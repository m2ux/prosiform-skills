# I16 Prosiform Evidence

Measurements behind the Problem sections of E04 to E07. Every figure names the revision and instrument that produced it. Paths are workflow-server's, where the skill stood when measured.

## Revisions

| Name | Revision | Note |
| --- | --- | --- |
| Head | workflow-server `785a5ee8c` (origin/workspace, 2026-11-02) | The evidence revision; the extraction is cut from workflow-server's `workspace` head once I17's Pre-Cutover Fixes epic closes. Exported with `git archive` and measured there. |
| Baseline candidate in md-composer | md-composer `93dad5b9` | Not an object in workflow-server. Its second parent is workflow-server `ed508443`, an ancestor of head. |
| Baseline candidate in workflow-server | `ed508443` | Work Planner markdown identical to md-composer `93dad5b9`; only `test/test_modes.py` differs. |

## Instrument

- `pf -v` reports `pf 0.12.0 (skill-markdown-v1)`, installed at `~/.local/bin/pf`.
- Prosiform's README at m2ux/prosiform `23882b7d` names profile `skill-markdown-v4`; its source declares version 0.16.0 and `PROFILE = "skill-markdown-v4"`.
- The latest release tags are `contract/v0.15.0` and `python/v0.15.0`, whose source declares `skill-markdown-v3`.
- The installed 0.12.0 prints no guide when run bare (`E_INVALID_USAGE: at least one entry reference is required`) and takes `-o FILE`; the README describes a guide printed by bare `pf`, the `↳` link form, and a bundle folder per run.
- Default output budget (`pf -h`): `-O 262144`.

## Bundle Sizes

Command, from the exported tree's root: `pf skills/work-planner/modes/<mode>-mode.md -O 4000000 -o <file>`, pf 0.12.0. No run printed a diagnostic.

| Mode | Head `785a5ee8c` | Baseline candidate `ed508443` | Over 262144 at head |
| --- | --- | --- | --- |
| deliver | 353717 | 352872 | yes |
| plan | 328950 | 323049 | yes |
| advance | 314874 | 309165 | yes |
| standup | 273929 | 268030 | yes |
| sync | 264276 | 258377 | yes |
| hoist | 239774 | 234050 | no |
| align | 215401 | 209675 | no |
| understand | 119382 | 119382 | no |
| revise | 65816 | 65816 | no |
| propose | 56661 | 56661 | no |
| SKILL.md | 405673 | 404832 | yes |

At `ed508443` four modes exceed the budget, Sync falling under it.

## Links

Counted at head by a script reading every Work Planner markdown file outside fenced blocks and code spans:

- 1075 internal links; 245 name a whole file, and every one of those targets carries a heading below its title.
- 25 whole-file links name a mode file: 10 in SKILL.md's Modes list, the rest in mode Prerequisites and steps of Advance, Deliver, Plan, Standup and Sync.
- 0 links carry a `¬`, `⇉` or `⫽` operator.

## Check Callers

- `skills/work-planner/modes/revise-mode.md` lines 78 to 98 run the shared check over a skill directory.
- Three Work Planner tests import the check module: `test_worktrees.py`, `test_documents.py`, `test_checkouts.py`.
- workflow-canon's `references/revise-mode.md` lines 72 to 73 also run workflow-server's copy of the check; that copy stays in workflow-server, as decision 3 states, and takes none of these findings.

## Bare Check Paths

At head, the only prose naming a check script by a code span is `skills/guidelines.md` line 198. Two further code spans name a `.py` file as an example rather than a check: Work Planner `guidelines.md` line 175 and `artifacts/work-item.md` line 62.

## Refresh, 13 December 2026

Measurements behind the Problems of I16, E02, E04, E06 and E07 as they now stand.

### Revisions

| Name | Revision | Note |
| --- | --- | --- |
| Head | workflow-server `8294105986d2524f29eaa5df0c099cc557e3fa46` (origin/workspace, 2026-12-12) | The evidence revision. Exported with `git archive`. |
| Earlier evidence revision | `785a5ee8c` | The 2 November measurements above; no body cites it. |
| Earlier baseline candidate | `ed508443` | Measured for the baseline decision; not the baseline. |

### Instrument

- `pf -v` reports `pf 0.47.0 (prosiform-markdown)`, installed at `/usr/bin/pf`; the release is `python/v0.47.0`, m2ux/prosiform `f3df36b6`.
- `pf` refuses an entry that declares no `prosiform`, so each tree is compiled from a copy whose every Markdown document, tests aside, declares `prosiform: {}`.
- Command, from the copy's root: `pf -d json --budget output-bytes=8000000 -o <dir> work-planner/modes/<mode>-mode.md`.
- Default `output-bytes` budget: 262144.
- `⫽` is refused, `→` and `↳` are operators, and the profile carries no version.

### Bundle Sizes

| Mode | `ed508443` | `785a5ee8c` | Head `829410598` | Over 262144 at head |
| --- | --- | --- | --- | --- |
| deliver | 335398 | 336243 | 445258 | yes |
| plan | 305572 | 311473 | 395688 | yes |
| standup | 268152 | 274051 | 371478 | yes |
| advance | 291687 | 297396 | 367660 | yes |
| sync | 258496 | 264395 | 359697 | yes |
| align | 209795 | 215521 | 300136 | yes |
| understand | 119507 | 119507 | 264866 | yes |
| hoist | 216579 | 222303 | 243448 | no |
| propose | 56783 | 56783 | 230403 | no |
| revise | 47529 | 47529 | fails | |

- Every successful compile raises `W_RESOURCE_PORTABILITY` and no other diagnostic.
- At head, Revise Mode and SKILL.md fail with `E_TARGET_NOT_FOUND`: `work-planner/guidelines.md:155` links `#input-contract`, which no heading carries.
- At `785a5ee8c`, SKILL.md compiles to 388241 bytes.

### Links

Counted at head by a script reading every Work Planner Markdown file outside fenced blocks and code spans:

- 68 Markdown documents; 2562 internal links; 173 name a whole file, and 121 of those targets carry a heading below their title.
- 21 links name a mode file: 10 in SKILL.md's Modes list, 9 in steps of Advance, Deliver, Plan, Standup and Sync, and 2 in the test README.
- No mode holds a Prerequisites section.
- 0 links open with an operator.
- 58 occurrences of `skills/work-planner` in 25 of the skill's files.

### Outside State

- workflow-server I17 and its three epics are closed, the last on 11 November 2026.
- workflow-server has four open pull requests against `workspace` changing skill files: #1469, #1653, #1719 and #1720. Board 17 holds no pull request.
- `test_reading_routes.py` and `reading-captures.json` left `workspace` at `bdb2f4523` on 12 November 2026.
- workflow-server's shared guide states at `guidelines.md` line 125 that SKILL.md is the compilation entry.
- Board 17's Priority field is a single-select, and no I16 item carries a `priority:` label.
