---
prosiform:
  default:
    brief: "#contract"
    level: retrieval
---
# Gather Review Threads

Collect a pull request's review comments into a threads document in the run folder.

Comply with [contract](#contract), [follow](../references/flow.md#graph-reading) the [graph](#graph).

## Contract
The [contract](../references/contracts.md#contract-rules) for what this work [takes](#given), what it [leaves](#leaves) and what it [answers](#answers).

### Given

- [pull request](../artifacts/log-run.md#pull-request) whose review threads are gathered
- [run folder](../artifacts/log-run.md#run-folder) receives the threads document

### Leaves

- [threads.md](../artifacts/review-threads.md#template) in the [run folder](../artifacts/log-run.md#run-folder), where the review comments were fetched

### Answers

- [gathered](../artifacts/review-threads.md#gathered)
- [failed](../artifacts/review-threads.md#failed)

## Graph

```mermaid
flowchart TD
    Entry(( )) --> Fetch(Fetch Review Comments)
    Fetch -->|fetched| Record(Record Review Threads)
    Fetch -->|unavailable| Failed(((Failed)))
    Record --> Gathered(((Gathered)))

    click Fetch href "#fetch-review-comments"
    click Record href "#record-review-threads"
    click Gathered href "../artifacts/review-threads.md#gathered"
    click Failed href "../artifacts/review-threads.md#failed"
```

### Fetch Review Comments

1. [Fetch review comments](../artifacts/review-threads.md#fetch-review-comments) for the pull request, retaining its comments, exit status and standard error.
2. Resolve as one of:
   - `fetched` where the exit status is 0, retaining the comments
   - `unavailable` where the exit status is nonzero, retaining the standard error as the reason

### Record Review Threads

[Record threads](../artifacts/review-threads.md#record-threads) from the retained comments, binding `threads.md` to the run folder and retaining its absolute path and number of threads.
