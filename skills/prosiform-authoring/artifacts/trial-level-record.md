---
prosiform:
  default:
    group: {artifacts: 1}
---
# Trial Level Record

The evidence and decision that establish a stage's tested capability level.

## Template

```markdown
# Trial Level Record

- Target revision: <revision>
- Target stage: <stage link>
- Harness: <harness>
- Model map: <level-to-model map>
- Success condition: <observable condition>

| Level | Release | Observed Model | Scored Output | Result | Evidence |
| --- | --- | --- | --- | --- | --- |
| <level> | <release link> | <model> | <output link> | <result> | <evidence link> |

- Selected level or next case: <decision>
- Declaration check: <compiler evidence link when established>
```

### Target Revision

The source revision of the stage being assessed. Each wording change names its own revision in the [case evidence](#case-evidence).

### Target Stage

The supplied [target workflow](trial-run.md#target-workflow) and stage whose capability level the record assesses, with its source link.

### Assessment Harness

The supplied harness on which the observed cases establish the level.

### Model Map

The target entry's mapping of each declared capability level to the model on the [assessment harness](#assessment-harness).

### Success Condition

The supplied observable stage behavior the trials must establish.

### Case Evidence

The released case reports and their artifacts in level capability order, with any operator fitness rulings. Each row has one of the following [evidence entries](#evidence-entries).

### Evidence Entries

Each row of [case evidence](#case-evidence) has the following fields.

#### Candidate Level

The capability level evaluated or covered by a fitness ruling.

#### Case Release

The link to the [release](trial-release-record.md#template) that authorized the case.

#### Case Model

The actual model observed for the assessed stage.

#### Scored Output

The observed artifact or reply that the [success condition](#success-condition) scores, with its evidence link.

#### Case Result

A verified pass, a verified miss, an operator fitness ruling or an unsettled case. A lower level omitted from selection has a verified miss that persists after a wording check or an operator fitness ruling.

#### Scoring Evidence

The evidence link and revision for the case result, including any wording check or fitness ruling and the evidence it covers.

### Next Case

The lowest-level case still needed where evidence is incomplete.

### Level Declaration

The selected least-capable passing level in the target stage's `default.level`, with a [declaration check](#declaration-check) link in the record.

### Declaration Check

The compiler evidence that identifies the selected entry, harness, source bytes and dispatch on the selected level's model. A supplied compiler record for a prepared declaration is equivalent where it identifies those same inputs and dispatch.

### Level Record Path

The supplied absolute destination of the level record.

### Level Assessment

The supplied [target stage](#target-stage), [assessment harness](#assessment-harness), [compiler](trial-run.md#compiler), [success condition](#success-condition), [case evidence](#case-evidence) and [level record path](#level-record-path). A [declaration check](#declaration-check) may be supplied for the prepared declaration.

## Operations

### Assess Cases

Comply with the trial rules for [levels and harnesses](../references/trials.md#levels-and-harnesses), [evaluation practice](../references/trials.md#evaluation-practice) and [native execution](../references/trials.md#native-execution).

1. Compare the [level assessment](#level-assessment) cases on the same fixture, harness, success condition and model map. Identify any wording change by revision in the record's [template](#template).
2. Read the release, native receipt and observed output for each case. Score the [success condition](#success-condition) only where the intended stage ran on its mapped model and the required output was observed. A missing observation, host failure or wrong model leaves the case unsettled.
3. Select the lowest passing level only when every lower candidate has a recorded miss that persists after a wording check or an operator fitness ruling. Write the case decisions and evidence to the [level record path](#level-record-path). Where evidence is incomplete, retain the [next case](#next-case) in the record.

### Write Level

Comply with the trial rules for [levels and harnesses](../references/trials.md#levels-and-harnesses).

Check the selected [level declaration](#level-declaration) in a copy of the target workflow. With the [compiler](trial-run.md#compiler), compile its entry or prepared shim on the [assessment harness](#assessment-harness). Use the ledger to verify the selected stage's source bytes and dispatch model against the [model map](#model-map). An equivalent supplied [declaration check](#declaration-check) can establish the same result.

When the check passes, set the target stage's `default.level` and link the compiler evidence in the record at its [level record path](#level-record-path), using the [template](#template).
