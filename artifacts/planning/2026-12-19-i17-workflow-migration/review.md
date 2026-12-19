# Goal trace and review

## Decisions

- The tracker and target are m2ux/prosiform-skills. The upstream Work Package is read-only. The Skills Development board holds one initiative with separate epic issues.
- Use the shared initiative branch `i17/main` for combined review after the isolated and native evidence passes. Planning records go directly to engineering. No lanes. Development and review can proceed in parallel after their common prerequisites.
- The decomposition review precedes executable work. Operator authority stays with the parent. Shared procedures and variant contracts follow the Prosiform authoring guidance.
- The [canonical repository layout](layout.md) keeps shared instructions outside the two thin skills. Keep local covers the entire review run, including report retention, retries and closeout.

## Compiler prerequisite

[Prosiform P10 — Structured Keys](https://github.com/m2ux/prosiform/issues/1024) blocks the entire initiative, starting with E00 W01. Keep E00 in Backlog until the feature is delivered. Proposal approval, conversion to an initiative or administrative closure alone cannot establish delivery.

**Recommendation**  Resolve E00’s open question with the compiler version or commit and a link to passing native checks for P10. Confirm selection from YAML and JSON, including a JSON Schema enum, and failure on a missing required key. Use the [pinned Work Package examples](https://github.com/m2ux/prosiform/blob/engineering/artifacts/planning/2026-12-19-structured-key-selection/feasibility.md#where-this-helps) if additional evidence is needed. Record the build and evidence here before removing the question. If P10 closes before delivery, carry the block forward to its implementation issue.

## Goal trace

| Goal clause | Initiative | Epics | Epic criteria | Requirement |
| --- | --- | --- | --- | --- |
| Install two thin skills over one external library | AC1 | E00–E05 | E00 AC1–AC7, E01 AC1–AC5, E02 AC1–AC3 and AC11, E03 AC1, E04 AC1, E05 AC1–AC3 | Layout, selection and relocation |
| Preserve decisions and observable outcomes | AC2 | E00–E05 | E00 AC1–AC7, E01 AC3 and AC7–AC8, E02 AC4–AC13, E03 AC1–AC9, E04 AC1–AC12, E05 AC4 | Source-based routing, delivery and disposition |
| Protect the reviewed revision and local outputs | AC3 | E00, E01, E02, E04, E05 | E00 AC3–AC7, E01 AC6 and AC9, E02 AC2–AC3 and AC6, E04 AC1–AC12, E05 AC2 and AC4 | Author control, zero remote writes for Keep local and explicit publication |
| Evaluate the parts before integration | AC4 | E00–E05 | E00 AC8, E01 AC1–AC9, E02 AC1–AC13, E03 AC1–AC9, E04 AC1–AC12, E05 AC4–AC6 | Isolated trials and native evidence |

## Ranked risks

1. **Review can reach development writes.** Branch sync, a critical blocker and fragment creation have separate counterexamples. The reviewed tree, refs, tracker calls and output bytes are observed independently.
2. **A simplified diagram can lose a decision.** The direct bindings, ordered exits, join inputs and specimen gaps feed the pre-implementation ledger and reviewed oracles.
3. **A preset can stop at a document boundary.** Inspect descendants, retained fragments and installation with only the intended dependencies. An unselected or unresolved key fails the build audit.
4. **A simulated success can conceal a failed handoff.** Separate compilation, controlled fixtures, transport and released native evidence. Include rejected and interrupted paths.

Scope and design evidence bind to the revisions in the source map. A changed source, profile or consumer requires a fresh affected-case review.

## Foundation review

The pinned authoring runner compares the ordered selections with the compiler ledger and checks each dispatch against its recorded parent. Disposable compilation controls rejected purpose-first declaration order, an intervening linked phase and a stub shadowing the production purpose key. Harness-first order, inline dispatch and substitution of a separate read passed the compiler checks. The [foundation gate](evals.md#foundation-gate) turns these controls into delivery requirements. No native migration run has been demonstrated.

## Composition review

A disposable pf 0.47.0 specimen used the [target reader design](composition.md) with Codex, both purpose presets, an inline parent phase and a dispatched child with a Contract brief. Each child contained one reader. Each parent received the shared fields and replies. A sibling write operation appeared in none of the four bundles.

- The build requested a choice when purpose was omitted. Selecting both returned `E_ALTERNATIVE_UNRESOLVED`. Removing the selected mapping returned `E_TARGET_NOT_FOUND`.
- Editing only the development reader changed its child bundle and ledger files. The development parent and the review build were byte-identical.
- These checks cover composition. The [evaluation plan](evals.md) requires behavioral and native evidence from the actual migration.

## Record format review

E00 records the smallest input each consumer needs and the cost of changing formats. E01 verifies preset selections and inspects the resulting Markdown separately from file digests. The [format experiments](record-formats.md#compiler-and-validator-experiments) support named YAML imports for configuration and heading links for instructions. No new TOML files or schema dependencies are needed beyond the existing plan.

[Four source records](record-formats.md) are read as whole JSON documents. Their schemas own structural validation. Markdown retains selectable meanings and operations. E00 AC5 checks ownership, E02 AC7 and AC13 cover record validation and the shared handoffs, E04 AC2 covers thread reconciliation, and E05 AC2 checks installation. The format checks remain independent of the authority and evidence audits.

## Publication review

| Epic | Priority | Starts after |
| --- | ---: | --- |
| [Workflow Decomposition](https://github.com/m2ux/prosiform-skills/issues/13) | 5 | [Verified P10 build](#compiler-prerequisite) and source baseline |
| [Executable Foundation](https://github.com/m2ux/prosiform-skills/issues/18) | 4 | Approved decomposition |
| [Shared Library](https://github.com/m2ux/prosiform-skills/issues/14) | 3 | Native foundation evidence |
| [Development Path](https://github.com/m2ux/prosiform-skills/issues/15) | 2 | Shared coordinator |
| [Review Path](https://github.com/m2ux/prosiform-skills/issues/16) | 2 | Shared coordinator |
| [Skill Entry Points](https://github.com/m2ux/prosiform-skills/issues/17) | 1 | Both purpose profiles |

The issue bodies, task plans and inventories form the planning baseline. The [initiative](https://github.com/m2ux/prosiform-skills/issues/12) and its epic rows own delivery progress. The decomposition review confirms the proposed file boundaries before implementation.

The dependency graph covers 21 tasks. E01 establishes the shared entry, repository README and purpose profiles. E03 and E04 extend their own profile independently. E05 connects the entry to the complete coordinator and finishes installation documentation. The explicit dependencies separate these edits. Development and review share no files. The combined review targets main through `i17/main`.
