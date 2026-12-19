# Workflow migration requirements

The unit is one [Work Package](https://github.com/m2ux/workflow-server/blob/fcce61e41dab4c9be7a29308351fe0d85eb6ba00/corpus/work-package/workflow.yaml), version 4.11.0. The deliverable belongs in prosiform-skills. The source corpus remains a historical baseline.

| Outcome | Observable requirement |
| --- | --- |
| Select work at build time | An operator invokes development or review directly. Each thin skill binds a fixed Prosiform preset to one shared instruction library. Neither run needs to infer the mode from a prompt. |
| Keep the library independent | The two skills each contain one `SKILL.md`. They resolve a single repository-level `library/work-package/` tree. The installation excludes tests and trials. |
| Preserve the work | Reconstruct the relevant routes from the graph, activity conditions, checkpoints, routines, technique contracts and resource templates. Preserve the outputs and decisions each path needs. |
| Protect the reviewed change | Review an existing pull request against ticket and base evidence. Findings belong to the author. Review may retain reports and submit an approved review. The reviewed tree, branch and ticket remain untouched. Keep local retains every report and the summary with zero remote writes throughout the run. |
| Keep both skills portable | An installation containing the selected skill and the library runs in another checkout without a workflow-server session, its working directories or its corpus. |
| Prove each part | Use the Prosiform Workflow Author guidance to test individual operations, stages and handoffs in isolation. Verify their composition on each route with separate evidence of what ran. |

## Boundaries

- Development includes its own review, revision and validation cycle. Independent PR review has no implementation, fix, push or merge path.
- The [workflow graph](https://github.com/m2ux/workflow-server/blob/fcce61e41dab4c9be7a29308351fe0d85eb6ba00/corpus/work-package/workflow.yaml#L178-L256) supplies destinations. The [review intent](https://github.com/m2ux/workflow-server/blob/fcce61e41dab4c9be7a29308351fe0d85eb6ba00/corpus/work-package/REVIEW-MODE.md#L18-L52) governs conflicting writes. [The submission activity](https://github.com/m2ux/workflow-server/blob/fcce61e41dab4c9be7a29308351fe0d85eb6ba00/corpus/work-package/activities/13-submit-for-review.yaml#L149-L238) allows refinement and local completion as well as posting.
- Scope covers the invoked behavior of shared dependencies. Wholesale migration of unrelated workflows, the plural roadmap workflow, changes to Prosiform and migration of live sessions are outside scope.
