---
prosiform:
  default:
    group: {artifacts: 1}
---
# Flow

How a reader follows a stage's graph.

## Graph Reading

Comply with [child contexts](contracts.md#child-contexts) for each dispatch.

- **A diagram orders the steps.** Each node links to its step's section.
- **A work node links its instruction.** Follow the link to the artifact operation or local decorator. A decorator binds values, composes operations or chooses the outgoing route.
- **A step lists its conditional edges.** Its routing conditions stand under "Resolve as:" for one guarded option or "Resolve as one of:" for several; take the edge whose condition holds. An unconditional edge continues after the step completes, retaining its results and reasons.
- **A dispatched stage's conditional edges select its answers.** Each alternative is a literal answer its Contract lists.
- **A terminal serves its consumer.** A dispatched stage reads its linked canonical reply definition and returns its exact literal status and payload. An operator-facing root follows the terminal's linked local section, which constructs its outcome message and presents it to the user.
