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
# Workflow Authoring

Route an operator's request about a prosiform workflow to the work that answers it.

Observe the [contract](#contract), then [follow](references/flow.md#graph-reading) the [graph](#graph).

## Contract
Follow the [rules](references/contracts-and-dispatch.md#contract-rules). What this work [takes](#given), what it [leaves](#leaves).

### Given

- [instruction](artifacts/workflow-request.md#instruction) states what the operator asks of the skill, with the paths and values it supplies

### Leaves

- [review.md](artifacts/workflow-review.md#template) in the [run folder](artifacts/review-run.md#template), where the request is a review
- [file reviews](artifacts/review-run.md#file-reviews), where the request is a review
- [workflow source](artifacts/authoring-run.md#template) in the [destination folder](artifacts/authoring-run.md#destination-folder), where the request is authoring and the folder opened empty
- [seam material](artifacts/trial-run.md#seam-material), where trial preparation read the seam
- [frozen package](artifacts/trial-package.md#template) and [release request](artifacts/trial-release-request.md#template), where preparation publishes planned cases
- [trial report](artifacts/trial-report.md#template), where released execution starts
- [retained evidence](artifacts/trial-report.md#retained-evidence), where released execution starts
- [level record](artifacts/trial-level-record.md#template), where trial evidence was assessed
- the stage's [level declaration](artifacts/trial-level-record.md#level-declaration), where the level is established

## Graph

```mermaid
flowchart TD
    Entry(( )) --> Classify{Classify Request}
    Classify -->|review| Review(⇉ Review Workflow)
    Classify -->|author| Author(⇉ Author Workflow)
    Classify -->|trial| Trial(⇉ Trial Workflow)
    Classify -->|other or incomplete| Finished((( )))
    Review -->|reviewed or failed| Finished
    Author -->|authored or failed| Finished
    Trial -->|prepared or completed or level set or level pending or failed| Finished

    click Classify href "#classify-request"
    click Review href "stages/review-workflow.md"
    click Author href "stages/author-workflow.md"
    click Trial href "stages/trial-workflow.md"
    click Finished href "#finished"
```

### Classify Request

1. [Bind request](artifacts/workflow-request.md#bind-request) from the instruction, retaining the request, its class and the class's bindings.
2. Resolve as one of:
   - `review` where the class is review and its workflow folder, compiler and run folder are bound
   - `author` where the class is author and its destination folder, compiler and installed skill folder are bound
   - `trial` where the class is trial and the preparation inputs, released run or level assessment is bound
   - `other` where the class is other
   - `incomplete` where the class is review, author or trial and Bind Request names a binding left out, retaining the class and each binding left out

### Finished

[Construct message](artifacts/outcome-message.md#construct-message) with the dispatched stage's [stage reply](artifacts/outcome-message.md#stage-reply), or the [unrouted](artifacts/outcome-message.md#unrouted) or [incomplete](artifacts/outcome-message.md#incomplete) outcome Classify Request retained, then [present message](artifacts/operator-interface.md#present-message) with it.
