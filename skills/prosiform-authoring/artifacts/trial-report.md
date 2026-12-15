---
prosiform:
  default:
    group: {artifacts: 1}
---
# Trial Report

The observed result and evidence of running released workflow cases.

## Template

````markdown
# Trial Report

Source revision `<revision>`. Compiler `<version>`.

[Package manifest](<manifest path>) · [Release record](<release path>)

## <case name>

Status `<status>`. Observed contexts <count>.

- <evidence links>

Token totals by native field <usage>.
````

### Report Path

The absolute path of the runner's `report.md` in the [output folder](trial-release-record.md#output-folder), where written.

### Source Revision

The full source revision of the frozen trial package.

### Compiler Version

The exact version of the compiler used for the package.

### Manifest Link

The link to the frozen [manifest](trial-package.md#manifest), where the source snapshot exists.

### Release Link

The link to the frozen [release record](trial-release-record.md#template) that authorized the run.

### Case Observations

One section per authorized case, ordered as released. The section contains or links the following [case entries](#case-entries).

### Case Entries

Each [case observation](#case-observations) contains these fields and evidence links.

#### Case Name

The name of the released case, as the case heading.

#### Case Status

The observed, failed or unstarted state. The execution receipt or preparation failure records the reason when the trial stops.

#### Observed Contexts

The count of contexts verified for the case.

#### Case Artifacts

Links to the retained invocation, execution receipt, diagnostics, case sources, compiler ledger, entry and dispatched bundles as available.

#### Context Evidence

Links to the retained thread journals and any agent metadata, with the observed model, effort and associated bundle in their receipts.

#### Token Totals

The recorded token usage grouped by native field and counted once per observed context, where available.

### Run Result

The runner's exit status, diagnostics and [report path](#report-path) where written. Exit zero with a complete observation for each authorized case establishes completion. A nonzero exit or incomplete observation supplies the failure reason and any retained evidence.

### Retained Evidence

The [output folder](trial-release-record.md#output-folder) contains the verified `release.json` and frozen `package/` snapshot once copied, plus one folder per prepared case. Each case folder holds its compiled bundles and ledger, diagnostics, invocation, native events, execution receipt and thread journals as those records become available. The report's [case entries](#case-entries) index the files the runner produced.

## Rules

### Reply Form

Return the selected Contract answer literally. Put its status alone on the first line and its remaining fields on the following lines.

## Operations

### Run Release

Comply with the trial rules for [evaluation practice](../references/trials.md#evaluation-practice), [seams and stand-ins](../references/trials.md#seams-and-stand-ins), [levels and harnesses](../references/trials.md#levels-and-harnesses) and [native execution](../references/trials.md#native-execution), and the rules for executable [paths](../references/contracts-and-dispatch.md#paths).

Run the [released run](trial-release-record.md#released-run) from the authorized [installed skill folder](../settings.md#installed-skill-folder). Use the absolute [package folder](trial-package.md#package-folder), [release record path](trial-release-record.md#release-record-path) and [output folder](trial-release-record.md#output-folder) identified by that release. The runner verifies the [release record](trial-release-record.md#template) against the published package, compiles the authorized cases and collects their native observations for the report's [template](#template).

`cd '[<installed skill folder>](../settings.md#installed-skill-folder)' && python3 '[<installed skill folder>](../settings.md#installed-skill-folder)/scripts/trial_run.py' --package '[<package folder>](trial-package.md#package-folder)' --release-record '[<release record path>](trial-release-record.md#release-record-path)' --output '[<output folder>](trial-release-record.md#output-folder)'`

Retain the [run result](#run-result). Cases run in release order. A failed or incomplete observation stops the sequence because the remaining context budget requires verified usage. The report records the later cases as unstarted. Retain any refusal or incomplete report for the caller.

## Replies

### Completed

Where every released case runs and has a complete observation: `completed`, followed by the report's absolute path.

The [reply form](#reply-form) applies.

### Level Set

Where the selected level was written and checked: `level set`, followed by the stage's absolute path, declared level and level record path.

The [reply form](#reply-form) applies.

### Level Pending

Where the evidence leaves a level decision open: `level pending`, followed by the level record path and the next case it names.

The [reply form](#reply-form) applies.

### Failed

Where preparation, release validation, execution, observation or level checking fails: `failed`, followed by the reason and any written trial report or level record's absolute path.

The [reply form](#reply-form) applies.
