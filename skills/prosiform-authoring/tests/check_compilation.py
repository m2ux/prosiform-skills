"""Compile the skill's workflow and every shim under each harness, and check the route."""

import itertools
import json
import re
import subprocess
import tempfile
from pathlib import Path

import yaml
from graph_contracts import check_dispatches, check_file, contract_answers

ROOT = Path(__file__).resolve().parents[1]
PINNED = (0, 47, 0)
DISPATCH = re.compile(r"\[⇉ [^\n]+?\]\(([^)]+)\) on ([\w.-]+)")
CHILD_LAUNCH = {
    "codex": ("fresh general-purpose Codex agent", "fork_turns set to none", "reasoning_effort set to high"),
    "claude": ("fresh general-purpose Claude Code agent",),
}


def frontmatter(path):
    return path.read_text().split("---", 2)[1]


def level_maps(path):
    """Each harness alternative of an entry with its level-to-model map, its own or imported from a settings file."""
    maps = {}
    for name, preset in yaml.safe_load(frontmatter(path))["prosiform"].items():
        if "choice" not in preset:
            continue
        explained = json.loads(
            subprocess.check_output(["pf", "--explain-preset", name, path.name], cwd=path.parent, text=True)
        )
        levels = {field["key"]: field["value"] for field in explained["fields"] if field["field"] == "levels"}
        if levels:
            maps[name] = levels
    return maps


def stubs(path):
    presets = yaml.safe_load(frontmatter(path))["prosiform"]
    return {name: len(preset["subst"]["pairs"]) for name, preset in presets.items() if "stub" in preset}


def stage_level(path):
    return re.search(r"^    level: (\w+)$", frontmatter(path), re.M)[1]


def graph(path):
    return path.read_text().split("```mermaid\n", 1)[1].split("```", 1)[0]


def contract(path):
    """A stage's public contract with file-relative links normalised."""
    text = path.read_text().split("\n## Contract\n", 1)[1].split("\n## ", 1)[0]
    return re.sub(
        r"\]\(([^)#]+)(#[^)]+)?\)", lambda match: f"]({(path.parent / match[1]).resolve()}{match[2] or ''})", text
    )


def check_file_review_route():
    """The file reader fans out per listed file between a fork and a join, and its stand-in keeps its interface."""
    stage = ROOT / "stages/review-workflow.md"
    diagram = graph(stage)
    assert re.search(r"^\s+List -->\|listed\| Fork@\{ shape: fork \}$", diagram, re.M)
    assert re.search(r"^\s+Fork --> Read\(⇉ Review Workflow File\)$", diagram, re.M)
    assert re.search(r"^\s+Read --> Join@\{ shape: join \}$", diagram, re.M)
    assert re.search(r"^\s+Join --> Merge\(Merge File Reviews\)$", diagram, re.M)
    assert re.search(r"^\s+Merge -->\|all file checks complete\| Span\(Read Rules Across Files\)$", diagram, re.M)
    assert re.search(r"^\s+Merge -->\|file check failed\| Close$", diagram, re.M)
    for node, target in [
        ("Fork", "../references/flow.md#fan-out-fork"),
        ("Read", "review-workflow-file.md"),
        ("Join", "../references/flow.md#fan-out-join"),
        ("Merge", "#merge-file-reviews"),
    ]:
        assert f'click {node} href "{target}"' in diagram, node
    reader = ROOT / "stages/review-workflow-file.md"
    stand_in = ROOT / "trials/stages/review-workflow-file.md"
    assert contract(reader) == contract(stand_in), "file-reader stand-in changes the public contract"
    assert stage_level(reader) == stage_level(stand_in)


