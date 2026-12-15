"""Attribute native trial journals to their released contexts and render the evidence index."""

import hashlib
import json
import os
import re
import shlex
from collections import Counter
from pathlib import Path
from urllib.parse import quote

import yaml
from trial_preflight import TrialError, digest, integer, load_object, relative, require

THREAD_ID = re.compile(r"[A-Za-z0-9][A-Za-z0-9-]{0,127}\Z")
CODEX_PERSISTENCE_TRUNCATION = b"\n... command output truncated for persistence ...\n"


def mapping(value):
    return value if isinstance(value, dict) else {}


def json_lines(path, *, live=False):
    with path.open() as stream:
        for line in stream:
            if live and not line.endswith("\n"):
                break
            if line.strip():
                value = json.loads(line)
                require(isinstance(value, dict), f"Malformed native journal row in {path.name}")
                yield value


def fresh_file(path, started):
    return not path.is_symlink() and path.is_file() and path.stat().st_mtime >= started - 1


def related_codex(folder, workspace, root, started):
    known, duplicates = {}, set()
    for path in folder.glob("*/*/*/*.jsonl"):
        if not fresh_file(path, started):
            continue
        try:
            with path.open() as stream:
                row = json.loads(stream.readline())
        except (ValueError, OSError):
            continue
        meta = mapping(mapping(row).get("payload"))
        identity = meta.get("id")
        if not isinstance(identity, str) or not THREAD_ID.fullmatch(identity):
            continue
        parent = mapping(mapping(mapping(meta.get("source")).get("subagent")).get("thread_spawn")).get(
            "parent_thread_id"
        )
        if parent is not None and not isinstance(parent, str):
            continue
        if identity in known:
            duplicates.add(identity)
        known[identity] = {"id": identity, "parent": parent, "path": path, "cwd": meta.get("cwd")}
    root_record = known.get(root)
    if root_record is None:
        return {}
    require(
        root_record["parent"] is None and root_record["cwd"] == str(workspace),
        "Native root does not belong to the case",
    )
    lineage = {root: root_record}
    while True:
        children = {
            identity: row for identity, row in known.items() if identity not in lineage and row["parent"] in lineage
        }
        if not children:
            break
        lineage.update(children)
    require(not duplicates.intersection(lineage), "Duplicate native journal for a trial thread")
    return lineage


def claude_content(row):
    content = mapping(row.get("message")).get("content")
    return [item for item in content if isinstance(item, dict)] if isinstance(content, list) else []


def related_claude(folder, workspace, root, started, *, live=False):
    roots = [path for path in folder.glob(f"*/{root}.jsonl") if fresh_file(path, started)]
    if not roots:
        return {}
    require(len(roots) == 1, "Ambiguous Claude root transcript")
    first = next((row for row in json_lines(roots[0], live=live) if row.get("cwd")), None)
    if first is None:
        return {}
    require(
        first.get("sessionId") == root and first["cwd"] == str(workspace), "Claude root does not belong to the case"
    )
    lineage = {root: {"id": root, "parent": None, "path": roots[0], "depth": 0}}
    subagents = roots[0].parent / root / "subagents"
    for path in sorted(subagents.glob("agent-*.jsonl")):
        if fresh_file(path, started):
            identity = path.stem.removeprefix("agent-")
            require(THREAD_ID.fullmatch(identity), "Invalid Claude agent identity")
            lineage[identity] = {"id": identity, "path": path, "parent": None}
            metadata = path.with_suffix(".meta.json")
            if fresh_file(metadata, started):
                lineage[identity]["metadata"] = metadata

    # Count live contexts before their sidecars and tool results are complete.
    if not live:
        bind_claude_lineage(lineage, workspace, root)
    return lineage


