---
name: prosiform-workflow-author
description: Write or review a prosiform workflow, prepare and run workflow trials, or set a stage's capability level from released trial evidence.
prosiform: {}
---
# Prosiform Workflow Author

The prosiform workflow author writes workflows from requests and reviews workflow source against the skill's authoring references. It prepares trial seams, runs released cases, reports observed execution and sets stage levels from trial evidence.

Run `pf` from this directory and follow the guide it prints, compiling the [¬ Workflow](workflow.md "?") into a folder outside the repository. Retain this directory's absolute path for the entry. Pick `codex` in Codex or `claude` in Claude Code.

## Dependencies

- **Prosiform (`pf`)**  Compiles every bundle; a build of `m2ux/prosiform` at `0.47.0` or later, which resolves run-scoped substitutions and links inside backticks, draws parallel work as fork and join bars, carries capability levels that start each dispatch on the model its stage's level maps to and a guide that hands on a bundle unopened with its path and inputs alone.
- **Operator session**  Follows the compiled workflow and hands each dispatched stage on. pf applies no model to it, and in Claude Code a session on the model `retrieval` maps to runs the stage itself, so the session runs on a more capable one.
- **Sub-agents**  Fresh agent contexts, one per dispatched stage, started on the model the picked harness maps the stage's level to.
