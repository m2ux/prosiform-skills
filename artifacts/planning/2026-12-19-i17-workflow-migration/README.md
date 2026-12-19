# Workflow Migration — December 2026

> Skills Development · Created 2026-12-19

## Executive Summary

**Blocked by [Prosiform P10 — Structured Keys](https://github.com/m2ux/prosiform/issues/1024).** Confirm the [compiler prerequisite](review.md#compiler-prerequisite) before starting decomposition.

One Work Package library supplies two thin skills. Development takes a change through implementation and delivery. Review evaluates an existing PR against its base and leaves the change to its author.

See the [canonical repository layout](layout.md) for the source and installation trees. The [composition guide](composition.md) shows how the library selects an operation. The [format guide](record-formats.md) shows when to use Markdown, YAML and validated JSON. Start with the [decomposition](decomposition.md). The [source map](sources.md) grounds the flow in the original definitions. The [executable foundation](e01.md) proves selection and dispatch before library expansion. The [evaluation plan](evals.md) covers each handoff before either installed route runs end to end.

## Artifacts

| Artifact | What it holds |
| --- | --- |
| [composition.md](composition.md) | Section interfaces, ownership, worked target example and SOLID checks |
| [decomposition.md](decomposition.md) | Artifact owners, phase and flow boundaries, pre-implementation review |
| [design.md](design.md) | Build selection, source conflicts and portability |
| [e00.md](e00.md) | [I17:E00] Workflow Decomposition: Work Package Responsibilities and Handoffs |
| [e00/w01.files.json](e00/w01.files.json) | Exact files for E00 W01 |
| [e00/w01.md](e00/w01.md) | Trace source behavior and resolved calls |
| [e00/w02.files.json](e00/w02.files.json) | Exact files for E00 W02 |
| [e00/w02.md](e00/w02.md) | Assign artifact owners and operation contracts |
| [e00/w03.files.json](e00/w03.files.json) | Exact files for E00 W03 |
| [e00/w03.md](e00/w03.md) | Review phase graphs and evaluation boundaries |
| [e01.md](e01.md) | [I17:E01] Executable Foundation: Build Selection and Native Trial Evidence |
| [e01/w01.files.json](e01/w01.files.json) | Exact files for E01 W01 |
| [e01/w01.md](e01/w01.md) | Build the shared entry and purpose profiles |
| [e01/w02.files.json](e01/w02.files.json) | Exact files for E01 W02 |
| [e01/w02.md](e01/w02.md) | Verify dispatch and isolation with the runner |
| [e01/w03.files.json](e01/w03.files.json) | Exact files for E01 W03 |
| [e01/w03.md](e01/w03.md) | Release native evidence for both purposes |
| [e02.md](e02.md) | [I17:E02] Shared Library: Reusable Instructions and Isolated Trials |
| [e02/w01.files.json](e02/w01.files.json) | Exact files for E02 W01 |
| [e02/w01.md](e02/w01.md) | Extend portable records and trial controls |
| [e02/w02.files.json](e02/w02.files.json) | Exact files for E02 W02 |
| [e02/w02.md](e02/w02.md) | Compose discovery and assumption settlement |
| [e02/w03.files.json](e02/w03.files.json) | Exact files for E02 W03 |
| [e02/w03.md](e02/w03.md) | Compose audit and parallel review evidence |
| [e02/w04.files.json](e02/w04.files.json) | Exact files for E02 W04 |
| [e02/w04.md](e02/w04.md) | Bind the complete structural analysis child |
| [e02/w05.files.json](e02/w05.files.json) | Exact files for E02 W05 |
| [e02/w05.md](e02/w05.md) | Verify the shared coordinator with isolated phases |
| [e03.md](e03.md) | [I17:E03] Development Path: From Ticket to Verified Delivery |
| [e03/w01.files.json](e03/w01.files.json) | Exact files for E03 W01 |
| [e03/w01.md](e03/w01.md) | Bind development intake and agreed task contracts |
| [e03/w02.files.json](e03/w02.files.json) | Exact files for E03 W02 |
| [e03/w02.md](e03/w02.md) | Join independent tests and implementation |
| [e03/w03.files.json](e03/w03.files.json) | Exact files for E03 W03 |
| [e03/w03.md](e03/w03.md) | Apply bounded fixes and verify the revision |
| [e03/w04.files.json](e03/w04.files.json) | Exact files for E03 W04 |
| [e03/w04.md](e03/w04.md) | Verify submission and delivery outcomes |
| [e04.md](e04.md) | [I17:E04] Review Path: Evidence and Verdict for an Existing Pull Request |
| [e04/w01.files.json](e04/w01.files.json) | Exact files for E04 W01 |
| [e04/w01.md](e04/w01.md) | Bind PR evidence and reconstruct the baseline |
| [e04/w02.files.json](e04/w02.files.json) | Exact files for E04 W02 |
| [e04/w02.md](e04/w02.md) | Keep review assessment free of repairs |
| [e04/w03.files.json](e04/w03.files.json) | Exact files for E04 W03 |
| [e04/w03.md](e04/w03.md) | Reconcile selected findings and rating |
| [e04/w04.files.json](e04/w04.files.json) | Exact files for E04 W04 |
| [e04/w04.md](e04/w04.md) | Control publication and local completion |
| [e05.md](e05.md) | [I17:E05] Skill Entry Points: Portable Development and Review Builds |
| [e05/w01.files.json](e05/w01.files.json) | Exact files for E05 W01 |
| [e05/w01.md](e05/w01.md) | Compile fixed choices from thin skill entries |
| [e05/w02.files.json](e05/w02.files.json) | Exact files for E05 W02 |
| [e05/w02.md](e05/w02.md) | Demonstrate both installed routes in native trials |
| [evals.md](evals.md) | Isolated cases, release controls and evidence |
| [initiative.md](initiative.md) | [I17] Workflow Migration: Development and Review From One Work Package Library |
| [layout.md](layout.md) | Canonical repository tree, installation and trial packaging |
| [record-formats.md](record-formats.md) | Format choices, selection granularity and validation experiments |
| [review.md](review.md) | Goal trace, ranked findings and planning decisions |
| [scope.md](scope.md) | Requirement baseline and boundaries |
| [sources.md](sources.md) | Pinned definitions, direct bindings and exit map |

## Links

| Resource | Link |
| --- | --- |
| Compiler prerequisite | [Prosiform P10 — Structured Keys](https://github.com/m2ux/prosiform/issues/1024) |
| Skills Development | [Board 21](https://github.com/users/m2ux/projects/21) |
| Source | [Work Package](https://github.com/m2ux/workflow-server/blob/fcce61e41dab4c9be7a29308351fe0d85eb6ba00/corpus/work-package/workflow.yaml) |
| [I17] Workflow Migration: Development and Review From One Work Package Library | [#12](https://github.com/m2ux/prosiform-skills/issues/12) |
| [I17:E00] Workflow Decomposition: Work Package Responsibilities and Handoffs | [#13](https://github.com/m2ux/prosiform-skills/issues/13) |
| [I17:E01] Executable Foundation: Build Selection and Native Trial Evidence | [#18](https://github.com/m2ux/prosiform-skills/issues/18) |
| [I17:E02] Shared Library: Reusable Instructions and Isolated Trials | [#14](https://github.com/m2ux/prosiform-skills/issues/14) |
| [I17:E03] Development Path: From Ticket to Verified Delivery | [#15](https://github.com/m2ux/prosiform-skills/issues/15) |
| [I17:E04] Review Path: Evidence and Verdict for an Existing Pull Request | [#16](https://github.com/m2ux/prosiform-skills/issues/16) |
| [I17:E05] Skill Entry Points: Portable Development and Review Builds | [#17](https://github.com/m2ux/prosiform-skills/issues/17) |
