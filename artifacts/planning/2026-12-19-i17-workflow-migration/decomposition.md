# Work Package decomposition

Settle the artifact model first. Match each input to its producer, then draw the routes that select operations. Allocate an independent context only when the work needs isolation. The first delivery review closes the source ledger, catalogue, graph and test oracles together. No executable migration starts with an unowned field or unresolved edge.

## Folder responsibilities

The [repository layout](layout.md) separates production instructions from skill entry points, tests and trial material. Use the [composition guide](composition.md) to choose section boundaries, file owners and points of variation.

| Under `library/work-package/` | Owns |
| --- | --- |
| `workflow.md` | Operator Contract, purpose and harness choices, start and finish. Each top-level skill outside the library fixes one purpose. |
| `settings.md`, `profiles/` | Give separately consumed static values their own headings. Use named YAML presets for harness maps and run-scoped purpose substitutions. |
| `references/execution.md` | Common runtime conventions for reading graphs, contracts and child handoffs. |
| `scripts/validate-record.cjs` | Apply the owning JSON Schema at the handoff and identify malformed data. |
| `artifacts/<subject>/` | One subject per definition. [Schemas](record-formats.md) own the structure of validated records. Named templates, fields, results, rules and operations for reading, creating, checking and updating that subject. A message and the interface that delivers it have separate owners. |
| `phases/` | Same-agent segments of the coordinator. Compose dispatching phases inline so ⇉ belongs to the actual parent bundle. Use → for same-agent segments that do not dispatch. The parent keeps authority, interaction and continuation. |
| `flows/` | A focused reusable procedure. Compose a local procedure inline. Use ⇉ for isolated work with a brief, Given, Leaves, Answers and drawn failure routes. |

## Artifact roots

Each row names the owner of the operation and the consumer of its result. Where a result is a collection, its definition owns membership, keys and completeness. Keep the [canonical homes](https://github.com/m2ux/workflow-server/blob/fcce61e41dab4c9be7a29308351fe0d85eb6ba00/corpus/work-package/resources/canonical-home-map.md) and [template guide](https://github.com/m2ux/workflow-server/blob/fcce61e41dab4c9be7a29308351fe0d85eb6ba00/corpus/work-package/resources/README.md#planning-artifact-to-guide-map) aligned.

| Artifact family | Inputs and writer | Output and consumer |
| --- | --- | --- |
| Request, target, authority and run | Entry intake binds original text, actual repositories, worktree ownership, artifact root and available tools | Verified identity for every child, evidence path and permitted operations for the parent |
| Ticket or review target | Ticket setup owns development issue state. Review intake owns head, base, ticket gaps and prior feedback dispositions | Requirements for classification, revision for analysis, rating constraints for publication |
| Design, comprehension, research and analysis | Separate flows retain decisions, open questions, evidence and expected changes | Planning reads named results, including the distinction between skipped and absent |
| Assumptions, plan and test plan | The join ingests branch contributions once. Settlement owns residual status. The plan owns task contracts or a retrospective reference | Approved task cases for development or comparison criteria for review |
| Implementation, contract suite and provenance | Independent producers write disjoint files. The join owns reconciliation | Tested revision and dispositions for audit, or a directed retry |
| Change, diff, audit and reports | Specialists own evidence, anchors and stable identifiers for the authored surface | Classification and validation consume bounded reports. Pre-existing issues remain separate |
| Validation, strategic findings and registers | Suite and scope flows retain status, severity, reachability and recommendations. Each register owns its entries | Delivery reads repair and deferral choices. Review reads selected findings and the complete report set |
| Summary, approval and receipt | Renderer owns bytes, operator owns decision, publisher owns verified event and destination | Review completion distinguishes local, posted and failed |
| PR, delivery, documentation and outcome | Development owns submission state. Closeout owns links, trace, usage, retrospective and resource release | Operator receives actual state, remaining work and evidence |

## Coordinator and phase contracts

```mermaid
flowchart TD
    A[Bound intake] --> B[Discover and settle]
    B -->|revisit| B
    B -->|ready| C[Produce change evidence]
    C --> D[Assess change]
    D --> E[Resolve findings and validation]
    E -->|rework permitted| C
    E -->|revise plan| B
    E -->|ready| F[Submit or retain]
    F -->|changes requested| B
    F -->|terminal evidence| G[Close work]
```

This is the design overview. The detailed phase graphs specialize the outgoing edges as well as their destinations. Only development binds rework and change-request edges. Each phase has a stopped or failed result that retains evidence and prevents unauthorized continuation.

| Source activities | Coordinator or flow | Interface and selection |
| --- | --- | --- |
| 01 | Start development or start review | Bind request → target ready, missing input or failed. Only the chosen intake can run. |
| 02, 15, 03 | Discover change → classify request, comprehend code, elicit requirements | Reclassify or deepen as needed. Only development elicits. A ticket gap becomes review evidence. |
| 04, 05, 06 | Research and analyse change → planning join | Accept one reply per opened branch. An empty research reply is valid. Omitted discovery is a separate route. The review baseline is mandatory. |
| 07 | Settle assumptions | Revisit comprehension, revise, discuss or proceed in source order. Development interviews on residuals. Review retains them. |
| 20, 08, 21 | Build change → write contract tests and implement tasks → join | Key both outputs by contract and base. Retry tests or implementation separately. Review supplies the bound change from its baseline. |
| 09, 16 | Assess change → audit and choose analysis | Development can simplify and remeasure. Complex review selects full analysis. |
| 17, 18, 19, 10 | Review code, structure and tests → inspect diff and join | Correlate all replies. For full analysis consume the child manifest and definitive findings at the join. Record diff attestations. |
| 11, 12 | Validate change and check scope | Return actual suite status. Development repairs, retries or revisits the plan. Review retains errors and raises selected findings. |
| 13 | Submit development or submit review | Development handles input, abort, revision and remote state. Review retains outputs locally or reconciles an approved publication with its receipt. |
| 14 | Close work | Retain registers, verify artifact links, clean up owned resources and present the evidenced outcome. |

## Review gate

Trace each step through its routines and inherited technique instructions to the artifact operation it invokes. Record the condition, actual input, answer, writer, consumer, authority and test. Name each reader’s smallest required section, preset or runtime result. Record the stored format, any loss of independent selection, the validation benefit and the evidence that must be checked separately. Check alternate route closures in both directions. A slot is interchangeable only when the caller can consume every legal answer. Where the successor set changes, select the enclosing procedure. Map each operation, phase, child and handoff to positive and adverse cases with an independent oracle. Reject any unreachable outcome, duplicate writer or missing negative case.
