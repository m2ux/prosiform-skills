---
prosiform:
  default:
    group: {artifacts: 1}
---
# Operator Interface

How a message reaches the operator in the operator-facing context.

## Operations

### Present Message

Comply with [observed facts](outcome-message.md#observed-facts). Present the supplied [message](outcome-message.md#template) to the operator as this run's answer, whole and exactly as constructed. Return after presentation without requesting acknowledgement.
