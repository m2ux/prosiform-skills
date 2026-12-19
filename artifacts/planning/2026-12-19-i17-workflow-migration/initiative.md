## Overview

An operator chooses development or independent PR review through a dedicated skill. Each builds the instructions it needs from one portable Work Package library. The selected route preserves the original decisions and can be evaluated one handoff at a time.

**Blocked by [Prosiform P10 — Structured Keys](https://github.com/m2ux/prosiform/issues/1024).** All six epics wait for a verified Prosiform build that delivers native YAML and JSON key selection, including JSON Schema as data. Proposal approval alone leaves the migration blocked.

Branch: `i17/main`

## Problem

The current workflow spreads the choice of work across the run.

- **Review is embedded in development.**
  The [entry](https://github.com/m2ux/workflow-server/blob/fcce61e41dab4c9be7a29308351fe0d85eb6ba00/corpus/work-package/activities/01-start-work-package.yaml#L229-L352) sets a mode flag that 14 activity definitions consult.
- **The reviewed change can reach a writer.**
  The [blocker exit](https://github.com/m2ux/workflow-server/blob/fcce61e41dab4c9be7a29308351fe0d85eb6ba00/corpus/work-package/activities/10-post-impl-review.yaml#L369-L373) routes back to implementation. The [planning step](https://github.com/m2ux/workflow-server/blob/fcce61e41dab4c9be7a29308351fe0d85eb6ba00/corpus/work-package/activities/06-plan-prepare.yaml#L91-L113) requires a workflows checkout.

## Proposal

- **Decompose the work first.**
  Assign each artifact, operation, phase and flow an owner. Trace every route and failure to its inputs, outputs and isolated evaluation.
- **Prove the entry and runner.**
  Build a small working route for each purpose. Require successful native trials of both routes and their failure exits before expanding the library.
- **Bind the purpose at build time.**
  Place both thin skills under `skills/` and select Prosiform presets from one sibling `library/work-package/` tree. Keep the reviewed revision read-only and retain the development repair cycle.
- **Verify each handoff.**
  Test the smallest relevant part with controlled neighbours. Require observed execution of both installed routes before the combined merge.

## Work Breakdown

| Epic | Description | Coverage | Depends on | Done |
| --- | --- | --- | --- | --- |
| [E00](https://github.com/m2ux/prosiform-skills/issues/13) | Workflow Decomposition | AC1, AC2, AC3, AC4 |  |  |
| [E01](https://github.com/m2ux/prosiform-skills/issues/18) | Executable Foundation | AC1, AC2, AC3, AC4 | [E00](https://github.com/m2ux/prosiform-skills/issues/13) |  |
| [E02](https://github.com/m2ux/prosiform-skills/issues/14) | Shared Library | AC1, AC2, AC3, AC4 | [E01](https://github.com/m2ux/prosiform-skills/issues/18) |  |
| [E03](https://github.com/m2ux/prosiform-skills/issues/15) | Development Path | AC1, AC2, AC4 | [E02](https://github.com/m2ux/prosiform-skills/issues/14) |  |
| [E04](https://github.com/m2ux/prosiform-skills/issues/16) | Review Path | AC1, AC2, AC3, AC4 | [E02](https://github.com/m2ux/prosiform-skills/issues/14) |  |
| [E05](https://github.com/m2ux/prosiform-skills/issues/17) | Skill Entry Points | AC1, AC2, AC3, AC4 | [E03](https://github.com/m2ux/prosiform-skills/issues/15), [E04](https://github.com/m2ux/prosiform-skills/issues/16) |  |

## Acceptance Criteria

- [ ] **AC1.** Each single or paired installation exposes only the requested route from one library outside the skill folders in the relocation audit.
- [ ] **AC2.** Each route reaches the expected work package outcome in the source-based native replay.
- [ ] **AC3.** Independent review leaves the reviewed change untouched in the mutation audit.
- [ ] **AC4.** Each required handoff has a reproducible isolated result in the trial evidence audit.

## Non-Goals

- Migrate the multi-package roadmap or unrelated workflows.
- Change the compiler or workflow-server.
- Transfer live session state.

## References

- **R1.** **Source.** [Migration requirements](https://github.com/m2ux/prosiform-skills/blob/f22ded7ed6a1389e1eb73d1560054820a5490538/artifacts/planning/2026-12-19-i17-workflow-migration/scope.md) — Required outcomes and boundaries.
- **R2.** [Planning record](https://github.com/m2ux/prosiform-skills/blob/engineering/artifacts/planning/2026-12-19-i17-workflow-migration/README.md) — Source map, decomposition, evaluations and work items.
- **R3.** [Work Package graph](https://github.com/m2ux/workflow-server/blob/fcce61e41dab4c9be7a29308351fe0d85eb6ba00/corpus/work-package/workflow.yaml#L178-L256) — Activity destinations.
- **R4.** [Repository layout](https://github.com/m2ux/prosiform-skills/blob/engineering/artifacts/planning/2026-12-19-i17-workflow-migration/layout.md) — Installation and ownership.
