---
prosiform:
  default:
    group: {artifacts: 1}
---
# Flow

The rules for stage graphs, artifact operations, local decorators and how a reader follows a graph.

## Rules

### Graph Shape

- **The graph holds the stage's flow.** Every stage loop, branch that changes which stage steps run and exit on failure is a node or an edge of the diagram. A read that a reference calls for on some answers alone, as opening an attachment when the meeting notes omit its contents, is a node behind its own edge, never a rule pointing at the reference.
- **A read is drawn once.** Where two reads would answer the same question, as checking the meeting date in the invitation after reading the agenda and again after reading the minutes, the graph draws it after the first alone; a reader skips the repeat as already made.
- **A loop is a decision node.** Its list takes the collection, then resolves as `next …`, taking the first item not yet handled, or `done` where each has been.
- **A node marks a route.** A run of nodes, each reached by one edge and left by one unlabelled edge, is one node: its label describes the whole run and its section lists the run's steps in order. Draw a node where an edge branches, joins or loops, not for each instruction or item of a linear sequence.
- **A large graph is too coarse a grain.** Split complex graphs by responsibility into focused stages with their own Contracts, using dispatch where the work warrants it. Assess coherence and hand-off cost rather than an arbitrary node-count ceiling. The parent retains coordination and operator decisions.
- **Equivalent routes share an edge.** Combine conditions with `or` where source, destination and handoff agree. Preserve each literal producing outcome and its result handling; keep separate edges for different bindings or actions.
- **Outcomes handled alike share a terminal.** Outcomes whose terminal sections would do the same work reach one terminal, and that terminal's one section handles whichever arrives, as an operator-facing root's single Finished presenting the outcome message its route produced.
- **A diagram is not narrated.** Prose never restates what a mark, node or edge already says, nor how to read the diagram: no lead under Graph describes the order, the step sections or the edges. How a reader follows the graph lives in [graph reading](#graph-reading); each lead's "follow" selects that section, and Graph begins at the diagram.

### Nodes and Steps

- **A node composes its local work.** Use a paragraph for one instruction and a numbered list for multiple steps. A decorator may select result handlers before resolving its outgoing edge; stage loops and decisions about which graph steps run stay in the diagram.
- **A node names its target.** A work node's label matches the linked section's heading, with its operator where applicable. Stage names contain at least two words and identify their action and subject, as Write Decision Log. Name variants with their full test or subject name. Shared named entries can select one implementation. Preset tags select variants.
- **A completion name covers its outputs.** Choose a name broad enough for every output the step completes.
- **A stage dispatch can link directly from its node.** Where the child Contract supplies the inputs, outputs and answers without caller-specific work, the node dispatches that stage with its preset tags. The compiled brief supplies the Contract; conditional edges use its literal answers. A decorator is needed for additional bindings, composition, handlers or result mapping, not to repeat those answers.
- **A value rule stays in its step.** A condition that only picks the value one step acts on, the same action either way, is written in that step.
- **A rule for one step is marked important there.** A rule that governs one step stands beneath that step's instructions as a `> [!IMPORTANT]` alert, never in a document-level Rules section.
- **A rule for several steps stands under Rules.** A rule that governs more than one step is an entry of the document's Rules section, never a lead under Graph or a copy beneath each step.
- **A step names where its output goes.** Each step that produces a value a later step, an edge or the Leaves use names where it goes: the field, section or record that receives it. The decorator selects the writing operation and binds its output location. The operation links the precise fields, template and governing rules it needs. Fixture assignments select their output fields directly. An alert that bounds a step names the operation or field retaining omitted work.

### Edges and Terminals

- **An edge's condition names what to test.** Each condition on a step's edge names the result, answer or field it tests and the value that picks the edge, as "`title missing` where the `Title` field is empty", never a description a reader must map onto it, as "where the check calls for it". A condition that names what produces a value and points back at that value without stating it, through the edge's own name or a word such as "it" or "that", is such a description: it names the producer, not the value.
- **An unconditional continuation needs no label.** Where every completed outcome continues to the same node, use an unlabelled edge without a routing-only clause. Preserve the producing results, reasons and completion checks required by later work. Branches and genuine guards retain their conditions, including a guard with one continuation. A dispatch's failure answer is no completed outcome: where its edge is unlabelled, the node that first reads its retained answer draws the failure edge [every level draws its failure](contracts-and-dispatch.md#answers-and-failures) requires.
- **The final instruction picks a conditional edge.** Use `Resolve as:` for one guarded option and `Resolve as one of:` for multiple options, followed by one bullet per routing condition. This is the last numbered step when the node has multiple steps, or a paragraph when it has one.
- **Each verb has one owner.** A step resolves as an edge; only the Contract leaves and answers, so a step's edge never reads as an output or a reply, and never takes one of its Contract's answers as its name. A step's name takes no Contract verb either: Complete the Evidence and Write the Report, never Leave the Evidence.
- **Every exit passes the steps that fill the output.** A path that skips the work, as a blocked input does, still runs each step that writes a section the Leaves name, so the output is whole on every edge. The graph keeps that guarantee, so a Leaves item states a condition only where the output is left on some answers alone, as "where the decision log was written".
- **Edges carry the outcomes.** No section restates its edges as an Answers list, so a document holds one Answers block, its Contract's. A step or decision node carries no Answers heading; its outcomes are its edges.
- **Edges and terminals have their own scope.** Use concise local conditions on edges. Give each caller-facing result terminal the shortest clear name in its workflow or dispatcher context; add a qualifier only to distinguish its outcomes. A dispatched stage's terminal links its canonical reply definition and returns that definition's exact literal status and payload. An operator-facing root's terminal may have no text; its link selects and presents the user outcome message. Required output retention precedes the appropriate terminal.

### Operations and Decorators

- **A node can link directly to an artifact operation.** Link the operation when it can consume the available inputs and continue along one unconditional edge. Use a local decorator for caller-specific bindings, composition, result handling or conditional routing. Each operation retains its own work, commands and result definition.
- **Operations are artifact entry points.** An artifact exposes named capabilities under Operations, including record updates. The graph node or its decorator links the selected operation. The stage owns selection, ordering, decisions and continuation. Operations describe their own inputs, work and results and link the fields, template, rules and nested operations they need. Unlinked sibling sections stay outside the selection.
- **Decorators select workflow result handlers.** Bare operations expose their own results independently of a particular caller. Decorators choose recording, recovery, retry and continuation policies and call the appropriate reusable operations. Retain the producing operation's result when it selects the final edge after those handlers. Keep an operation nested inside another only where it is intrinsic to that capability, rather than selected by its calling workflow.
- **Record answers on their producing paths.** Returned responses pass through their own recording step, including empty, partial and stopped responses. Unavailable reads record limitations without answer entries. A parent retains its children's recorded answers; shared exit steps handle only state common to those exits. Stopped paths reach their own terminal after required retention; success-only completion stays on the successful path.
- **Shared artifact work preserves distinct routes.** Reuse artifact operations across separate outcome routes on the same record. Each route retains its required observations and limitations and preserves the producing outcome. A producer that completes all required retention can lead directly to its outcome's terminal.
- **A decorator coordinates artifact capabilities.** Move substantive extraction, assessment, validation and record construction into named operations on the owning artifact. Keep caller bindings, iteration, operator decisions, handler selection and routing local; retain the producing outcome through handlers. Audit operation dependencies and matching seams whenever work moves.
- **Artifacts include intangible subjects.** An artifact owns the thing a workflow creates, reads or manages: documents, derived results, registries, policies and interfaces. Keep its shape, fields, operations and governing guidance together. Review verbose graph sections for subject definitions and link their artifact owner; stages retain their private coordination.
- **Interaction has distinct owners.** A message artifact owns content construction; an operator-interface artifact owns delivery and response collection. Graphs own interaction timing, decisions and continuation.

### Composition

- **Variation belongs in presets behind neutral contracts.** A choice group offers interchangeable implementations of the same operation. A title tag layers its preset over `default` to override a common configuration. Use `subst` to select the implementation by section and `levels` to bind each variant's model map. Keep common inputs, outputs and steps in one place. A shared section links the neutral operation and leaves variant names, branching and literal model values to their preset or selected implementation.
- **Preset inputs stay at their binding site.** A substitution declared on a stage applies to that stage's own references. Bind its selected test or component through links on the operation call; the artifact operation consumes those supplied inputs. Inspect compiled variants for their actual definitions and unresolved placeholders.
- **Phases encapsulate outcomes.** Keep the coordinator's normal path sequential. Each phase owns its failure branches and outcome messages; its caller preserves the actual outcome through any continuation or finish signal. Source decomposition alone introduces no agent boundary.
- **Flows are focused procedures.** Keep reusable procedure graphs directly in flows/ and coordinating segments in phases/. Keep a shared flow in one file and select the sections that vary through its preset bindings.
- **Phases share their caller's context.** A same-agent link opens a separate phase bundle. Inline composition places a phase graph in the caller's bundle. Both use the caller's Contract and carry the phase result back to its outgoing edges. Put substitutions used across bundles on the run entry.
- **A unit gets its own file.** A stage when it is handed to another agent, entered on its own or between two operator decisions; a document when it crosses a stage boundary as a file; a reference when two or more stages read it or a preset swaps it; a script when the same input always gives the same output. A stub replaces a reference section for section.
- **A chain of bundles stays within five hops.** Each `→` and `⇉` hop to a generated bundle counts along a chain from the entry, and a chain past five publishes with `W_DISPATCH_DEPTH`, which a compilation check treats as a failure. Flatten a deeper chain by running its innermost work inline.

## Graph Reading

Comply with [child contexts](contracts-and-dispatch.md#child-contexts) for each dispatch.

- **A diagram orders the steps.** Each node links to its step's section.
- **A work node links its instruction.** Follow the link to the artifact operation or local decorator. A decorator binds values, composes operations or chooses the outgoing route.
- **The decorator selects result handling.** It selects workflow-specific result recording, recovery and continuation. A bare operation exposes its own outcome independently of those choices.
- **A step lists its conditional edges.** Its routing conditions stand under "Resolve as:" for one guarded option or "Resolve as one of:" for several; take the edge whose condition holds. An unconditional edge continues after the step completes, retaining its results and reasons.
- **Joined conditions retain their producing outcomes.** Conditions with the same source, destination and handoff share one edge joined with "or"; retain each producing outcome for result handling.
- **A dispatched stage's conditional edges select its answers.** Each alternative is a literal answer its Contract lists. A sole unlabelled edge continues after the child completes, retaining its answer and payload.
- **A terminal serves its consumer.** A dispatched stage reads its linked canonical reply definition and returns its exact literal status and payload; Contract Answers links the same definition and its caller routes on that status. An operator-facing root follows the terminal's linked local section, which constructs its outcome message and presents it to the user. Incoming-edge labels select local routes; a caller-facing terminal's text identifies the boundary outcome.
- **An included graph shares its caller's context and Contract.** Its terminal returns the linked status and payload to the calling graph's local continuation. Ordinary links select included sections within the compiled bundle. Only the top-level graph's outcome ends the run.

## Parallel Dispatch

A fork bar and its join bar each link one of these sections, or a local section that follows one and completes the work it gathers, as merging what the branches answered; each flow between them is an ordinary dispatch.

### Fan-Out Fork

Start one dispatch of the flow between the bars for each value the fork's incoming edge carries, keeping up to [branch limit](#branch-limit) running at once: start that many before waiting on any, and start the next waiting value as each answers. Give each dispatch its own value and the caller's inputs its Contract takes. A failure cancels nothing.

### Fan-Out Join

Go on once every dispatch started at the fork has answered or failed, retaining each answer with the value its dispatch was given.

### Parallel Fork

Start every distinct flow leaving the fork at once, each given the value the fork's incoming edge carries, before waiting on any. A failure cancels nothing.

### Parallel Join

Go on once every flow reaching the join has answered or failed, retaining each answer with its flow.

### Branch Limit

Start up to the available concurrent child slots. Apply any lower limit in the stage's Dispatch or the run's release.
