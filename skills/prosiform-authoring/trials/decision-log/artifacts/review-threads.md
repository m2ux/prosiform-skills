---
prosiform:
  default:
    group: {artifacts: 1}
---
# Review Threads

A pull request's review comments, grouped into the threads they form.

## Template

```markdown
# Review Threads: {owner}/{repository}#{number}

## {path}:{line}

- {author}, {created}: {body}
```

### Heading

The pull request the threads belong to, by its [owner](#owner), [repository](#repository) and [number](#number).

#### Owner

The pull request's [repository owner](log-run.md#owner).

#### Repository

The pull request's [repository name](log-run.md#repository).

#### Number

The [pull request number](log-run.md#number).

### Thread

One section per thread, in the order its first comment was created, headed by its [path](#path) and [line](#line).

#### Path

The file path addressed by the thread's first comment.

#### Line

The line in that file addressed by the thread's first comment.

#### Comment

One bullet per comment of the thread, oldest first, with the [author](#author), [created](#created) and [body](#body) fields.

#### Author

The comment author's login.

#### Created

The time the comment was created.

#### Body

The fetched comment text.

## Rules

### Verbatim Comments

Copy each comment's body as fetched. Add, merge or summarise nothing.

## Operations

### Fetch Review Comments

Comply with [verbatim comments](#verbatim-comments). Run the GitHub CLI for every review comment of the pull request, and return the comments, the exit status and its standard error:

Command values follow [owner](log-run.md#owner), [repository](log-run.md#repository), [number](log-run.md#number).

`gh api --paginate 'repos/[<owner>](log-run.md#owner)/[<repository>](log-run.md#repository)/pulls/[<number>](log-run.md#number)/comments'`

Exit status 0 returns the comments as JSON; a nonzero status leaves them unfetched.

### Record Threads

Comply with [verbatim comments](#verbatim-comments). Group the supplied comments into threads, each comment with no "in_reply_to_id" opening a thread and each other comment joining the thread it replies to, and write them as the [template](#template) shapes them into the bound file. A pull request with no review comments gets the heading alone.

## Replies

### Gathered

Where the review comments were fetched: `gathered`, followed by the threads document's absolute path and its number of threads.

### Failed

Where the review comments cannot be fetched: `failed`, followed by the reason and the pull request.
