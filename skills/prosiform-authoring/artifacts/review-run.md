---
prosiform:
  default:
    group: {artifacts: 1}
---
# Review Run

The inputs one review is run with, and the compile check it runs on the workflow's entries.

## Template

Records follow the [review template](workflow-review.md#template).

```text
<run-folder>/
+-- <review>
`-- <file-reviews>/
    `-- <file-review-name> (one per workflow file)
```

### Workflow Folder

The supplied absolute folder of the prosiform workflow under review: its `workflow.md` or procedure files, with the artifacts, references and trials beside them.

### Compiler

The `pf` executable, by its path or its name on the PATH: the [compiler](../settings.md#compiler) setting, or the value the instruction states.

### Run Folder

The supplied absolute folder, outside the workflow folder, that holds the review.

### Review

The combined [review record](workflow-review.md#template) at `review.md` in the run folder.

### File Reviews

The run folder's `files/` folder: one [file review](workflow-review.md#template) for each [workflow file](#workflow-file) reviewed, each as its [file review name](#file-review-name).

### Workflow File

One file under the workflow folder, by its path from that folder, as `flows/judge-finding.md`.

### File Review Name

The [workflow file](#workflow-file)'s relative path, preserving its folders and extension, as `flows/judge-finding.md`.

### File Kind

What a file is to the workflow, by where it sits under the workflow folder, and the references whose rules govern it.

| Kind | Where it sits | References |
| --- | --- | --- |
| entry | `workflow.md` at the folder's root, and each file in `trials/shims/` | flow, contracts and dispatch, wording, headings and sections, trials |
| stage | `stages/` | flow, contracts and dispatch, wording, headings and sections |
| flow | `flows/` and `phases/` | flow, contracts and dispatch, wording, headings and sections |
| artifact | `artifacts/` | flow, contracts and dispatch, wording, headings and sections |
| trial | `trials/` outside `trials/shims/` | trials, flow, contracts and dispatch, wording, headings and sections |
| reference | `references/` | wording, headings and sections |
| skill | `SKILL.md` | contracts and dispatch, headings and sections |
| other | Any other place | wording, headings and sections |

### Entry Path

An entry's path from the workflow folder, as `trials/shims/review-workflow.md`.

### Selection

The tags one compilation selects, comma-separated: one [harness profile](#harness-profile), alone or followed by the entry's remaining stubs. Without a profile, the selection is empty or carries only those stubs.

### Harness Profile

An entry preset identifying one harness, by its own `choice` declaration or its name matching a harness alternative in the workflow folder's `workflow.md`. An atomic profile carries its model map and trial substitutions together as a `stub`; its identity is independent of whether its map is correct.

### Compilation

One [entry path](#entry-path), [selection](#selection), [exit status](#exit-status) and its [diagnostics](#diagnostics), retained together.

### Exit Status

The compiler process's integer exit status: 0 for successful compilation, nonzero for refusal or failure. A compiler that cannot be run has no compiler exit status.

### Diagnostics

The compiler's standard error, retained verbatim, including each error or warning's code, message, source, location and dispatch chain where supplied.

### Diagnostic Expectations

The target's source or compiler checks declaring an intentional outcome for a particular entry and selection: its exit status, required diagnostics' codes, messages and source identities, locations or dispatch chains where supplied, and the reason that scope is intentional. Without a declaration, no diagnostic is established as intentional.

## Operations

### Check Entry Compilations

Comply with the [seams and stand-ins](../references/trials.md#seams-and-stand-ins) and [levels and harnesses](../references/trials.md#levels-and-harnesses) trial rules. Identify the entry's [harness profiles](#harness-profile), keep each in the matrix and compare its map with the workflow's independently. Take the entry's remaining presets carrying `stub` as its composable stubs.

[Compile entry](#compile-entry) once for each entry profile, alone and with each combination of the composable stubs. Where the entry declares no profile, compile its actual default selection alone and with each combination of those stubs. Select only presets the entry declares. Also check the negative selections the target's [diagnostic expectations](#diagnostic-expectations) declare. Retain every [compilation](#compilation), and any reason the compiler cannot be run. A declared negative check passes only when its expected refusal matches; a refusal is not a successful compilation.

### Compile Entry

Comply with the executable [paths](../references/contracts-and-dispatch.md#paths) rules. Check one entry and selection without publishing and retain its [compilation](#compilation).

Command values follow [workflow folder](#workflow-folder), [compiler](#compiler), [entry path](#entry-path), [selection](#selection).

`cd '[<workflow folder>](#workflow-folder)' && '[<compiler>](#compiler)' -c '[entry]([<entry path>](#entry-path) "[<selection>](#selection)")'`

Exit status 0 compiles; a nonzero status with compiler diagnostics refuses the source. Either way the diagnostics stand. A shell that reports the compiler missing or not executable leaves the entry uncompiled.