def bind_claude_lineage(lineage, workspace, root):
    require(root in lineage, "Missing Claude root journal")
    call_to_parent, completed = {}, {}
    for identity, journal in lineage.items():
        events = [row for row in json_lines(journal["path"]) if row.get("type") in {"assistant", "user"}]
        require(
            events
            and all(row.get("sessionId") == root and row.get("cwd") == str(workspace) for row in events)
            and (identity == root or all(row.get("agentId") == identity for row in events)),
            "Claude journal does not belong to the case",
        )
        for row in events:
            for content in claude_content(row):
                call = content.get("id")
                if content.get("type") == "tool_use" and content.get("name") in {"Agent", "Task"}:
                    require(
                        isinstance(call, str) and call not in call_to_parent, "Duplicate or invalid Claude tool-use ID"
                    )
                    call_to_parent[call] = identity
                result = mapping(row.get("toolUseResult"))
                if (
                    content.get("type") == "tool_result"
                    and not content.get("is_error")
                    and result.get("status") == "completed"
                ):
                    completed[content.get("tool_use_id")] = (identity, result.get("agentId"))

    bound_calls = set()
    for identity, journal in lineage.items():
        if identity == root:
            continue
        metadata = journal.get("metadata")
        require(metadata is not None, f"Missing Claude agent metadata for {identity}")
        sidecar = load_object(metadata)
        call, depth = sidecar.get("toolUseId"), sidecar.get("spawnDepth")
        parent = call_to_parent.get(call) if isinstance(call, str) else None
        require(
            parent is not None
            and call not in bound_calls
            and completed.get(call) == (parent, identity)
            and sidecar.get("finished") is True
            and integer(depth, 1),
            f"Missing or inconsistent Claude spawn receipt for {identity}",
        )
        bound_calls.add(call)
        journal.update(parent=parent, depth=depth)
    for journal in lineage.values():
        parent = journal["parent"]
        require(parent is None or lineage[parent]["depth"] + 1 == journal["depth"], "Inconsistent Claude spawn depth")


def discover(case, case_dir, workspace, session, started, *, live=False):
    if case["harness"] == "codex":
        root = next(
            (
                row.get("thread_id")
                for row in json_lines(case_dir / "events.jsonl", live=live)
                if row.get("type") == "thread.started"
            ),
            None,
        )
        if not root:
            return {}
        require(isinstance(root, str) and THREAD_ID.fullmatch(root), "Invalid native root identity")
        folder = Path(os.environ.get("CODEX_HOME", Path.home() / ".codex")) / "sessions"
        return related_codex(folder, workspace, root, started)
    folder = Path(os.environ.get("CLAUDE_CONFIG_DIR", Path.home() / ".claude")) / "projects"
    return related_claude(folder, workspace, session, started, live=live)


def codex_read_receipt(item, workspace, bundles):
    if (
        item.get("type") != "CommandExecution"
        or item.get("status") != "completed"
        or item.get("exit_code") != 0
        or item.get("cwd") not in {str(workspace), workspace.as_uri()}
    ):
        return None
    commands = item.get("parsed_cmd")
    output = item.get("aggregated_output")
    if not isinstance(commands, list) or len(commands) != 1 or not isinstance(output, str):
        return None
    command = mapping(commands[0])
    if command.get("type") != "read" or not isinstance(command.get("path"), str):
        return None
    path = command["path"]
    expected = bundles.get(path)
    if expected is None:
        return None
    captured = output.encode()
    if captured == expected:
        evidence = "completed read"
    else:
        full_read = f"cat {shlex.quote(path)}"
        if item.get("command") != ["/bin/bash", "-lc", full_read] or command.get("cmd") != full_read:
            return None
        head, marker, tail = captured.partition(CODEX_PERSISTENCE_TRUNCATION)
        if not (
            marker
            and head
            and tail
            and CODEX_PERSISTENCE_TRUNCATION not in tail
            and len(head) + len(tail) < len(expected)
            and expected.startswith(head)
            and expected.endswith(tail)
        ):
            return None
        evidence = "completed read with truncated journal output"
    return (path, hashlib.sha256(expected).hexdigest()), evidence


def codex_thread(journal, workspace, bundles):
    turns, prompts, usage, calls, completed, reads = [], [], None, 0, False, {}
    for row in json_lines(journal):
        payload = mapping(row.get("payload"))
        if row.get("type") == "turn_context":
            turns.append((payload.get("model"), payload.get("effort")))
        elif row.get("type") == "event_msg" and payload.get("type") == "token_count":
            usage = mapping(payload.get("info")).get("total_token_usage") or usage
        elif row.get("type") == "event_msg" and payload.get("type") == "task_complete":
            completed = True
        elif row.get("type") == "event_msg" and payload.get("type") == "item_completed":
            if read := codex_read_receipt(mapping(payload.get("item")), workspace, bundles):
                receipt, evidence = read
                if evidence == "completed read" or receipt not in reads:
                    reads[receipt] = evidence
        elif row.get("type") == "response_item" and payload.get("type") == "function_call":
            calls += payload.get("name", "").split(".")[-1] == "spawn_agent"
        elif row.get("type") == "response_item" and payload.get("type") == "message" and payload.get("role") == "user":
            prompts.extend(mapping(item).get("text", "") for item in payload.get("content", []))
    return turns, "\n".join(prompts), usage, calls, completed, reads


