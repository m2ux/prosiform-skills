# How the skills compose

## Entry points

- **Problem.** [Activation](https://github.com/m2ux/workflow-server/blob/fcce61e41dab4c9be7a29308351fe0d85eb6ba00/corpus/work-package/activities/01-start-work-package.yaml#L229-L352) infers intent and leaves a flag in session state. Fourteen activity definitions mention it. Even a selected review can still reach code that writes to the branch.
- **Design.** Follow the [repository layout](layout.md). Install `skills/work-package-develop/SKILL.md` or `skills/work-package-review/SKILL.md` alongside `library/work-package/`. Each describes its trigger, resolves the library from its own location, compiles the same entry with its fixed alternative and follows the exact emitted root. Supply the operator's original instruction verbatim. Keep paths, artifact roots, harness and retrieved PR data as separate bindings. A missing PR prompts for the PR alone.

| Caller | Link passed to pf from the library directory | Product |
| --- | --- | --- |
| Development | `[Develop](workflow.md "develop, ?harness")` | An implemented change and its verified delivery state |
| Review | `[Review](workflow.md "review, ?harness")` | A review tied to one PR head, posted or kept local |

Use one choice group for purpose and another for the harness. Each bootstrap fixes purpose in the entry link. The harness pick imports its model map. The selected purpose declares run-scoped substitution pairs. Test both links in a relocated install. The skill owns no procedure, copied Contract, mode detector or runtime fallback.

## Instruction library

- **Problem.** The [overview](https://github.com/m2ux/workflow-server/blob/fcce61e41dab4c9be7a29308351fe0d85eb6ba00/corpus/work-package/REVIEW-MODE.md#review-mode-flow) compresses the graph. A skipped research operation, an omitted fork and a failed child leave different evidence.
- **Design.** Use one shared coordinator with neutral phase references. Swap an entire phase when its graph changes and an artifact operation when just its implementation changes. Keep common definitions in one place. Paths below are relative to the shared library. Use [section bindings](composition.md) for individual operations and select a whole graph when its decisions differ. A substituted link retains its fragment unless the pair supplies one.

| Boundary | Shared responsibility | Development selection | Review selection |
| --- | --- | --- | --- |
| Intake | Resolve host, component, planning records and evidence | Ticket setup, worktree and draft PR | PR identity, ticket gaps, base and head, prior threads |
| Discovery | Classification, comprehension, research, analysis, reconciliation and assumptions log | Elicit, allow optional skip, plan tasks, interview residuals | Ticket evidence, required base comparison, reference plan, log gaps |
| Produce subject | Return a bounded change and provenance for analysis | Contract tests and implementation join | Read the reviewed revision and authored files |
| Assess | Lean audit, structural pipeline, code, tests, diff, findings and validation evidence | Rework, fix and rerun | Report blockers, failures and recommendations |
| Finish | Artifact integrity, registers, retrospective and cleanup | Delivery, revision, private push or stop | Select findings, confirm exact summary and retain disposition |

Use [run scope](https://github.com/m2ux/prosiform/blob/f3df36b63e9fa07f889291181790d5b1b5e2c481/docs/writing/substitution.md#scope) on the actual compilation entry. The mapping reaches composed sections, dispatched briefs and child bundles. A deferred compilation starts a new run. Keep mode-dependent instructions within the original bundle set. Trial shims import the production profiles. Keep the purpose operation real and stub a separate dependency below it at its own original key. Substitution happens once. A second pair aimed at a replacement cannot redirect the original reference.

## Mechanics to preserve

- [Stage contracts](https://github.com/m2ux/prosiform-skills/blob/acbfc0dc11f21f310bb74e72526e8399229b7499/skills/prosiform-authoring/references/contracts-and-dispatch.md#contracts) declare Given, Leaves and literal Answers. Graphs own decisions, retries, forks, joins and failure exits. Artifact operations own field shapes, instructions and evidence. Map inherited technique rules at their narrowest common owner. Pass only actual parent inputs and produced values.
- Checkpoint selection takes precedence, then the first true exit in declaration order, then the default. Distinguish skipped steps, dismissed gates and chosen options. Carry recorded replies and immediate exits. Apply only declared defaults at soft gates. Keep unobservable facts and publication decisions interactive. Preserve loop entry, continuation, collection order, bounds and unresolved outcomes.
- Match branch results to their producer, require every expected reply for this attempt and let one join write each shared artifact. Retain stopped and failed branches. Preserve the successful sibling on a directed retry. Reject mixed revisions. Run tools through portable operations with explicit prerequisites. Derive links from actual repositories, revisions and artifact roots.

## Conflicts resolved in the plan

| Source risk | Decision and counterexample |
| --- | --- |
| [Optional skip](https://github.com/m2ux/workflow-server/blob/fcce61e41dab4c9be7a29308351fe0d85eb6ba00/corpus/work-package/activities/15-codebase-comprehension.yaml) can bypass analysis | Review always derives expected changes at the base and resets to the verified PR head. A skipped research branch still supplies its empty result when the fan runs. |
| [Branch sync](https://github.com/m2ux/workflow-server/blob/fcce61e41dab4c9be7a29308351fe0d85eb6ba00/corpus/work-package/activities/06-plan-prepare.yaml#L272-L283) and [change fragments](https://github.com/m2ux/workflow-server/blob/fcce61e41dab4c9be7a29308351fe0d85eb6ba00/corpus/work-package/activities/12-strategic-review.yaml#L175-L199) can write | Development owns sync, ticket mutation, fragment creation and cleanup. Review records gaps using a disposable checkout. Compare refs, files and tool receipts, including ignored and untracked files. |
| [Critical blocker](https://github.com/m2ux/workflow-server/blob/fcce61e41dab4c9be7a29308351fe0d85eb6ba00/corpus/work-package/activities/10-post-impl-review.yaml#L369-L373) returns to implementation | Development returns for rework. Review carries the blocker into the findings and verdict, with no route to the implementer. |
| [Approval](https://github.com/m2ux/workflow-server/blob/fcce61e41dab4c9be7a29308351fe0d85eb6ba00/corpus/work-package/activities/13-submit-for-review.yaml#L149-L238) can set a posted flag before the API answers | Distinguish confirmation from receipt. Refine asks again. Keep local retains all reports and the summary without any remote writes from intake through closeout. Defer every push, upload and mutation until explicit publication approval. A failed or stale write cannot produce a posted result. Reconcile live edits before replacement. |
| [Completion](https://github.com/m2ux/workflow-server/blob/fcce61e41dab4c9be7a29308351fe0d85eb6ba00/corpus/work-package/activities/14-complete.yaml) also follows abort and private push | Report the verified terminal state. A PR awaiting disposition is open. A failed run retains evidence. Clean up only worktrees owned by the run. |

## Compiler inspection

A disposable pf 0.47.0 specimen used a choice group mapping one shared child link to development or review. Both child bundles retained a common section and only the selected operation. No selection prompted for a choice and a dual selection failed. A trial stub at the same key took precedence and reported the shadowed production pair. The authoring runner rejects that shadowed binding. Keep the specimen as a refusal case. It establishes neither a compiled migration nor native execution.

## Profile bindings

The entry imports each purpose from its own YAML file through `use`. Select the harness separately. Keep the [smallest selectable unit](record-formats.md#protect-selection) explicit for each caller. Use `pf --explain-preset` to check the effective bindings and inspect the emitted documents to check what each reader receives. A shared caller links to the neutral key. A profile declares its key relative to the YAML file and its destination relative to the key. Use the same fragment at each endpoint when the caller requests a section.

| Neutral reference from the library root | Development destination | Review destination | Observable result |
| --- | --- | --- | --- |
| `artifacts/run/target.md#resolve-target` | `develop-target.md#resolve-target` | `review-target.md#resolve-target` | Verified target identity or input failure |
| `phases/start.md#graph` | `start-development.md` | `start-review.md` | Bound target or recorded stop |
| `flows/select-analysis.md` | `choose-analysis.md` | `choose-review-analysis.md` | Inline or full structural analysis |
| `phases/disposition.md#graph` | `remediate-change.md` | `assess-review.md` | Verified evidence for submission or an explicit stop |
| `phases/submit.md#graph` | `submit-development.md` | `submit-review.md` | Retained terminal evidence or permitted revision |

The [target reader](composition.md) is the first operation shared by both builds. In the phase rows the whole-document mapping preserves the caller’s `#graph` fragment. An exact fragment mapping names its destination fragment explicitly.

The procedure that owns a loop also owns its return target. For example, the development disposition can re-enter implementation. The review procedure returns a finding. A shared parent must never link directly to an unconditional development retry. Check both caller and child reachability.

A second isolated compiler check used [YAML imports](https://github.com/m2ux/prosiform/blob/f3df36b63e9fa07f889291181790d5b1b5e2c481/docs/writing/presets.md#shared-settings) with separate purpose and harness groups. For each combination of development or review with Codex or Claude, the same-agent phase and its dispatched child contained only their respective purpose markers. The specimen tested selection, including a retained graph fragment. It exercised no harness or model.
