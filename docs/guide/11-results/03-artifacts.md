# Artifacts

::: basics
Artifacts are the files that a run leaves behind: its reports, its logs, a summary of its failures, and the files that your Blocks wrote. Open them after a run to see what it produced, or download them as proof.

::: details
An artifact is a file that belongs to one run. WAVE writes some artifacts itself, and the Blocks of your Tests can write others.

You find artifacts in two places:

- **'Artifacts' in the sidebar** shows the files of every run that WAVE keeps.
- **The 'Artifacts' button in the [Workbench](../05-workbench/index.md)** shows the files of the Test or Function that is open there.

The input files of a Test are not artifacts. They are its [Test Data](04-test-data.md).

::: design
The Artifact Browser is the top-level RESULTS surface for inspecting the files an execution leaves behind. It is execution-first: the landing page lists executions that produced artifacts, and opening one drills into that execution's outputs grouped by meaning. It reuses the application list-page chrome and the shared detail header, so it reads as a sibling of the Executions and Reports surfaces.

**Artifact zone vs persistence zone**: The browser shows only the artifact zone - the files written under each execution's artifact directory. The persistence zone (entity and execution definitions and records) is never shown here. Ephemeral Workbench session runs write to a separate transient area and are excluded from the global browser; they are surfaced inside the Workbench itself.
:::

## Find the artifacts of a run

::: basics
Click 'Artifacts' in the sidebar. The list has one row for each run that left files. Click the name of a run to see its files.

::: details
Each row shows the name of the run, its type, its status, when it finished, the number of artifacts and their size together. You can search the list, filter it, and choose which columns show. The filters are the type of the run and its status: 'Passed', 'Failed', 'Stopped' or 'Skipped'. The list comes in pages.

Click the arrow at the end of a row to open the artifacts of that run. The `⋮` menu next to it downloads or deletes them. When you delete the last file of a run, the run leaves this list.

::: design
**Landing list** (ARTIF-1, ARTIF-2): execution-centric, one row per execution that has artifacts, with the standard list-page chrome (search, Type / Status filters, Columns selector, pagination, selection mode). The Status filter offers Passed, Failed, Stopped and Skipped. Columns: Execution, Type, Status, Finished, Artifacts (count), Size, Actions. A row's chevron opens the drill; its kebab offers Download (.zip) and Delete artifacts. Selection mode adds a toolbar Mass action menu (Download (.zip), Delete artifacts) over the selected executions' artifacts. Delete removes artifacts only - the execution record itself is untouched.

An execution whose artifacts are all deleted has no row in the landing list.
:::

## Look at the files of a run

::: basics
The files of a run are in up to four groups: 'Failure summary', 'Reports', 'Logs' and 'Files'. After a failed run, the failure summary shows what went wrong.

::: details
The page of a run has its files in four groups, always in this order. A group shows only when it has files, and you can close each one.

| Group | What is in it |
|---|---|
| Failure summary | `error.json`, with the errors of a failed run. A red sign counts the Tests with errors, such as `2 failures`. A run with no failure does not have this group. |
| Reports | `report.json` and `report.html`, the two files of the [report](02-reports.md). |
| Logs | One log file for each Test, such as `logs/<suite>/<test>.log`, with every line of the Test. |
| Files | The files that your Blocks wrote. |

'Logs' and 'Files' each have a switch, 'Tree' or 'Flat'. 'Logs' starts as a tree of the Suites and their Tests. 'Files' starts as a flat list.

In the tree of the logs, the icon of a Test is red when the failure summary names the Test, and green when it does not. A Suite shows how many of its Tests failed, how many Tests it has, and the size of its logs. When a name is too long to fit, point at it to see it whole.

