"""Compile and execute the cases in a revision-bound trial release."""

import argparse
import json
import os
import shutil
import signal
import subprocess
import time
import uuid
from pathlib import Path

import yaml
from trial_observe import bind_claude_lineage, discover, json_lines, observed_threads, report
from trial_preflight import (
    TrialError,
    digest,
    parse_object,
    relative,
    require,
    validate_package,
    validate_release,
    validate_tools,
)


def write_json(path, data):
    path.write_text(json.dumps(data, indent=2) + "\n")


def verify_snapshot(package, manifest, manifest_sha256):
    require(
        digest(package / "manifest.json") == manifest_sha256
        and validate_package(package, check_tools=False) == manifest,
        "Frozen package changed",
    )


def verify_ledger(target, bundle_root, case, compiler_version):
    ledger_path = bundle_root / "ledger.yaml"
    recorded_digest = (bundle_root / "ledger.yaml.sha256").read_text().split()[0]
    require(recorded_digest == digest(ledger_path), "Compiler ledger digest differs")
    ledger = yaml.safe_load(ledger_path.read_text())
    build = ledger["build"]
    require(
        f"{build['tool']} {build['version']} ({build['profile']})" == compiler_version,
        "Compiler ledger build differs from the release",
    )
    require(ledger["schema"] == 1, "Unsupported compiler ledger schema")

    for source in ledger["sources"]:
        source_path = target / relative(source["path"])
        require(digest(source_path) == source["sha256"], f"Compiler source bytes differ for {source['path']}")
    bundles = {bundle["file"]: bundle for bundle in ledger["bundles"]}
    require(len(bundles) == len(ledger["bundles"]), "Compiler ledger repeats a bundle path")
    for path, bundle in bundles.items():
        require(digest(bundle_root / relative(path)) == bundle["sha256"], f"Compiler bundle bytes differ for {path}")
    entries = [bundle for bundle in bundles.values() if bundle["role"] == "entry"]
    contexts = case["contexts"]
    require(
        len(entries) == 1
        and entries[0]["document"] == case["shim"]
        and entries[0]["file"] == contexts[0]["bundle"]
        and entries[0]["selected"] == case["presets"],
        "Compiler entry differs from the released shim and presets",
    )
    levels = {level["name"]: level["model"] for level in ledger["levels"] or []}
    for context in contexts[1:]:
        bundle = bundles[context["bundle"]]
        parent = bundles[contexts[context["parent"]]["bundle"]]
        model = context["model"]
        require(
            bundle["role"] == "dispatched"
            and bundle["model"] == model
            and levels[bundle["level"]] == model
            and any(
                edge.get("bundle") == bundle["file"] and edge.get("model") == model
                for edge in parent.get("dispatches", [])
            ),
            f"Released child model or parent differs from the compiler ledger for {bundle['file']}",
        )
    return ledger


def compile_case(target, case_dir, case, compiler):
    destination = case_dir / "compile"
    selection = ", ".join(case["presets"])
    reference = f'[Entry]({case["shim"]} "{selection}")'
    command = [compiler["path"], "-d", "json", "--ledger", "-o", str(destination), reference]
    write_json(case_dir / "compile-invocation.json", {"argv": command, "cwd": str(target)})
    with (
        (case_dir / "compile-stdout.log").open("x") as stdout,
        (case_dir / "compile-diagnostics.jsonl").open("x") as stderr,
    ):
        result = subprocess.run(command, cwd=target, stdout=stdout, stderr=stderr, timeout=case["timeout_seconds"])
    diagnostics = [
        json.loads(line) for line in (case_dir / "compile-diagnostics.jsonl").read_text().splitlines() if line
    ]
    require(
        result.returncode == 0
        and [entry["code"] for entry in diagnostics] == ["W_SUBST_USED"] * case["expected_substitutions"]
        and all(isinstance(entry.get("resolved"), str) and entry["resolved"] for entry in diagnostics)
        and len({entry["resolved"] for entry in diagnostics}) == len(diagnostics),
        f"Unexpected compiler outcome for {case['name']}",
    )
    bundle_dirs = list(destination.glob("*.bundles"))
    require(len(bundle_dirs) == 1, "Compiler must publish one bundle set")
    bundle_root = bundle_dirs[0]
    verify_ledger(target, bundle_root, case, compiler["version"])
    return bundle_root


def maximum_depth(case):
    depth = [0]
    for context in case["contexts"][1:]:
        depth.append(depth[context["parent"]] + 1)
    return max(1, max(depth))


