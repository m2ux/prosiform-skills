# I16 Prosiform Epics Review

Plan Mode's Review Initiative Goal over the prosiform epics, E04 to E07, and the initiative that carries them. Format results: `format.py` over each body. Ordering: the [dependency report](dependencies.txt). Epic numbers below are I16's.

## Round 1, Drafted as a Separate Initiative

### Criteria

- **R1-1. Initiative criteria restated single epic criteria.**  Major.
  - Problem: the draft's initiative criteria each restated one epic criterion. Source: initiative-issue-body.md Initiative Acceptance Criteria, "One that restates a single epic's criterion is a duplicate".
  - Resolution: raised to what the epics achieve together; link scope, operators and check definitions each one outcome. Applied.
- **R1-2. A criterion joined two invariants.**  Minor.
  - Problem: `format.py`: "AC3 may state several invariants; state one per criterion".
  - Resolution: restated as one condition, no link compiling content its reader need not have (I16 AC9). Applied.
- **R1-3. The budget criterion restates E07 AC2.**  Minor.
  - Problem: the same duplicate rule.
  - Resolution: kept; I16 AC7 is goal clause G1 and E07 AC2 is the row that makes it true. Recorded.

### Format

- **R1-4. Change narrative in References.**  Minor.
  - Problem: `format.py` flagged the word superseded in the #1427 reference.
  - Resolution: the reference states what #1427 holds. Applied.
- **R1-5. E05 title over length.**  Minor.
  - Problem: `format.py`: "title subtitle runs to 11 words"; Issue Body Titles, "The name is two or three words".
  - Resolution: `[I16:E05] Check Definitions: Each Check Defined in the Shared Guide, Named by Link`. Applied.

### Ordering

- **R1-6. Implied and missing epic edges.**  Minor.
  - Problem: `deps.py` reported an implied edge and two missing initiative edges.
  - Resolution: dropped the implied edge and set both initiative cells. Applied.

### Outside Threats

- **R1-7. An absent instrument could pass silently.**  Major.
  - Problem: a check that skips the compile when `pf` is missing would report a clean skill.
  - Resolution: E07 AC7 makes an absent or mismatched `pf` a finding.
