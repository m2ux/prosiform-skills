---
prosiform:
  default:
    group: {artifacts: 1}
---
# Log Request

What an operator asks of the workflow, the class that routes it, and the values the log class binds.

## Fields

### Instruction

The operator's original instruction, as given, with every value it supplies.

### Request

The text of what the instruction asks of the workflow.

### Request Class

What the request asks the workflow to do, by the first of these that fits:

| Class | The request asks to |
| --- | --- |
| log | Summarise a pull request's review threads into a decision log |
| other | Do anything else |

### Class Bindings

The values the log class binds: the [pull request](log-run.md#pull-request) the instruction names and its [run folder](log-run.md#run-folder); none for other.

## Rules

### Stated Values

Bind a value the instruction states explicitly over its setting. Supply no owner, repository or number the instruction does not state.

## Operations

### Bind Request

Comply with [stated values](#stated-values). Take the [request](#request) and its [request class](#request-class) from the supplied [instruction](#instruction) and bind its [class bindings](#class-bindings). For a log request without a stated run folder, bind the [default folder name](log-run.md#default-folder-name) under the [run root](../settings.md#run-root) once the pull request is known. Return the request, class and bindings, or name each required binding that is missing.