Each file has three buttons: copy its path, download it, and delete it. In a tree, a folder and a Suite have them too. The path that you copy starts with `artifact://`, as [the paths in a Block](#write-files-from-a-test) do.

::: design
**Drill view** (ARTIF-3 through ARTIF-12): a detail page under the shared detail header (back to Artifacts, entity icon, execution name, entity-type chip, status; right-aligned Download all (.zip)), a "Finished - N artifacts - total size" meta line, and a Show removed toggle. Artifacts group into four collapsible sections in fixed order:

| Section | Content |
|---------|---------|
| Failure summary | The single error.json causal summary - the error/fatal log entries that caused tests to fail, correlated to the failing block; carries a failure-count badge. Absent for clean runs |
| Reports | report.html and report.json for the execution, each with download / delete |
| Logs | Per-test logs (`logs/<suite>/<test>.log`) shown as a Regression > Suite > Test tree by default, with a Tree / Flat toggle |
| Files | Plugin-written artifacts (File I/O outputs) shown flat by default, with a Tree / Flat toggle |

The Logs tree carries entity icons matching the sidebar vocabulary (regression, suite, test); a test leaf's icon is status-tinted (passed green, failed red) so a failed test never reads as a failed log, and suite/regression nodes summarize "N failed - M tests/suites". Every file row has copy path, download, and delete; suite and regression nodes additionally expose their aggregate size, a subtree download (.zip), and a subtree delete. Long names cap with an ellipsis and reveal the full name in a popover only when clipped.
:::

## What WAVE saves by itself

::: basics
WAVE saves a log file for each Test. When a Test fails, it also saves a summary of the errors.

::: details
WAVE writes these files for each run that it keeps, and you set up nothing:

| File | When WAVE writes it |
|---|---|
| `error.json` | As soon as a Test fails. A failed run has one such file, with the ERROR and FATAL lines of the run and the Block of each line. |
| The log of each Test | When the run ends. |
| `report.json` and `report.html` | When you open or export the [report](02-reports.md) for the first time. |

In a Suite or a Regression, `error.json` is there before the run ends, so you have it even when the run stops in the middle. The file is JSON, so a program can read it too.

After the run, these files stay as they are, and WAVE keeps no older versions of them. To make a report again, [delete its files](#delete-artifacts) first.

::: design
WAVE-generated outputs (failure captures, reports, exports) are produced through a single artifact store that writes into the owning execution's artifact directory under a plain logical name. Each artifact is single-instance per execution: regenerating an output is an explicit delete-then-write, never a new version. The store provides serialization validation and optional compression. Plugin-written files share the same directories through the artifact:// path scheme but are plain filesystem writes - WAVE imposes no structure or compression on plugin output.

**REQ-4.3.3** Artifact persistence

Artifact persistence ensures that execution results, diagnostic data, and runtime state are reliably captured even during failures and abnormal termination, guaranteeing critical execution information survives for analysis and historical tracking.

**Direct Artifact Writes**: Artifacts are written directly to their final locations within the execution's artifact directory. JSON artifacts are serialized and validated in memory before writing, catching serialization errors before I/O operations. WAVE-generated artifacts are written under their plain logical name and are single-instance per execution (no version suffixes): an execution's report, failure summary, and per-test logs are immutable for that execution and are replaced only by an explicit delete-then-regenerate, never by silent overwrite. Write failures are logged with clear error context but do not halt execution unless critical artifacts cannot be written.

**Failure-Resilient Generation**: The persistence layer continues artifact generation during execution failures. When errors occur, the writer captures the execution identifier and its failures in the failure summary. Critical artifact generation occurs within exception handlers, ensuring diagnostic data survives even when failures prevent normal completion.

**Concurrent Write Safety**: Multiple components may write artifacts concurrently during parallel execution. The artifact directory structure isolates artifacts by type and execution phase into separate files, minimizing write contention. Individual artifact files are independent with no shared state requiring coordination beyond filesystem guarantees.

**Error Handling Integration**: Error handlers invoke artifact persistence to ensure error context is written before cleanup. Failure-capture artifacts are written synchronously when a run reaches a failed state, so diagnostic data is on disk before execution termination even when normal completion paths are skipped. The failure-capture artifact (error.json) is a single per-execution causal summary: it aggregates the error and fatal log entries that caused tests to fail, correlated to the failing block, rather than duplicating the full per-test log stream.

**Log Artifacts**: On execution completion each test's captured log stream is persisted as a per-test file within the execution's artifact directory under a `logs/<suite>/<test>` layout, making execution traces first-class, browsable artifacts alongside reports and plugin outputs.

**Observability**: Artifact writes by plugins are logged at INFO level with path, size, and timing information. Write failures are logged at ERROR level with filesystem error details and available space diagnostics. This logging provides visibility into artifact generation and aids troubleshooting when artifacts are missing or incomplete.

**REQ-3.7.1.1** JSON artifact generation

The artifact store generates JSON artifacts from structured execution data. Content is serialized and validated in memory before any I/O occurs, catching non-serializable values and circular references before a partial file can reach disk. Text and binary artifacts are supported through the same write surface for non-JSON outputs.

The framework's failure capture is a JSON artifact: a failed execution produces a single structured error summary that aggregates the error and fatal log entries that caused the failure, each correlated to the originating block and scope. This gives post-mortem analysis a machine-readable causal failure summary alongside whatever files the workflow itself produced.

**REQ-3.7.1.3** Artifact compression

Each WAVE-generated artifact write can select a compression mode: none, gzip, or zip. Compression is applied after complete artifact generation, and compressed artifacts carry the corresponding file extension so the compression state is visible in the directory listing. Compression failures fall back to uncompressed storage rather than losing data. Plugin output is never compressed by the framework.
:::

## Download artifacts

::: basics
Download one file, or all the files of a run as one `.zip` file.

::: details
| What you want | What to click |
|---|---|
| One file | The download button of the file. |
| A folder, or the logs of one Suite | The download button of its row in the tree. You get a `.zip` file. |
| All files of one run | 'Download all (.zip)' on the page of the run, or 'Download .zip' in the `⋮` menu of its row in the list. |
| The files of several runs | Click 'Mass Action' above the list and select the runs. Then pick 'Download (.zip)'. You get a `.zip` file for each run. |

::: design
**REQ-5.2.1.41** Artifact browser

The Artifact Browser lists every execution's artifacts and downloads them. Listing is execution-first - the landing list of executions, then the drill's four per-execution sections (Failure summary, Reports, Logs, Files). Download retrieves a single file, a suite/regression subtree as a .zip, or an execution's whole artifact set as a .zip; compressed artifacts are handled transparently on download. WAVE-written artifacts are single-instance (see REQ-6.1.4 and [the artifact-persistence design](#what-wave-saves-by-itself)), so there is no version history to compare; replacing an artifact is the delete-then-regenerate flow.
:::

## Delete artifacts

::: basics
You can delete files that you no longer need. The run itself stays. WAVE asks first, because you cannot get a deleted file back.

::: details
| What you want to delete | What to click |
|---|---|
| One file | The trash icon of the file. |
| A folder, or the logs of one Suite | The trash icon of its row in the tree. |
| All files of one run | 'Delete artifacts' in the `⋮` menu of its row in the list. |
| The files of several runs | Click 'Mass Action' above the list and select the runs. Then pick 'Delete artifacts'. |

WAVE always asks first, and the question names what goes. For all files of a run, or of several runs, you also type `delete` to confirm. You cannot delete artifacts while their run goes on.

When you delete an artifact, this happens:

- The space on the disk is free again. You cannot restore the file.
- The run stays in [Past runs](01-past-runs.md), with its result.
- WAVE keeps a record of the file: its name, path and size, when it was deleted, and by whom.

To see these records, turn on 'Show removed' on the page of the run. It shows only when the run has removed files. A removed file shows in gray, with a line through its name, the date and the user. It has no buttons.

After you delete the files of a report, WAVE makes new ones the next time that you open or export the [report](02-reports.md).

When you delete the run itself in Past runs, all its artifacts and these records go with it.

::: design
**Soft-delete and history**: Deleting an artifact (a file, a subtree, or an execution's whole set) frees its bytes but leaves a permanent tombstone record (name, path, size, removed-at, removed-by). Removed rows are hidden by default; the Show removed toggle reveals them muted, as an audit trail. There is no restore - the record documents what was removed; it is not a recycle bin.

**REQ-5.2.6.4.8** Bulk artifact operations

The browser supports bulk operations over artifacts. In the landing list, selecting several executions downloads their combined artifacts as a .zip or deletes their artifacts together. In the drill, a suite or regression node downloads or deletes its whole log subtree at once, and Download all packages an execution's complete artifact set. Bulk deletes follow the same soft-delete-with-tombstone model as a single delete and confirm before proceeding. Every delete in the browser confirms first, whatever its size: a single artifact, a whole log subtree, or a selection of executions. The confirmation names what is going and says that removed artifacts stay as an audit record and cannot be restored.

Deleting all artifacts of an execution, or of several executions, asks the person to type `delete` first. While an execution runs or is paused, WAVE refuses to delete its artifacts. The Show removed toggle shows only when the execution has removed artifacts.

**REQ-4.3.3**

**Deletion and Tombstones**: Artifact deletion is a soft operation. Removing an artifact frees its bytes but records a tombstone (logical name, relative path, size, removed-at, removed-by) so the record of what an execution produced is never silently lost. Tombstones are themselves directory entries, keeping the directory self-describing with no separate index, and are surfaced read-only as an audit trail; there is no restore.

Deleting the execution itself removes its whole artifact directory, the records of deleted artifacts included.
:::

## See the files of a run in the Workbench

::: basics
Click 'Artifacts' in the bar under the toolbar to see the files that your Test wrote. These files are temporary, so download the ones that you want to keep. WAVE deletes them when you close the Test.

::: details
The 'Artifacts' button is on the right in the bar under the toolbar, next to 'Reset'. A number on it says how many files your [session](../13-ai-assistants/03-work-in-the-same-test.md) in the Workbench has. The canvas of a past run does not have this button.

The button opens the window 'Session Artifacts', which you can drag to another place. It lists each file with its name, folder and size. While a Test runs, new files appear as the Blocks write them. You can also refresh the list with the button at the top.

With the buttons of a file, you copy its path, download it or delete it. A check mark shows for two seconds when the path is copied.

**These files are temporary.** They belong to the Test or Function that is open in the Workbench:

| What happens | What it does to the files |
|---|---|
| You click 'Reset' | WAVE deletes them. To keep them for the next run, clear the box 'Files' in the [window that opens](../09-run-and-debug/04-watch-a-run.md#when-a-run-ends). |
| You run the whole Test or Function again | The files of the new run replace them. |
| You close the Test or Function, or open another one | WAVE deletes them. |
| WAVE restarts | WAVE deletes them. |

In a tab that only [watches](../13-ai-assistants/03-work-in-the-same-test.md#watch-another-session), 'Reset' and opening another Test clear that tab alone. The files stay.

Before a reset, a new run or a close deletes files, WAVE asks. The window says how many files go, and that the [Test Data](04-test-data.md) stays. For a new run, these rules hold:

- When the option 'Reset State on Run' is on, you see the same window as for 'Reset', so you can keep the files. The menu beside ['Debug'](../09-run-and-debug/05-debug-a-test.md) has this option.
- When it is off, or when you start the run on another page of WAVE, the window asks `Delete the Last Run's Files?`. 'Cancel' keeps the files and starts no run.
- Each of these two windows has a box `Don't ask again until this Test is closed`.
- When an AI assistant starts the run, WAVE does not ask.

You can also delete a single file. WAVE asks first, then the file goes for good, and WAVE keeps no record of it.

When the Workbench shows a run that WAVE keeps, the files are the permanent ones of that run. You can read and download them there. To delete them, use 'Artifacts' in the sidebar. They stay when you click 'Reset', start a new run or close the Test.

::: design
The Workbench surfaces the live session's artifacts in place, so a test engineer inspecting a run never has to leave the canvas to reach the files it wrote. Ephemeral Workbench runs write into a transient per-session area that the global Artifact Browser deliberately excludes; this surface is that area's one and only viewer.

**Chip** (ARTIF-14): an "Artifacts" affordance sits on the right side of the canvas breadcrumb bar, beside Reset, sharing Reset's visibility rules (absent on historical and read-only canvases). It carries a count badge whenever the session holds at least one artifact, doubling as the ambient signal that the session owns files worth protecting.

**Session Artifacts sheet** (ARTIF-15, ARTIF-16): the chip opens a floating, draggable sheet in the Workbench's floating-surface family. Its header names the surface and summarizes count and total size, with refresh and close actions. Rows reuse the Artifact Browser drill's file-row vocabulary - file-type tile, monospaced name, folder subtitle for nested paths, size, and per-file copy path, download and delete - so the two surfaces read as one system. Copy path copies the row's artifact:// reference and confirms with a check icon for two seconds, matching the app's copy idiom (TDATA-7). A footer note states the lifecycle contract: session artifacts are temporary. A reset deletes them unless Files is unticked in its window, a new full run replaces them, and closing the Test or Function deletes them. In a tab that only watches, a reset or a close clears that tab alone and deletes no file (RESET-8). Before any run has written files, the sheet presents an empty state explaining that plugin-written files appear here. While a run is executing with the sheet open, the listing tracks new files as plugins write them.

**Lifecycle and deletion semantics**: The session area is scratch space. Deleting a session artifact confirms first and then removes the file permanently - no tombstone, no removal history - in contrast to the audited soft-delete of the permanent artifact zone. The confirmation is the same one every other file surface uses, because the file is gone for good either way. A session that tracks a stored execution resolves its artifacts to that execution's permanent directory instead; there the sheet is a read-and-download window, and per-file deletion is refused because those files are governed by the Artifact Browser's soft-delete model. The files belong to the open Test or Function: files kept through a reset are there for the next run, and closing or switching deletes them. A reset, a run that replaces them, a close and a switch ask first; the confirmation behavior for those gestures is part of the destructive-action dialog design (REQ-5.2.1.23 in [Errors and confirmations](../../ui-design/04-feedback/03-errors-and-confirmations.md)).

**REQ-5.2.1.41** Artifact browser (workbench session surface)

The live session surface lists the active Workbench session's artifact files with their sizes and paths, downloads any file on demand, and deletes individual files. Listing and retrieval always reflect the session's current directory contents, including files written moments ago by a still-running test.

A restart of WAVE also deletes the artifacts of every Workbench session.
:::

## Write files from a Test

::: basics
Start a path with `artifact://` in a Block, such as `artifact://output.json`. WAVE saves the file with the run, so you do not need a path to a folder on the disk.

::: details
A path that starts with `artifact://` points to the folder of the current run. The same path works in the Workbench, in a run of the Test alone, and in a run of a Suite or a Regression. In a Suite or a Regression, all Tests share the folder of that one run, so one Test can read a file that an earlier Test wrote.

| Path | What it means |
|---|---|
| `artifact://output.json` | A file in the folder of the run. |
| `artifact://data/results.json` | A file in a folder `data`. WAVE makes the folder when it is missing. |
| `artifact://` | The folder of the run itself. |

Use the same paths to read a file that an earlier Block wrote. Folders help you to keep order. For example, use `data` and `screenshots`, or `setup` and `teardown`, or one folder for each part that you test.

Every setting with a 'Browse' button takes such a path, and [this table](04-test-data.md#pick-a-file) lists them all. A Block can also write artifacts without one:

- [Shell Script and Shell Exec](../../blocks/06-system/01-shell-script-and-shell-exec.md) find the folder in the environment variable `WAVE_ARTIFACTS_DIR`. [Python](../../blocks/06-system/02-python.md) has it too on the WAVE host.
- [SFTP](../../blocks/04-remote/03-sftp.md) saves a download with no 'Destination' in the folder of the run, under its own name.

Some limits hold:

- Blocks can list, inspect and copy the folder of the run itself. No Block deletes or moves it.
- WAVE follows a `..` in a path wherever it leads, also out of the folder of the run.
- The path names a folder on the WAVE host. On a remote host, inside a [Remote Execution](../../blocks/04-remote/04-remote-execution.md), only [a few settings](04-test-data.md#use-a-file-in-a-block) take such a path. All other Blocks there fail with it.

When File I/O, SFTP or [K8s Copy](../../blocks/07-kubernetes/04-run-and-copy-in-pods.md) writes an artifact, the log of the run names its path at the level INFO. The files of a shell script, a command, an HTTP download or Excel get no such lines. You see them in the list of artifacts.

::: design
**REQ-3.4.3.1** Store files in test artifacts directory

File-addressed blocks (File I/O, HTTP file bodies and downloads, Excel, K8s Copy, SFTP uploads and downloads, Helm charts, Shell Script and Shell Exec) integrate with the test artifact directory system, enabling workflows to store generated files, captured data, and intermediate results in the current execution's artifact directory without explicit path management. Shell Script and Shell Exec also receive the run's artifacts folder as WAVE_ARTIFACTS_DIR in their environment; the files a script or command writes there are not logged one by one, and the artifact directory listing shows them. An SFTP Download writes into the run's files, and one whose Destination is left empty lands there under the source's own name (SFTP-4).

Python also receives `WAVE_ARTIFACTS_DIR` when it runs on the WAVE host.

**Artifact Directory Integration**: The plugin receives the current run's artifact directory path through the execution context, eliminating the need for workflows to construct or manage artifact paths. When the destination path parameter uses a special artifact:// scheme prefix (e.g., artifact://output.json), the plugin automatically resolves this to the full path within the current run's artifact directory. This integration provides path abstraction where workflows reference logical artifact names rather than absolute filesystem paths, automatic directory creation ensuring the artifact directory structure exists, and isolation ensuring each execution's artifacts are stored separately without collisions.

**Resolution Scope**: The scheme behaves uniformly across run modes. Tracked executions resolve to the execution's artifact directory; test runs that belong to a suite or regression execution resolve to that parent execution's directory; interactive workbench runs without an execution record resolve to the session's temporary artifact directory. Workflows therefore use identical artifact:// paths whether run interactively or as part of a tracked execution. A reference resolves from the artifact directory, and a `..` segment is followed wherever it leads, including out of that directory. The scheme names a folder on WAVE, so a block running on the remote host inside a Remote Execution body refuses an artifact:// path at run time, except in a setting whose file WAVE reads and sends along ([Test Data and file paths](04-test-data.md#use-a-file-in-a-block) lists these settings).

**Artifact Path Scheme**: The artifact:// scheme provides intuitive artifact storage references. artifact://filename.txt resolves to the root of the execution's artifact directory. artifact://subdir/filename.txt creates subdirectories within the artifact directory automatically. The scheme works consistently across all write, copy, and move operations. Workflows using artifact paths remain portable across different execution environments since artifact directory locations are configured per environment rather than hardcoded in workflows. Reading from artifacts uses the same scheme, enabling workflows to read previously written artifacts by logical name. Slashes after the scheme never leave the artifact directory, and a bare artifact:// names the directory itself: blocks list, inspect and copy it through that reference, while every block that deletes or moves a path by reference refuses the directory itself.

**Artifact Metadata Tracking**: When files are written to the artifact directory, the plugin logs artifact creation at INFO level, providing visibility into artifact generation during execution. Artifact logs include logical artifact name, actual filesystem path, file size, and operation type. This logging creates an audit trail of artifact generation visible in execution reports. The artifact directory itself is the source of truth for what exists - discovery enumerates the directory rather than consulting a manifest.

**Artifact Organization Patterns**: Workflows can organize artifacts using subdirectory hierarchies within the artifact directory. Common organization patterns include artifacts by type (artifact://logs/service.log, artifact://data/results.json, artifact://screenshots/state.png), artifacts by workflow stage (artifact://setup/config.yaml, artifact://execution/trace.log, artifact://teardown/cleanup.log), and artifacts by component under test (artifact://component-a/output.json, artifact://component-b/metrics.csv). The plugin creates these subdirectories automatically, enabling self-documenting artifact structures without explicit directory management operations.
:::

## Where the files are

::: basics
Each run has its own folder on the WAVE host. You can move the files of a run to other storage and look at them later as proof of the run.

::: details
All artifacts are in one folder on the WAVE host. By default, it is the folder `artifacts` in the [data folder](../14-settings/01-config-file-and-data-folder.md#the-data-folder) of WAVE. The environment variable `WAVE_STORAGE_ARTIFACTS_DIR` can point to another place, such as a larger disk. You cannot change it in WAVE.

In that folder, each run has a folder of its own with its date and time in the name, so the files of two runs never mix. A folder `sessions` holds the temporary files of the Workbench. The [Test Data](04-test-data.md) of your Tests is in a separate folder in the data folder, and that place cannot be set on its own.

The folder of a run needs nothing outside it to make sense. You can pack it together with the record of the run, move both to other storage, and review them later as proof of the run.

When a run starts, WAVE looks at the free space on the disk. Below 1 GB, it writes a warning to its own log, and the run goes on.

::: design
**REQ-4.3.3**

**Initialization Validation**: During workflow initialization, the system creates the artifact directory and its parent hierarchy if needed and checks available disk space. Below a fixed 1 GiB it issues a warning and execution proceeds. This upfront check catches configuration issues early without imposing per-write overhead.

**Artifact Organization**: Artifacts are organized within timestamped execution directories. Subdirectories may be used to group artifacts by type or workflow stage as the writing party sees fit. The directory contents are the complete source of artifact metadata - there is no separate manifest or index - keeping every execution directory self-describing and relocatable.

**REQ-3.7.1.4** Store artifacts in configurable temp folder

All artifact directories live under a single configurable artifact root. The location is resolved from an environment override when present, defaulting to an artifacts area inside the storage base path. The root contains the per-execution timestamped directories and the sessions area holding temporary per-session directories for workbench runs.

Because each execution's directory is isolated, self-describing, and relocatable, the artifact root can be placed on dedicated or temporary storage with large capacity, and a complete execution (its append-only record plus its artifact directory) can be bundled, moved to external storage, and later reviewed as proof of a run.

**REQ-4.7.9** Test artifacts directory configuration

Files live in two zones under the storage base. The artifacts zone holds a run's outputs: its root is the artifacts area inside the storage base, or the existing environment override for the artifact root when one is set, and it contains the per-execution timestamped directories and the workbench sessions area. The test data zone holds each test's own input files, one folder per test in a dedicated area directly under the same storage base; a test's folder is created on its first upload and removed with the test, and the zone takes no override of its own.

Both roots are launch-time facts of the storage base. The UI shows them as they are - the Artifact Browser and the Test Data sheet address files inside them by relative path - and never edits them. There is no configuration key and no environment variable for test data beyond the storage base setting that already places everything else.

The environment variable that overrides the artifact root is `WAVE_STORAGE_ARTIFACTS_DIR`.
:::

::: design
## Design decisions

| ID | Decision |
|----|----------|
| ARTIF-1 | The Artifacts page (`/artifacts`, sidebar RESULTS section) is execution-centric: one row per execution that produced artifacts, with the standard list-page chrome (search, Type / Status filters, Columns selector, pagination, selection mode). Columns: Execution, Type, Status, Finished, Artifacts (count), Size, Actions. Subtitle: "Browse outputs by execution. Open one to see its reports, logs and files." |
| ARTIF-2 | Per-row actions: a chevron (open the execution's artifact drill) and a kebab menu (Download (.zip), Delete artifacts). Selection mode adds a Mass action menu in the toolbar = Download (.zip) + Delete artifacts; the mass menu carries no per-execution "open" item |
| ARTIF-3 | Opening an execution drills into a detail page using the shared detail-header (back to Artifacts, entity icon, execution name, entity-type chip, status dot+label; right-aligned Download all (.zip)), a "Finished - N artifacts - total size" meta line, and a "Show removed" toggle |
| ARTIF-4 | The drill groups artifacts into four collapsible semantic sections in fixed order: Failure summary, Reports, Logs, Files. A section renders only when it has content; Failure summary carries a failure-count badge |
| ARTIF-5 | error.json is one per-execution causal failure summary that aggregates the error/fatal log entries that caused tests to fail (correlated to the failing block), not a copy of every log line; it is the single file of the Failure summary section |
| ARTIF-6 | Logs are first-class artifacts: on execution completion each test's log is written as `logs/<suite>/<test>.log` inside the execution's artifact directory and surfaced in the Logs section |
| ARTIF-7 | The Logs and Files sections each carry an independent Tree \| Flat toggle (Logs defaults to Tree, Files to Flat). Failure summary and Reports have no toggle - they are flat lists of a few files |
| ARTIF-8 | The Logs tree nests Regression > Suite > Test. Each node shows its entity icon reusing the sidebar/breadcrumb vocabulary (regression GitBranch violet, suite FolderKanban amber, test TestTube2); a test leaf's icon is tinted by status (passed green, failed red) so a failed test never reads as a failed log. Suite and regression nodes show a "N failed - M tests/suites" summary |
| ARTIF-9 | Every file row carries download and delete. Regression and suite tree nodes additionally carry their aggregate size + download (.zip of that subtree's logs) + delete (the subtree), and the size/download/delete columns align with leaf rows. There is no "open in viewer" affordance anywhere in the drill |
| ARTIF-10 | Entity and file names cap at a fixed width with an ellipsis and reveal the full name in a hover/focus popover only when actually clipped, at every tree level (the shared TruncatedName affordance governs the cap) |
| ARTIF-11 | Delete is a soft-delete: deleting an artifact frees its bytes but leaves a permanent tombstone record (name, path, size, removed-at, removed-by). Removed rows are hidden by default and, when "Show removed" is on, appear muted (struck name, "Removed <date> - <user>" tag) with no actions. There is no restore - the removed row is an audit record, not a recycle bin |
| ARTIF-12 | WAVE-written artifacts are not versioned: they use their plain logical name (report.json, report.html, error.json, `<test>.log`), never name.vN.ext. Regenerating a report is delete-then-regenerate - the Report Viewer regenerates on next open per RVIEW-3 - and there is no version-compare anywhere |
| ARTIF-13 | The browser shows only the artifact zone: files under the per-execution artifact directories. Persistence-zone records (entity and execution definitions/records) never appear. Ephemeral workbench session runs write to the `sessions/` area and are excluded from the global browser (they are surfaced in the workbench's Session Artifacts sheet, ARTIF-15) |
| ARTIF-14 | The live workbench session's artifacts surface via an "Artifacts" chip on the right side of the canvas breadcrumb bar, left of Reset, sharing Reset's history-mode gating (hidden on historical/read-only canvases). The chip carries a count badge only when the session holds at least one artifact; with no session or zero artifacts the chip still opens the sheet, whose empty state explains where files come from |
| ARTIF-15 | The chip opens a floating, draggable Session Artifacts sheet (the DraggableSheet family shared with config sheets, watchers and the Functions Library). Header: archive icon, "Session Artifacts", "N files - total size" meta, refresh and close actions. Rows mirror the drill's file-row idiom: file-type tile, mono filename, folder subtitle when nested, size, download + delete. A footer note states the ephemerality: session artifacts are temporary: a reset deletes them unless Files is unticked, a new full run replaces them, and closing the Test or Function deletes them |
| ARTIF-16 | Session-artifact delete is a hard delete with no tombstone - the `sessions/` area is ephemeral scratch, unlike the audited soft-delete of the permanent store - and confirms first, matching the drill's per-row delete behavior |
| ARTIF-17 | Whatever would delete the open Test's or Function's files asks first, and only when there are files: Reset through its Files choice (RESET-2), a new run through the Reset window or the file window (RESET-5), Close and Switch through their two file rows (CLOSE-4), on the Tests page and for New Test too. Each says how many files in `artifact://` go and that `testdata://` remains intact. A run an assistant starts goes on without asking; tracked runs never warn because their artifacts persist in the global store |
:::
