---
prosiform:
  default:
    group: {artifacts: 1}
---
# Trials

The rules for testing a workflow: evaluations, seams, stand-ins, stubs, levels and the evidence they report.

## Rules

### Evaluation Practice

- **Every epic reviews its authoring.** Apply these preferences throughout implementation. Before epic handoff, pin the guidance revision, exact source head and target; review every changed definition and affected consumer, fixture, entry and child bundle; retain source and bundle links, compiler diagnostics and observing checks; repair and recheck every finding. Native success establishes its observed behavior independently of authoring conformance. Historical specimens and failures remain immutable evidence.
- **An evidence boundary includes its producers.** Producers, recordings and stand-ins share the consumer's accepted shape.
- **An evaluation exposes its inputs.** Provide local file links to each variant's exact source files and compiled entry and child bundles alongside its results. Responses link the principal source and bundles directly; an index collects the full set. A comparison links both before and after, with local fragments and child links that resolve within each variant. Published records also carry durable links.
- **A compiled specimen is labelled as compiled.** Distinguish bundles compiled for inspection from bundles executed in native agent evaluations. Record compiler and source revisions with each result; identify an unreleased compiler candidate separately from the installed release.
- **Live state is refreshed before it is asserted.** Refresh issue, branch, release and board state before asserting publication, merge or release.
- **A compiled root is selected by exact identity.** Select it by its entry identity, not a filename-prefix glob. Assert the entry's dispatcher graph and required children, and pin those bytes before a native launch.
- **Reuse scope follows the boundary.** Distinguish an ordinary source reference, a callable script boundary and a complete workflow route; identical child bundles and an unchanged parent graph support scoped reuse, not native reliability for an expanded parent.
- **An explicit review hold sets the test scope.** Keep deferred suites and native evaluations on hold while manual authoring review continues. Use permitted source checks and focused compiler specimens; these establish no workflow performance acceptance.
- **A comparison keeps its controls.** Pin exact source and bundle bytes; match fixture, harness, model and effort across variants, using fresh roots and children. Retain failures, retries and all timing/token observations; count cumulative usage once per thread. Report overhead separately from functional success.
- **Historical variants stay immutable.** A correction is published as a separately identified version.
- **Small samples report their uncertainty.** No global speed or performance winner is inferred.
- **Changed instructions need fresh evidence.** Expanded instruction changes need fresh evidence on the affected runs. An earlier result is reused only with unchanged entry, inputs, product, harness, scorer and model pins, the equality proof published and the original retained; byte-identical bundles support documented reuse, not a new native run.
- **The operator chooses a reading-layout tradeoff.** The choice follows the measured data.
- **A location or policy failure is preserved and corrected at its owner.** Correct the command on its owning branch before a new source freeze.
- **A failed experiment keeps its diagnostics.** An experiment or review discussion authorizes no compiler change.
- **A frozen scorer stays as frozen.** A correction to instrumentation publishes the audited scorer and its evidence separately; an omitted required status word stays a failure; an old result is never silently amended.
- **A scorer is preflighted against retained journals.** Preflight it before it is frozen; roles and identity come from parent IDs, agent paths, tool calls and outputs, not encrypted or printed text.
- **Durations use elapsed time.** Deadlines and durations use elapsed or monotonic time; wall-clock timestamps are audit labels.
- **A traversal bound needs evidence.** Evaluate thresholds against representative inputs and execution cost. Preserve collection-wide limits across fresh children and record omitted work with the bound it reached.
- **A guard rejects the baseline it replaces.** Show rejection of the actual baseline, such as a mixed-format corpus. Check the complete corpus and rebase copied links.
- **A changed result is re-run on its own inputs.** Where a trial's result moves, the stage that moved it is re-run alone on that trial's inputs, on its own bundle and on the candidate fix, so a slip is told from a cause before the workflow changes.

### Prosiform Changes

