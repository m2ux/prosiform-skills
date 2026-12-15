---
prosiform:
  default:
    group: {artifacts: 1}
---
# Contracts

The rules every Contract introduction links, and the context each dispatched stage starts in.

## Rules

### Contract Rules

- **Each list is whole.** Take only the Given inputs, read as the Graph directs, and write exactly what Leaves names.
- **The consumer determines the response.** In a dispatched stage, return the Contract answer alone in its defined form. In an operator-facing root, present the terminal's linked outcome message.

### Child Contexts

Use a fresh general-purpose context for each dispatch, on the target's published model. In Codex, spawn it with fork_turns set to none and reasoning_effort set to high. In Claude Code, use a fresh general-purpose agent on the published target model. Give the child the bundle path and Contract Given inputs alone. Release completed children.