def check_route():
    source = ROOT / "workflow.md"
    diagram = graph(source)
    edges = re.findall(r"^\s+(\w+).*?-->(?:\|([^|]+)\|)?\s*(\w+)", diagram, re.M)
    assert ("Classify", "review", "Review") in edges
    assert ("Classify", "author", "Author") in edges
    assert ("Classify", "trial", "Trial") in edges
    for node, label, target in [
        ("Review", "Review Workflow", "stages/review-workflow.md"),
        ("Author", "Author Workflow", "stages/author-workflow.md"),
        ("Trial", "Trial Workflow", "stages/trial-workflow.md"),
    ]:
        assert re.search(rf"\b{node}\(⇉ {label}\)", diagram), (node, "the node dispatches its stage")
        assert f'click {node} href "{target}"' in diagram, node
    assert ("Classify", "other or incomplete", "Finished") in edges
    for node, name in [("Review", "review-workflow"), ("Author", "author-workflow"), ("Trial", "trial-workflow")]:
        stage = ROOT / "stages" / f"{name}.md"
        answers = set(contract_answers(stage))
        routes = {status for origin, label, _ in edges if origin == node for status in re.split(r"\s+or\s+", label)}
        assert routes == answers, (node, routes, answers)
        assert stage_level(stage) in {"retrieval", "judgement"}, stage
        assert (ROOT / "trials/shims" / f"{name}.md").is_file(), name
    assert stage_level(ROOT / "stages/review-workflow.md") == "judgement"
    assert stage_level(ROOT / "stages/author-workflow.md") == "judgement"
    assert stage_level(ROOT / "stages/trial-workflow.md") == "judgement"
    assert stage_level(ROOT / "trials/decision-log/stages/write-decision-log.md") == "retrieval"
    assert stage_level(ROOT / "stages/review-workflow-file.md") == "judgement"
    classes = re.findall(r"^\| (\w+) \|", (ROOT / "artifacts/workflow-request.md").read_text(), re.M)
    assert classes == ["Class", "review", "author", "trial", "other"], classes
    skill = (ROOT / "SKILL.md").read_text()
    assert '[¬ Workflow](workflow.md "?")' in skill
    assert re.search(r"^name: prosiform-workflow-author$", frontmatter(ROOT / "SKILL.md"), re.M)
    assert {target for origin, _, target in edges if origin in ("Review", "Author", "Trial")} == {"Finished"}, (
        "every route ends at one terminal"
    )
    check_file(source, consumer="user")
    check_dispatches(source)
    for path in [*sorted((ROOT / "stages").glob("*.md")), *sorted((ROOT / "trials/stages").rglob("*.md"))]:
        check_file(path, complete=not path.is_relative_to(ROOT / "trials/stages"))
        check_dispatches(path)


def check_maps():
    maps = level_maps(ROOT / "workflow.md")
    assert set(maps) == set(yaml.safe_load((ROOT / "profiles/models.yaml").read_text())), (
        "one harness per model profile",
        maps,
    )
    for path in sorted((ROOT / "stages").glob("*.md")):
        assert all(stage_level(path) in levels for levels in maps.values()), path
    for shim in sorted((ROOT / "trials/shims").glob("*.md")):
        assert level_maps(shim) == maps, shim
    return maps


def bundle_source(bundle):
    """A bundle's path within its bundle set, which mirrors its source's path from the entry's folder."""
    bundle_set = next(parent for parent in bundle.parents if parent.suffix == ".bundles")
    return bundle.relative_to(bundle_set).as_posix()


def check_harness_choice(maps, folder=ROOT):
    """SKILL.md's deferred entry asks for one harness: pf answers I_CHOICE_REQUIRED naming every harness alternative."""
    run = subprocess.run(
        ["pf", "-d", "json", "-c", '[¬ Workflow](workflow.md "?")'], cwd=folder, capture_output=True, text=True
    )
    diagnostics = [json.loads(line) for line in run.stderr.splitlines() if line.strip()]
    asked = [d for d in diagnostics if d["code"] == "I_CHOICE_REQUIRED"]
    assert run.returncode == 5 and len(asked) == 1, (run.returncode, diagnostics)
    offered = {a["name"] for group in asked[0]["presets"]["groups"] for a in group["alternatives"]}
    assert offered == set(maps), ("the entry asks for no harness", offered)


