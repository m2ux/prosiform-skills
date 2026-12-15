"""Verify a frozen trial package and the release that permits its execution."""

import argparse
import hashlib
import json
import os
import re
import shutil
import subprocess
from pathlib import Path, PurePosixPath

SCRIPTS = Path(__file__).resolve().parent
CLIENTS = {"claude", "codex"}
RELEASE_SCRIPTS = ("trial_run.py", "trial_observe.py", "trial_preflight.py")


class TrialError(ValueError):
    """A package, release, or observation does not meet the trial protocol."""


def require(condition, reason):
    if not condition:
        raise TrialError(reason)


def digest(path):
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def parse_object(data, path):
    def unique(pairs):
        result = {}
        for key, value in pairs:
            require(key not in result, f"Duplicate JSON key {key} in {path}")
            result[key] = value
        return result

    result = json.loads(data, object_pairs_hook=unique)
    require(isinstance(result, dict), f"Expected a JSON object in {path}")
    return result


def load_object(path):
    return parse_object(path.read_bytes(), path)


def is_hex(text, width):
    return isinstance(text, str) and re.fullmatch(r"[0-9a-f]{%d}" % width, text) is not None


def name(value):
    return isinstance(value, str) and re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._-]*", value) is not None


def integer(value, minimum):
    return type(value) is int and value >= minimum


def relative(value):
    require(isinstance(value, str) and value and not any(c in value for c in "\\\r\n\0"), "Invalid package path")
    path = PurePosixPath(value)
    require(
        not path.is_absolute() and ".." not in path.parts and path.parts and str(path) == value,
        f"Expected a normalized relative path, got {value}",
    )
    return path


def file_inventory(package):
    files = {}
    for directory, dirs, names in os.walk(package):
        for member in dirs + names:
            path = Path(directory) / member
            require(not path.is_symlink() and (path.is_file() or path.is_dir()), f"Unsupported package member {path}")
        for filename in names:
            path = Path(directory) / filename
            key = path.relative_to(package).as_posix()
            if key != "manifest.json":
                relative(key)
                files[key] = digest(path)
    return files


def validate_tool(label, identity):
    require(isinstance(identity, dict), f"Missing {label} tool identity")
    path = Path(identity["path"])
    trusted = shutil.which(label)
    require(
        path.is_absolute() and path.name == label and path.is_file() and os.access(path, os.X_OK),
        f"Expected an executable named {label} at its pinned absolute path",
    )
    require(trusted and Path(trusted).resolve() == path.resolve(), f"{label} must match the operator's tool path")
    require(is_hex(identity.get("sha256"), 64) and digest(path) == identity["sha256"], f"Changed {label} executable")
    observed = subprocess.run([str(path), "--version"], capture_output=True, text=True, check=True, timeout=30)
    require(observed.stdout.strip() == identity["version"], f"Unexpected {label} version")


def validate_contexts(case):
    contexts = case.get("contexts")
    require(isinstance(contexts, list) and contexts, "Expected at least one planned context")
    for index, context in enumerate(contexts):
        require(isinstance(context, dict) and name(context.get("model")), "Missing expected context model")
        require(relative(context.get("bundle")).name.endswith(".bundle.md"), "Expected a compiled bundle path")
        parent = context.get("parent")
        if index == 0:
            require(parent is None and context["model"] == case["root_model"], "The first context must be the root")
        else:
            require(integer(parent, 0) and parent < index, "Each child needs an earlier planned parent")
    cap = case.get("maximum_concurrent_subagents")
    require(
        integer(cap, 0) and cap <= len(contexts) - 1 and (len(contexts) == 1 or cap >= 1),
        "Invalid concurrent subagent limit",
    )


def validate_case(package, case, harnesses):
    require(isinstance(case, dict) and name(case.get("name")), "Invalid case name")
    require(
        case["name"] not in {"package", "report.md", "release.json", "preparation-failure.json"}, "Reserved case name"
    )
    harness = case.get("harness")
    require(isinstance(harness, str) and harness in harnesses, "Unsupported case harness")
    require(name(case.get("root_model")) and name(case.get("effort")), "Invalid root model or effort")
    presets = case.get("presets")
    require(
        isinstance(presets, list)
        and presets
        and all(name(item) for item in presets)
        and len(set(presets)) == len(presets)
        and presets[0] == harness,
        "Presets must start with the selected harness and contain unique names",
    )
    shim = relative(case.get("shim"))
    require(
        shim.suffix == ".md" and re.fullmatch(r"[A-Za-z0-9_./-]+", str(shim)) and (package / "target" / shim).is_file(),
        "Missing or invalid shim",
    )
    inputs = package / relative(case.get("inputs"))
    workspace = package / relative(case.get("workspace"))
    require(inputs.suffix == ".md" and inputs.is_file() and workspace.is_dir(), "Missing case inputs or workspace")
    require(
        integer(case.get("timeout_seconds"), 1) and integer(case.get("expected_substitutions"), 0),
        "Invalid case timeout or substitution count",
    )
    require("observed_effort" not in case, "The observed effort must match the selected effort")
    validate_contexts(case)
    for context in case["contexts"]:
        model = context["model"]
        observed = context.get("observed_model", model)
        require(name(observed), "Invalid observed model")
        require(
            observed == model
            or (
                harness == "claude" and model in {"opus", "sonnet", "haiku"} and observed.startswith(f"claude-{model}-")
            ),
            "The observed model must resolve the selected model",
        )
    if harness == "claude":
        require(
            len(case["contexts"]) - 1 <= case["maximum_concurrent_subagents"],
            "The Claude case plans more children than it permits concurrently",
        )


