---
prosiform:
  default:
    brief: "#contract"
    level: retrieval
---
# Write Decision Log

Settle the decision each review thread reached and write them as the pull request's decision log in the run folder.

Comply with [contract](#contract), [follow](../references/flow.md#graph-reading) the [graph](#graph).

## Contract
The [contract](../references/contracts.md#contract-rules) for what this work [takes](#given), what it [leaves](#leaves) and what it [answers](#answers).

### Given

- [pull request](../artifacts/log-run.md#pull-request) the log belongs to
- [run folder](../artifacts/log-run.md#run-folder) receives the decision log
- [threads.md](../artifacts/review-threads.md#template) in the run folder holds the review threads

### Leaves

- [decision-log.md](../artifacts/decision-log.md#template) in the [run folder](../artifacts/log-run.md#run-folder), where the threads document was read

### Answers

- [written](../artifacts/decision-log.md#written)
- [failed](../artifacts/decision-log.md#failed)

## Graph

```mermaid
flowchart TD
    Entry(( )) --> Read(Read Review Threads)
    Read -->|readable| Compose(Compose Decision Log)
    Read -->|unreadable| Failed(((Failed)))
    Compose --> Written(((Written)))

    click Read href "#read-review-threads"
    click Compose href "#compose-decision-log"
    click Written href "../artifacts/decision-log.md#written"
    click Failed href "../artifacts/decision-log.md#failed"
```

### Read Review Threads

1. [Read threads](../artifacts/decision-log.md#read-threads) from `threads.md` in the run folder, retaining its threads or reason.
2. Resolve as one of:
   - `readable` where Read threads returns threads, retaining them
   - `unreadable` where Read threads returns a reason, retaining it

### Compose Decision Log

[Settle decisions](../artifacts/decision-log.md#settle-decisions) from the retained threads and [write log](../artifacts/decision-log.md#write-log) with the resulting entries, binding `decision-log.md` to the run folder and retaining its absolute path and number of entries.
