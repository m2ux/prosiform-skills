---
prosiform:
  default:
    group: {artifacts: 1}
---
# Headings and Sections

The rules for headings, sections and the compiled hierarchy.

## Rules

### Contract Openings

- **A stage's Contract introduction follows its heading directly.** Use this line as one source line, with no blank line after the heading. Resolve the link to the [contract rules](contracts-and-dispatch.md#contract-rules) from the stage's folder.

  ```markdown
  The [contract](../references/contracts-and-dispatch.md#contract-rules) for what this work [takes](#given), what it [leaves](#leaves) and what it [answers](#answers).
  ```

- **The root workflow keeps its own Contract opening.** It links the contract rules, its Given and its Leaves. An operator-facing root has no Answers section: it answers with the user messages its terminals present, so its opening names no answers. A route shim carries it by composing the workflow's Contract.

  ```markdown
  Follow the [rules](references/contracts-and-dispatch.md#contract-rules). What this work [takes](#given), what it [leaves](#leaves).
  ```

### Headings

- **Headings use plain Title Case.** Omit articles and filler from headings and graph-step names; retain words carrying meaning, as Value At Risk. Keep headings free of code marks and command fences. Descriptive prose links use natural sentence casing independently of the target heading. Preserve proper names and literal answer tokens. Labels on graph work nodes name their target headings.
- **A linked heading is unique.** Every heading a link names takes a slug no other heading of its document shares, since `pf` refuses a fragment it cannot tell apart.

### Document Structure

- **Each template has its own subsection.** A template is a form the reader copies or fills. Give each form a named subsection with one template code block, and link directly to that subsection.
- **The compiled hierarchy fits Markdown.** Keep generated headings within H6. Restructure source composition where it overflows; preserve authored sections and use the compiler's ordinary overflow refusal.
- **A reference groups its rules by concern.** A reference whose rules serve more than one kind of work holds them in titled subsections of Rules, each gathering the rules one kind of work applies, as artifact shape, operations or edges. An operation links the subsections it applies; a reader that checks every rule, as a review does, links Rules whole.
- **Only empty generated wrappers are pruned.** `pf` removes an empty, unreferenced generated wrapper without a diagnostic. Preserve authored empty sections, meaningful document identities, link targets and contentful descendants. Compilation refuses broken links.
- **Sections organise.** Content keeps its sections, and placement is never fixed by flattening them.
- **A heading can carry a document's identity.** Grouping can place a document's content under other headings while references still address its member heading. Assess the references and content when judging whether a heading is redundant. Match title and file identity where no distinct identity is intended. Preserve titles that supply serialized values when aligning filenames. A distinct authored title is retained and can leave a bare preamble copy; preserve meaningful linked identities.

### Skill File

- **`SKILL.md` holds when to use the skill and the link that enters it.** Deferral keeps the trigger file small.
