---
prosiform:
  default:
    brief: "#contract"
    level: judgement
---
# Review Workflow File

Review one file of a prosiform workflow against each rule of the references its kind names and record each place it departs from one.

Comply with [contract](#contract), [follow](../../references/flow.md#graph-reading) the [graph](#graph).

## Contract
The [contract](../../references/contracts-and-dispatch.md#contract-rules) for what this work [takes](#given), what it [leaves](#leaves) and what it [answers](#answers).

### Given

- [workflow folder](../../artifacts/review-run.md#workflow-folder)
- [workflow file](../../artifacts/review-run.md#workflow-file) is the file reviewed
- [file kind](../../artifacts/review-run.md#file-kind) is the workflow file's kind
- [compiler](../../artifacts/review-run.md#compiler) compiles the workflow's entries
- [run folder](../../artifacts/review-run.md#run-folder) holds the file review

### Leaves

- [file review](../../artifacts/workflow-review.md#template) as its [file review name](../../artifacts/review-run.md#file-review-name) in the [file reviews](../../artifacts/review-run.md#file-reviews)

### Answers

- [succeeded](../../artifacts/workflow-review.md#succeeded)
- [failed](../../artifacts/workflow-review.md#failed)

## Graph

```mermaid
flowchart TD
    Entry(( )) --> Write(Write File Review)
    Write -->|complete| Read(((Succeeded)))
    Write -->|stopped| Failed(((Failed)))

    click Write href "#write-file-review"
    click Read href "../../artifacts/workflow-review.md#succeeded"
    click Failed href "../../artifacts/workflow-review.md#failed"
```

### Write File Review

1. [Start review](../../artifacts/workflow-review.md#start-review) with the workflow folder and compiler, binding its output to the file review the Leaves name.
2. Check whether the workflow file can be opened and, for an entry, whether the compiler can run. Retain any failure reason.
3. [Close review](../../artifacts/workflow-review.md#close-review) with an empty departures list and any retained reason.
4. Resolve as one of:
   - `complete` where the workflow file opens and its compiler can run when required
   - `stopped` where the workflow file cannot be opened or its required compiler cannot run, retaining the reason
