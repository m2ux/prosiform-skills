---
prosiform:
  default:
    group: {artifacts: 1}
---
# Decision Log

The decisions a pull request's review threads reached, one entry per thread.

## Template

```markdown
# Decision Log: {owner}/{repository}#{number}

## {decision}

- Status: {status}
- Thread: {path}:{line}
- Rationale: {rationale}
```

### Heading

The pull request the log belongs to, by its [owner](#owner), [repository](#repository) and [number](#number).

#### Owner

The pull request's [repository owner](log-run.md#owner).

#### Repository

The pull request's [repository name](log-run.md#repository).

#### Number

The [pull request number](log-run.md#number).

### Entry

One section per thread of the threads document, in its order.

#### Decision

The thread's decision in one sentence, used as the entry heading.

#### Status

What the thread settled, by the first of these that fits:

| Status | The thread |
| --- | --- |
| adopted | ends with the change it raises agreed or made |
| declined | ends with the change it raises refused |
| open | ends with no agreement either way |

#### Thread

The file path and line that head the thread in the threads document.

#### Rationale

The reason the thread gives for its status, in one or two sentences, or "none given".

## Rules

### Grounded Decisions

Take each decision, status and rationale from the thread's comments alone. Supply no decision the comments do not reach.

## Operations

### Read Threads

Read the supplied threads document, and return its threads where it exists and follows the [review threads template](review-threads.md#template), or the reason it cannot be read.

### Settle Decisions

Comply with [grounded decisions](#grounded-decisions). Use the [template](#template) to settle each thread's [entry](#entry) from its comments, including its [decision](#decision), [status](#status), [thread](#thread) and [rationale](#rationale). Return the entries.

### Write Log

Comply with [grounded decisions](#grounded-decisions). Write the supplied entries as the [template](#template) shapes them into the bound file. A threads document with no threads gets the heading alone.

## Replies

### Written

Where the decision log was written: `written`, followed by the log's absolute path and its number of entries.

### Failed

Where the threads document cannot be read: `failed`, followed by the reason and the threads document's path.
