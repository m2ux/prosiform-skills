# How the instruction library fits together

**Keep flows. Make a named section the smallest callable unit, a file the owner of one subject or procedure, and a folder a way to find related owners.** The compiled bundle is what a reader receives. Its contents depend on reachable links and selected presets.

Keep three decisions separate. A heading selects instructions, a named preset selects compiler settings, and an operation reads a stored value. The [format guide](record-formats.md) shows the cost of grouping several independently used fields in one structured block.

## Where to put a change

| Change | Owner | Check |
| --- | --- | --- |
| Change the accepted shape of a validated record | Its JSON Schema | Producers and consumers validate the same stored data. |
| Define a field’s meaning or evidence | Its artifact section | Consumers link the same definition. |
| Read, verify or update that record | A named operation on the artifact | A reader can select the read without receiving a writer. |
| Choose a retry, join branches or settle a failure | The narrowest graph that owns the decision | Every exit retains its required result. |
| Substitute work with the same observable promise | A purpose profile and a concrete operation | The caller and its fixtures still work with either implementation. |
| Change the steps or available decisions | A distinct flow or phase graph | The selected graph contains only legal successors. |
| Change model assignments | The harness profile | The procedure and purpose stay fixed. |

## Lessons from Finding Classifier

The comparison used the Finding Classifier source at `e2bdac355c9439aa465d2b10f6678c5adad4d3c6`. It is a design reference. Work Package behavior comes from the [source map](sources.md).

- **Keep the separation in `phases/classify-findings.md` and `flows/assess-finding.md`.** The phase owns the continuation. The worker has a contract and its own decisions. Put a dispatching phase in the actual parent bundle so the trial runner sees the dispatch.
- **Narrow the responsibility of a run record.** The classifier's `artifacts/classification-run.md` combines folder locations, forms, presentation, navigation and several outcomes. In Work Package the run owns locations and membership, the outcome owns terminal facts, and the operator message owns presentation. Each changes for a different reason.
- **Limit what an interface pulls in.** The classifier's root links many templates from Leaves. A link to a parent section also selects its descendants. Link a precise output definition with its path and conditions. Link the full form from the writer. Keep every externally visible output accounted for.
- **Keep runtime dependencies inside the installed library.** The classifier imports models and instructions from a neighbouring skill. Work Package selects its own harness map and ships the small set of runtime rules it needs. Authoring guidance remains a design and review dependency.

## Section boundaries

| File | Section pattern | Callers may rely on |
| --- | --- | --- |
| `workflow.md` | Contract with Given and Leaves, Graph, local presentation nodes | Original instruction, retained outputs and operator-visible outcome. The root has no machine Answers. |
| `phases/*.md` | Graph, then local Nodes as needed | Entry conditions and exits of a coordinator segment. It shares its caller's context and contract. |
| `flows/*.md` | Graph and local Nodes. A separately dispatched stage also owns Contract with optional Dispatch, Given, Leaves and Answers. | The selected procedure's handoff and literal outcomes. A child uses `brief: "#contract"` so both parties see the same declaration. |
| `artifacts/<subject>/*.md` | Fields, Templates, Results, Rules and Operations as needed | Named fields, forms, response definitions and operations. Give each a unique heading. Select a leaf directly. |
| `references/execution.md` | Contract Rules, Graph Reading, Child Contexts | Only the shared runtime conventions needed by that reader. |

A link to `#graph` selects the graph and its reachable links. Link the local nodes from the graph and ensure the parent supplies its governing contract. A file preamble outside the selected section cannot supply an implicit prerequisite.

Keep headings only where they carry content. Keep **facts declarative** in fields and contracts. Put actions in operations. Put conditions that pick the next step in graphs. A graph node can call an operation directly. Add a local node section only for binding, combining results or deciding where to go next.

Keep an operation with its subject while the two change together. Extract a file when it has independent consumers, a distinct authority boundary, a swappable implementation or its own entry. Avoid files that forward one call. A single-use value choice stays at the step. A reusable procedure with branching belongs in `flows/`.

## Verify a target

