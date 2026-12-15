---
prosiform:
  default:
    brief: "#contract"
    level: judgement
---
# Review Workflow File

Review one file of a prosiform workflow against each rule of the references its kind names and record each place it departs from one.

Comply with [contract](#contract), [follow](../references/flow.md#graph-reading) the [graph](#graph).

## Contract
The [contract](../references/contracts-and-dispatch.md#contract-rules) for what this work [takes](#given), what it [leaves](#leaves) and what it [answers](#answers).

### Given

- [workflow folder](../artifacts/review-run.md#workflow-folder)
- [workflow file](../artifacts/review-run.md#workflow-file) is the file reviewed
- [file kind](../artifacts/review-run.md#file-kind) is the workflow file's kind
- [compiler](../artifacts/review-run.md#compiler) compiles the workflow's entries
- [run folder](../artifacts/review-run.md#run-folder) holds the file review

### Leaves

- [file review](../artifacts/workflow-review.md#template) as its [file review name](../artifacts/review-run.md#file-review-name) in the [file reviews](../artifacts/review-run.md#file-reviews)

### Answers

- [succeeded](../artifacts/workflow-review.md#succeeded)
- [failed](../artifacts/workflow-review.md#failed)

## Graph

```mermaid
flowchart TD
    Entry(( )) --> Start(Start File Review)
    Start --> Open(Open Workflow File)
    Open -->|entry| Compile(Compile Entry)
    Open -->|other| Next{Next Reference}
    Open -->|unreadable| Close(Close File Review)
    Compile -->|compiled| Next
    Compile -->|unavailable| Close
    Next -->|next reference| Check(Check Each Rule)
    Next -->|done| Close
    Check --> Next
    Close -->|reviewed| Read(((Succeeded)))
    Close -->|stopped| Failed(((Failed)))

    click Start href "#start-file-review"
    click Open href "#open-workflow-file"
    click Compile href "#compile-entry"
    click Next href "#next-reference"
    click Check href "#check-each-rule"
    click Close href "#close-file-review"
    click Read href "../artifacts/workflow-review.md#succeeded"
    click Failed href "../artifacts/workflow-review.md#failed"
```

### Start File Review

[Start review](../artifacts/workflow-review.md#start-review) with the workflow folder and compiler, binding its output to the file review the Leaves name.

### Open Workflow File

1. Read the workflow file whole, keeping its line numbers.
2. Resolve as one of:
   - `entry` where its file kind is entry
   - `other` where its file kind is any other
   - `unreadable` where the file cannot be opened, retaining that as the reason

### Compile Entry

1. [Check entry compilations](../artifacts/review-run.md#check-entry-compilations) on the workflow file with the supplied compiler and workflow folder then [record diagnostics](../artifacts/workflow-review.md#record-diagnostics) with the retained [compilations](../artifacts/review-run.md#compilation), binding departures to this file's review.
2. Resolve as one of:
   - `compiled` where the compiler ran on every selection
   - `unavailable` where the compiler cannot be run, retaining that as the reason

### Next Reference

1. Take the references the file kind names, in the order its row lists them: [flow](../references/flow.md#rules), [contracts and dispatch](../references/contracts-and-dispatch.md#rules), [wording](../references/wording.md#rules), [headings and sections](../references/headings-and-sections.md#rules) and [trials](../references/trials.md#rules).
2. Resolve as one of:
   - `next reference`, taking the first of them not yet checked
   - `done` where each has been checked

### Check Each Rule

[Check file rules](../artifacts/workflow-review.md#check-file-rules) with the workflow file and current reference, binding departures to this file's review.

### Close File Review

1. [Close review](../artifacts/workflow-review.md#close-review) with the retained reason, where there is one.
2. Resolve as one of:
   - `reviewed` where no reason is retained
   - `stopped` where a reason is retained
