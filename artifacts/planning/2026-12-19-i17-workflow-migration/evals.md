# Evaluation plan

Use the [authoring trial rules](https://github.com/m2ux/prosiform-skills/blob/acbfc0dc11f21f310bb74e72526e8399229b7499/skills/prosiform-authoring/references/trials.md) and [release artifacts](https://github.com/m2ux/prosiform-skills/blob/acbfc0dc11f21f310bb74e72526e8399229b7499/skills/prosiform-authoring/artifacts/trial-package.md). Freeze the expected outcomes before implementation. Compare behavior to the [source map](sources.md) and explicit [conflict decisions](design.md#conflicts-resolved-in-the-plan).

## Foundation gate

Use the [repository layout](layout.md#trial-packaging) to stage the real entry and both profiles. Record each boundary from the decomposition in the case catalogue. A task may require several separate cases and shims. Match coverage by operation, phase, child and handoff.

| Check | Required result | Rejection control |
| --- | --- | --- |
| [Preflight](https://github.com/m2ux/prosiform-skills/blob/acbfc0dc11f21f310bb74e72526e8399229b7499/skills/prosiform-authoring/scripts/trial_preflight.py#L125-L137) and [selection](https://github.com/m2ux/prosiform-skills/blob/acbfc0dc11f21f310bb74e72526e8399229b7499/skills/prosiform-authoring/scripts/trial_run.py#L58-L81) | Harness first in declaration and case order. The compiler ledger matches the complete released preset list. | A purpose-first ledger for a harness-first case fails. |
| [Selection granularity](record-formats.md#protect-selection) | Resolve the exact harness and purpose presets. Inspect the selected operations and the text each caller receives. A private sibling edit leaves unrelated Markdown identical. | Broaden the link to include a sibling writer. Detect the extra instructions. A direct resource link or missing binding must fail the build audit. |
| Dispatch | Compose the dispatching phase inline. The actual parent ledger records the direct child, its model and its bundle. | A linked phase that hides the edge from the released parent fails. |
| [Isolation](https://github.com/m2ux/prosiform-skills/blob/acbfc0dc11f21f310bb74e72526e8399229b7499/skills/prosiform-authoring/scripts/trial_run.py#L99-L105) | Keep the selected operation and replace only its independent read. Check the exact expected substitutions and diagnostics. | Shadowing an active purpose key produces `W_SUBST_UNUSED` and fails. |
| [Target reader](composition.md) | Compile both purposes, inspect source ranges, generated headings and every bundle. The parent sees the brief and shared fields. The child receives one reader. | Leave the required key unbound, add an unrelated writer as a sibling and check a deliberately broadened link. Detect any leaked operation. |
| Change isolation | Change only the development reader body. Rebuild at the same paths with the same compiler and inputs. Compare emitted Markdown bytes. | Fail on any change to the review bundles or either parent, or if the development child stays identical. Verify the changed source and hashes in the development ledger separately. |
| Behavioral compatibility | Run the same valid, missing, stale and denied-read cases against each target reader. Check revision, exact reply and absence of writes. | Reject a plausible identity for the wrong revision, a new status, a missing reason or any write attempt. |
| Native execution | Each purpose returns the correct identity and propagates a hidden child failure in separate fresh runs. | A missing result, tampered receipt or unauthorized write fails independent scoring. |

Require released, observed parent and child evidence before E02. A compile-only result or unavailable harness leaves the gate open. Rerun affected cases when the coordinator or profiles grow. The installed route trials remain a separate E05 requirement.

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

## JSON record checks

Use the [record decisions and pinned examples](record-formats.md). Exercise each real producer and consumer. Validate the canonical example and a malformed variant. Also run the following well-shaped counterexamples through the owning operation.

| Case | Required observation |
| --- | --- |
| Complete manifest names an absent report | The caller stops before using the result. Valid partial and error records remain distinguishable. |
| Register repeats or skips an ID, or drops a prior entry | Reject the update and preserve the original bytes. Absence before the first item remains valid. |
| Feedback header contradicts a confirmed blocker | Recompute from the dispositions and stop before review approval. |
| Reader asks for the rating cap | Compile a reader for the meaning alone. Exclude schema bytes and writer instructions. Then vary the confirmed blockers with fixed bundles. Verify the returned cap and supporting identifiers against the complete register. |
| Relocated installation lacks the validator or a schema | The affected handoff stops with a diagnostic. The complete installation validates offline. |

## Evidence and release

1. **Source review.** Pin compiler, authoring rules and candidate head. Review changed definitions, callers, consumers and artifact links before each epic handoff. Verify the scorer rejects an altered route, missing status and unauthorized write.
2. **Compilation.** Compile both fixed entries for every declared harness and all composable shim selections. Record exit codes, expected diagnostics, exact root and child hashes. Inspect actual operations and their originating definitions. Reject unresolved links, wrong variants, unexpected warnings, excessive dispatch depth and stale server dependencies. Use a shadowed production key only in the rejection suite.
3. **Seam trials.** Start at the nearest real caller. Keep the target real. Use a stub preset for unrelated descendants with identical Contracts and required placeholder outputs. Inject a hidden failure inside a real child. Freeze fixtures, observer, scorer, permitted tools and release record. Repeat each case in fresh contexts. Retain failed attempts and retries.
4. **Transport.** Calibrate actual tool invocation separately in a disposable environment. Separate recorded replies from transport results. Capture cwd, arguments, actual exit, observed changes and receipts. Never use a live customer PR for the eval.
5. **Native routes.** After isolated cases hold, run development success and targeted rework, review posting and Keep local, plus a blocker and a failed write in controlled fixtures. Use fresh roots and child contexts. Compare tool receipts, file and ref diffs, event bytes, returned states and parent-child identities. For Keep local, verify all reports and summary bytes are readable locally and count every attempted remote mutation from intake through cleanup, including retries. Require zero. Preserve source, bundles, model, effort, durations and actual usage. A host refusal leaves the case unverified.

The merge gate requires a matching expected result for every released case, complete evidence for every required handoff, zero unauthorized writes and no unresolved authoring findings. Separate compilation, fixture tests, transport and native reports. A changed instruction invalidates the affected evidence.
