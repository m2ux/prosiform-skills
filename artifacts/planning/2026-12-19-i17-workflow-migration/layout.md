# Canonical repository layout

The repository root is the checkout of `m2ux/prosiform-skills` on the product branch. The workspace, engineering records and per-run output have separate roots.

```text
prosiform-skills/
├── README.md
├── skills/
│   ├── prosiform-authoring/          existing authoring skill
│   ├── work-package-develop/
│   │   └── SKILL.md
│   └── work-package-review/
│       └── SKILL.md
├── library/
│   └── work-package/
│       ├── workflow.md
│       ├── settings.md
│       ├── profiles/
│       │   ├── harness.yaml
│       │   ├── develop.yaml
│       │   └── review.yaml
│       ├── scripts/
│       │   ├── validate-record.cjs
│       │   ├── package.json
│       │   └── package-lock.json
│       ├── references/
│       │   └── execution.md
│       ├── artifacts/
│       │   ├── run/
│       │   ├── planning/
│       │   ├── implementation/
│       │   ├── assessment/
│       │   └── delivery/
│       ├── phases/
│       └── flows/
├── tests/
│   └── work-package/
└── trials/
    └── work-package/
        ├── shims/
        ├── cases/
        ├── profiles/
        ├── artifacts/
        ├── flows/
        ├── foundation/
        └── routes/
```

## Ownership

- **Skills**  Each new skill owns one trigger, dependency checks, a fixed purpose and the handoff to the compiled root. Keep each folder to one `SKILL.md`.
- **Library**  Each workflow family owns a single `library/<family>/` tree. Work Package owns the [production definitions](decomposition.md#folder-responsibilities) for both routes, including their distinct operations. The library has no dependency on a skill folder, test fixture or workspace location.
- **Checks**  Keep deterministic checks and expected results in `tests/<family>/`. Keep trial inputs, shims, doubles and evidence scoring in `trials/<family>/`. Each case names its boundary and oracle. A shared shim may serve multiple cases when they have the same caller and isolation boundary.
- **Documentation**  The repository README explains installation and links to the library, each entry and their checks. The existing authoring skill stays in place. The [composition guide](composition.md) explains the design choices and the lessons from Finding Classifier.

## Library navigation

Keep `phases/` and `flows/` flat. Use action and subject names such as `verify-target.md`. Group artifacts one level deep by the subject they describe. Both purposes can use a subject. A folder name never selects an implementation.

| Artifact directory | Examples |
| --- | --- |
| `run/` | Request, reference and identity, authority, tools, operator interface and messages |
| `planning/` | Ticket, baseline, prior feedback, assumptions, plan and task contract |
| `implementation/` | Implementation, contract suite, provenance, repairs and change fragment |
| `assessment/` | Change, diff, reports, structural evidence, validation and recommendations |
| `delivery/` | Review summary, approval, receipts, PR, registers and final outcome |

For the [four validated JSON records](record-formats.md), put each `.schema.json` beside its subject. Keep the deterministic validator in `scripts/`. Keep common fields and operations beside their concrete variants. The [target example](composition.md#verify-a-target) shows one consumer and two interchangeable readers. Keep trial-only implementations under `trials/work-package/`.

## Installation and resolution

Install either or both entry directories and one copy of `library/work-package/` from the same revision under a common root. Preserve the repository paths. Resolve `../../library/work-package/workflow.md` from the directory of the installed `SKILL.md`. Run pf from the resolved library directory with the [fixed selection](design.md#entry-points). Keep generated bundles and run outputs outside the installation.

A missing or unreadable library stops the entry before execution and identifies the required location. Test a clean install for each skill alone with the library and one paired install. Invoke each from an unrelated working directory with no source checkout, workspace, test tools or other skill required. Inspect every reachable child and reject any second library copy under a skill.

## Trial packaging

For a [frozen trial package](https://github.com/m2ux/prosiform-skills/blob/acbfc0dc11f21f310bb74e72526e8399229b7499/skills/prosiform-authoring/artifacts/trial-package.md#package-folder), stage the production tree under `target/library/work-package/` and the required shims and doubles under `target/trials/work-package/`. Keep relative paths intact and bind the shim relative to `target/`. Pin source identity and verify staged file hashes. Keep case inputs and seed workspaces at the manifest paths. Write observations outside the frozen package. Packaging does not add trial files to an installation.

## Delivery checks

1. E00 reconciles every inventory with these roots and records each definition's owner.
2. E01 builds the relocated library, tests import direction and exercises the runner against staged sources. The repository README records the layout.
3. E02–E04 extend the library and its sibling checks. Neither purpose can import its sibling skill.
4. E05 publishes the two thin entries and installation instructions. The installation tests check the three layouts above, the validator and its local schemas, and refusals for missing dependencies.
