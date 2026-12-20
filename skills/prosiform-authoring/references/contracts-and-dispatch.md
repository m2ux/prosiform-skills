---
prosiform:
  default:
    group: {artifacts: 1}
---
# Contracts and Dispatch

The rules for a stage's opening line, its Contract and the hand-over to a dispatched stage, and the contract rules every Contract introduction links.

## Rules

### Stage Openings

- **The opening line names what governs the work.** A stage's lead ends with this line, naming the applicable rule subsection only where the stage has one. The contract link comes first. A workflow shim composes each governing section once.

  ```markdown
  Comply with [contract](#contract) and [context budget](#context-budget), [follow](flow) the [graph](#graph).
  ```

- **The opening line links the sub-sections.** The Contract's lead links its Given, Leaves and Answers from the words that name them in its prose, so a reader meets them before the dispatch line.

  ```markdown
  what this work [takes](#given)
  ```

- **A shim carries no Contract of its own.** A shim is an entry, not a stage: a stage shim's dispatch places the stage's Contract in its bundle as the brief, and a route shim composes the workflow's Contract, so neither writes a Contract section. Its lead still names what governs the work it composes.

### Contracts

- **The Contract is the brief.** A stage declares `brief: "#contract"` in `default`, and its dispatcher composes nothing of it by hand.
- **Given names actual external inputs.** An operator-facing entry takes the user's original instruction; its intake establishes interpreted requests and runtime bindings. A dispatched stage takes bindings its caller can provide. Put clarification and evaluation in the graph, with a focused included intake graph where needed.
- **Settings hold static values; profiles hold alternative sets.** An operator-facing entry takes the user's instruction alone. Its other values come from a settings document, static and shared by every run, or from a profile, one of several cohesive alternative configurations the entry selects, as a harness's level-to-model map. A value the instruction states explicitly overrides either; a blank setting or profile field supplies no value.
- **Dispatch policy belongs in the Contract.** Where a stage has specific invocation constraints, an optional `### Dispatch` subsection precedes Given. It states invocation granularity, permitted concurrency and child lifecycle declaratively, and travels with the Contract brief. Given defines the inputs; the caller owns collection selection, repetition, joining and completion. Shared harness mechanics retain their common runtime owner.
- **The Contract is shared.** Dispatcher and dispatchee read the same Contract. Its items state shared inputs, outputs and outcomes in declarative phrases, without addressing either reader or directing an action.
- **A Given is met by its dispatcher.** Every input a stage's Given names is in its dispatcher's Given or is produced by its dispatcher's steps, so a dispatcher never hands over what it was never given.
- **A helper's runtime-bound input is declared where it is consumed.** Declare it in every consuming stage's Given and in each matching stand-in; the dispatcher's Given alone does not carry it.
- **A stage's Given names every runtime input its references read.** A value produced by a stage belongs in the consuming stage's Given.
- **An entry binds settings fixed for the run.** With a compiler that supports Structured Keys, select an entry preset that declares the settings file with `data.scope: run`. Link to the setting's key in the consuming step, such as a script directory at `settings.yaml#/script-root`. The compiler puts the value in that stage's bundle. The stage's Given holds the runtime inputs it receives from its caller.
- **The Contract carries the interface.** Every input a stage takes, every output it leaves, with its filename and folder, and every answer its caller reads stand in its Given, Leaves and Answers, and its Leaves list everything the run leaves behind. A step binds those items and never restates them, and a dispatcher reads a child's outputs through the child's Answers and Leaves, never through prose describing where they land.
- **A collection is one item with a defined shape.** A Given or Leaves item that covers several records links a field defining the collection: its members, how many and how each is named. The field lives in the artifact that holds the collection, beside its member's definitions, and needs no artifact of its own. Every declaration naming the collection reads that one definition, where prose standing in for it drifts between declarations, as "for each listed file".

### Answers and Failures

- **Answers use the stage's scope.** Prefer concise literal answers such as `complete` and `failed` where the stage supplies the context. A caller's edges match those Contract answers, and its own replies carry its boundary's meaning. For example, Gather Review Threads answers `gathered` or `failed`, and Prepare Decision Log maps those to `ready` or `collection failed`. Contract answers, caller edges and step mappings stay consistent.
- **Reply definitions have one owner.** Each canonical reply section defines one exact literal status and its payload. The matching Contract Answers item and result terminal link that same section.
- **Every level draws its failure.** Each dispatched stage's Answers list its failure with the reason, and each diagram draws that edge, so a failure travels up every level it passes. A step that maps a failed answer onto another result in its prose draws no edge.
- **A failure is one the stage can meet.** A stage's failure answer names a condition its own steps can reach at run time, as a document it cannot open.
- **User interaction is a graph step.** Artifact operations construct and return notifications and questions. Local workflow sections own presentation and question delivery; the operator-facing graph selects their boundaries explicitly. A root workflow answering the user links each terminal to a local presentation section that constructs its outcome message and has no machine Answers section. Dispatched stages retain canonical reply definitions and Answers. Trials may substitute message delivery and explicit response transport while retaining message construction and routing.

### Dispatch

