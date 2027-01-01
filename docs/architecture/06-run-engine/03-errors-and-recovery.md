# Errors and recovery

::: basics
Runs can fail, and WAVE itself can stop in the middle of one. This page tells what WAVE does then: it cleans up, keeps what the run produced so far and tells you what went wrong.

::: details
When something fails, WAVE keeps running and does four things:

- It writes the error to the log, with the name of the Block that failed.
- It keeps the results that the run has so far.
- It keeps the failure from spreading to other parts of the run.
- It releases what the run opened, whatever went wrong.

You decide in the Test what comes after an error. A [Try / Catch](../../blocks/02-controls/06-try-catch.md) handles it, and its finally path cleans up. A [Halt](../../blocks/02-controls/10-halt.md) can end the run.

::: design
**REQ-4.3.1** Graceful error handling

Graceful error handling ensures the execution engine maintains system stability, preserves partial results, and provides comprehensive diagnostic information when failures occur, while preventing error cascades and guaranteeing resource cleanup regardless of failure mode.

The system implements comprehensive error handling:

**Error Handler Components**:
- Error handling through Try/Catch and Halt
- Context-aware error logging with full execution state
- Try/Catch finally path for cleanup
- Error categorization for appropriate response

**Error Processing Flow**:
- Capture and log error with full context
- Run the Try/Catch finally path for resource cleanup
- Continue or end the run as Try/Catch and Halt direct
:::

## Kinds of errors

::: basics
WAVE sorts errors into three kinds. A transient error, such as a network failure, can go away when you try again. A permanent error stays. A critical error is a problem of WAVE itself.

::: details
| Category | Examples | What it means |
|---|---|---|
| Transient | A network failure | A new try can work, so WAVE marks the error as retryable. |
| Permanent | A wrong configuration, a failed Assert, or a connection that the other side refuses by its policy | A new try does not help. When no Try / Catch handles the error, the Test ends in a controlled way. |
| Critical | A failure of the run engine, or no memory left | It matters more to keep WAVE stable than to go on with the run. |

Errors come from plugins, failed Asserts, time limits, resources that are not there and the infrastructure.