- **R1-8. The instrument's version moves the measurements.**  Major.
  - Problem: installed `pf` is `skill-markdown-v1`; prosiform `main` is `skill-markdown-v4`, whose guide the bootstrap needs. See [evidence](evidence.md#instrument).
  - Resolution: E07 AC3 compares both revisions with one version; which version is [OQ1](decisions.md#oq1-grammar-version).
- **R1-9. The stated baseline does not resolve in workflow-server.**  Major.
  - Problem: `93dad5b9` is an md-composer commit; `git cat-file` in workflow-server: "Not a valid object name 93dad5b9".
  - Resolution: [OQ2](decisions.md#oq2-baseline-revision), held open by the user.

### Skill

- **R1-10. Same-board reference.**  Advisory.
  - Problem: issue-body.md References, "An issue's References section does not link issues or pull requests on the same board"; #1427 stands on board 17.
  - Resolution: kept as a recorded departure, decision 19.

## Round 2, Integrated into I16

### Structure

- **R2-1. A check caller outside the repository.**  Major.
  - Problem: the draft held the prosiform findings to skills named by a command-line option, so workflow-canon's run of the check drew none.
  - Resolution: decision 15. The check holds every skill it runs over; workflow-canon runs workflow-server's own copy. The option and its criterion are gone. Applied.
- **R2-2. Findings against a branch's own files.**  Major.
  - Problem: with no naming option, check findings landing in E04 would report against Work Planner on every base until E06 and E07 conform.
  - Resolution: the link-scope, mode-reach and compile findings are E07 W04 and W05, joined, after E07 W01 and W02; E04 states the rules only. Applied.
- **R2-3. A finding before the prose it reads.**  Minor.
  - Problem: E05's bare-path finding preceded the row that links each check from prose, so E05's base would carry it between merges.
  - Resolution: E05 W02 links the prose and W03 adds the finding. Applied.
- **R2-4. E06's instrument does not exist yet.**  Major.
  - Problem: E06 AC1 and AC2 were observed by check findings that now land in E07.
  - Resolution: E06 AC1 and AC2 are observed by the link and mode-link inventories each task records here; E07 AC8 confirms them through the check. Applied.
- **R2-5. The compile run had no Checks entry.**  Minor.
  - Problem: E05 defined the compile run, which lands in E07.
  - Resolution: E07 W04 and W05 extend the shared check's Checks entry, and `guidelines.md` enters their declarations. Applied.

### Paths and Format

- **R2-6. Paths named the old layout.**  Major.
  - Problem: every declaration and instrument named `skills/…`.
  - Resolution: decision 14; root paths, and commands in the form E02 establishes. Applied.
- **R2-7. A count in an initiative criterion.**  Minor.
  - Problem: `format.py`: "AC13 carries a count (3)", from a command naming `python3`.
  - Resolution: AC13 names the check's own test suite. Applied; `format.py` reports nothing on any of the nine bodies.

### Ordering

- **R2-8. E06's initiative edge.**  Minor.
  - Problem: `deps.py`: "initiative E06: Depends on should be E02, E04, not E00, E01".
  - Resolution: set. Applied.
- **R2-9. Independent pairs unaccounted.**  Minor.
  - Problem: `deps.py` listed E01 W01 and W02, E02 W01 and W02, E07 W01 and W02, and E07 W03 with W04 and with W05.
  - Resolution: each recorded with why in [joins](joins.md). Applied.
- **R2-10. Component contention.**  Advisory.
  - Problem: `guidelines.md` (E04, E05), `scripts/check_skill_files.py` (E02, E05, E07), `work-planner/SKILL.md` (E00, E02, E06, E07) and `deliver-mode.md` (E06, E07) are each extended from two or more epics.
  - Resolution: the user's ranking, decision 11, puts every contending pair in epics of different numbers.

## Round 3

Review Initiative Goal repeated over the saved bodies: every clause traces to a criterion and every criterion to an epic and a task row ([trace](goal-trace.md)); `format.py` reports nothing to fix, apply or decide on the initiative or any of its eight epics; `deps.py` reports no problem. No content or structural finding remains. OQ1 stands on E04 and E07, OQ2 on E07.

## Round 4, 13 December 2026

Review Initiative Goal over the saved initiative and its eight epics, against the skill at workflow-server `829410598` and `pf` 0.47.0, in at most five passes. Decisions are numbered as [decisions](decisions.md#review-cycle-13-december-2026) records them.

### Pass 1

- **R4-1. `⫽` is refused.**  Blocker.
  - Problem: I16, E04 and E06 mark a set of hand-offs with `⫽`. Source: prosiform `docs/writing/operators.md` line 29, "The parallel dispatch mark is refused."
  - Resolution: `⫽` leaves every body and work item; a set is one `⇉` link per hand-off. Applied.
- **R4-2. Two operators unplanned.**  Major.
  - Problem: a step running another mode took `⇉`, the sub-agent mark; `→` and `↳` were unstated. Source: the same file, lines 21 to 26.
  - Resolution: decision 25. Applied to I16, E04, E06 and their work items.
- **R4-3. No mode compiles without a warning.**  Major.
  - Problem: every compile raises `W_RESOURCE_PORTABILITY`. Source: [evidence](evidence.md#bundle-sizes).
  - Resolution: decision 26. Applied to I16 AC7, E04 AC5, E07 AC2 and AC6.
- **R4-4. The release question named a floor without the grammar.**  Major.
  - Problem: OQ1 read "v0.24.0 or later"; the profile carries no version, so E07 AC7's profile comparison detects nothing.
  - Resolution: decision 27. E04 gains AC6; E07 AC7 compares versions; E07's Open Questions section goes.
- **R4-5. The Problems understate the overflow.**  Major.
  - Problem: seven modes cross the budget at head, not five, and no mode holds a Prerequisites section.
  - Resolution: decision 31. Applied.
- **R4-6. The baseline cannot compile as written.**  Major.
  - Problem: neither candidate declares `prosiform`. Source: `E_TARGET_NOT_FOUND` on an undeclared entry.
  - Resolution: decision 28. Applied to I16 AC11, E07 AC3 and E07 W04.
- **R4-7. E07 W08 names a harness that is gone.**  Major.
  - Problem: `git log --diff-filter=D` shows both harness files deleted at `bdb2f4523`; W08 had no work item, inventory or initiative criterion.
  - Resolution: decision 29. E07 holds seven rows and eleven criteria. Applied.
- **R4-8. The guide's entry rule contradicts E07.**  Major.
  - Problem: `guidelines.md` line 125, "SKILL.md is the compilation entry."
  - Resolution: E04's Problem names it and E04 W01 restates the rule. Applied.
- **R4-9. Running from the skill's folder leaves the project.**  Major.
  - Problem: `conventions.md` line 5, "`gh` resolves `{owner}/{repo}` from the git remote of the directory it runs in"; through the link that directory is the submodule.
  - Resolution: decision 30. Applied to E02 and E02 W01.
- **R4-10. Pull requests in flight at the extraction.**  Minor.
  - Problem: four open pull requests change the kept paths.
  - Resolution: decision 32. E00's Proposal and E00 W00 state the precondition. Applied.
- **R4-11. One condition, two wordings.**  Minor.
  - Problem: E00 named three I17 epics as the extraction's condition, I16 R1 one; all are closed.
  - Resolution: both state the open-pull-request condition. Applied.
- **R4-12. AC16 joined two conditions.**  Minor.
  - Resolution: split into AC16 and AC17, one criterion added. Applied.
- **R4-13. The record trailed the tracker.**  Minor.
  - Problem: the trace lacked AC15 and AC16, and the dependency report held E07's earlier numbering.
  - Resolution: [trace](goal-trace.md) and [dependency report](dependencies.txt) regenerated.

### Pass 2

- **R4-14. E06 is checked against bundles nothing can compile.**  Major.
  - Problem: E06 AC3 reads "against the compiled bundles", and the declaration stood in E07 W01.
  - Resolution: decision 33. E06 gains W00 and AC5, one row and one criterion. Applied.
- **R4-15. E07 repeated E04's open question.**  Minor.
  - Resolution: E07's Open Questions section goes; the guide names the release. Applied.
- **R4-16. A work item named a host path.**  Minor.
  - Problem: E02 W01 gave `skills/work-planner` as an example, which E02 AC1's grep forbids.
  - Resolution: the definition names no host path. Applied.

### Pass 3

- **R4-17. I16's Proposal kept the earlier bootstrap wording.**  Minor. Applied.
- **R4-18. E07 AC5's specimen named a dispatch alone.**  Minor. It names an operator link. Applied.
- **R4-19. AC14's instrument could not observe a definition.**  Minor. Planning decision recorded. Applied.
- **R4-20. `pf` writes into the working directory.**  Minor. E07 W01 names an output folder outside the checkout. Applied.

### Pass 4

`format.py` reports nothing to fix, apply or decide on the initiative or any epic, as drafts and as saved; `deps.py` reports no problem; each saved body equals its draft. No content or structural finding remains. OQ1 stands on E04.

### After the Cycle

- **R4-21. Two evidence revisions.**  Minor.
  - Problem: E01, E03 and E05 cited `785a5ee8c`, where E03 placed the `RANK` pattern in `board-queue.py`; at head it stands in `priority.py` line 5.
  - Resolution: each cited line re-read at `829410598` and every citation moved there; E05's check citation names the line that strips code spans. `format.py` and `deps.py` report nothing. Applied.

- **R4-22. E07 AC10 and AC11 each joined two conditions.**  Minor.
  - Problem: issue-body.md Shared Acceptance Criteria, "Each criterion states a single condition that holds or does not."
  - Resolution: the second condition of each stands at the end of the list as AC12 and AC13, two criteria added. `format.py` then reported "W02: delivers 4 criteria; split it into tasks one pull request each can deliver", so the rubric and Revise Mode's check are W08, one row added, and W02 is the review alone, delivered by its report (user). Applied.

### Recorded, Not Changed

- The inventories of rows bounded by `work-planner/**/*.md` name one file each, so the contention report understates those rows; each row's Analysis lists its files.
- deps.py advises that E07:W08 can start before E07:W07 yet is numbered after it. W08 stands last so that no row is renumbered (user).
