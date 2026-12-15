---
prosiform:
  claude:
    choice: The run uses Claude Code.
    use:
      - ../../profiles/models.yaml: [claude]
    subst:
      scope: run
      pairs: []
  codex:
    choice: The run uses Codex.
    use:
      - ../../profiles/models.yaml: [codex]
    subst:
      scope: run
      pairs: []
  parent-only:
    stub: Each file Review Workflow dispatches is read by a stand-in.
    subst:
      scope: run
      pairs:
        - ../../stages/review-workflow-file.md: ../trials/stages/review-workflow-file.md
---
# Review Workflow, Alone

Run Review Workflow as the unit under test, on the model its level maps to.

Comply with the dispatched stage's Contract and [child contexts](../../references/contracts-and-dispatch.md#child-contexts).

Hand [⇉ Review Workflow](../../stages/review-workflow.md) the inputs you were given, and answer with its answer.
