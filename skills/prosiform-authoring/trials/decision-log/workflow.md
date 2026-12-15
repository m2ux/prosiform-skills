---
prosiform:
  claude:
    choice: The run uses Claude Code.
    use:
      - profiles/models.yaml: [claude]
    subst:
      scope: run
      pairs: []
  codex:
    choice: The run uses Codex.
    use:
      - profiles/models.yaml: [codex]
    subst:
      scope: run
      pairs: []
---
# Decision Log

Route an operator's request to summarise a pull request's review threads into a decision log.

Comply with [contract](#contract), [follow](references/flow.md#graph-reading) the [graph](#graph).

## Contract
Follow the [rules](references/contracts.md#contract-rules). What this work [takes](#given), what it [leaves](#leaves).

### Given

- [instruction](artifacts/log-request.md#instruction) states what the operator asks of the workflow, with the values it supplies

### Leaves

- [threads.md](artifacts/review-threads.md#template) in the [run folder](artifacts/log-run.md#run-folder), where the request is log and the review comments were fetched
- [decision-log.md](artifacts/decision-log.md#template) in the [run folder](artifacts/log-run.md#run-folder), where the threads document was read

## Graph

```mermaid
flowchart TD
    Entry(( )) --> Classify{Classify Request}
    Classify -->|log| Gather(⇉ Gather Review Threads)
    Classify -->|other or incomplete| Finished((( )))
    Gather -->|gathered| Write(⇉ Write Decision Log)
    Gather -->|failed| Finished
    Write -->|written or failed| Finished

    click Classify href "#classify-request"
    click Gather href "stages/gather-review-threads.md"
    click Write href "stages/write-decision-log.md"
    click Finished href "#finished"
```

### Classify Request

1. [Bind request](artifacts/log-request.md#bind-request) from the instruction, retaining the request, its class and the class's bindings.
2. Resolve as one of:
   - `log` where the class is log and its pull request and run folder are bound
   - `other` where the class is other
   - `incomplete` where the class is log and Bind Request names a binding left out, retaining each binding left out

### Finished

[Construct message](artifacts/outcome-message.md#construct-message) with the producing stage's [stage reply](artifacts/outcome-message.md#stage-reply) or the retained [unrouted](artifacts/outcome-message.md#unrouted) or [incomplete](artifacts/outcome-message.md#incomplete) outcome. [Present message](artifacts/operator-interface.md#present-message) with the result.