def validate_package(package, *, check_tools=True):
    require(package.is_dir() and not package.is_symlink(), "Expected a regular package directory")
    files = file_inventory(package)
    manifest = load_object(package / "manifest.json")
    require(is_hex(manifest.get("source_revision"), 40), "A full source revision is required")
    require(files == manifest.get("files"), "Frozen package contents changed")
    harnesses = manifest.get("harnesses")
    require(isinstance(harnesses, dict) and harnesses and harnesses.keys() <= CLIENTS, "Invalid harness inventory")
    cases = manifest.get("cases")
    require(isinstance(cases, list) and cases, "A manifest must name its cases")
    for case in cases:
        validate_case(package, case, harnesses)
    require(len({case["name"] for case in cases}) == len(cases), "Duplicate case name")
    if check_tools:
        validate_tools(manifest, cases)
    return manifest


def validate_tools(manifest, cases):
    validate_tool("pf", manifest["compiler"])
    for client in dict.fromkeys(case["harness"] for case in cases):
        validate_tool(client, manifest["harnesses"][client])


def verify_publication(package, revision):
    root = subprocess.check_output(["git", "rev-parse", "--show-toplevel"], cwd=package, text=True, timeout=30)
    relative_manifest = (package / "manifest.json").relative_to(Path(root.strip()))
    frozen = subprocess.check_output(["git", "show", f"{revision}:{relative_manifest}"], cwd=package, timeout=30)
    require(frozen == (package / "manifest.json").read_bytes(), "Published manifest bytes differ")


def validate_release(package, manifest, release, output, *, check_publication=True):
    require(release.get("approved_by_coordinator") is True, "Trial release is required")
    manifest_path = package / "manifest.json"
    require(release.get("manifest_sha256") == digest(manifest_path), "Release names a different manifest")
    require(load_object(manifest_path) == manifest, "Frozen manifest changed during preflight")
    require(is_hex(release.get("publication_commit"), 40), "A full publication revision is required")
    require(type(release.get("attempts")) is int and release["attempts"] == 1, "A release permits one attempt")
    require(
        release.get("output") == str(output)
        and output.is_absolute()
        and not output.exists()
        and not output.is_relative_to(package),
        "Release must name a fresh output directory outside the package",
    )

    by_name = {case["name"]: case for case in manifest["cases"]}
    names = release.get("cases")
    require(
        isinstance(names, list)
        and names
        and all(name(item) and item in by_name for item in names)
        and len(set(names)) == len(names),
        "Release names an unknown or duplicate case",
    )
    selected = [by_name[item] for item in names]
    maximum = release.get("maximum_contexts")
    require(
        integer(maximum, 1) and sum(len(case["contexts"]) for case in selected) <= maximum,
        "Released cases exceed the context budget",
    )

    for filename, key in zip(RELEASE_SCRIPTS, ("launcher_sha256", "observer_sha256", "preflight_sha256"), strict=True):
        require(release.get(key) == digest(SCRIPTS / filename), f"Release names a different {filename}")
    if check_publication:
        verify_publication(package, release["publication_commit"])
    return selected


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--package", type=Path, required=True)
    parser.add_argument("--release-record", type=Path)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    try:
        package = args.package.resolve()
        manifest = validate_package(package, check_tools=False)
        require(bool(args.release_record) == bool(args.output), "Supply --release-record and --output together")
        if args.release_record:
            selected = validate_release(package, manifest, load_object(args.release_record), args.output.resolve())
            validate_tools(manifest, selected)
            print(json.dumps({"released": [case["name"] for case in selected]}))
        else:
            print(json.dumps({"package": [case["name"] for case in manifest["cases"]]}))
    except (TrialError, ValueError, OSError, KeyError, subprocess.SubprocessError) as error:
        parser.exit(1, f"Trial preflight refused: {error}\n")


if __name__ == "__main__":
    main()
