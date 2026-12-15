---
prosiform:
  default:
    group: {artifacts: 1}
---
# Outcome Message

The message that reports how a run ended, constructed for the operator from the run's actual results.

## Template

```text
{reply}
```

### Reply

The whole message: the dispatched stage's reply, or the run's own outcome where no stage was dispatched.

#### Stage Reply

The reply a dispatched stage gave, exactly as it gave it, with nothing added, removed, reworded or reformatted, and without the frame, notes or line indentation a harness places around a dispatched stage's reply.

#### Unrouted

When the request's class is other, use "unrouted" followed by one sentence naming what the request asks for.

#### Incomplete

When the instruction leaves out a binding its class needs, use "incomplete" followed by the class and each missing binding.

## Rules

### Observed Facts

Use the actual reply and the values the instruction gave. Supply no status, path, count or reason that no step returned.

## Operations

### Construct Message

Comply with [observed facts](#observed-facts). Use the [template](#template) to construct a message from the supplied stage reply, unrouted outcome or incomplete outcome. Return the whole message to the caller.