def native_command(client, case, workspace, session, case_dir, bundle_root):
    model = case["root_model"]
    if case["harness"] == "codex":
        settings = {
            "model_reasoning_effort": case["effort"],
            "features.memories": False,
            "features.multi_agent_v2": False,
            "agents.enabled": len(case["contexts"]) > 1,
            "agents.max_depth": maximum_depth(case),
            "agents.max_concurrent_threads_per_session": max(1, case["maximum_concurrent_subagents"]),
            "agents.default_subagent_reasoning_effort": case["effort"],
            "sandbox_workspace_write.network_access": False,
            "web_search": "disabled",
        }
        options = [part for key, value in settings.items() for part in ("-c", f"{key}={json.dumps(value)}")]
        return [
            client,
            "--no-daemon",
            "--ask-for-approval",
            "never",
            "exec",
            "--ignore-user-config",
            "--skip-git-repo-check",
            "--cd",
            str(workspace),
            "--sandbox",
            "workspace-write",
            "--model",
            model,
            *options,
            "--json",
            "--output-last-message",
            str(case_dir / "answer.md"),
            "-",
        ]

    tools = "Read,Write,Edit,Agent" if len(case["contexts"]) > 1 else "Read,Write,Edit"
    # Claude can read the compiler evidence while edits remain confined to the run folder.
    compile_folder = bundle_root.parent
    read_only = [f"{tool}(/{compile_folder}/**)" for tool in ("Write", "Edit")]
    transport = (
        f"The exact output of invoking pf with no arguments is in {compile_folder / 'compiler-guide.txt'}. "
        "Read that file to follow the bundle's compiler guidance. "
        "For a Prosiform ⇉ dispatch use the Agent tool with subagent_type general-purpose, "
        "the published model alias, and run_in_background false. Hand it the absolute bundle path and its Given inputs."
    )
    return [
        client,
        "--print",
        "--restricted",
        "--strict-mcp-config",
        "--mcp-config",
        '{"mcpServers":{}}',
        "--session-id",
        session,
        "--permission-mode",
        "acceptEdits",
        "--permission-prompts",
        "none",
        "--disable-slash-commands",
        "--tools",
        tools,
        "--add-dir",
        str(compile_folder),
        "--settings",
        json.dumps({"permissions": {"deny": read_only}}),
        "--append-system-prompt",
        transport,
        "--append-subagent-system-prompt",
        transport,
        "--model",
        model,
        "--effort",
        case["effort"],
        "--output-format",
        "stream-json",
        "--verbose",
    ]


def stop(process):
    try:
        os.killpg(process.pid, signal.SIGTERM)
        process.wait(timeout=5)
    except subprocess.TimeoutExpired:
        os.killpg(process.pid, signal.SIGKILL)
        process.wait()
    except ProcessLookupError:
        process.wait()


def native_run(case, case_dir, workspace, command, session, compiler):
    env = {**os.environ, "PATH": str(Path(compiler).parent) + os.pathsep + os.environ.get("PATH", os.defpath)}
    if case["harness"] == "claude":
        env["CLAUDE_CODE_EFFORT_LEVEL"] = case["effort"]
        env["CLAUDE_CODE_MAX_CONCURRENT_SUBAGENTS"] = str(max(1, case["maximum_concurrent_subagents"]))
        env["CLAUDE_CODE_MAX_SUBAGENT_SPAWN_DEPTH"] = str(maximum_depth(case))
    began = time.monotonic()
    started_at = time.time()
    reason = None
    with (
        (case_dir / "prompt.md").open() as prompt,
        (case_dir / "events.jsonl").open("x") as events,
        (case_dir / "stderr.log").open("x") as stderr,
    ):
        with subprocess.Popen(
            command, stdin=prompt, stdout=events, stderr=stderr, cwd=workspace, env=env, start_new_session=True
        ) as process:
            try:
                while process.poll() is None:
                    if time.monotonic() - began > case["timeout_seconds"]:
                        reason = "The released case timed out"
                    elif len(discover(case, case_dir, workspace, session, started_at, live=True)) > len(
                        case["contexts"]
                    ):
                        reason = "The native case exceeded its planned context count"
                    if reason:
                        stop(process)
                        break
                    time.sleep(0.5)
            except BaseException:
                stop(process)
                raise
    return {
        "exit": process.returncode,
        "elapsed_seconds": time.monotonic() - began,
        "started_at": started_at,
        "stop_reason": reason,
    }


