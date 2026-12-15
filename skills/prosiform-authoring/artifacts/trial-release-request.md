---
prosiform:
  default:
    group: {artifacts: 1}
---
# Trial Release Request

The proposed scope and limits presented to the operator before executing a frozen trial.

## Template

```markdown
# Trial Release Request

- Package: <package link>
- Publication commit: <commit>
- Manifest SHA-256: <digest>
- Cases: <ordered case names>
- Maximum contexts: <budget including roots>
- Output: <absolute fresh output folder>
- Attempts: 1
- Preflight SHA-256: <digest>
- Launcher SHA-256: <digest>
- Observer SHA-256: <digest>

Authorize the named cases and context budget for these exact inputs and scripts.
```

### Publication

The frozen [package folder](trial-package.md#package-folder) link, publication commit and exact manifest SHA-256 proposed for release.

### Execution Scope

The ordered proposed case names, one attempt per case, maximum total contexts including roots, and absolute fresh output folder.

### Script Fingerprints

The SHA-256 of each revision-bound preflight, launcher and observer the request proposes to run.

### Request Path

The absolute path next to the package directory, named by appending `-release-request.md` to that directory's basename.

## Operations

### Write Release Request

Comply with the trial rules for [evaluation practice](../references/trials.md#evaluation-practice) and [levels and harnesses](../references/trials.md#levels-and-harnesses).

Write the [template](#template) at the bound [request path](#request-path) for the operator's decision. Retain the path of the request. Only the operator's explicit release authorizes execution.
