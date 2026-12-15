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
---
# Review Workflow File, Alone

Run Review Workflow File as the unit under test, on the model its level maps to.

Comply with the dispatched stage's Contract and [child contexts](../../references/contracts-and-dispatch.md#child-contexts).

Hand [⇉ Review Workflow File](../../stages/review-workflow-file.md) the inputs you were given, and answer with its answer.
