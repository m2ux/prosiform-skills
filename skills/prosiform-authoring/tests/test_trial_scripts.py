"""Exercise the release gate, compiler ledger and native receipt projection without starting a model."""

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import call, patch
from urllib.parse import unquote

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))

from trial_observe import (  # noqa: E402
    CODEX_PERSISTENCE_TRUNCATION,
    observed_threads,
    related_claude,
    related_codex,
    report,
)
from trial_preflight import (  # noqa: E402
    RELEASE_SCRIPTS,
    SCRIPTS,
    TrialError,
    digest,
    validate_package,
    validate_release,
    validate_tools,
)
from trial_run import compile_case, native_command, native_run, run, run_case, verify_ledger  # noqa: E402


class TrialTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.package = self.root / "package"
        self.output = self.root / "native"
        self.case = {
            "name": "decision-log",
            "harness": "codex",
            "shim": "trials/shim.md",
            "presets": ["codex", "decision-log-only"],
            "inputs": "inputs.md",
            "workspace": "inputs",
            "root_model": "gpt-test",
            "effort": "high",
            "maximum_concurrent_subagents": 1,
            "timeout_seconds": 180,
            "expected_substitutions": 0,
            "contexts": [
                {"bundle": "trials/shim-codex+decision-log-only.bundle.md", "model": "gpt-test", "parent": None},
                {"bundle": "stages/decision-log.bundle.md", "model": "gpt-test", "parent": 0},
            ],
        }
        self.files = {}
        for path in ("target/trials/shim.md", "target/stages/decision-log.md", "inputs.md", "inputs/threads.md"):
            local = self.package / path
            local.parent.mkdir(parents=True, exist_ok=True)
            local.write_text("fixture\n")
            self.files[path] = digest(local)
        self.manifest = {
            "source_revision": "1" * 40,
            "files": self.files,
            "harnesses": {"codex": {}},
            "compiler": {"version": "pf 0.44.0 (prosiform-markdown)"},
            "cases": [self.case],
        }
        self.manifest_path = self.package / "manifest.json"
        self.freeze()
        self.release = {
            "approved_by_coordinator": True,
            "manifest_sha256": digest(self.manifest_path),
            "publication_commit": "2" * 40,
            "output": str(self.output),
            "cases": ["decision-log"],
            "maximum_contexts": 2,
            "attempts": 1,
        }
        for filename, key in zip(
            RELEASE_SCRIPTS, ("launcher_sha256", "observer_sha256", "preflight_sha256"), strict=True
        ):
            self.release[key] = digest(SCRIPTS / filename)

    def freeze(self):
        self.manifest_path.write_text(json.dumps(self.manifest))

    def validate(self, **changes):
        return validate_release(
            self.package, self.manifest, {**self.release, **changes}, self.output, check_publication=False
        )

    def test_an_explicit_release_selects_exactly_its_cases_in_order(self):
        second = {**self.case, "name": "repeat"}
        self.manifest["cases"].append(second)
        self.freeze()
        self.release["manifest_sha256"] = digest(self.manifest_path)
        self.assertEqual([self.case], self.validate())
        self.assertEqual([second, self.case], self.validate(cases=["repeat", "decision-log"], maximum_contexts=4))

    def test_validates_tools_only_for_released_cases(self):
        self.manifest["harnesses"]["claude"] = {}
        with patch("trial_preflight.validate_tool") as validate:
            validate_tools(self.manifest, [self.case])
        self.assertEqual(validate.call_args_list, [call("pf", self.manifest["compiler"]), call("codex", {})])

    def test_release_refuses_a_manifest_changed_after_parsing(self):
        self.manifest_path.write_text(json.dumps({**self.manifest, "source_revision": "3" * 40}))
        with self.assertRaisesRegex(TrialError, "changed during preflight"):
            self.validate(manifest_sha256=digest(self.manifest_path))

    def test_expected_effort_cannot_differ_from_the_configured_effort(self):
        self.case["observed_effort"] = "low"
        self.freeze()
        with self.assertRaisesRegex(TrialError, "observed effort"):
            validate_package(self.package, check_tools=False)

    def test_refuses_an_unreleased_case(self):
        with self.assertRaisesRegex(TrialError, "unknown or duplicate case"):
            self.validate(cases=["not-in-manifest"])
        with self.assertRaisesRegex(TrialError, "release is required"):
            self.validate(approved_by_coordinator=False)

    def test_refuses_over_budget_before_native_execution(self):
        with self.assertRaisesRegex(TrialError, "context budget"):
            self.validate(maximum_contexts=1)

    def test_refuses_reuse_or_redirect_of_one_attempt(self):
        with self.assertRaisesRegex(TrialError, "fresh output"):
            self.validate(output=str(self.root / "alternate"))
        self.output.mkdir()
        with self.assertRaisesRegex(TrialError, "fresh output"):
            self.validate()

    def test_refuses_changed_manifest_and_frozen_files(self):
        self.assertEqual(validate_package(self.package, check_tools=False), self.manifest)
        self.manifest_path.write_text(self.manifest_path.read_text() + "\n")
        with self.assertRaisesRegex(TrialError, "different manifest"):
            self.validate()
        (self.package / "inputs.md").write_text("changed")
        with self.assertRaisesRegex(TrialError, "contents changed"):
            validate_package(self.package, check_tools=False)

    def test_refuses_symlink_and_unpublished_manifest(self):
        (self.package / "linked-input").symlink_to(self.package / "inputs.md")
        with self.assertRaisesRegex(TrialError, "Unsupported package member"):
            validate_package(self.package, check_tools=False)
        with patch("trial_preflight.verify_publication", side_effect=TrialError("Unpublished")):
            with self.assertRaisesRegex(TrialError, "Unpublished"):
                validate_release(self.package, self.manifest, self.release, self.output)

    def test_rejects_model_override_and_context_path_escape(self):
        self.case["contexts"][1]["observed_model"] = "other-model"
        self.freeze()
        with self.assertRaisesRegex(TrialError, "resolve the selected model"):
            validate_package(self.package, check_tools=False)
        self.case["contexts"][1]["bundle"] = "../../unrelated.bundle.md"
        self.freeze()
        with self.assertRaisesRegex(TrialError, "relative path"):
            validate_package(self.package, check_tools=False)

    def make_ledger(self):
        bundle_root = self.root / "bundles"
        bundles = []
        for index, item in enumerate(self.case["contexts"]):
            path = bundle_root / item["bundle"]
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text("bundle fixture\n")
            bundle = {"file": item["bundle"], "role": "entry" if index == 0 else "dispatched", "sha256": digest(path)}
            if not index:
                bundle.update(
                    document=self.case["shim"],
                    selected=self.case["presets"],
                    dispatches=[
                        {"bundle": self.case["contexts"][1]["bundle"], "model": "gpt-test"},
                    ],
                )
            else:
                bundle.update(model="gpt-test", level="judgement")
            bundles.append(bundle)
        ledger = {
            "schema": 1,
            "build": {"tool": "pf", "version": "0.44.0", "profile": "prosiform-markdown"},
            "sources": [{"path": "trials/shim.md", "sha256": self.files["target/trials/shim.md"]}],
            "levels": [{"name": "judgement", "model": "gpt-test"}],
            "bundles": bundles,
        }
        path = bundle_root / "ledger.yaml"
        path.write_text(yaml.safe_dump(ledger))
        (bundle_root / "ledger.yaml.sha256").write_text(digest(path))
        return bundle_root

    def test_ledger_binds_child_to_level_model_and_compiled_parent(self):
        bundle_root = self.make_ledger()
        version = self.manifest["compiler"]["version"]
        self.assertEqual(len(verify_ledger(self.package / "target", bundle_root, self.case, version)["bundles"]), 2)
        self.case["contexts"][1]["model"] = "wrong-model"
        with self.assertRaisesRegex(TrialError, "child model or parent"):
            verify_ledger(self.package / "target", bundle_root, self.case, version)

    def test_duplicate_replacement_diagnostics_do_not_count_as_two_stand_ins(self):
        self.output.mkdir()
        self.case["expected_substitutions"] = 2
        note = {"code": "W_SUBST_USED", "resolved": "trials/stages/one.md"}

        def compiler_result(argv, *, stderr, **kwargs):
            stderr.write(json.dumps(note) + "\n" + json.dumps(note) + "\n")
            return subprocess.CompletedProcess(argv, 0)

        with patch("trial_run.subprocess.run", side_effect=compiler_result):
            with self.assertRaisesRegex(TrialError, "Unexpected compiler outcome"):
                compile_case(self.package / "target", self.output, self.case, {"path": "/usr/bin/pf"})

    def test_unobserved_case_stops_the_release_before_the_next_launch(self):
        self.manifest["cases"].append({**self.case, "name": "repeat"})
        self.freeze()
        self.release.update(
            manifest_sha256=digest(self.manifest_path), cases=["decision-log", "repeat"], maximum_contexts=4
        )
        release_path = self.root / "release.json"
        release_path.write_text(json.dumps(self.release))
        with (
            patch("trial_preflight.verify_publication"),
            patch("trial_run.validate_tools"),
            patch("trial_run.compile_case", return_value=self.make_ledger()),
            patch("trial_run.run_case", side_effect=TrialError("Unverified context count")) as run_native,
        ):
            self.assertFalse(run(self.package, release_path, self.output))
        run_native.assert_called_once()
        self.assertFalse((self.output / "repeat/execution.json").exists())
        self.assertEqual((self.output / "release.json").read_bytes(), release_path.read_bytes())
        self.assertIn("## repeat\n\nStatus `unstarted`", (self.output / "report.md").read_text())

    def test_native_command_uses_a_fixed_client_and_its_concurrency_limit(self):
        command = native_command("/usr/bin/codex", self.case, self.output, "root", self.output, self.root / "bundles")
        self.assertIn("agents.max_concurrent_threads_per_session=1", command)
        self.assertIn("workspace-write", command)
        self.assertIn("sandbox_workspace_write.network_access=false", command)
        self.assertIn("--ignore-user-config", command)

    def test_claude_guide_reaches_root_and_children_without_shell_tools(self):
        self.case["harness"] = "claude"
        bundle_root = self.root / "bundles"
        command = native_command("/usr/bin/claude", self.case, self.output, "root", self.output, bundle_root)
        self.assertIn("--restricted", command)
        self.assertIn("--strict-mcp-config", command)
        self.assertEqual(command[command.index("--tools") + 1], "Read,Write,Edit,Agent")
        root = command[command.index("--append-system-prompt") + 1]
        child = command[command.index("--append-subagent-system-prompt") + 1]
        self.assertEqual(root, child)
        self.assertIn(str(bundle_root.parent / "compiler-guide.txt"), child)
        self.assertIn(
            f"Write(/{bundle_root.parent}/**)",
            json.loads(command[command.index("--settings") + 1])["permissions"]["deny"],
        )

    def test_claude_effort_environment_binds_cross_model_children(self):
        self.case["harness"] = "claude"
        self.output.mkdir()
        (self.output / "prompt.md").write_text("Trial fixture")
        with (
            patch.dict("trial_run.os.environ", {"CLAUDE_CODE_EFFORT_LEVEL": "low"}),
            patch("trial_run.subprocess.Popen") as start,
        ):
            process = start.return_value.__enter__.return_value
            process.poll.return_value = 0
            process.returncode = 0
            native_run(self.case, self.output, self.output, ["claude"], "root", "/usr/bin/pf")
        self.assertEqual(start.call_args.kwargs["env"]["CLAUDE_CODE_EFFORT_LEVEL"], "high")

    def claude_journals(self, bundle_root, workspace=None):
        self.case["harness"] = "claude"
        self.case["contexts"][0].update(model="opus", observed_model="claude-opus-5-5")
        self.case["contexts"][1].update(model="haiku", observed_model="claude-haiku-5-5")
        workspace = workspace or self.output
        project = self.root / "projects/workspace"
        children = project / "root/subagents"
        children.mkdir(parents=True)
        for index, identity in enumerate(("root", "child")):
            bundle = bundle_root / self.case["contexts"][index]["bundle"]
            meta = {"sessionId": "root", "cwd": str(workspace), **({"agentId": identity} if index else {})}
            assistant = {**meta, "type": "assistant", "effort": "high"}
            message = {
                "id": f"message-{identity}",
                "model": self.case["contexts"][index]["observed_model"],
                "usage": {"input_tokens": 10, "output_tokens": 5},
            }

            def user_result(content):
                return {**meta, "type": "user", "message": {"content": [content]}}

            rows = [
                {**meta, "type": "user", "message": {"content": f"Follow {bundle}"}},
                {
                    **assistant,
                    "message": {
                        **message,
                        "content": [
                            {
                                "type": "tool_use",
                                "id": "tool-read",
                                "name": "Read",
                                "input": {"file_path": str(bundle)},
                            },
                        ],
                    },
                },
                user_result({"type": "tool_result", "tool_use_id": "tool-read", "content": "1\tbundle fixture\n2\t"}),
            ]
            if not index:
                rows.extend(
                    [
                        {
                            **assistant,
                            "message": {
                                **message,
                                "content": [
                                    {
                                        "type": "tool_use",
                                        "id": "tool-spawn",
                                        "name": "Agent",
                                        "input": {"model": "haiku"},
                                    },
                                ],
                            },
                        },
                        {
                            **user_result({"type": "tool_result", "tool_use_id": "tool-spawn", "content": "written"}),
                            "toolUseResult": {"status": "completed", "agentId": "child"},
                        },
                    ]
                )
            journal = children / "agent-child.jsonl" if index else project / "root.jsonl"
            journal.write_text("\n".join(map(json.dumps, rows)) + "\n")
        sidecar = children / "agent-child.meta.json"
        sidecar.write_text(json.dumps({"toolUseId": "tool-spawn", "spawnDepth": 1, "finished": True}))
        return sidecar

    def test_claude_joins_finished_sidecar_to_parent_result_and_bundle_read(self):
        bundle_root = self.make_ledger()
        sidecar = self.claude_journals(bundle_root)
        lineage = related_claude(self.root / "projects", self.output, "root", 0)
        result = observed_threads(self.case, lineage, bundle_root, self.output)
        self.assertEqual(result[1]["parent"], "root")
        self.assertEqual(result[1]["bundle_evidence"], "completed read")
        self.assertEqual(result[1]["observed_model"], "claude-haiku-5-5")
        self.assertEqual(result[1]["agent_metadata_sha256"], digest(sidecar))

        child = lineage["child"]["path"]
        child.write_text(child.read_text().replace("bundle fixture", "partial fixture"))
        with self.assertRaisesRegex(TrialError, "No native context identified the bundle"):
            observed_threads(self.case, lineage, bundle_root, self.output)

    def test_claude_counts_live_child_but_refuses_unfinished_sidecar(self):
        sidecar = self.claude_journals(self.make_ledger())
        sidecar.write_text(json.dumps({"toolUseId": "tool-spawn", "spawnDepth": 1, "finished": False}))
        self.assertEqual(len(related_claude(self.root / "projects", self.output, "root", 0, live=True)), 2)
        with self.assertRaisesRegex(TrialError, "inconsistent Claude spawn receipt"):
            related_claude(self.root / "projects", self.output, "root", 0)

    def test_claude_verifies_lineage_from_retained_journals_and_sidecars(self):
        bundle_root = self.make_ledger()
        workspace = self.output / "workspace"
        self.claude_journals(bundle_root, workspace)
        lineage = related_claude(self.root / "projects", workspace, "root", 0, live=True)
        self.output.mkdir()
        self.manifest["compiler"]["path"] = "/usr/bin/pf"
        self.manifest["harnesses"]["claude"] = {"path": "/usr/bin/claude"}
        self.case["root_model"] = "opus"
        result = {"type": "result", "session_id": "root", "is_error": False, "subtype": "success"}
        (self.output / "events.jsonl").write_text(json.dumps(result) + "\n")
        with (
            patch("trial_run.uuid.uuid4", return_value="root"),
            patch("trial_run.verify_ledger"),
            patch("trial_run.subprocess.check_output", return_value=b"Compiler guidance"),
            patch("trial_run.native_run", return_value={"exit": 0, "stop_reason": None, "started_at": 0}),
            patch("trial_run.discover", side_effect=[lineage]) as discover,
        ):
            execution = run_case(
                self.package, self.case, self.output, bundle_root, digest(bundle_root / "ledger.yaml"), self.manifest
            )
        discover.assert_called_once()
        child = execution["threads"][1]
        self.assertEqual(child["parent"], "root")
        self.assertEqual(child["agent_metadata_sha256"], digest(self.output / child["agent_metadata"]))

    def test_claude_read_keeps_unicode_separators_in_bundle_bytes(self):
        bundle_root = self.make_ledger()
        self.claude_journals(bundle_root)
        lineage = related_claude(self.root / "projects", self.output, "root", 0)
        child_bundle = bundle_root / self.case["contexts"][1]["bundle"]
        child_bundle.write_text("before\u2028after\n")
        journal = lineage["child"]["path"]
        journal.write_text(journal.read_text().replace("bundle fixture", r"before\u2028after"))

        threads = observed_threads(self.case, lineage, bundle_root, self.output)
        self.assertEqual(threads[1]["bundle_evidence"], "completed read")

    def make_journals(self, bundle_root, child_model="gpt-test"):
        folder = self.root / "sessions/2026/12/12"
        folder.mkdir(parents=True)
        for index, identity in enumerate(("root", "child")):
            source = {"subagent": {"thread_spawn": {"parent_thread_id": "root"}}} if index else "cli"
            rows = [
                {"type": "session_meta", "payload": {"id": identity, "source": source, "cwd": str(self.output)}},
                {"type": "turn_context", "payload": {"model": child_model if index else "gpt-test", "effort": "high"}},
                {
                    "type": "response_item",
                    "payload": {
                        "type": "message",
                        "role": "user",
                        "content": [
                            {"type": "input_text", "text": str(bundle_root / self.case["contexts"][index]["bundle"])},
                        ],
                    },
                },
                *(
                    []
                    if index
                    else [{"type": "response_item", "payload": {"type": "function_call", "name": "spawn_agent"}}]
                ),
                {
                    "type": "event_msg",
                    "payload": {"type": "token_count", "info": {"total_token_usage": {"input_tokens": 3}}},
                },
                {
                    "type": "event_msg",
                    "payload": {"type": "token_count", "info": {"total_token_usage": {"input_tokens": 5}}},
                },
                {"type": "event_msg", "payload": {"type": "task_complete"}},
            ]
            (folder / f"{identity}.jsonl").write_text("\n".join(map(json.dumps, rows)) + "\n")
        (folder / "other.jsonl").write_text('{"payload":{"id":"other","source":{"subagent":"compact"}}}\n')
        (folder / "unreadable.jsonl").write_text("not json")
        return related_codex(self.root / "sessions", self.output, "root", 0)

    def test_guarded_discovery_and_observation_count_cumulative_usage_once(self):
        bundle_root = self.make_ledger()
        lineage = self.make_journals(bundle_root)
        self.output.mkdir()
        self.assertEqual(set(lineage), {"root", "child"})
        result = observed_threads(self.case, lineage, bundle_root, self.output)
        self.assertEqual([thread["usage"] for thread in result], [{"input_tokens": 5}, {"input_tokens": 5}])
        self.assertEqual(result[1]["parent"], "root")
        self.assertEqual(result[1]["observed_model"], "gpt-test")

    def test_case_observes_the_retained_journals(self):
        bundle_root = self.make_ledger()
        lineage = self.make_journals(bundle_root)
        self.output.mkdir()
        self.manifest["compiler"]["path"] = "/usr/bin/pf"
        self.manifest["harnesses"]["codex"]["path"] = "/usr/bin/codex"
        exit_receipt = {"exit": 0, "stop_reason": None, "started_at": 10}
        with (
            patch("trial_run.native_run", return_value=exit_receipt),
            patch("trial_run.discover", return_value=lineage) as discover,
        ):
            result = run_case(
                self.package, self.case, self.output, bundle_root, digest(bundle_root / "ledger.yaml"), self.manifest
            )
        discover.assert_called_once()
        for thread in result["threads"]:
            retained = self.output / thread["journal"]
            self.assertEqual(lineage[thread["id"]]["path"], retained)
            self.assertEqual(thread["sha256"], digest(retained))

    def test_case_refuses_a_compiler_ledger_changed_during_execution(self):
        bundle_root = self.make_ledger()
        lineage = self.make_journals(bundle_root)
        self.output.mkdir()
        self.manifest["compiler"]["path"] = "/usr/bin/pf"
        self.manifest["harnesses"]["codex"]["path"] = "/usr/bin/codex"

        def change_ledger(*args):
            ledger = bundle_root / "ledger.yaml"
            ledger.write_text(ledger.read_text() + "\n")
            (bundle_root / "ledger.yaml.sha256").write_text(digest(ledger))
            return {"exit": 0, "stop_reason": None, "started_at": 10}

        with (
            patch("trial_run.native_run", side_effect=change_ledger),
            patch("trial_run.discover", return_value=lineage),
        ):
            with self.assertRaisesRegex(TrialError, "Compiler ledger changed"):
                run_case(
                    self.package,
                    self.case,
                    self.output,
                    bundle_root,
                    digest(bundle_root / "ledger.yaml"),
                    self.manifest,
                )

    def test_observation_refuses_wrong_model_or_missing_thread(self):
        bundle_root = self.make_ledger()
        lineage = self.make_journals(bundle_root, child_model="a-different-model")
        self.output.mkdir()
        with self.assertRaisesRegex(TrialError, "wrong observed model"):
            observed_threads(self.case, lineage, bundle_root, self.output)
        with self.assertRaisesRegex(TrialError, "context count differs"):
            observed_threads(self.case, {"root": lineage["root"]}, bundle_root, self.output)

    def test_encrypted_child_prompt_requires_a_completed_read_of_the_exact_bundle(self):
        bundle_root = self.make_ledger()
        lineage = self.make_journals(bundle_root)
        self.output.mkdir()
        bundle = bundle_root / self.case["contexts"][1]["bundle"]
        child = lineage["child"]["path"]
        rows = [json.loads(line) for line in child.read_text().splitlines()]
        for row in rows:
            if row["type"] == "response_item" and row["payload"]["type"] == "message":
                row["payload"]["content"][0]["text"] = "encrypted launch prompt"
        read = {
            "type": "CommandExecution",
            "status": "completed",
            "exit_code": 0,
            "cwd": self.output.as_uri(),
            "parsed_cmd": [{"type": "read", "path": str(bundle)}],
            "aggregated_output": "truncated output",
        }
        rows.append({"type": "event_msg", "payload": {"type": "item_completed", "item": read}})
        child.write_text("\n".join(map(json.dumps, rows)) + "\n")
        with self.assertRaisesRegex(TrialError, "No native context identified"):
            observed_threads(self.case, lineage, bundle_root, self.output)
        read["aggregated_output"] = bundle.read_text()
        child.write_text("\n".join(map(json.dumps, rows)) + "\n")
        result = observed_threads(self.case, lineage, bundle_root, self.output)
        self.assertEqual(result[1]["bundle_evidence"], "completed read")

        bundle.write_text("prefix\n" + "large body\n" * 8000 + "suffix\n")
        marker = CODEX_PERSISTENCE_TRUNCATION.decode()
        command = f"cat {bundle}"
        read["command"] = ["/bin/bash", "-lc", command]
        read["parsed_cmd"][0]["cmd"] = command
        read["aggregated_output"] = "prefix\n" + marker + "suffix\n"
        child.write_text("\n".join(map(json.dumps, rows)) + "\n")
        result = observed_threads(self.case, lineage, bundle_root, self.output)
        self.assertEqual(result[1]["bundle_evidence"], "completed read with truncated journal output")

        read["aggregated_output"] = "prefix\n" + marker + "different suffix\n"
        child.write_text("\n".join(map(json.dumps, rows)) + "\n")
        with self.assertRaisesRegex(TrialError, "No native context identified"):
            observed_threads(self.case, lineage, bundle_root, self.output)

        read["command"][-1] = f"sed -n '1,20p' {bundle}"
        read["parsed_cmd"][0]["cmd"] = read["command"][-1]
        read["aggregated_output"] = "prefix\n" + marker + "suffix\n"
        child.write_text("\n".join(map(json.dumps, rows)) + "\n")
        with self.assertRaisesRegex(TrialError, "No native context identified"):
            observed_threads(self.case, lineage, bundle_root, self.output)

    def test_failed_preparation_report_has_only_resolving_links(self):
        self.output.mkdir()
        (self.output / "release.json").write_text("{}")
        (self.output / "preparation-failure.json").write_text("{}")
        report(self.output, self.manifest, [self.case], [])
        report_text = (self.output / "report.md").read_text()
        for line in report_text.splitlines():
            if "](" in line:
                self.assertTrue((self.output / unquote(line.split("](", 1)[1].split(")", 1)[0])).exists())
        self.assertIn("Status `unstarted`", report_text)

    def test_report_links_the_claude_guide_outside_the_bundle_set(self):
        compiler_output = self.output / self.case["name"] / "compile"
        bundle_set = compiler_output / "entry.bundles"
        bundle_set.mkdir(parents=True)
        (bundle_set / "ledger.yaml").write_text("sources: []\nbundles: []\n")
        (compiler_output / "compiler-guide.txt").write_text("Compiler guidance")
        (self.output / "release.json").write_text("{}")

        report(self.output, self.manifest, [self.case], [])

        self.assertIn(
            "[Compiler guidance](decision-log/compile/compiler-guide.txt)",
            (self.output / "report.md").read_text(),
        )


if __name__ == "__main__":
    unittest.main()
