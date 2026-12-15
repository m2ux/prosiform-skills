---
prosiform:
  default:
    group: {artifacts: 1}
---
# Workflow Review

The record of a workflow, or of one of its files, read against the skill's references: each place its source departs from a rule, and whether that changes what an agent does.

## Template

```markdown
# Workflow Review

- Workflow folder: {absolute workflow folder}
- Compiler: {absolute compiler path}
- Answer: {reviewing, reviewed or failed}
- Reason: {failure reason, or none}

## Departures

### {departure number}. {rule lead}

- Reference: {reference title}
- File: {path from the workflow folder}
- Line: {line number}
- Quote: "{departing text}"
- Agent effect: {changes or none}, {what a reader of the compiled bundle does differently, or why nothing it does differs}

## Summary

- Departures: {departure count}
- Changing what an agent does: {changing count}
```

### Workflow Folder

The reviewed [workflow folder](review-run.md#workflow-folder).

### Compiler

The [compiler](review-run.md#compiler) the review compiled the workflow's entries with.

### Answer

The review's state: reviewing while departures are recorded, reviewed once every file it covers has been read, or failed where the review stopped short.

### Reason

What stopped the review, as a folder or file that cannot be opened or a compiler that cannot be run, each reason where there are several; none where it did not stop.

### Departures

One entry for each place the source departs from a rule of the references, in the order found.

### Departure Number

The entry's position among the departures, counting from 1.

### Rule Lead

The broken rule's bold lead, quoted whole, as "A node names its target."

### Reference

The title of the reference holding the rule, as Flow or Contracts and Dispatch.

### File

The departing file's path from the workflow folder, as `flows/judge-finding.md`.

### Line

The line of that file where the departing text starts; for something the file lacks, the line where it belongs.

### Quote

The departing text copied from that line, or the text beside the place where something missing belongs.

### Agent Effect

"changes" or "none", by one test: whether a reader following the bundle compiled from the departing file, as written, would read, run, route, write or answer otherwise than it would with the departure corrected. A read, edge, step, section or rule that bundle lacks, or an output its Leaves name left unwritten on some edge, always passes the test, even where a later step or another stage reaches the same outcome another way; a difference of form, wording or tidiness alone never does. Its explanation names the act that differs, or why none does.

### Summary

The review's totals, written when it closes.

### Departure Count

The number of departure entries.

### Changing Count

The number of those entries whose agent effect is "changes".

### Reviewed

Where every listed file has been read: `reviewed`, followed by the review's absolute path, its departure count and its changing count.

### Succeeded

Where the one file a file review covers has been checked against every rule its kind names: `succeeded`, followed by the file review's absolute path and its departure count.

### Failed

Where the workflow folder cannot be opened or holds neither a `workflow.md` nor a flow or stage, a file under review cannot be opened, or the compiler cannot be run: `failed`, followed by the reason and the review's absolute path.

## Rules

### One Entry Per Departure

Record one entry for each rule, file and line where the source departs. Repeated reads or compilations of the same departure add no entry.

## Operations

### Start Review

Comply with [one entry per departure](#one-entry-per-departure). Write the [template](#template)'s header to the bound review file, with the supplied workflow folder and compiler, answer reviewing and reason none, followed by an empty Departures section.

### Record Departure

Comply with [one entry per departure](#one-entry-per-departure). Append the departure under Departures, numbered next, with its rule lead, reference, file, line, quote and agent effect, following the [template](#template).

### Check File Rules

Comply with [one entry per departure](#one-entry-per-departure). Take the supplied reference's rules one at a time, in their order.

For each rule, find every part of the supplied file it governs: each node, edge and edge condition, step, alert, Contract item, heading, link and preset. Test every governed part against the rule as its lead and body state it. A rule's example illustrates it; the rule governs every part its lead names, not only parts like the example.

Where a rule asks for something only where the file holds something else, first establish from the file whether it holds it, and ask for that thing only where it does. A stage declares a context budget where it holds a Context Budget section; the opening line's context-budget link is asked only of a stage that declares one.

Under [variation belongs in presets behind neutral contracts](../references/flow.md#composition), report shared instructions naming a variant, branching on a variant or giving a command a literal model. A variant name in the preset declaration or its selected implementation belongs to that variant. Under [each template has its own subsection](../references/headings-and-sections.md#document-structure), identify forms from explicitly declared templates and blocks meant to be copied or filled. Report template subsections holding multiple forms and template links that fail to select one form.

Then take the file's step edges one at a time, in line order: each bullet under a step's Resolve as, with its graph edge. Test that edge's name and condition against every rule of the reference that governs an edge or its condition.

Then take the file's steps one at a time, in line order, with every document the file links. For each step, list the rules of those documents that govern what it does, including every rule under the Rules of a document whose Template its output takes; read each such document's Rules whole to list them. Test the step against every rule of the reference that governs which rules a stage's bundle carries, naming each listed rule the bundle compiled from the file lacks, whether or not the step's own words restate it.

Where an explanation depends on compiler refusal, [check entry compilations](review-run.md#check-entry-compilations) for the affected entry and retain the refusing selection and diagnostic. A successful compilation supplies no refusal.

[Record departure](#record-departure) for each part that departs, with the line where the departing text starts. Judge its [agent effect](#agent-effect) against the bundle the file would compile to with that part corrected: whatever that bundle holds and the file's own lacks is a change.

### Record Diagnostics

Comply with [one entry per departure](#one-entry-per-departure). Compare each supplied [compilation](review-run.md#compilation) with the target's [diagnostic expectations](review-run.md#diagnostic-expectations). Check the entry, selection, exit status and each diagnostic's code, message and source identity, location or dispatch chain where supplied against the declared scope. Retain expected warnings and refusals as observations. A matching refusal verifies the declared negative selection.

Inspect every unexpected diagnostic, missing expected diagnostic and mismatched exit status against the source and references. [Record departure](#record-departure) for each independently confirmed source-rule violation, at the source location that violates it. A diagnostic code alone supplies no exemption, and an expectation does not excuse a source-rule violation found by this check or another source read.

### Review Across Files

Comply with [one entry per departure](#one-entry-per-departure). Read each supplied file of kind entry, flow, stage or trial whole, with each file it links that the comparisons below name.

Compare, one comparison at a time:

1. Each step that runs the reads a reference calls for with that reference, under [the graph holds the stage's flow and a read is drawn once](../references/flow.md#rules)
2. Each stage that writes a document with that document's Rules, under [a rule reaches the stage that applies it](../references/contracts-and-dispatch.md#rules)
3. Each dispatched stage's Given and Answers with its dispatcher's Given, steps and edges, under [a Given is met by its dispatcher, every level draws its failure and answers use the stage's scope](../references/contracts-and-dispatch.md#rules)
4. Each stand-in with the stage it stands in for, under the [stand-in rules](../references/trials.md#rules)
5. Each shim's level map with the workflow's, and each stage's level with the levels a shim or stand-in runs it on, under [a level is declared by the stage, a model by the entry](../references/trials.md#rules)
6. Variant implementations of the same operation with each other, under [variation belongs in presets behind neutral contracts](../references/flow.md#composition). Follow the preset bindings to each implementation, including artifacts and references, and report duplicated contracts or steps that belong in shared source.

[Record departure](#record-departure) for each departure found, at the file and line that departs.

### Merge File Review

Comply with [one entry per departure](#one-entry-per-departure). Read the supplied file review using the [template](#template). Append each departure under Departures with the next number and copy the other fields verbatim.

### Close Review

Set the header's answer to reviewed, or to failed with the supplied reasons, and write the Summary with the departure count and changing count, following the [template](#template).
