# Choose a format by what the caller needs

**Start with the smallest piece a caller needs to select or replace.** Keep that piece independently addressable. Choose how to store data separately from how to compose instructions.

## Format decisions

| Consumer needs | Format and owner | Smallest unit available to pf | Trade-off |
| --- | --- | --- | --- |
| A rule, field meaning, operation, template or graph | Markdown in the owning subject or procedure | One named section and its reachable dependencies | A broad heading also selects its descendants. Use sibling headings for independently used parts. |
| One structured example that travels together | A fenced block under a named Markdown heading | The enclosing section | A fence preserves formatting. Its internal keys cannot be selected. |
| A static value or subtree from a declared source | YAML, JSON or JSON Schema as data | One key or subtree using the [verified P10 build](review.md#compiler-prerequisite) | Select only the required data. A selected schema fragment supplies no validation on its own. |
| A set of compiler settings | Prosiform YAML frontmatter and named `.yaml` presets in `profiles/` | One named preset through `use` | Settings compose by preset. A selector cannot extract an arbitrary nested key. |
| A complete record read or written by a tool | JSON at the run or trial location | No fields through ordinary links | A runtime operation can read the record and return a narrow result. |
| Repeatable structural validation of a stored record | Adjacent JSON Schema consumed by the validator | The validator consumes the whole schema | A schema adds a validator, packaging and maintenance. It pays for itself only where a failed check prevents a bad handoff. |
| Configuration mandated by a particular tool | The tool's native format, including TOML | No TOML keys through ordinary links | No Work Package consumer currently requires new TOML. Keep existing tool configuration with its tool. |

## Protect selection

- **For independent choices**, place the smallest meaningful instructions under sibling headings. Split at an actual difference in readers, replacement or authority. Keep fields together when every reader needs them together. There is no need for a file per key.
- **For static settings**, keep values that steps read separately under headings in `settings.md`. Keep compiler choices in [named YAML presets](https://github.com/m2ux/prosiform/blob/f3df36b63e9fa07f889291181790d5b1b5e2c481/docs/writing/presets.md#shared-settings). Select the harness independently of purpose. Use exact names for the two fixed routes. Introduce a shared nested preset only for a setting reused as a unit.
- **For compound data**, validate the complete record where it is written and consumed. Have the responsible operation return only what its caller needs. Keep separate instructions for interpreting that result. A Markdown heading selects instructions at build time. A running operation supplies actual values.
- **For a new structured file**, name its producer, whole-record consumer, validation benefit and the selection that would be lost. When the only consumer is an agent reading one rule, keep the rule in Markdown. Avoid maintaining a second representation to recover lost selection.

Outside declared data selections and preset imports, an ordinary link to YAML, TOML, JSON or JSON Schema is a [resource reference](https://github.com/m2ux/prosiform/blob/f3df36b63e9fa07f889291181790d5b1b5e2c481/docs/writing/references.md#what-is-carried-as-text). Use the delivered P10 contract for static selections. Resolve runtime data through a bound path and its owner. Use the compiler's import mechanism for preset YAML. [Frontmatter](https://github.com/m2ux/prosiform/blob/f3df36b63e9fa07f889291181790d5b1b5e2c481/docs/writing/frontmatter.md) configures a document and supplies no instruction text.

## Which records get a schema

Use JSON Schema when another step consumes a complete stored record and rejecting a malformed record protects a decision. These four handoffs already use JSON in the source workflow. A manifest controls acceptance of a child result. The two registers survive updates and control closeout. Prior feedback constrains the verdict. Each has an independent consumer and a concrete failure case.

| Record and source | Schema checks | Separate evidence or decision | Owner |
| --- | --- | --- | --- |
| [RUN-MANIFEST.json](https://github.com/m2ux/workflow-server/blob/fcce61e41dab4c9be7a29308351fe0d85eb6ba00/corpus/prism/resources/run-manifest.md#template) | Required paths, unit array, per-unit shape and distinct run and unit status values | The producer checks expected units and files. The caller verifies the named reports and claimed outcome against the bound run. A valid partial or error record follows its own exit. | E02 W04 |
| [follow-ups.json](https://github.com/m2ux/workflow-server/blob/fcce61e41dab4c9be7a29308351fe0d85eb6ba00/corpus/work-package/resources/follow-ups-guide.md#template) | Required item, source and next step, F-series ID and legal status | Check ID uniqueness, append order, update in place and outstanding work before closeout. | E02 W05 |
| [deferred-items.json](https://github.com/m2ux/workflow-server/blob/fcce61e41dab4c9be7a29308351fe0d85eb6ba00/corpus/work-package/resources/deferred-items-guide.md#template) | D-series ID, reason, source and a null or complete issue reference | Compare against the prior register. Only unraised items can be proposed. Issue creation requires authority and live evidence. | E02 W05 |
| [prior-feedback-triage.json](https://github.com/m2ux/workflow-server/blob/fcce61e41dab4c9be7a29308351fe0d85eb6ba00/corpus/work-package/resources/prior-feedback-triage-guide.md#template) | Thread entries, author classes, dispositions, blocker flags, counts and allowed rating cap | Reconcile every source thread, recompute counts and the cap, then apply the separate verdict rules. | E04 W01 |

Preserve the [manifest producer](https://github.com/m2ux/workflow-server/blob/fcce61e41dab4c9be7a29308351fe0d85eb6ba00/corpus/prism/techniques/emit-run-manifest.md#protocol) and [consumer](https://github.com/m2ux/workflow-server/blob/fcce61e41dab4c9be7a29308351fe0d85eb6ba00/corpus/prism/techniques/read-run-manifest.md#protocol) responsibilities. Use the manifest to locate files. A directory scan cannot substitute for a missing manifest. Both registers are created on first use. No items can mean no file. A malformed existing file always fails validation.

## What stays composable

- **Markdown instructions and reports.** Keep plans, findings, human review, templates, rationale, flow graphs, operations and trial briefs addressable by heading. Keep the operator-approved review summary as exact Markdown bytes.
- **Small handoffs.** A target identity or a child reply used through its named fields stays in the artifact and Contract. A new file, schema and validator add no value to an in-context result with no independent reader.
- **Local working data.** Preserve the JSON [comprehension log](https://github.com/m2ux/workflow-server/blob/fcce61e41dab4c9be7a29308351fe0d85eb6ba00/corpus/work-package/resources/codebase-comprehension.md#comprehension-log-template) alongside its durable Markdown explanation. The source gives the log a local working role. Reconsider a schema if another stage starts consuming the whole log.
- **Existing formats.** The authoring runner owns its [trial package](https://github.com/m2ux/prosiform-skills/blob/acbfc0dc11f21f310bb74e72526e8399229b7499/skills/prosiform-authoring/artifacts/trial-package.md) and preflight. Prosiform owns preset YAML and its compiler ledger. Keep one validator for each existing protocol.

## Example — prior feedback

```text
artifacts/planning/
    prior-feedback-triage.schema.json   stored register shape
    prior-feedback.md                  meanings, operations and evidence
        Fields
            Rating Cap
        Operations
            Record Disposition
            Verify Coverage
            Derive Rating Cap
```

1. **Compile.** The rating consumer links `prior-feedback.md#rating-cap` for meaning and provenance. Place the writer and other field guidance outside that section. The compiler selects only the linked guidance.
2. **Run.** Triage validates the complete register, reconciles source threads and derives the cap. It returns the cap and the identifiers needed to justify it. The rating step receives those values through its handoff. A step that actually audits the threads can request the underlying evidence separately.
3. **Change.** Editing the writer alone must leave the rating consumer's Markdown identical. Changing a confirmed blocker must affect the derived result even when the compiled instructions are identical.

Keep reusable shape fragments inside a schema with `$defs` and local `$ref` where useful. These references serve a validator. For [Prosiform field selection](https://github.com/m2ux/prosiform/blob/f3df36b63e9fa07f889291181790d5b1b5e2c481/docs/writing/references.md#what-is-carried-as-text) use a heading. Preserve a single schema source. Avoid a generated Markdown field catalogue or a second schema in a code fence.

## Validation and failure

1. The owning operation supplies the record kind and data path. Resolve its packaged schema relative to the installed library. The validator reads local data and schemas offline. The record cannot choose a schema or request a network lookup.
2. Validate proposed bytes before replacing a good record and validate input again at the consuming boundary. Reject invalid JSON, missing required properties, unknown properties in closed records, bad types and illegal states. Identify the record and offending path.
3. Run the subject's evidence checks before taking action. A valid status alone cannot establish completion, permission or publication. Retain the last good file and the reason on failure. Stop the affected handoff when validation is unavailable.
4. Include the schema, tool and pinned dependencies in installation and trial checks. Bind the installed library location separately from the user's instruction and pass it to any child that needs the validator. Verify the packaged schema bytes and tool identity independently of the compiler ledger.

The planned record tool uses Node and Ajv with JSON Schema Draft 2020-12. Lock the dependency with the tool. Install dependencies once during setup. Keep the dependency tree outside compiled Markdown and out of the frozen source snapshot. Pin the resolved validator in trial evidence. E05 checks relocation, missing dependencies and offline execution.

## Compiler and validator experiments

Disposable examples used pf 0.47.0 and Ajv 8.17.1. These were planning experiments.

| Probe | Observation |
| --- | --- |
| Link directly to YAML, TOML, JSON and JSON Schema | All four links stayed as text with `W_RESOURCE_PORTABILITY`. No field content was selected. |
| Import the same policy through a named preset | Direct and nested `.yaml` imports selected the intended substitution. `review.subst` did not select a subfield. TOML, JSON and schema file imports failed. |
| Edit an unselected declaration in a shared YAML file | The selected preset explanation and emitted Markdown stayed identical. The ledger tracked the changed file digest. |
| Select one heading in each of four Markdown files with fenced examples | YAML, TOML, JSON and schema examples each excluded a sibling writer. Selecting the whole file included it. Both keys of a single YAML block stayed together. |
| Link to a JSON Pointer, then remove the JSON file | Both builds retained the link as text and emitted `W_RESOURCE_PORTABILITY`. The [trial runner](https://github.com/m2ux/prosiform-skills/blob/acbfc0dc11f21f310bb74e72526e8399229b7499/skills/prosiform-authoring/scripts/trial_run.py#L99-L105) rejects the warning. |
| Select a Markdown field and a separate fenced schema in two builds | The field reader received only the meaning. The writer received the whole schema. A fenced block is selectable as a unit and still needs parsing to validate data. |
| Validate the four pinned templates against candidate schemas | All four passed. Invalid statuses, missing fields, wrong types, incomplete issue references and an unexpected property were rejected. |
| Supply well-shaped but misleading data | A missing report in a simulated file set, duplicate follow-up ID, skipped deferral ID and inconsistent rating cap all passed shape validation. The independent checks caught them. |

Delivery requires the [isolated cases](evals.md) against the actual installed library.
