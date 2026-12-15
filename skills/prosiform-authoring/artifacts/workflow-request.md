---
prosiform:
  default:
    group: {artifacts: 1}
---
# Workflow Request

What an operator asks of the skill about a prosiform workflow, the class that routes it, and the values each class binds.

## Fields

### Instruction

The operator's original instruction, as given, with every path and value it supplies.

### Request

The text of what the instruction asks of the skill concerning a prosiform workflow.

### Request Class

What the request asks the skill to do, by the first of these that fits:

| Class | The request asks to |
| --- | --- |
| review | Read an existing workflow's source against the skill's references |
| author | Write a new workflow's source from what the request describes |
| trial | Prepare a workflow seam, run a released seam, or assess a stage's level from trials |
| other | Do anything else with a workflow |

### Class Bindings

The values a class's stage takes:

- For review, the [workflow folder](review-run.md#workflow-folder) the instruction names, the [compiler](../settings.md#compiler) setting and a fresh [run folder](review-run.md#run-folder) under the [run root](../settings.md#run-root) setting.
- For author, the [destination folder](authoring-run.md#destination-folder) the instruction names, the [compiler](../settings.md#compiler) setting and the [installed skill folder](../settings.md#installed-skill-folder) the executing skill supplies.
- For trial preparation, the [preparation inputs](trial-run.md#preparation-inputs) with the [compiler](../settings.md#compiler) setting. For released trial execution, the [released run](trial-release-record.md#released-run) the instruction names. For a level decision, the [level assessment](trial-level-record.md#level-assessment) the instruction names. The executing skill supplies the [installed skill folder](../settings.md#installed-skill-folder) for package preflight and released runs.
- For other, no values.

## Operations

### Bind Request

Comply with the [contracts](../references/contracts-and-dispatch.md#contracts) rules. Take the [request](#request) and its [request class](#request-class) from the supplied [instruction](#instruction) and bind the [class bindings](#class-bindings). Return the request, class and bindings. Name each required binding that neither the instruction nor its setting supplies.