- **Inline composition selects its own content.** `↳` places the linked section in the current bundle; it applies no automatic brief. `⇉` places the declared brief in the caller and builds the dispatched bundle separately.
- **A same-agent bundle keeps one context.** `→` builds the linked section as a bundle of its own, which the current agent opens and follows; the target adds nothing to the bundle carrying the link. Link with `→` where the same agent follows a procedure kept out of its own bundle, with `⇉` where the work needs a fresh context, and with `↳` where it belongs inline.
- **An authored node label carries the operator.** A diagram dispatch writes its mark in the node's label, as `(⇉ Write Decision Log)`, and the click line's tooltip carries only tags or the pick token `?`. In the bundle, the label keeps its mark exactly when its click targets a bundle file; a click targeting a local section has a plain label.
- **A generated dispatch section has a plain name.** Named brief and Dispatch Pick headings have plain names; their contained bundle hand-off links retain the dispatch mark. The compiler renders this distinction from the authored dispatch link.
- **The bundle is the hand-over.** A dispatch hands over the bundle its link names and the inputs its Contract's Given lists, verbatim, with no added framing, limits or reply form.
- **A dispatch earns its cost.** Each `⇉` is weighed against the work it hands on; where that work is negligible, the stage runs it inline as steps of its own.
- **Parallel work is drawn as a fork and a join.** An unlabelled Mermaid fork bar and join bar, each linking the section that states its meaning, bound the flows that run at once, with one `⇉` dispatch per flow between them.
- **The join's successor writes the shared record.** A fork branch may write its own output as its Contract declares. It hands its result or output path to the join in its answer. The step after the join writes any shared record from those results.
- **A choice line names the situation it fits.** A reader picks a `?` alternative by its choice line alone, so the line describes the task it suits, not the alternative's content.

### Shared Context

- **Shared context has one grouped owner.** Ordinary references select shared fields and contract rules; grouping presents each canonical definition once per bundle. Each dispatched child still receives the definitions it uses. Repeated inline composition copies content at each use.
- **Documents travel by path.** A stage's substance is in the document it leaves, and its reply is one answer.
- **The boundary is enforced where it is read.** Enforce a record's boundary at the consuming stage or script. Write agent prose from Markdown templates; use the canonical machine-readable form required by a tool consumer. Domain operations may validate and produce their own machine records. Add no standalone record-writing script, JSON Schema wrapper or duplicate parent-acceptance layer for agent prose.
- **A rule reaches the stage that applies it.** A rule stands in, or is linked from, the bundle of each stage whose step applies it; a rule held only where another stage reads it binds none of the stages that need it.
- **A reader of a form links its template.** A stage whose answer takes the shape of a document it does not write links the artifact's Template section. A bound filename is the template link's label; surrounding text supplies location and applicability. Link the container's Template where its structure locates the record; omit hierarchy already expressed by that template. Contracts reference the required fields and forms; executable work enters through the named operation.
- **An operation links its governing context.** When an operation applies a governing rule, its first sentence names and links the governing rule subsections. The following sentence describes the operation. Link text identifies the rule and each target selects its specific subsection. Inherited compliance belongs inside the subsection it governs; field descriptions remain declarative. Link other required context from the operation or its required fields. A sibling heading's presence in the source supplies no dependency; selecting the whole artifact also selects unrelated operations.

  ```markdown
  Comply with [atomic corrections](#atomic-corrections).
  ```

- **Rules follow their operation.** Each standalone operation selection includes its governing rules through precise links; another stage's imports supply no dependency. A selected parent rule includes its nested rules.
- **A step links a reference's sections, never its variant.** The variant a step gets is chosen by the binding, not named by the step.
- **Every variant carries every linked section.** A variant of a reference carries every section its stages link, so a variant missing one fails the build.

### Judgement Steps

- **What a judgement rests on is a step.** A premise the judgement starts from, as the behaviour the reading gives where no answer contradicts it, is the first step of the node that settles it, and the settling step counts it as evidence of its kind; an alert beneath the steps is read after the judgement is made.
- **A check is a step.** A dispatcher takes its sub-agent's answer as given, so where an answer needs checking, the diagram draws a step that checks it.

### Paths

- **Executable paths use the installed skill.** `pf` leaves non-Markdown resource paths as authored. Resolve executables supplied by the skill against one canonical binding for its installed folder. Use absolute input and output file paths. State the working directory when it resolves a path. A `pf` entry selector names a document relative to its invocation directory. Verify execution from a fresh bundle folder.
- **Machine-specific paths come from the run's bindings.** An installation path fixed at the entry is a setting. A path determined during the run is a runtime input.

## Contract Rules

- **Each list is whole.** Take only the Given inputs, read as the Graph directs, and write exactly what Leaves names.
- **The consumer determines the response.** A dispatched stage hands back its Contract answer alone in its defined form. An operator-facing root presents its terminal's linked outcome message to the user.
- **A dispatched stage settles its own decisions.** It asks no one for permission or a decision: it decides each step by its Graph, and a decision it cannot settle travels in its answer. A route it cannot finish returns its Contract's failure answer for that route, with the reason. A workspace instruction to ask before proceeding does not reach it: its bundle settles when it proceeds. Use the harness's execution approval mechanism where an operation requires it. A tool denial travels through the stage's failure route.

## Child Contexts

Use a model shown to hand off its dispatches in the operator-facing session for the selected profile.

Use the [child launch](#child-launch) for each dispatch. The initial brief is the only parent-to-child message. It contains the bundle path and Contract Given inputs alone. Received bundles are already compiled. Bare `pf` supplies the guide; the received bundle supplies the procedure. Release completed children and preserve the declared nesting and independent parallel capacity.

Wait on the original dispatch for its terminal answer. A wait timeout or progress report leaves the dispatch pending. Wait again on the same unresolved children. A stopped child, a request for instructions, or a terminal result without a valid answer is a failed dispatch. Carry the actual reason through the caller's failure route. Each graph step that dispatches again starts a fresh context with its own initial brief.

## Child Launch

The dispatched stage runs in a fresh general-purpose context on its published model.