def run_case(package, case, case_dir, bundle_root, ledger_sha256, manifest):
    ledger_path = bundle_root / "ledger.yaml"
    require(digest(ledger_path) == ledger_sha256, "Compiler ledger changed before native execution")
    verify_ledger(package / "target", bundle_root, case, manifest["compiler"]["version"])
    workspace = case_dir / "workspace"
    shutil.copytree(package / relative(case["workspace"]), workspace)
    bundle = bundle_root / relative(case["contexts"][0]["bundle"])
    compiler_guide = None
    guide_sha256 = None
    if case["harness"] == "claude":
        compiler_guide = bundle_root.parent / "compiler-guide.txt"
        compiler_guide.write_bytes(subprocess.check_output([manifest["compiler"]["path"]], cwd=workspace, timeout=30))
        guide_sha256 = digest(compiler_guide)
    prompt = (package / relative(case["inputs"])).read_text()
    (case_dir / "prompt.md").write_text(
        f"Follow the compiled entry at {bundle}. The run folder is {workspace}.\n"
        "Pass the absolute path of the child bundle to each dispatched stage. Use fresh child contexts.\n\n" + prompt
    )
    session = str(uuid.uuid4())
    command = native_command(
        manifest["harnesses"][case["harness"]]["path"], case, workspace, session, case_dir, bundle_root
    )
    write_json(
        case_dir / "invocation.json",
        {
            "argv": command,
            "cwd": str(workspace),
            "bundle_sha256": digest(bundle),
            "bundle": str(bundle),
            "compiler_ledger_sha256": ledger_sha256,
            "case": case["name"],
            **(
                {"compiler_guide_sha256": guide_sha256, "claude_effort_level": case["effort"]} if compiler_guide else {}
            ),
        },
    )
    execution = native_run(case, case_dir, workspace, command, session, manifest["compiler"]["path"])
    write_json(case_dir / "native-exit.json", execution)
    lineage = discover(case, case_dir, workspace, session, execution["started_at"], live=bool(compiler_guide))
    receipts = case_dir / "threads"
    receipts.mkdir()
    for identity, journal in lineage.items():
        for field, suffix in (("path", ".jsonl"), ("metadata", ".meta.json")):
            if field in journal:
                retained = receipts / f"{identity}{suffix}"
                shutil.copyfile(journal[field], retained)
                journal[field] = retained
    require(
        execution["exit"] == 0 and execution["stop_reason"] is None,
        execution["stop_reason"] or f"The native client exited {execution['exit']}",
    )
    if compiler_guide:
        require(digest(compiler_guide) == guide_sha256, "Compiler guidance changed during native execution")
        bind_claude_lineage(lineage, workspace, session)
        results = [row for row in json_lines(case_dir / "events.jsonl") if row.get("type") == "result"]
        require(
            len(results) == 1
            and results[0].get("session_id") == session
            and results[0].get("is_error") is False
            and results[0].get("subtype") == "success",
            "Missing successful Claude session result",
        )
    execution["threads"] = observed_threads(case, lineage, bundle_root, workspace)
    require(digest(ledger_path) == ledger_sha256, "Compiler ledger changed during native execution")
    verify_ledger(package / "target", bundle_root, case, manifest["compiler"]["version"])
    return execution


def run(package, release_path, output):
    manifest = validate_package(package, check_tools=False)
    release_bytes = release_path.read_bytes()
    release = parse_object(release_bytes, release_path)
    cases = validate_release(package, manifest, release, output)
    output.mkdir()
    (output / "release.json").write_bytes(release_bytes)
    snapshot = output / "package"
    results = []
    errors = (TrialError, ValueError, OSError, KeyError, TypeError, subprocess.SubprocessError, yaml.YAMLError)
    try:
        shutil.copytree(package, snapshot, symlinks=True)
        verify_snapshot(snapshot, manifest, release["manifest_sha256"])
        validate_tools(manifest, cases)
        bundles = {}
        for case in cases:
            case_dir = output / case["name"]
            case_dir.mkdir()
            bundle_root = compile_case(snapshot / "target", case_dir, case, manifest["compiler"])
            bundles[case["name"]] = bundle_root, digest(bundle_root / "ledger.yaml")
        for case in cases:
            case_dir = output / case["name"]
            try:
                verify_snapshot(snapshot, manifest, release["manifest_sha256"])
                bundle_root, ledger_sha256 = bundles[case["name"]]
                execution = run_case(snapshot, case, case_dir, bundle_root, ledger_sha256, manifest)
                verify_snapshot(snapshot, manifest, release["manifest_sha256"])
                execution["status"] = "observed"
            except errors as error:
                execution = {"status": "failed", "reason": str(error)}
            execution["case"] = case["name"]
            write_json(case_dir / "execution.json", execution)
            results.append(execution)
            if execution["status"] != "observed":
                break
    except errors as error:
        write_json(output / "preparation-failure.json", {"status": "failed", "reason": str(error)})
        raise
    finally:
        report(output, manifest, cases, results)
    return all(result["status"] == "observed" for result in results)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--package", type=Path, required=True)
    parser.add_argument("--release-record", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    try:
        return 0 if run(args.package.resolve(), args.release_record.resolve(), args.output.resolve()) else 1
    except (TrialError, ValueError, OSError, KeyError, TypeError, subprocess.SubprocessError, yaml.YAMLError) as error:
        parser.exit(1, f"Trial failed: {error}\n")


if __name__ == "__main__":
    raise SystemExit(main())
