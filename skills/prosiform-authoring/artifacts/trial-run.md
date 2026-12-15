---
prosiform:
  default:
    group: {artifacts: 1}
---
# Trial Run

The seam one trial isolates in a target workflow, the material that isolates it and the compile check that material passes.

## Template

```text
<target-workflow>/
`-- trials/
    +-- shims/
    |   `-- <shim-file> (one per stage under test)
    `-- stages/
        `-- <stand-in-file> (one per replaced stage)
```

### Target Workflow

The supplied absolute folder of the prosiform workflow a stage of which is tested.

### Preparation Inputs

The [target workflow](#target-workflow), [stage under test](#stage-under-test), [replaced stages](#replaced-stages), [seam](#seam) and [compiler](#compiler), with a [case plan](trial-package.md#case-plan) where the operator supplies one.

### Stage Under Test

The supplied stage of the target workflow the seam tests, by its path from the target workflow, as `stages/judge-finding.md`.

### Replaced Stages

The supplied stages the seam leaves out: each a stage the stage under test dispatches, at any depth, by its path from the target workflow.

### Compiler

The [compiler](review-run.md#compiler) the shim is compiled with.

### Seam

The stub preset's name, naming what the seam keeps, as `home-only`.

### Seam Material

The shim and its stand-ins in the target workflow's `trials/` folder.

#### Shim File

The shim of the stage under test at `trials/shims/`, named as the stage's file is.

#### Stand-In File

One replaced stage's stand-in at `trials/stages/`, by the replaced stage's path below `stages/`.

### Harness

One harness alternative of the target workflow's entry, by its name.

### Seam Compilation

One harness of the shim compiled with the seam, the compiler's exit status and its standard error, retained together.

### Seam Check

Whether the seam compiles as isolated. It holds when the target declares a harness and every harness's seam compilation exits 0 with one `W_SUBST_USED` for each replaced stage and no other diagnostic.

### Prepared

Where preparation succeeds: `prepared`, followed by the shim's absolute path, the seam and each stand-in's absolute path. With a supplied case plan, the reply also carries the frozen package and release request paths.

The [reply form](trial-report.md#reply-form) applies.

## Operations

### Read Seam

Comply with the [seams and stand-ins](../references/trials.md#seams-and-stand-ins) trials rules. Read the supplied [target workflow](#target-workflow)'s entry, the [stage under test](#stage-under-test) and each stage it dispatches at any depth, and confirm each supplied [replaced stage](#replaced-stages) is one of them.

### Write Stand-Ins

Comply with the [seams and stand-ins](../references/trials.md#seams-and-stand-ins) trials rules and the [contracts](../references/contracts-and-dispatch.md#contracts) contracts and dispatch rules. Write each [replaced stage](#replaced-stages)'s stand-in as its [stand-in file](#stand-in-file): its stage's front matter, lead and Contract verbatim, its links rebased from the stand-in's folder, and steps that write the empty form of each item its Leaves name and answer the stage's success answer. Where the seam needs the stage to fail, the stand-in is the stage copied whole with one step changed so the failure is met at run time.

### Write Shim

Comply with the [seams and stand-ins](../references/trials.md#seams-and-stand-ins) and [levels and harnesses](../references/trials.md#levels-and-harnesses) trials rules. Write the [stage under test](#stage-under-test)'s shim as its [shim file](#shim-file): one harness alternative for each of the target workflow's entry, imported and scoped as the entry declares it with paths rebased from the shim's folder, and a stub preset named for the [seam](#seam) whose `subst` pairs key each replaced stage's file to its stand-in. The shim's lead runs the stage as the unit under test, on the model its level maps to, and hands the stage the inputs given.

### Compile Seam

Comply with the executable [paths](../references/contracts-and-dispatch.md#paths) rules. Check the shim under one [harness](#harness) with the [seam](#seam) without publishing a bundle.

Command values follow [target workflow](#target-workflow), [compiler](#compiler), [shim file](#shim-file), [harness](#harness), [seam](#seam).

`cd '[<target workflow>](#target-workflow)' && '[<compiler>](#compiler)' -d json -c '[shim]([<shim file>](#shim-file) "[<harness>](#harness), [<seam>](#seam)")'`

Retain the exit status and standard error as the [seam compilation](#seam-compilation). If the compiler cannot run, retain the reason.
