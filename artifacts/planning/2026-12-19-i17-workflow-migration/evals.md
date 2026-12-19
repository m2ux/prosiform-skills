# Evaluation plan

Use the [authoring trial rules](https://github.com/m2ux/prosiform-skills/blob/acbfc0dc11f21f310bb74e72526e8399229b7499/skills/prosiform-authoring/references/trials.md) and [release artifacts](https://github.com/m2ux/prosiform-skills/blob/acbfc0dc11f21f310bb74e72526e8399229b7499/skills/prosiform-authoring/artifacts/trial-package.md). Freeze the expected outcomes before implementation. Compare behavior to the [source map](sources.md) and explicit [conflict decisions](design.md#conflicts-resolved-in-the-plan).

## Isolated cases

The linked [source specimens](https://github.com/m2ux/workflow-server/tree/fcce61e41dab4c9be7a29308351fe0d85eb6ba00/corpus/specimens) seed the cases. Add the omissions below. Every implementation row owns its own tests and isolated trials.

| Boundary | Inputs to vary | Independent observation |
| --- | --- | --- |
| Intake and gates | PR supplied or absent, ambiguous words, conflicting checkpoint and exit, hard and soft gates | Selected skill remains fixed. Capture the exact typed reply, first applicable exit and default eligibility. |
| [discovery-fan](https://github.com/m2ux/workflow-server/tree/fcce61e41dab4c9be7a29308351fe0d85eb6ba00/corpus/specimens/work-package-discovery-fan-conformance) | Research requested, no research, bypass, missing reply | Check branch identities and one assumptions ingest. Review retains base evidence. |
| [assumptions-review](https://github.com/m2ux/workflow-server/tree/fcce61e41dab4c9be7a29308351fe0d85eb6ba00/corpus/specimens/work-package-assumptions-review-conformance) | Open and settled assumptions, competing revision flags | Development interviews once per required decision. Review retains unresolved items. |
| [task-contract](https://github.com/m2ux/workflow-server/tree/fcce61e41dab4c9be7a29308351fe0d85eb6ba00/corpus/specimens/work-package-task-contract-conformance) | Complete task and each missing field | Reject missing signatures, behaviours, errors or acceptance before dispatch. |
| [contract-tests-fan](https://github.com/m2ux/workflow-server/tree/fcce61e41dab4c9be7a29308351fe0d85eb6ba00/corpus/specimens/work-package-contract-tests-fan-conformance) | Red and false-green base, duplicate or delayed child | Check separate roots, observed base result and absence of implementation bytes in test inputs. |
| [contract-join](https://github.com/m2ux/workflow-server/tree/fcce61e41dab4c9be7a29308351fe0d85eb6ba00/corpus/specimens/work-package-contract-join-conformance) | Pass, rework, rewrite tests, accepted dispute | Check the retried producer, preserved sibling and original failed evidence. |
| [prism-decision](https://github.com/m2ux/workflow-server/tree/fcce61e41dab4c9be7a29308351fe0d85eb6ba00/corpus/specimens/work-package-prism-decision-conformance) | Simple, complex, zero measured diff, remeasure | Read the actual chosen procedure and gate record, including automatic full analysis in complex review. |
| [review-fan](https://github.com/m2ux/workflow-server/tree/fcce61e41dab4c9be7a29308351fe0d85eb6ba00/corpus/specimens/work-package-review-fan-conformance) | Inline, deferred structural analysis, incomplete manifest | Confirm all producer receipts and preserved designators. Reject a false empty report. |
| [registers](https://github.com/m2ux/workflow-server/tree/fcce61e41dab4c9be7a29308351fe0d85eb6ba00/corpus/specimens/work-package-registers-conformance) | Absent, partial, already raised | Only unraised deferrals remain eligible. Review creates no issue. |
| Diff and validation | Critical flagged block, absent fragment, failing or unavailable suite, exhausted retries | Inspect checkout snapshots and tool audit. Only development can repair. Distinguish failure, skipped and passed. |
| Summary and approval | Prior blocker, refutation, selected subset, none, invalid links, rating mismatch, refine and skip | Compare report IDs, cap, rendered event, bytes, reviewed SHA and publication ref. A refused or stale post cannot produce success. |
| Completion | Private push, open PR, confirmed merge, abort, post, local only, failed write | Match actual action log, receipts, links, remaining obligations and cleanup to the terminal outcome. |

## Evidence and release

1. **Source review.** Pin compiler, authoring rules and candidate head. Review changed definitions, callers, consumers and artifact links before each epic handoff. Verify the scorer rejects an altered route, missing status and unauthorized write.
2. **Compilation.** Compile both fixed entries for every declared harness and all composable shim selections. Record exit codes, expected diagnostics, exact root and child hashes. Inspect actual operations and their originating definitions. Reject unresolved links, wrong variants, unexpected warnings, excessive dispatch depth and stale server dependencies. A deliberately shadowed production key has a named diagnostic expectation.
3. **Seam trials.** Start at the nearest real caller. Keep the target real. Use a stub preset for unrelated descendants with identical Contracts and required placeholder outputs. Inject a hidden failure inside a real child. Freeze fixtures, observer, scorer, permitted tools and release record. Repeat each case in fresh contexts. Retain failed attempts and retries.
4. **Transport.** Calibrate actual tool invocation separately in a disposable environment. Separate recorded replies from transport results. Capture cwd, arguments, actual exit, observed changes and receipts. Never use a live customer PR for the eval.
5. **Native routes.** After isolated cases hold, run development success and targeted rework, review posting and local skip, plus a blocker and a failed write in controlled fixtures. Use fresh roots and child contexts. Compare tool receipts, file and ref diffs, event bytes, returned states and parent-child identities. Preserve source, bundles, model, effort, durations and actual usage. A host refusal leaves the case unverified.

The merge gate requires a matching expected result for every released case, complete evidence for every required handoff, zero unauthorized writes and no unresolved authoring findings. Separate compilation, fixture tests, transport and native reports. A changed instruction invalidates the affected evidence.
