---
prosiform:
  default:
    brief: "#contract"
    level: judgement
---
# Review Workflow

Review one prosiform workflow's source against the skill's references and record each place it departs from a rule.

Comply with [contract](#contract), [follow](../references/flow.md#graph-reading) the [graph](#graph).

## Contract
The [contract](../references/contracts-and-dispatch.md#contract-rules) for what this work [takes](#given), what it [leaves](#leaves) and what it [answers](#answers).

### Given

- [workflow folder](../artifacts/review-run.md#workflow-folder) holds the workflow under review
- [compiler](../artifacts/review-run.md#compiler) compiles its entries
- [run folder](../artifacts/review-run.md#run-folder) holds the review

### Leaves

- [review.md](../artifacts/workflow-review.md#template) in the [run folder](../artifacts/review-run.md#template)
- [file reviews](../artifacts/review-run.md#file-reviews)

### Answers

- [reviewed](../artifacts/workflow-review.md#reviewed)
- [failed](../artifacts/workflow-review.md#failed)

## Graph

```mermaid
flowchart TD
    Entry(( )) --> Start(Start Review)
    Start --> List(List Workflow Files)
    List -->|listed| Fork@{ shape: fork }
    List -->|unreadable| Close(Close Review)
    Fork --> Read(⇉ Review Workflow File)
    Read --> Join@{ shape: join }
    Join --> Merge(Merge File Reviews)
    Merge -->|all file checks complete| Span(Read Rules Across Files)
    Merge -->|file check failed| Close
    Span --> Close
    Close -->|complete| Reviewed(((Reviewed)))
    Close -->|stopped| Failed(((Failed)))

    click Start href "#start-review"
    click List href "#list-workflow-files"
    click Fork href "../references/flow.md#fan-out-fork"
    click Read href "review-workflow-file.md"
    click Join href "../references/flow.md#fan-out-join"
    click Merge href "#merge-file-reviews"
    click Span href "#read-rules-across-files"
    click Close href "#close-review"
    click Reviewed href "../artifacts/workflow-review.md#reviewed"
    click Failed href "../artifacts/workflow-review.md#failed"
```

### Start Review

[Start review](../artifacts/workflow-review.md#start-review) with the workflow folder and compiler, binding its output to `review.md` in the run folder.

### List Workflow Files

1. List every file under the workflow folder by its path from that folder, each as a [workflow file](../artifacts/review-run.md#workflow-file) with its [file kind](../artifacts/review-run.md#file-kind).
2. Resolve as one of:
   - `listed` where the folder holds a `workflow.md` or a file of [kind](../artifacts/review-run.md#file-kind) flow or stage, retaining the files in path order
   - `unreadable` where the folder cannot be opened or holds neither, retaining that as the reason

### Merge File Reviews

1. [Merge file review](../artifacts/workflow-review.md#merge-file-review) for each file review a retained child answer names, in path order.
2. Resolve as one of:
   - `all file checks complete` where every child answered `succeeded`
   - `file check failed` where at least one child answered `failed` or stopped before replying, retaining each failure reason or the file whose check stopped before its reply

### Read Rules Across Files

[Review across files](../artifacts/workflow-review.md#review-across-files) on the listed files, binding departures to `review.md` in the run folder.

### Close Review

1. [Close review](../artifacts/workflow-review.md#close-review) with the retained reasons, where there are any.
2. Resolve as one of:
   - `complete` where no reason is retained
   - `stopped` where a reason is retained
