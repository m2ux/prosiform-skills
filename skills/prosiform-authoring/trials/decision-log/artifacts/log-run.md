---
prosiform:
  default:
    group: {artifacts: 1}
---
# Log Run

The pull request one decision log is written for, and the run folder that holds what the run leaves.

## Template

```text
<run-folder>/
+-- <threads-document>
`-- <decision-log>
```

### Run Folder

The absolute folder that receives the run's threads document and decision log.

### Default Folder Name

The relative name for a run under the [run root](../settings.md#run-root), formed from the pull request's [owner](#owner), [repository](#repository) and [number](#number) joined by hyphens, as "acme-widgets-42".

### Threads Document

One [review threads record](review-threads.md#template) at `threads.md`, where review comments were fetched.

### Decision Log

One [log](decision-log.md#template) at `decision-log.md`, where the threads document was read.

### Pull Request

The pull request whose review threads the run summarises, by its owner, repository and number.

#### Owner

The account or organisation that owns the repository.

#### Repository

The repository's name.

#### Number

The pull request's number.