def check_bundle_models(out, levels, stage_levels):
    dispatches = [d for bundle in out.rglob("*.bundle.md") for d in DISPATCH.findall(bundle.read_text())]
    assert dispatches, out
    for target, model in dispatches:
        owner = next((name for name in stage_levels if name in target), None)
        assert owner, ("dispatch of an unknown stage", target)
        assert model == levels[stage_levels[owner]], (target, model)


def check_child_launch(out, harness):
    other = next(name for name in CHILD_LAUNCH if name != harness)
    for bundle in out.rglob("*.bundle.md"):
        text = bundle.read_text()
        assert all(mark not in text for mark in CHILD_LAUNCH[other]), (bundle, harness)
        if "The initial brief is the only parent-to-child message." in text:
            assert all(mark in text for mark in CHILD_LAUNCH[harness]), (bundle, harness)


def check_worked_examples(folder):
    """Each worked example's entry compiles under every harness of its own level maps with no diagnostic."""
    checked = 0
    for entry in sorted((ROOT / "trials").glob("*/workflow.md")):
        maps = level_maps(entry)
        assert set(maps) == {"claude", "codex"}, (entry, maps)
        check_harness_choice(maps, entry.parent)
        for harness in maps:
            reference = f'[Entry](workflow.md "{harness}")'
            out = Path(folder) / f"example-{entry.parent.name}-{harness}"
            run = subprocess.run(
                ["pf", "-d", "json", "-o", str(out), reference], cwd=entry.parent, capture_output=True, text=True
            )
            assert run.returncode == 0 and not run.stderr.strip(), (entry, harness, run.stderr)
            checked += 1
    assert checked, "no worked example"
    return checked


def main():
    version = subprocess.check_output(["pf", "--version"], text=True).strip()
    match = re.search(r"pf (\d+)\.(\d+)\.(\d+)", version)
    assert match and tuple(map(int, match.groups())) >= PINNED, version
    check_route()
    check_file_review_route()
    maps = check_maps()
    check_harness_choice(maps)
    stage_levels = {path.stem: stage_level(path) for path in sorted((ROOT / "stages").glob("*.md"))}
    checked = 0
    with tempfile.TemporaryDirectory(prefix="author-compile-") as folder:
        for entry in [ROOT / "workflow.md", *sorted((ROOT / "trials/shims").glob("*.md"))]:
            names = stubs(entry)
            selections = [c for count in range(len(names) + 1) for c in itertools.combinations(names, count)]
            for harness, levels in maps.items():
                for selected in selections:
                    tags = ", ".join([harness, *selected])
                    reference = f'[Entry]({entry.relative_to(ROOT)} "{tags}")'
                    out = Path(folder) / str(checked)
                    run = subprocess.run(
                        ["pf", "-d", "json", "-o", str(out), reference], cwd=ROOT, capture_output=True, text=True
                    )
                    assert run.returncode == 0, (reference, run.stderr)
                    diagnostics = [json.loads(line) for line in run.stderr.splitlines() if line.strip()]
                    expected = ["W_SUBST_USED"] * sum(names[name] for name in selected)
                    assert [diagnostic["code"] for diagnostic in diagnostics] == expected, (reference, diagnostics)
                    check_bundle_models(out, levels, stage_levels)
                    check_child_launch(out, harness)
                    for bundle in out.rglob("*.bundle.md"):
                        source = bundle_source(bundle)
                        if source.startswith("trials/shims/") and "```mermaid" not in bundle.read_text():
                            continue
                        if "/" not in source and source.startswith("workflow-"):
                            check_file(bundle, consumer="user")
                        else:
                            check_file(bundle, complete=not source.startswith("trials/stages/"))
                    checked += 1
        examples = check_worked_examples(folder)
    print(f"{version}: {checked} entry and harness selections and {examples} worked-example compilations passed")


if __name__ == "__main__":
    main()
