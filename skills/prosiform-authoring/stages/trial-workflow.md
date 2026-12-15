---
prosiform:
  default:
    brief: "#contract"
    level: judgement
---
# Trial Workflow

Prepare a workflow seam, run released cases, or set a stage's capability level from observed trials.

Comply with [contract](#contract), [follow](../references/flow.md#graph-reading) the [graph](#graph).

## Contract
The [contract](../references/contracts-and-dispatch.md#contract-rules) for what this work [takes](#given), what it [leaves](#leaves) and what it [answers](#answers).

### Given

- [preparation inputs](../artifacts/trial-run.md#preparation-inputs) identify the seam and its optional case plan where the operator asks to prepare it
- [released run](../artifacts/trial-release-record.md#released-run) names the frozen package, release record and output folder where the operator asks to run it
- [level assessment](../artifacts/trial-level-record.md#level-assessment) supplies the stage, success condition and trial records where the operator asks to set its level
- [installed skill folder](../settings.md#installed-skill-folder) supplies the scripts where preparation freezes planned cases or execution runs a released trial

### Leaves

- [seam material](../artifacts/trial-run.md#seam-material), where the seam was read
- [frozen package](../artifacts/trial-package.md#template), where preparation freezes planned cases
- [release request](../artifacts/trial-release-request.md#template) at its [path](../artifacts/trial-release-request.md#request-path), where preparation freezes planned cases
- [trial report](../artifacts/trial-report.md#template), where execution starts
- [retained evidence](../artifacts/trial-report.md#retained-evidence) in the release's output folder, where execution starts
- [level record](../artifacts/trial-level-record.md#template), where level evidence was assessed
- the stage's [level declaration](../artifacts/trial-level-record.md#level-declaration), where the level is established

### Answers

- [prepared](../artifacts/trial-run.md#prepared)
- [completed](../artifacts/trial-report.md#completed)
- [level set](../artifacts/trial-report.md#level-set)
- [level pending](../artifacts/trial-report.md#level-pending)
- [failed](../artifacts/trial-report.md#failed)

## Graph

```mermaid
flowchart TD
    Entry(( )) --> Select{Select Trial Request}
    Select -->|prepare| Read(Read Seam)
    Select -->|released| Run(Run Released Cases)
    Select -->|assess| Assess(Assess Level Evidence)
    Select -->|incomplete| Failed(((Failed)))
    Read -->|read| Prepare(Write Seam)
    Read -->|unreadable| Failed
    Prepare --> Next{Next Harness}
    Next -->|next harness| Compile(Compile Seam)
    Compile -->|checked| Next
    Compile -->|compiler unavailable| Failed
    Next -->|done| Close(Check Preparation)
    Close -->|package planned| Freeze(Freeze Planned Cases)
    Close -->|seam prepared| Prepared
    Close -->|stopped| Failed
    Freeze -->|ready| Prepared(((Prepared)))
    Freeze -->|stopped| Failed
    Run --> Report(Read Trial Report)
    Report -->|observed| Completed(((Completed)))
    Report -->|incomplete| Failed
    Assess -->|established| Set(Write Stage Level)
    Assess -->|pending| Pending(((Level Pending)))
    Assess -->|unreadable| Failed
    Set -->|checked| LevelSet(((Level Set)))
    Set -->|stopped| Failed

    click Select href "#select-trial-request"
    click Read href "#read-seam"
    click Prepare href "#write-seam"
    click Next href "#next-harness"
    click Compile href "#compile-seam"
    click Close href "#check-preparation"
    click Freeze href "#freeze-planned-cases"
    click Run href "#run-released-cases"
    click Report href "#read-trial-report"
    click Assess href "#assess-level-evidence"
    click Set href "#write-stage-level"
    click Prepared href "../artifacts/trial-run.md#prepared"
    click Completed href "../artifacts/trial-report.md#completed"
    click LevelSet href "../artifacts/trial-report.md#level-set"
    click Pending href "../artifacts/trial-report.md#level-pending"
    click Failed href "../artifacts/trial-report.md#failed"
```

### Select Trial Request

1. Read the supplied [preparation inputs](../artifacts/trial-run.md#preparation-inputs), [released run](../artifacts/trial-release-record.md#released-run) or [level assessment](../artifacts/trial-level-record.md#level-assessment).
2. Resolve as one of:
   - `prepare` where preparation is requested and its inputs are bound, retaining them
   - `released` where execution is requested and the package, release record and output folder are bound, retaining them
   - `assess` where level assessment is requested and its inputs are bound, retaining them
   - `incomplete` where the required inputs for the requested operation are absent, retaining which

### Read Seam

1. [Read seam](../artifacts/trial-run.md#read-seam) in the target workflow for the stage under test and the replaced stages.
2. Resolve as one of:
   - `read` where the entry, the stage under test and each replaced stage are read, and each replaced stage is a dispatch below the stage under test
   - `unreadable` where any of them cannot be read or a replaced stage is no dispatch below the stage under test, retaining which as the reason

### Write Seam

1. [Write stand-ins](../artifacts/trial-run.md#write-stand-ins) for the replaced stages, binding each to its [stand-in file](../artifacts/trial-run.md#stand-in-file) in the target workflow.
2. [Write shim](../artifacts/trial-run.md#write-shim) for the stage under test and the seam, binding it to its [shim file](../artifacts/trial-run.md#shim-file) in the target workflow.

### Next Harness

1. Take the target workflow entry's [harnesses](../artifacts/trial-run.md#harness) in declaration order, with the retained [seam compilations](../artifacts/trial-run.md#seam-compilation).
2. Resolve as one of:
   - `next harness` where a harness has no retained compilation, selecting the first such harness
   - `done` where every harness has a retained compilation

### Compile Seam

1. [Compile seam](../artifacts/trial-run.md#compile-seam) for the selected harness, retaining its [seam compilation](../artifacts/trial-run.md#seam-compilation) or the reason the compiler could not run.
2. Resolve as one of:
   - `checked` where the compiler ran for the selected harness
   - `compiler unavailable` where the compiler could not run, retaining the reason

### Check Preparation

1. Check the retained compilations against the [seam check](../artifacts/trial-run.md#seam-check).
2. Resolve as one of:
   - `package planned` where the seam check holds and the preparation inputs include a [case plan](../artifacts/trial-package.md#case-plan)
   - `seam prepared` where the seam check holds and the preparation inputs have no case plan
   - `stopped` where the target declares no harness or a compilation fails the seam check, retaining the missing harness or that compilation's diagnostics as the reason

### Freeze Planned Cases

1. [Freeze package](../artifacts/trial-package.md#freeze-package) from the selected case plan. Bind the [request path](../artifacts/trial-release-request.md#request-path) next to the package and retain both paths or the reason preparation stopped.
2. Resolve as one of:
   - `ready` where the package and release request were published
   - `stopped` where the package or release request could not be published, retaining the reason

### Run Released Cases

[Run release](../artifacts/trial-report.md#run-release) with the supplied package, release record and output folder. Retain the runner's exit status, report path and diagnostics.

### Read Trial Report

1. Read the retained [run result](../artifacts/trial-report.md#run-result) and [trial report](../artifacts/trial-report.md#template) under the [native execution](../references/trials.md#native-execution) rules.
2. Resolve as one of:
   - `observed` where the runner exits zero and the report records a complete observation for each released case
   - `incomplete` where the runner refuses or its report records a failed or incomplete observation, retaining the reason and any report path

### Assess Level Evidence

1. [Assess cases](../artifacts/trial-level-record.md#assess-cases), retaining their level record and the next case needed, if any.
2. Resolve as one of:
   - `established` where the level record identifies the least capable passing level and accounts for each lower candidate
   - `pending` where the level record names a missing case or a miss that still needs its wording check
   - `unreadable` where the assessment inputs or their evidence cannot be read, retaining the reason

### Write Stage Level

1. [Write level](../artifacts/trial-level-record.md#write-level) established by the level record, retaining the compiler outcome.
2. Resolve as one of:
   - `checked` where the written declaration compiles under the assessment harness
   - `stopped` where the declaration could not be written or checked, retaining the reason