You see the category in the [error object](../../blocks/02-controls/06-try-catch.md#read-the-error) of a Try / Catch. Use it there to choose what to do.

::: design
**REQ-4.3.1**

**Error Detection and Classification**: The execution engine detects errors from plugin failures, assertion failures, timeouts, resource unavailability, and infrastructure failures, then classifies them into three categories. Transient errors like network failures are marked retryable. Permanent errors like invalid configuration, assertion failures or a connection the far side's policy refuses (administratively prohibited) are marked non-retryable and trigger graceful termination. Critical errors like engine failures or memory exhaustion are escalated with priority on system stability over execution continuity. Classification runs for the Try/Catch error object.
:::

## What a failure affects

::: basics
A failure stays where it happens. A failed Test does not touch the other Tests of its Suite, and you still see the failure at each level.

::: details
Each level keeps its own state, resources and errors, so a failure does not spread to its neighbors:

| What fails | Where the failure stays |
|---|---|
| A plugin | In its Block |
| A Block | In its Test |
| A Test | In its Suite |
| A Suite | In its Regression |

[How a run works](01-how-a-run-works.md#when-a-block-fails) tells what the levels above do after a failure.

::: design
**REQ-4.3.1**

**Error Isolation Boundaries**: The execution hierarchy establishes isolation boundaries preventing cascading failures while maintaining error visibility. Plugin failures are contained within their block, block failures within their test workflow, test failures within their suite, and suite failures within their regression. The blocks of a test or a Function can intercept and handle errors through try-catch constructs without affecting sibling entities. Boundaries are implemented through execution context separation where each level maintains isolated state, resources, and error tracking.
:::

## Handle an error in a Test

::: basics
Put the Blocks that can fail in a Try / Catch. Its catch path can read the error and decide what to do. When the error is handled, the Test goes on.

::: details
The log gets one line for the error, with the name of the Block and the message. A Try / Catch gets more, in its [error object](../../blocks/02-controls/06-try-catch.md#read-the-error):

- The Block that failed
- The type and the message of the error
- Its category
- Its stack trace

The Blocks in the catch path can read the error object and choose how to recover.

- An error that a Try / Catch handles goes no further, and the Test goes on.
- An error that nothing handles goes up to the next level.

WAVE also stores the artifacts of a run, so what you need to find the cause is still there after a failure. See [Artifacts](../../guide/11-results/03-artifacts.md).

::: design
**REQ-4.3.1**

**Error Context Preservation**: Each error is enriched with comprehensive context including origin location in the hierarchy, and its type, message, category and stack trace. This context is logged for analysis and made available to error handling constructs for runtime decisions.

**Integration with Error Handling Constructs**: Try-catch blocks receive enriched error context for inspection and recovery decisions. Successfully handled errors prevent upward propagation and allow execution to continue. Unhandled errors propagate upward.

**Observability and Diagnostics**: Structured logging provides full error context for pattern analysis. Integration with artifact persistence ensures diagnostics survive execution failures.
:::

## Cleanup after an error

::: basics
After an error, WAVE closes what the run opened, such as its connections. It starts at the Block and goes up to the whole run.

::: details
WAVE releases resources in the reverse order: what a run opened last goes first. The cleanup starts at the plugin and goes up level by level.

| Level | What the cleanup does |
|---|---|
| Plugin | Releases connections and temporary resources. |
| Block | Closes its logs and stores the results so far. |
| Test | Stores its state. |
| Suite, Regression | Collects the results. |

When the cleanup of a plugin fails, its Block fails too, also when the plugin did its work.

::: design
**REQ-4.3.1**

**Resource Cleanup Guarantees**: Errors trigger deterministic unwinding that releases resources in reverse acquisition order. The engine captures current context including resources, operations, and cleanup tasks, then proceeds upward through the hierarchy invoking cleanup handlers at each level. Plugin cleanup releases connections and temporary resources, block cleanup finalizes logs and stores partial results, test cleanup stores state, and suite/regression cleanup aggregates results and finalizes reporting. Bottom-up unwinding prevents leaks and maintains ordering even when cleanup itself encounters errors.

**Error Recovery Coordination**: Multiple concurrent errors are handled deterministically with primary errors from normal execution taking precedence over secondary errors from handling or cleanup. Cleanup failures are logged but don't block remaining handlers. State transitions remain consistent even when errors occur during transitions, preventing undefined engine states.

**Graceful Degradation**
- Timeout handling
- Resource cleanup
:::

## Stop a run

::: basics
When you stop a run, WAVE ends every process that the running Blocks started, and the run gets the state stopped. You can still look at its results.

::: details
You can stop a run in three places:

- On the page ['Executions'](../../guide/11-results/01-past-runs.md#stop-repeat-or-delete-a-run)
- In the Workbench, for the run that it shows, whoever started it. A tab that only [watches another session](../../guide/13-ai-assistants/03-work-in-the-same-test.md#watch-a-run) has no 'Stop'.
- With the [API](../07-rest-api/03-runs-and-live-updates.md)

All three do the same. WAVE stops at once and ends every process that a running Block started. This includes the Blocks in the branches of a [Parallel](../../blocks/02-controls/07-parallel.md).

SSH sessions and their tunnels stay open after a stop, so that you can run another Block on them. WAVE closes them when you close or reset the Test. See [SSH sessions](../../blocks/04-remote/01-ssh-sessions.md#close-a-session).

The run ends as `stopped`. A run that a restart of WAVE cut short gets the same state.

::: design
**REQ-4.3.2** Test execution recovery

Test execution recovery defines how WAVE handles executions that do not complete normally, preserving accumulated artifacts. Recovery spans user-initiated Stop, backend process interruption, and orphan detection on startup, producing a uniform terminal state from which the user may inspect results.

**Unified Stopped Semantics**: The `stopped` status represents an early termination that a Stop or an interruption caused. The status applies uniformly to user-initiated Stop via the UI, user-initiated Stop via the API, backend process interruption, and orphan recovery on startup. The status is the same whatever the cause.

**User Control**: Users control execution lifecycle via Stop actions in the UI (Executions list, Workbench tracked execution viewer) and via the execution Stop API. Both paths route through the same service function and produce `stopped` state.

The Stop button of the Workbench also ends a run that was started there. It belongs to the holder of the session, whoever started the run; a tab that only watches has none (RUNM-4, RUNM-8).

**Stop**: An immediate stop ends every process group a running block started, leaving nothing behind, including a block running inside a Parallel branch, because a Stop cancels every lane (SHRUN-15).

A Stop leaves the SSH sessions of the run and their tunnels open, so that another Block can use them, until the Test is closed or reset.
:::

## After a restart of WAVE

::: basics
When WAVE goes down during a run, that run does not go on later. At the next start, WAVE marks it as stopped and keeps its logs and files.

::: details
At each start, WAVE looks for runs that are still marked as `running` or `paused`. For each one, it does this:

1. It sets the state to `stopped`.
2. It sets the end time to the current time.
3. It adds a line to the log that tells about the recovery.

The artifacts, the logs and the stored variables of the run stay as they were, so you can look at them. WAVE does not continue such a run.

A run in the Workbench has no record. It is stopped too, and the list of Tests [keeps that result](../02-storage/01-files-and-folders.md#last-result-of-a-test). An open tab [says what happened](../../guide/09-run-and-debug/01-run-a-test.md#when-wave-restarts-during-a-run).

An error in the run engine itself is another case. It ends the run as `failed`.

::: design
**REQ-4.3.2**

**Interruption Detection and Handling**: The system detects interruptions through process termination signals and external stop commands. An unhandled exception in the execution engine ends the run as `failed`. The interrupted test's artifacts remain on disk for inspection.

**Orphan Recovery on Startup**: When the backend starts, the storage layer scans executions in `running` or `paused` state. Each such execution is transitioned to `stopped` with `ended_at` set to the current time and a log entry indicating recovery by orphan sweep. Artifacts, logs, and variable snapshots are preserved intact. No automatic resumption is attempted. A Workbench run, which has no execution record, is settled the same way from the last result kept with its test: `running` becomes `stopped`, with the time of this start.
:::

## Save without losing changes

::: basics
A version never changes after it is made. A program that uses the API can also make WAVE refuse a save over a newer change, as [REST API](../07-rest-api/index.md#read-an-error) tells.

::: details
WAVE follows these rules when it saves Tests, Suites, Regressions, Functions, connection profiles and settings.

**Two changes at the same time**: A program that uses the API can make WAVE refuse a save over a newer change, as [REST API](../07-rest-api/index.md#read-an-error) tells. Any other save replaces what is stored.

**Versions**: A version never changes after it is made. When a version with that number exists, WAVE refuses to make it again.

**How WAVE writes a file**:

| What you save | How WAVE writes it |
|---|---|
| Functions, settings files and test data | It writes a new file next to the old one, then puts the new one in its place. |
| Everything else | It writes the file in place. |

When you publish a Function, WAVE writes the new version first, and then the Function index.

**Errors**: A save that breaks a rule fails at once. WAVE logs the failure with what it did and the cause.

**Restore from a backup**: WAVE restores entry by entry. Each entry is written whole, or reported as not restored. After an entry that fails, WAVE goes on with the rest. There is one limit: a Test that the restore replaces can be left partly written when its data files fail on the way. WAVE reports that Test as not restored. See [Backup and restore](../../guide/14-settings/06-backup-and-restore.md).

::: design
**REQ-4.3.5** Transaction support for state changes

Transaction support covers how WAVE saves its system state including test definitions, suites, regressions, profiles, and configuration, and how it detects conflicting writes.

**File-Based Transactional Writes**: Functions, settings files and test data are written beside their target and renamed into place. Other entity documents are saved in place.

**Version Immutability and Conflict Detection**: Transactions enforce version immutability by verifying versions don't exist before creation, creating files or records, and failing on conflicts. This prevents overwrites and race conditions during concurrent version creation. Optimistic locking using version numbers or timestamps detects concurrent modifications, failing transactions when expected versions mismatch actual versions.

A request sends the `ETag` of the item that it read in the header `If-Match`. A save without this header replaces what is stored.

**Metadata Consistency**: A Function publish writes the version, then the Function index.

**Error Recovery**: Failures like validation errors return immediately. The layer logs failures with diagnostic context including operations and causes.

**Concurrent Access Coordination**: The layer detects concurrent modifications through version checks or timestamps, failing on conflicts rather than overwriting. Clear conflict messages enable manual merge or retry.

**Backup and Restore Consistency**: A restore is applied entry by entry: each entry is written whole or reported as not restored, and a restore that meets a failing entry goes on with the rest (REQ-5.2.4.9.6). One limit holds: a Test being overwritten whose data files fail part way is reported as not restored and can be left partly written.
:::