- **The source answers for its wording.** A trial failure that traces to a source's wording or structure is fixed in the source, not in the compiler. A gap in prosiform's own mechanics or guide is raised as a prosiform issue. A workflow never restates prosiform mechanics.
- **Compiler mechanism is not added for a layout authoring can avoid.** Prefer the simpler structural rule and name the authoring mitigation; no compiler refusal exists only to compensate.
- **A content change is deferred to the user.** A content change that trial failures call for goes to the user with the evidence and a proposed change.
- **The workflow owns its hand-off terms.** The compiler guide describes how to deliver a bundle. Define the concrete inputs, output and replies in the stage's Contract, and let the compiled brief carry those terms to the dispatcher.
- **The run-pf line stays.** No proposal removes or conditions it; a reader's pf call is not overhead in trial cost analysis.
- **A compiler question gets a specimen.** Where the doubt is how `pf` or its guide is read, rather than how the workflow is written, a purpose-built specimen of a few documents tests it, its arms differing in the one feature under test.
- **A proposed prosiform change comes with a specimen set.** Links to the sources in the proposed form, the expected compiled output, a README naming what the form needs, the hand-written output marked and the accepted part compiled.

### Seams and Stand-ins

- **A seam is tested on its own.** A change to one stage or one hand-off is tested from the nearest stage that reaches it, never by a full run; a full run tests the route, once each seam holds. A seam test keeps the workflow's required routing-status checks intact.
- **Test layers establish only themselves.** Every report separates protocol tests with fixture backends, actual-tool transport checks and fresh agent runs; passing one establishes none of the others.
- **CLI framing is tested at the production projection.** Mocked JSON proves no HTTP-header parsing.
- **A stricter precondition reaches every seam.** Route-only and recorded doubles are included; fixture responses cross the same validation boundary, identified as recordings, with no bypass.
- **A stub that ignores the query hides a missed name.** Read a query-dependent step from its inputs, not the stub's result.
- **A stand-in keeps the Contract.** A stage left out of a seam's test is replaced by a stand-in carrying that stage's Contract verbatim, so its dispatcher briefs and hands off exactly as it would to the stage.
- **A stand-in honours its Leaves.** Its steps write what its Leaves name as placeholders, and its Contract answers, so its Contract and its steps agree and the next stage's Given holds. No step replies.
- **A stand-in reads as its stage.** Its lead is its stage's lead and its placeholder is the empty form of its stage's output, so nothing its dispatcher reads or receives marks the test.
- **A stand-in sits below the dispatcher under test.** A dispatcher may read the bundle it hands on, and a stand-in's steps cannot pass for the stage's, so the dispatcher under test always hands on real stages and the stand-ins replace only what those stages dispatch.
- **A failing child is the child itself.** Where a seam needs a dispatched stage to fail, its stand-in is that stage copied whole, one step changed so the failure is met at run time. A hollow stand-in under the dispatcher under test is read through, and the dispatcher does the child's work itself.
- **A copied stand-in rebases every path.** Its links and its presets' `subst` keys alike resolve from the stand-in's own folder; a key left at the stage's path matches nothing, `pf` warns `W_SUBST_UNUSED`, and the copy runs without the documents it stands on.
- **A stub preset selects the seam.** The shim of the stage under test declares a stub per seam, named for what it keeps, as `summary-only`, whose `subst` pairs key each stage the seam leaves out by its file and redirect every dispatch of it, at any depth, to its stand-in. The test compiles from that shim with its harness, the stub and the recording stub, and the stand-ins' `W_SUBST_USED` warnings are the expected ones.

  ```text
  pf '[Build Report](trials/shims/build-report.md "codex, recorded, summary-only")'
  ```

- **A seam's test is repeated, not widened.** The isolated run is cheap enough to repeat a few times, so a seam's behaviour is read across runs rather than from one full trial.
- **A batch stays under the harness's limit.** The runs of one batch, with every sub-agent each dispatches, stay under the harness's limit on concurrent sub-agents. A run whose dispatch the harness refuses tests nothing, and is re-run alone from a fresh folder.
- **The harness starts sub-agents a fixed depth down.** A stage dispatched at the limit cannot dispatch.
- **Compilation establishes no runtime capacity.** Check deepest nesting, simultaneous fan-out and completed-child lifecycle on the pinned client; keep automatic-review contexts apart from task-thread usage.
- **A compilation check covers every combination.** Check every entry's own harness profiles, each with every combination of its remaining composable stubs. Identify profiles by explicit entry alternatives and workflow harness names present in the entry, independently of map correctness; check their maps separately. An entry without a profile is checked under its actual default and remaining stubs. Retain entry, selection, exit status and diagnostics together, including declared negative selections. Compare intentional warnings and refusals with the target's source-scoped expectations; a refusal establishes no successful compilation, and an expectation excuses no source-rule violation.

