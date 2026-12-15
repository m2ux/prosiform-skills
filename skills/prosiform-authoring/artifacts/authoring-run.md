---
prosiform:
  default:
    group: {artifacts: 1}
---
# Authoring Run

The inputs one authoring is run with, the source it writes and the compile check it runs on the written entry.

## Template

```text
<destination-folder>/
+-- SKILL.md
+-- workflow.md
+-- stages/
|   `-- <stage-file> (one per stage)
+-- artifacts/
|   `-- <artifact-file> (one per artifact)
+-- references/
|   `-- <reference-file> (one per reference, where two or more stages read it)
`-- <profile-directory>/
    `-- <model-profiles>
```

### Destination Folder

The supplied absolute folder, empty or absent, that receives the workflow's source.

### Compiler

The [compiler](review-run.md#compiler) the written entry is compiled with.

### Destination State

What opening the destination folder finds: empty where it holds no file, whether absent or present; occupied where it holds a file; uncreatable where it is absent and a file lies on its path.

### Workflow Plan

The workflow settled from the request before any file is written: its routes, each stage with its Contract's inputs, outputs and answers and its level, each artifact with the record or subject it owns, and each reference with the stages that read it.

### Stage File

One stage's file, named for the stage's name in lowercase words joined by hyphens, as `check-in-book.md`.

### Artifact File

One artifact's file, named for the subject it manages in lowercase words joined by hyphens, as `return-slip.md`.

### Reference File

One reference's file, named for the rules or context it holds in lowercase words joined by hyphens, as `context.md`.

### Level Map

The entry's harness alternatives, one for each preset of the [model profiles](#model-profiles). Each alternative takes its preset's name, imports that preset and uses the choice line the skill's own entry gives the harness.

### Profile Directory

The `profiles/` directory inside the destination folder.

### Model Profiles

The written workflow's `models.yaml` in the profile directory. Each preset carries the corresponding `levels` map from `profiles/models.yaml` in the [installed skill folder](../settings.md#installed-skill-folder). A preset's imports and substitutions belong to the workflow whose source they select.

### Entry

The absolute path of the written `workflow.md`.

### Release

The compiler's version line, as `pf --version` prints it.

### Compilation

One harness alternative of the entry, the compiler's exit status and its standard error, retained together.

### Deferred Entry

The link the written SKILL.md gives the compiler to enter the workflow, leaving the harness to the reader:

```markdown
[¬ Workflow](workflow.md "?")
```

### Entry Check

Whether the deferred entry asks for a harness: it asks where the compiler exits 5 with one `I_CHOICE_REQUIRED` naming every harness of the [level map](#level-map), and refuses on any other result, which is retained with its standard error.

### Blocking Diagnostics

The diagnostics a repair addresses: those of a compilation whose exit status is nonzero, any `W_DISPATCH_DEPTH`, and the [entry check](#entry-check) where it refuses. Any other warning is reported with the answer and is not repaired.

### Warnings

Each warning the compilations of the entry retain, by its code and message, or none.

### Authored

Where every harness alternative of the entry compiles: `authored`, followed by the [entry](#entry), the [release](#release) and the [warnings](#warnings).

### Failed

Where the destination folder holds files already or cannot be written, the compiler cannot be run, or a repair leaves no fewer [blocking diagnostics](#blocking-diagnostics) than the compile before it: `failed`, followed by the reason and the destination folder's absolute path.

## Operations

### Open Destination Folder

Search the supplied [destination folder](#destination-folder) for the files it holds, and retain what the search finds as its [destination state](#destination-state). An absent folder is created by the first file written into it.

### Settle Workflow Plan

Comply with the [graph shape](../references/flow.md#graph-shape), [composition](../references/flow.md#composition) and [operations and decorators](../references/flow.md#operations-and-decorators) flow rules, the [contracts](../references/contracts-and-dispatch.md#contracts), [answers and failures](../references/contracts-and-dispatch.md#answers-and-failures), [dispatch](../references/contracts-and-dispatch.md#dispatch) and [shared context](../references/contracts-and-dispatch.md#shared-context) contracts and dispatch rules, the [artifact ownership](../references/wording.md#artifact-ownership) wording rules and the [levels and harnesses](../references/trials.md#levels-and-harnesses) trials rules. Settle the [workflow plan](#workflow-plan) from the supplied request:

1. Split the work the request describes into stages, naming each for its action and subject.
2. Give each stage its Contract's inputs, outputs and answers, and the level the request names for its work, or else retrieval, the least capable level of the [level map](#level-map).
3. Give each record or subject a stage writes, reads or manages its artifact, and each body of rules or context two or more stages read its reference.
4. Name the routes the entry sorts a request into and the stage each route dispatches.

### Write Artifact Files

Comply with the [marks and links](../references/wording.md#marks-and-links), [instructions and statements](../references/wording.md#instructions-and-statements), [answers](../references/wording.md#answers), [artifact ownership](../references/wording.md#artifact-ownership), [templates](../references/wording.md#templates), [fields](../references/wording.md#fields) and [operations](../references/wording.md#operations) wording rules, the [headings](../references/headings-and-sections.md#headings) and [document structure](../references/headings-and-sections.md#document-structure) headings and sections rules, the [operations and decorators](../references/flow.md#operations-and-decorators) flow rules and the [shared context](../references/contracts-and-dispatch.md#shared-context) contracts and dispatch rules. Write each artifact of the supplied [workflow plan](#workflow-plan) as its [artifact file](#artifact-file) and each reference as its [reference file](#reference-file), in the bound destination folder as the [template](#template) places them.

### Write Stage Files

Comply with the [graph shape](../references/flow.md#graph-shape), [nodes and steps](../references/flow.md#nodes-and-steps), [edges and terminals](../references/flow.md#edges-and-terminals), [operations and decorators](../references/flow.md#operations-and-decorators) and [composition](../references/flow.md#composition) flow rules, the [stage openings](../references/contracts-and-dispatch.md#stage-openings), [contracts](../references/contracts-and-dispatch.md#contracts), [answers and failures](../references/contracts-and-dispatch.md#answers-and-failures), [dispatch](../references/contracts-and-dispatch.md#dispatch), [shared context](../references/contracts-and-dispatch.md#shared-context), [judgement steps](../references/contracts-and-dispatch.md#judgement-steps) and [paths](../references/contracts-and-dispatch.md#paths) contracts and dispatch rules, the [contract openings](../references/headings-and-sections.md#contract-openings), [headings](../references/headings-and-sections.md#headings) and [document structure](../references/headings-and-sections.md#document-structure) headings and sections rules and the [marks and links](../references/wording.md#marks-and-links), [instructions and statements](../references/wording.md#instructions-and-statements), [contracts](../references/wording.md#contracts), [answers](../references/wording.md#answers) and [operations](../references/wording.md#operations) wording rules and the [levels and harnesses](../references/trials.md#levels-and-harnesses) trial rules. Write each stage of the supplied [workflow plan](#workflow-plan) as its [stage file](#stage-file), in the bound destination folder as the [template](#template) places it, with its level in its `default` preset.

### Write Entry File

Comply with the [graph shape](../references/flow.md#graph-shape), [nodes and steps](../references/flow.md#nodes-and-steps), [edges and terminals](../references/flow.md#edges-and-terminals), [operations and decorators](../references/flow.md#operations-and-decorators) and [composition](../references/flow.md#composition) flow rules, the [stage openings](../references/contracts-and-dispatch.md#stage-openings), [contracts](../references/contracts-and-dispatch.md#contracts), [answers and failures](../references/contracts-and-dispatch.md#answers-and-failures), [dispatch](../references/contracts-and-dispatch.md#dispatch), [shared context](../references/contracts-and-dispatch.md#shared-context), [judgement steps](../references/contracts-and-dispatch.md#judgement-steps) and [paths](../references/contracts-and-dispatch.md#paths) contracts and dispatch rules, the [contract openings](../references/headings-and-sections.md#contract-openings), [headings](../references/headings-and-sections.md#headings) and [document structure](../references/headings-and-sections.md#document-structure) headings and sections rules, the [marks and links](../references/wording.md#marks-and-links), [instructions and statements](../references/wording.md#instructions-and-statements), [contracts](../references/wording.md#contracts) and [operations](../references/wording.md#operations) wording rules and the [levels and harnesses](../references/trials.md#levels-and-harnesses) trials rules. Write `workflow.md` for the supplied [workflow plan](#workflow-plan) in the bound destination folder, carrying each harness of the [level map](#level-map) as a `choice` alternative that imports its model profile and declares run substitution scope, writing the profiles it imports, and dispatching each route's stage.

### Write Skill File

Comply with the [skill file](../references/headings-and-sections.md#skill-file), [headings](../references/headings-and-sections.md#headings) and [marks and links](../references/wording.md#marks-and-links) rules. Write `SKILL.md` for the supplied [workflow plan](#workflow-plan) in the bound destination folder, naming when to use the workflow and giving its [deferred entry](#deferred-entry).

### Correct Diagnosed Source

Comply with the [flow](../references/flow.md#rules), [contracts and dispatch](../references/contracts-and-dispatch.md#rules), [wording](../references/wording.md#rules), [headings and sections](../references/headings-and-sections.md#rules) and [trials](../references/trials.md#rules) rules that govern each corrected part. Correct the source in the bound destination folder at each location its [blocking diagnostics](#blocking-diagnostics) name, and the harness alternatives of the entry where the [entry check](#entry-check) refuses.

### Read Release

Run the compiler for its version line, and retain it as the [release](#release):

Command values follow [compiler](#compiler).

`'[<compiler>](#compiler)' --version`

A shell that reports the compiler missing or not executable leaves the release unread.

### Compile Every Harness

Comply with the [seams and stand-ins](../references/trials.md#seams-and-stand-ins) and [levels and harnesses](../references/trials.md#levels-and-harnesses) trial rules. [Compile entry](#compile-entry) once for each harness of the written entry's [level map](#level-map), and retain every [compilation](#compilation).

### Compile Entry

Comply with the executable [paths](../references/contracts-and-dispatch.md#paths) rules. Check the entry under one harness alternative of the [level map](#level-map) without publishing. Retain its [compilation](#compilation).

Command values follow [destination folder](#destination-folder), [compiler](#compiler), [harness](#level-map).

`cd '[<destination folder>](#destination-folder)' && '[<compiler>](#compiler)' -c '[entry](workflow.md "[<harness>](#level-map)")'`

Exit status 0 compiles; a nonzero status with compiler diagnostics refuses the source. Either way the diagnostics stand.

### Check Deferred Entry

Comply with the executable [paths](../references/contracts-and-dispatch.md#paths) rules. Run the compiler from the destination folder on the [deferred entry](#deferred-entry) without publishing and retain its [entry check](#entry-check).

Command values follow [destination folder](#destination-folder), [compiler](#compiler), [deferred entry](#deferred-entry).

`cd '[<destination folder>](#destination-folder)' && '[<compiler>](#compiler)' -d json -c '[<deferred entry>](#deferred-entry)'`