```text
workflow.md
  phases/verify-target.md#graph             parent handles success and failure
    ⇉ flows/verify-target.md                child owns the verification procedure
      artifacts/run/target.md#reference     shared input
      artifacts/run/target.md#resolve-target   selected at build time
      artifacts/run/target.md#identity      shared output
```

The common subject defines Reference, Identity, Verified, Failed and the Resolution rule. A supplied reference must resolve to the same repository and expected revision or fail with a reason. Both implementations are read-only. The flow knows nothing about PR lookup or development base selection.

| Call from the child | Development build | Review build |
| --- | --- | --- |
| `target.md#resolve-target` | `develop-target.md#resolve-target` reads the development base | `review-target.md#resolve-target` reads the existing PR head |
| `target.md#identity` | Common definition | Common definition |

The relevant entry in `profiles/review.yaml` uses the following binding.

```yaml
review:
  choice: {group: purpose, states: Review an existing pull request.}
  subst:
    scope: run
    pairs:
      - "../artifacts/run/target.md#resolve-target": "review-target.md#resolve-target"
```

The left side is a required [substitution key](https://github.com/m2ux/prosiform/blob/f3df36b63e9fa07f889291181790d5b1b5e2c481/docs/writing/substitution.md#lookup-order). The subject has no default implementation at that fragment. An omitted binding therefore fails the build. The right side resolves relative to the key's directory. Both implementations link the same Resolution rule and result definitions. A trial may replace the underlying read at `target-source.md#read-reference` while keeping the selected operation real.

The [selection map](e00/w03.md) records the caller, key, inputs, outputs, legal failures, allowed effects, concrete destinations and test cases. This is a planning and verification index. Production declarations stay with their owners. The compiler resolves the links. Behavioral compatibility needs the same contract tests against both implementations.

## How much to compose

- **Ordinary fragment links** select a [section and its descendants](https://github.com/m2ux/prosiform/blob/f3df36b63e9fa07f889291181790d5b1b5e2c481/docs/writing/references.md#whole-documents-and-sections). Use them for shared definitions. A [layout group](https://github.com/m2ux/prosiform/blob/f3df36b63e9fa07f889291181790d5b1b5e2c481/docs/writing/hierarchy.md#the-basics) such as `group: {artifacts: 1}` arranges selected material by subject. A folder or group grants no access control.
- **Local placement** with [↳](https://github.com/m2ux/prosiform/blob/f3df36b63e9fa07f889291181790d5b1b5e2c481/docs/writing/composition.md#the-basics) places a section beneath its caller. Use it when the reader needs the material there. Repeating it copies the contribution. Keep frequently reused definitions linked once and check generated headings through H6.
- **Context** follows the [link operator](https://github.com/m2ux/prosiform/blob/f3df36b63e9fa07f889291181790d5b1b5e2c481/docs/writing/operators.md#the-basics). An ordinary phase link keeps the graph in the parent bundle. Use → for a separate same-agent bundle without child dispatches. Use ⇉ with a [brief](https://github.com/m2ux/prosiform/blob/f3df36b63e9fa07f889291181790d5b1b5e2c481/docs/writing/briefs.md) for independent work. A deferred compilation needs fresh bindings.
- **Composition stops at the smallest stable interface.** Bind one fragment when the surrounding graph is common. Select the enclosing graph when choices differ. Development rework belongs inside a development graph. A review caller cannot receive that edge or its writer.

## SOLID review

| Principle | Concrete review question |
| --- | --- |
| Single responsibility | Can the report format change without editing the review graph or publication transport? |
| Open for extension | Can a new target reader be selected by adding its implementation and binding while keeping the consuming flow intact? |
| Substitutability | Do both readers accept the declared inputs, produce only legal results and stay within the same write permissions? |
| Interface segregation | Does the child receive the fields and operations it needs while the parent receives the [contract](https://github.com/m2ux/prosiform-skills/blob/acbfc0dc11f21f310bb74e72526e8399229b7499/skills/prosiform-authoring/references/contracts-and-dispatch.md#contracts) and no private child work? |
| Dependency inversion | Can the graph name a capability without knowing its concrete implementation, host or test double? |

Apply these questions to real changes. A stable, single implementation can be linked directly. Introduce indirection only at observed variation or isolation boundaries.