def claude_thread(journal, workspace):
    turns, usage_by_message, calls, pending_reads, reads = [], {}, set(), {}, {}
    for row in json_lines(journal):
        message = mapping(row.get("message"))
        if row.get("type") == "assistant" and message.get("model") not in {None, "<synthetic>"}:
            turns.append((message["model"], row.get("effort") or message.get("effort")))
            if message.get("id") and isinstance(message.get("usage"), dict):
                usage_by_message[message["id"]] = message["usage"]
            for item in claude_content(row):
                if item.get("type") == "tool_use" and item.get("name") in {"Agent", "Task"}:
                    calls.add(item["id"])
                inputs = mapping(item.get("input"))
                path = inputs.get("file_path")
                if (
                    item.get("type") == "tool_use"
                    and item.get("name") == "Read"
                    and isinstance(path, str)
                    and Path(path).is_absolute()
                    and row.get("cwd") == str(workspace)
                    and inputs.get("offset") is None
                    and inputs.get("limit") is None
                ):
                    pending_reads[item["id"]] = path
        elif row.get("type") == "user":
            for item in claude_content(row):
                path = pending_reads.get(item.get("tool_use_id"))
                result = item.get("content")
                if path and item.get("type") == "tool_result" and not item.get("is_error") and isinstance(result, str):
                    numbered = [re.fullmatch(r"\s*(\d+)\t(.*)", line) for line in result.split("\n")]
                    if numbered and all(match and int(match[1]) == number for number, match in enumerate(numbered, 1)):
                        # Claude Read includes the numbered empty line when a file ends in a newline.
                        text = "\n".join(match[2] for match in numbered)
                        reads[(path, hashlib.sha256(text.encode()).hexdigest())] = "completed read"
    usage_totals = Counter()
    for usage in usage_by_message.values():
        for field in ("input_tokens", "output_tokens", "cache_creation_input_tokens", "cache_read_input_tokens"):
            require(integer(usage.get(field, 0), 0), "Invalid Claude token record")
            usage_totals[field] += usage.get(field, 0)
    return turns, "", dict(usage_totals) if usage_by_message else None, len(calls), bool(turns), reads


def observed_threads(case, lineage, bundle_root, workspace):
    contexts = case["contexts"]
    require(len(lineage) == len(contexts), "Native context count differs from the release")
    if case["harness"] == "codex":
        bundles = {bundle_root / relative(context["bundle"]) for context in contexts}
        bundle_bytes = {str(bundle): bundle.read_bytes() for bundle in bundles}
        journals = {
            identity: codex_thread(record["path"], workspace, bundle_bytes) for identity, record in lineage.items()
        }
    else:
        journals = {identity: claude_thread(record["path"], workspace) for identity, record in lineage.items()}
    threads = []
    used = set()
    for index, context in enumerate(contexts):
        parent_index = context["parent"]
        expected_parent = threads[parent_index]["id"] if parent_index is not None else None
        bundle = bundle_root / relative(context["bundle"])
        receipt = (str(bundle), digest(bundle))
        matches = [
            identity
            for identity, record in lineage.items()
            if identity not in used
            and record["parent"] == expected_parent
            and (
                receipt in journals[identity][5]
                or (case["harness"] == "codex" and str(bundle) in journals[identity][1])
            )
        ]
        require(matches, f"No native context identified the bundle {context['bundle']}")
        if len(matches) > 1:
            # Identical sibling dispatches are interchangeable only where their planned subtrees are leaves.
            repeated = [
                offset
                for offset, item in enumerate(contexts[index:], index)
                if item["parent"] == parent_index and item["bundle"] == context["bundle"]
            ]
            require(
                len(matches) == len(repeated) and not any(item["parent"] in repeated for item in contexts),
                f"Ambiguous native context for {context['bundle']}",
            )
        identity = min(matches)
        used.add(identity)
        turns, _, usage, calls, completed, reads = journals[identity]
        expected_model = context.get("observed_model", context["model"])
        expected_effort = case["effort"]
        require(
            completed and turns and all(model == expected_model for model, _ in turns),
            f"Missing or wrong observed model for {context['bundle']}",
        )
        efforts = {effort for _, effort in turns if effort is not None}
        require(
            efforts == {expected_effort} and (case["harness"] == "claude" or all(effort for _, effort in turns)),
            f"Missing or wrong observed effort for {context['bundle']}",
        )
        require(
            usage and all(integer(value, 0) for value in usage.values()), f"Missing or invalid usage for {identity}"
        )
        children = sum(item["parent"] == index for item in contexts)
        require(calls == children, f"Native spawn count differs for {context['bundle']}")
        threads.append(
            {
                "id": identity,
                "parent": expected_parent,
                "bundle": context["bundle"],
                "bundle_evidence": reads.get(receipt, "initial prompt"),
                "declared_model": context["model"],
                "observed_model": expected_model,
                "observed_effort": expected_effort,
                "usage": usage,
                "journal": f"threads/{identity}.jsonl",
                "sha256": digest(lineage[identity]["path"]),
                **(
                    {
                        "agent_metadata": f"threads/{identity}.meta.json",
                        "agent_metadata_sha256": digest(lineage[identity]["metadata"]),
                    }
                    if "metadata" in lineage[identity]
                    else {}
                ),
            }
        )
    return threads


