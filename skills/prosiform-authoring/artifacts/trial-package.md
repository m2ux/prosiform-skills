---
prosiform:
  default:
    group: {artifacts: 1}
---
# Trial Package

The frozen source and inputs of planned workflow trials.

## Template

```text
<package-folder>/
+-- manifest.json
+-- target/
+-- <case-inputs>
`-- <seed-workspace>/
```

### Package Folder

The absolute folder of the package. Its `target/` holds the target source, including the prepared shim and stand-ins. Its [case inputs](#case-inputs) and [seed workspaces](#seed-workspace) live at the paths their cases declare.

### Case Plan

The operator's planned [cases](#cases), [package folder](#package-folder) and [source revision](#source-revision). Each plan identifies its prepared shim, selected presets, fixture inputs and workspace, expected native contexts, concurrency and timeout.

### Manifest

The package's `manifest.json` with the following JSON form. The [cases](#cases) and the tool identities use the fields defined below.

```json
{
  "source_revision": "<git revision>",
  "compiler": {"path": "<absolute executable>", "version": "<version>", "sha256": "<digest>"},
  "harnesses": {},
  "files": {},
  "cases": []
}
```

#### Source Revision

The `source_revision` field is the full Git revision of the target source under trial.

#### Compiler

The `compiler` field is the [executable identity](#executable-identity) of Prosiform.

#### Harnesses

The `harnesses` object keys each selected native harness by name. Each value is its [executable identity](#executable-identity).

#### Files

The `files` object keys each package file except `manifest.json` by its package-relative path. Each value is the SHA-256 of that file's exact bytes.

#### Cases

The `cases` array holds the planned cases in order. Its [case entries](#case-entries) identify the input, selected compiled route and native run limits.

### Executable Identity

The [compiler](#compiler) and each [harness](#harnesses) share these identity properties.

#### Executable Path

The `path` field holds the absolute path of the executable selected on the operator's tool path.

#### Executable Version

The `version` field holds the exact nonblank version line reported by the executable.

#### Executable SHA-256

The `sha256` field holds the SHA-256 of the executable's bytes.

### Case Entries

Each item of [cases](#cases) has the following properties.

#### Case Name

The `name` field is the case's unique identity in the manifest.

#### Harness

The `harness` field is the name of one native client in the [harnesses](#harnesses) map.

#### Presets

The `presets` array is the ordered set of unique preset names, beginning with the [harness](#harness) and followed by the selected stubs.

#### Shim

The `shim` field is the prepared Markdown shim path relative to `target/`.

#### Case Inputs

The `inputs` field is the package-relative path of the Markdown instruction file for the case.

#### Seed Workspace

The `workspace` field is the package-relative path of the directory copied into the fresh case workspace before execution.

#### Root Model

The `root_model` field holds the native root model, also recorded in the root's [model](#context-model).

#### Effort

The `effort` field holds the native reasoning effort. The observed effort matches it on each [context](#contexts).

#### Contexts

The `contexts` array orders the root first and every child after its parent. Its [context entries](#context-entries) describe bundle, model and lineage.

#### Concurrent Subagents

The `maximum_concurrent_subagents` field holds the maximum number of active child contexts in the case.

#### Timeout Seconds

The `timeout_seconds` field holds the case deadline in seconds.

#### Expected Substitutions

The `expected_substitutions` field counts the replaced stages expected to produce `W_SUBST_USED` diagnostics.

### Context Entries

Each item of [contexts](#contexts) has the following properties.

#### Context Bundle

The `bundle` field is the expected bundle path relative to the compiler's bundle set.

#### Context Model

The `model` field holds the expected model for the context. A child's value matches its dispatched stage's level-to-model mapping in the compiler ledger.

#### Parent Context

The `parent` field is null for the root and otherwise the zero-based index of an earlier context.

#### Observed Model

The optional `observed_model` field pins the full native model identifier where the declared Claude model is an alias. Otherwise the observation names the [context model](#context-model).

### Package Preflight Result

The preflight process exit status, package case names on success and diagnostics on refusal. Exit zero establishes that the package matches its manifest and planned cases.

## Operations

### Freeze Package

Comply with the trial rules for [evaluation practice](../references/trials.md#evaluation-practice), [seams and stand-ins](../references/trials.md#seams-and-stand-ins) and [levels and harnesses](../references/trials.md#levels-and-harnesses).

1. Copy the target source, bound shim and stand-ins, case inputs and seed files into the [package folder](#package-folder) using the [template](#template). Compile each chosen shim and presets to identify its exact entry, dispatched bundles and model map.
2. Fill the [manifest](#manifest) from the source revision, executable identities, exact package bytes and planned cases, then [run package preflight](#run-package-preflight) on that package.
3. After successful preflight, publish the package and [write the release request](trial-release-request.md#write-release-request) with its publication commit and manifest hash. If preflight refuses, retain its diagnostics as the reason preparation stops.

### Run Package Preflight

Comply with the rules for executable [paths](../references/contracts-and-dispatch.md#paths) and trial [evaluation practice](../references/trials.md#evaluation-practice).

Check the package's bytes and case declarations before publication. Run the command with the [installed skill folder](../settings.md#installed-skill-folder) and absolute [package folder](#package-folder), selecting the [template](#template) for the package form.

`cd '[<installed skill folder>](../settings.md#installed-skill-folder)' && python3 '[<installed skill folder>](../settings.md#installed-skill-folder)/scripts/trial_preflight.py' --package '[<package folder>](#package-folder)'`

Retain the [package preflight result](#package-preflight-result). On refusal retain the diagnostics for the caller.
