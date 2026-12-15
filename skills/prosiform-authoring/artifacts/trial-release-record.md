---
prosiform:
  default:
    group: {artifacts: 1}
---
# Trial Release Record

The operator's authorization to run specific cases from a published trial package.

## Template

```json
{
  "approved_by_coordinator": true,
  "publication_commit": "<commit>",
  "manifest_sha256": "<digest>",
  "cases": ["<case name>"],
  "maximum_contexts": 1,
  "attempts": 1,
  "output": "<absolute fresh output folder>",
  "preflight_sha256": "<digest>",
  "launcher_sha256": "<digest>",
  "observer_sha256": "<digest>"
}
```

### Approved By Coordinator

The `approved_by_coordinator` field is true after the operator has explicitly authorized the execution scope for the published package and script bytes.

### Publication Commit

The `publication_commit` field is the full Git revision that published the frozen manifest.

### Manifest SHA-256

The `manifest_sha256` field is the SHA-256 of the published `manifest.json` bytes.

### Authorized Cases

The `cases` array is the ordered list of unique authorized names from the package's manifest.

### Maximum Contexts

The `maximum_contexts` field is the total permitted contexts for all authorized cases, including their roots.

### Attempts

The `attempts` field is one. A later attempt requires its own release and fresh output folder.

### Output Folder

The `output` field holds the absolute path of the fresh output directory outside the package.

### Preflight SHA-256

The `preflight_sha256` field is the SHA-256 of the authorized `trial_preflight.py` bytes.

### Launcher SHA-256

The `launcher_sha256` field is the SHA-256 of the authorized `trial_run.py` bytes.

### Observer SHA-256

The `observer_sha256` field is the SHA-256 of the authorized `trial_observe.py` bytes.

### Release Record Path

The absolute path of the operator-authorized JSON record.

### Released Run

The [package folder](trial-package.md#package-folder), [release record path](#release-record-path) and bound [output folder](#output-folder) supplied to the authorized installation of the skill.

## Operations

### Record Authorization

Comply with the trial rules for [evaluation practice](../references/trials.md#evaluation-practice) and [levels and harnesses](../references/trials.md#levels-and-harnesses).

Record the operator's explicit authorization of the published [release request](trial-release-request.md#template) using the [template](#template). Retain the exact authorized scope, budget, output and fingerprints at the [release record path](#release-record-path).
