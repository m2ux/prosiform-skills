---
prosiform:
  default:
    brief: "#contract"
    level: judgement
---
# Author Workflow

Write a new prosiform workflow's source from a request into a destination folder, held to the skill's references, and compile its entry.

Comply with [contract](#contract), [follow](../references/flow.md#graph-reading) the [graph](#graph).

## Contract
The [contract](../references/contracts-and-dispatch.md#contract-rules) for what this work [takes](#given), what it [leaves](#leaves) and what it [answers](#answers).

### Given

- [request](../artifacts/workflow-request.md#request) describes the workflow to write
- [destination folder](../artifacts/authoring-run.md#destination-folder) receives its source
- [compiler](../artifacts/authoring-run.md#compiler) compiles its entry
- [installed skill folder](../settings.md#installed-skill-folder) holds the source entry and model profiles

### Leaves

- [workflow source](../artifacts/authoring-run.md#template) in the [destination folder](../artifacts/authoring-run.md#destination-folder), where the folder opened empty

### Answers

- [authored](../artifacts/authoring-run.md#authored)
- [failed](../artifacts/authoring-run.md#failed)

## Graph

```mermaid
flowchart TD
    Entry(( )) --> Open(Open Destination)
    Open -->|open| Write(Write Workflow)
    Open -->|unusable| Close(Close Authoring)
    Write --> Compile(Compile Workflow)
    Compile -->|clean| Close
    Compile -->|diagnosed| Repair(Repair Source)
    Compile -->|stalled or unavailable| Close
    Repair --> Compile
    Close -->|compiled| Authored(((Authored)))
    Close -->|stopped| Failed(((Failed)))

    click Open href "#open-destination"
    click Write href "#write-workflow"
    click Compile href "#compile-workflow"
    click Repair href "#repair-source"
    click Close href "#close-authoring"
    click Authored href "../artifacts/authoring-run.md#authored"
    click Failed href "../artifacts/authoring-run.md#failed"
```

### Open Destination

1. [Open destination folder](../artifacts/authoring-run.md#open-destination-folder) with the destination folder, retaining its [destination state](../artifacts/authoring-run.md#destination-state).
2. Resolve as one of:
   - `open` where the destination state is empty
   - `unusable` where the destination state is occupied or uncreatable, retaining it as the reason

### Write Workflow

1. [Settle workflow plan](../artifacts/authoring-run.md#settle-workflow-plan) from the request and [write artifact files](../artifacts/authoring-run.md#write-artifact-files) with the resulting [workflow plan](../artifacts/authoring-run.md#workflow-plan), binding the files to the destination folder.
2. [Write stage files](../artifacts/authoring-run.md#write-stage-files) with the workflow plan, binding its files to the destination folder.
3. [Write entry file](../artifacts/authoring-run.md#write-entry-file) with the workflow plan, binding `workflow.md` to the destination folder and retaining its absolute path as the [entry](../artifacts/authoring-run.md#entry).
4. [Write skill file](../artifacts/authoring-run.md#write-skill-file) with the workflow plan, binding `SKILL.md` to the destination folder.

### Compile Workflow

1. [Read release](../artifacts/authoring-run.md#read-release), retaining the release.
2. [Compile every harness](../artifacts/authoring-run.md#compile-every-harness) in the destination folder, retaining its compilations.
3. [Check deferred entry](../artifacts/authoring-run.md#check-deferred-entry) in the destination folder, retaining its [entry check](../artifacts/authoring-run.md#entry-check).
4. Resolve as one of:
   - `clean` where the release is read and the compilations and entry check hold no [blocking diagnostics](../artifacts/authoring-run.md#blocking-diagnostics), retaining their warnings
   - `diagnosed` where the release is read, no compilation's shell reports the compiler missing, and the compilations and entry check hold [blocking diagnostics](../artifacts/authoring-run.md#blocking-diagnostics) fewer than at the compile before the last repair, or no repair has run
   - `stalled` where a repair has run and the compilations and entry check hold no fewer [blocking diagnostics](../artifacts/authoring-run.md#blocking-diagnostics) than at the compile before it, retaining them as the reason
   - `unavailable` where the release is unread or a compilation's shell reports the compiler missing, retaining that as the reason

### Repair Source

[Correct diagnosed source](../artifacts/authoring-run.md#correct-diagnosed-source) with the retained compilations and entry check, binding its corrections to the destination folder.

### Close Authoring

1. Take the retained compilations and reason.
2. Resolve as one of:
   - `compiled` where no reason is retained, retaining the compilations' warnings
   - `stopped` where a reason is retained