def report(output, manifest, cases, results):
    def link(label, path):
        return f"[{label}]({quote(path.relative_to(output).as_posix())})"

    lines = [
        "# Trial Report",
        "",
        f"Source revision `{manifest['source_revision']}`. Compiler `{manifest['compiler']['version']}`.",
        "",
        f"{link('Package manifest', output / 'package/manifest.json')} · "
        f"{link('Release record', output / 'release.json')}",
        "",
    ]
    # A failed copy can leave no manifest. Publish only links to evidence which exists.
    if not (output / "package/manifest.json").is_file():
        lines[4] = link("Release record", output / "release.json")
    if (output / "preparation-failure.json").is_file():
        lines += [link("Preparation failure", output / "preparation-failure.json"), ""]
    by_case = {result["case"]: result for result in results}
    for case in cases:
        case_dir = output / case["name"]
        result = by_case.get(case["name"], {"status": "unstarted"})
        threads = result.get("threads", [])
        lines += [f"## {case['name']}", "", f"Status `{result['status']}`. Observed contexts {len(threads)}.", ""]
        for filename in (
            "execution.json",
            "native-exit.json",
            "compile-diagnostics.jsonl",
            "invocation.json",
            "events.jsonl",
            "stderr.log",
        ):
            if (case_dir / filename).is_file():
                lines.append(f"- {link(filename, case_dir / filename)}")
        guide = case_dir / "compile" / "compiler-guide.txt"
        if guide.is_file():
            lines.append(f"- {link('Compiler guidance', guide)}")
        for path in (case_dir / "compile").glob("*.bundles/ledger.yaml"):
            lines.append(f"- {link('Compiler ledger', path)}")
            try:
                ledger = yaml.safe_load(path.read_text())
                for item in ledger["sources"]:
                    source = output / "package/target" / relative(item["path"])
                    if source.is_file():
                        lines.append(f"- {link('Source', source)} `{item['path']}`")
                for item in ledger["bundles"]:
                    bundle = path.parent / relative(item["file"])
                    if bundle.is_file():
                        lines.append(f"- {link(item['role'].title() + ' bundle', bundle)} `{item['file']}`")
            except (TrialError, KeyError, TypeError, yaml.YAMLError):
                lines.append("- The compiler ledger could not be indexed.")
        totals = Counter()
        for thread in threads:
            totals.update(thread["usage"])
            lines.append(
                f"- {link('Thread ' + thread['id'], case_dir / thread['journal'])} "
                f"`{thread['observed_model']}` on `{thread['bundle']}`"
            )
            if "agent_metadata" in thread:
                lines.append(f"  {link('Agent metadata', case_dir / thread['agent_metadata'])}")
        if not threads:
            for path in sorted((case_dir / "threads").glob("*.jsonl")):
                lines.append(f"- {link('Unverified native journal', path)}")
            for path in sorted((case_dir / "threads").glob("*.meta.json")):
                lines.append(f"- {link('Unverified agent metadata', path)}")
        if totals:
            lines += [
                "",
                "Token totals by native field "
                + ", ".join(f"`{key}` {value}" for key, value in sorted(totals.items()))
                + ".",
            ]
        lines.append("")

    (output / "report.md").write_text("\n".join(lines))