### Levels and Harnesses

- **A stage's model is set by trial.** Each stage is tried first on the least capable model. Where it misses a behaviour that a more capable model meets on the same inputs, and no rewording settles the miss, the stage takes that model's capability level. A construction is tested on the least capable model it must serve, and what holds there is taken to hold on the more capable ones.
- **Construction is proven before a workflow is tuned.** Prove prosiform's construction first, on the least capable model as the cost-effective avenue; tune a workflow's quality afterwards. Where a seam shows both a construction gap and a workflow defect, pursue the construction gap.
- **A stage runs on its level.** Once a stage's level is set, every seam and trial runs it on that level's model. A stage run below its level tests the model, not the change.
- **A level is declared by the stage, a model by the entry.** A stage's `default` preset states the level its work needs; the run's entry, the workflow or a shim, maps each level to a model, and every shim's map is the workflow's.
- **An entry's session runs above the least capable model.** pf applies no level to the session that follows an entry, and a session on the model a harness maps `retrieval` to can open the bundle a `⇉` names and run it itself. A trial starts each entry's root on a model shown to hand its dispatches on for that harness, and records it.
- **Each harness has an explicit profile selected at the entry.** Use a `choice` alternative that imports its model map from the workflow's model profiles, a settings file with one preset per harness, or a mutually exclusive `stub` profile where the harness map and trial substitutions form one atomic selection. Keep atomic profiles separate from composable stubs; each profile retains the workflow's map for its harness. A harness alternative declares run substitution scope with no pairs, since `pf` asks only for a choice group that substitutes or lays out, and an alternative holding a model map alone does neither.

  ```yaml
  claude:
    choice: The run uses Claude Code.
    use:
      - profiles/models.yaml: [claude]
    subst:
      scope: run
      pairs: []
  ```

- **Compilation and execution profiles agree.** Bind the entry and preset selection to the actual capture mode, client, model and effort, child capacity and input identities. Preserve atomic offline profiles. Runtime permissions, tool startup, capture attestations and actual execution receipts retain their harness owners; a selected preset establishes none of them.
- **Guidance stays harness-neutral.** Claude-specific paths and model names are no universal defaults.
- **A model map holds for its own harness.** It establishes no accuracy or least-capability claim for another harness; two levels may map to the same model.
- **A thread's model and effort are verified from the harness record.** Verify each thread's actual model and effort there.

### Specimens

- **A specimen's answer names its path.** Each way a reader could take, compiled, read raw or wrongly picked, yields a different answer, so the reply alone shows which was taken.
- **A failure is the leaf's to see.** A specimen testing how a failure travels hides its cause from every level above the one that meets it; an evident failure draws its dispatcher to answer it.
- **A specimen's dispatched work is more than a command.** A dispatcher that sees a child's work done in one command takes it inline, so a specimen testing dispatch gives each child work it cannot see through, and counts an inline run as that work's size, not the construction's.

### Native Execution

- **A host failure is not a stage answer.** A refused sub-agent write is no stage answer or workflow route; evals flag it during design, and a document a stage leaves takes a name the host lets a sub-agent write.
- **A target's refusal is the target's answer.** A refusal by the target a run writes to stays a stage outcome.
- **Execution is verified from the tool call.** Verify the actual call's working directory and the matching completed output; a substring test over command text is insufficient. A native working directory may be a file URI, parsed and decoded.
- **Native policy is calibrated before a whole route.** Calibrate it with one bounded fixture call, keeping tool arguments, output, model, usage and monotonic duration; transport calibration shows no workflow behaviour.
- **An outer launcher's permissions stop at its own commands.** They do not reach commands the nested model chooses; a separately frozen execution-policy appendix supplies host execution alone, changing neither routing nor answers.
- **Native item receipts show actual execution.** Inspect command, cwd, status and exit, tool calls and file changes; join child metadata, receipts, service audit, snapshot hashes and output bytes.
- **A successful command can return truncated output.** Record artifact and captured-output sizes.
- **A read receipt matches actual tool operations.** Match every completed and stopped read receipt to them and verify it survives final completion; dispatch counts alone miss output loss.
