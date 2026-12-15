---
prosiform:
  default:
    group: {artifacts: 1}
---
# Wording

The rules for how definitions, artifacts, templates, fields and answers are worded and owned.

## Rules

### Marks and Links

- **A code mark names an edge or an answer.** Code marks set off an edge a step resolves as, an answer its Contract lists, an unlinked file name and an identifier such as a commit or a path. A value a step writes into a document stands in plain text or quotes, in prose and in a template alike, since a writer copies a template's marks into what it writes.
- **A link holds no code mark.** Link labels and targets carry no backticks.

### Instructions and Statements

- **Rules direct actions; Contract items state what holds.** Address the reader directly when it must act, as in "Hand on the bundle link." State required properties as invariants of the source, artifact or context they govern. Assign an action to the context that must perform it. Write Contract bullets, field definitions and templates as declarative phrases.
- **A slip is not answered with more text.** Where a rule is stated and one run in several breaks it, the run is recorded, not met with a second statement aimed at that run.
- **A linked definition starts with its operative content.** The referring link supplies the context. A definition's introduction adds information only where the link leaves something to explain.
- **A direction points at a form, not an example.** An example answer is copied whole, its fields with it, so a direction names the form Answers gives rather than showing one filled in.

### Contracts

- **Contract rules have one owner.** Each stage's Contract introduction links the shared [contract rules](contracts-and-dispatch.md#contract-rules), whose reference's default preset declares `group: {artifacts: 1}`. It governs the input/output lists and reply form and appears once per bundle, including when carried as a dispatch brief. Navigation links remain local to Given, Leaves and Answers.
- **A Contract references each definition owner.** Given, Leaves and Answers use ordinary declarative bullets linking precise template or field sections. Command fences hold executable commands; inline code marks unlinked filenames and literal values. Templates provide shape; fields provide meaning and answer conditions. Every dispatched bundle carries the definitions it uses.
- **Context earns its words.** Given and Leaves add only relationships or scope missing from the enclosing Contract and linked definitions. Answers and self-contained Leaves items can consist solely of the linked status or output. Contract items are declarative and omit trailing full stops.
- **A Leaves item names its owned scope.** Use output or state noun phrases; graph steps and operations describe how outputs are produced. Reference the template of a whole output or the field description of each section the stage writes. A section's definition names its containing document and location; that referenced scope is the stage's ownership.

### Answers

- **Each answer owns its form.** Its definition names the exact status that selects an exit edge, followed by its payload, and determines layout and length. The status is a required routing value.
- **An answer's condition states when, never where.** The answer's definition states when it is given and what it carries. The output's Contract bullet or field description owns its location.
- **An answer over many names its scope.** An answer that sums several reads says how many it covers, as `all answered`, so it is never read as any one of them; a step's edge over its one read stays bare, as `answered`.
- **Terminal names agree with replies.** A terminal's visible name identifies its linked canonical answer, with the required literal status preserved in its definition and caller routing.

### Artifact Ownership

- **An artifact names the thing it manages.** Name definition files after the concrete subject, such as finding record, classification report or component map. Distinguish a finding from its record. Runtime filenames are creator bindings; they need not match definition filenames.
- **Each lifecycle has an artifact owner.** The initial proposal, mutable review, correction request and confirmation record have separate shapes and relevant operations. A digest or reference between records is a field; a whole record definition is an artifact.
- **The artifact is not a field of itself.** An operation links its Template for the record's shape; the Contract binds its filename and folder. A whole-record proxy adds no property. Distinct record shapes have their own artifact definitions; actual paths, digests and references between records can be fields.
- **Creators bind artifact instances.** Artifact definitions describe shape, meaning and operations independently of an instance's filename or location. Creation Contracts and steps own those bindings. Paths retained as actual record content remain part of its schema.
- **A template belongs to its artifact.** Its definition holds Template and Rules as sibling sections, each where applicable, and declares `group: {artifacts: 1}`. Contracts link the required section. The bundle groups each artifact's form, meanings and rules together.
- **Artifact preambles carry no template link.** Operations and schema consumers explicitly select the Template they need; an introductory link creates an unintended compiler dependency.
- **A self-reference uses local context.** An artifact links its own template as `template`; a link to another artifact's template names that artifact.

### Templates

- **A template defines form and field meanings.** The Contract bullet using it names the filename, containing folder and condition under which it is required.
- **Folder templates show structure.** ASCII trees use root and member slugs defined under the tree's template. Creators bind concrete names and record-presence conditions; the tree states permitted members and cardinality. Record contents stay with their existing artifact owners.
- **Path construction has a template owner.** Formats and parameter meanings live in named artifact template sections. Decorators bind values and select routes.
- **A form agrees with its consumer.** Match serialized names, status words and section headings to the consumer's validation. Contract fixtures use the canonical form's names when testing that boundary.

### Fields

- **Each definition has one concern.** A folder definition describes the folder; a template defines a document's form. A Contract bullet links the owners and states only their relationship in this use. A compound requirement stays in one bullet; independent requirements have their own bullets.
- **A field heading supplies its name.** The body explains the value's meaning and scope; location or a generic rules reference alone adds no definition. Readiness conditions belong in Given, rather than proxy fields. An answer definition puts its condition before the literal reply form, so its status word specifies required syntax.
- **A template includes its field definitions.** Put each named property, nested property, table column and document section under the template whose form uses it. Use Title Case headings and identify the serialized name where it differs. Selecting a template includes its field sections.
- **Nested properties have named field sections.** A collection's Entries section contains or links its item fields. Keep each property's meaning with that field, governing constraints under Rules, and consumer-specific ordering with the consumer.
- **Each field is independently selectable.** Link individual definitions for their values or rules. Operations and form consumers select the template explicitly.
- **Policy definitions have named fields.** Map a rubric's scope, risk types, severity set, assignment and defaults to Fields. Introduce named variants with linked bullets. Preserve every definition, qualifier, exception and mapping when reshaping.

### Operations

- **Compliance is a standing constraint.** When an operation applies a governing rule, open with a standalone `Comply with` sentence linking its precise rule sections. The next sentence describes the operation.
- **Operation links name the action.** Start the link label with the operation's verb, as Record diagnostics. The linked verb is the step's verb, so no other verb precedes it: "Open destination folder with the destination folder", never "Apply open destination folder". Use run for an executable command.
- **An immediate handoff is one step.** When an operation produces the value the next operation consumes, link both actions in order in one step and name the value passed between them. Give independent actions their own steps.
- **Invocations belong to the surrounding prose.** Introduce each executable block as the command or tool call performing the operation's stated action, with its inputs and result linked at use. The operation's own input requirements and validation precede execution; following prose identifies its result and failure handling. Operator decisions and caller routing remain with the caller.
- **Artifact commands use standalone code spans.** Put each shell command or tool call on one line between single backticks. Link each bound argument to its definition. The command and surrounding prose identify each input and result. Link the required definitions in the operation's prose so Prosiform carries them into the bundle. Use those prose links to resolve placeholders from a compiled bundle. Preserve literal shell syntax and quoting when substituting values before execution.

  ```markdown
  `gh api 'repos/[<owner>](#owner)/[<repository>](#repository)'`
  ```

- **Tool notes carry explanatory context.** Keep necessary instrument commentary in a NOTE alert within its operation. Required actions, input checks, governing rules and outcomes retain their operative instructions; remove commentary that repeats them.

### Repository

- **Tests have their own folder.** Runtime helpers live in `scripts/`; deterministic tests and compiler checks live in `tests/`.
- **A rename leaves no alias.** The obsolete path holds nothing.
