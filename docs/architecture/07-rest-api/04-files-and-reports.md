# Files and reports API

::: basics
Use this API to work with the files of WAVE from another program. It gives you the files that a run made, the files that a Test reads, and reports. For example, a CI/CD system can fetch the report of a run.

::: details
These endpoints cover four things:

- Artifacts, the files that a run made.
- Test data, the input files of one Test.
- Reports of runs that have ended.
- Three settings of WAVE: the log levels, the defaults of the Workbench and the masking of secrets.

The API calls a run an execution. To see the address and the fields of each request, [open the pages of the API](index.md#read-and-try-the-api).

::: design
**REQ-5.2.4.12** Configuration and artifacts endpoints

Configuration and artifacts endpoints provide access to system configuration parameters and execution artifacts, enabling operational control over WAVE behavior and retrieval of test execution outputs. Configuration endpoints expose runtime settings while artifact endpoints provide access to execution results, logs, and generated files stored during test runs.
:::

## Find and download artifacts

::: basics
An artifact is a file that a run made, such as a report or a file that a Block wrote. List the artifacts, then download the ones that you need.

::: details
Each run has a folder for its artifacts. WAVE writes files there, and so do the plugins of the Test. All these folders are in one folder, the artifact root. The person who sets up WAVE can [choose its place](../../guide/11-results/03-artifacts.md#where-the-files-are).

The ID of an artifact is a path: the name of the run's folder, then the path of the file in that folder. WAVE refuses an ID that leads out of the artifact root.

| What you ask for | What you get |
|---|---|
| The list | One entry for each artifact, in pages, with the newest first. You can limit the list to one run by its ID. |
| One artifact | Its run, content type, size and checksum. WAVE computes the checksum when you ask, so it always fits the file on the disk. |
| The content | The file itself. For a large file, you can ask for a part of it with a range request. |
| A zip file | All artifacts of one run, or the files of one folder in it. |
| The runs with artifacts | One entry for each run that has files. You can search by text, and filter by type and status. |

Each entry of the list holds the ID, the run, the name, the compression, the size, the time of creation and the content type. The list leaves out the files of [Workbench sessions](#files-of-a-workbench-session).

You choose how the browser gets the content:

- **`attachment`** (the default): The browser downloads the file with its real type and name.
- **`inline`**: The browser shows the file, such as an HTML report.

WAVE refuses any other value. A file that a browser shows as a page, such as HTML, SVG or XML, opens in a sandbox. Its scripts run, but the page cannot read the data of WAVE. The same holds for session artifacts and test data.

When no artifact has the ID that you sent, the answer is not found. It repeats the ID.

[Artifacts](../../guide/11-results/03-artifacts.md) shows the same files in the app.

::: design
**REQ-5.2.4.12**

**Artifact Storage Model**: An artifact is any file inside an execution's artifact directory under the configurable artifact root - WAVE-generated outputs and plugin-written files alike. Artifact identity is path-shaped: the execution directory name combined with the artifact's relative path inside it, giving deterministic, human-readable addressing derived directly from the self-describing directory layout. There is no separate artifact metadata store; the filesystem is the source of truth. Identifiers are validated for containment within the artifact root before any filesystem access.

**Artifact Listing**: The artifact list endpoint scans execution artifact directories and returns paginated artifact metadata including identifier, execution reference, logical name, compression state, size, creation timestamp, and content type. Logical name and compression are derived from the artifact filename convention. Filtering supports the execution identifier; results are sorted by creation time, newest first, with page-based pagination. Temporary workbench session directories are excluded from this listing.

**Artifact Retrieval**: Individual artifact retrieval returns metadata including execution context, content type, size, and an integrity checksum computed on demand from the file content. The download endpoint streams artifact content with appropriate content-type headers for binary or text data. Large artifacts support range requests for partial retrieval. Missing artifacts return not found with the requested identifier for troubleshooting.

Two more endpoints give the artifacts of one run as a zip file and list the runs that have artifacts.

Artifact-specific operations beyond basic CRUD support artifact integrity verification and lifecycle management.

**Artifact Integrity**: Retrieval operations compute content checksums on demand from the file itself, so integrity information always reflects the current bytes on disk and requires no stored bookkeeping.

**Content Disposition**: Artifact content retrieval supports caller-selected disposition. The default treats content as a download attachment; callers may request inline disposition so browser-viewable artifacts, such as generated HTML reports, render directly in the browser instead of downloading. Invalid disposition values are rejected with a validation error. Opened inline, a file a browser shows as a page, such as HTML, SVG or XML, renders in a sandbox on every file surface: artifacts, session artifacts and test data. Its scripts run, but never with WAVE's origin, so the page cannot read WAVE's data. A download keeps the file's real type and name.

**Security Considerations**: Sensitive configuration values are masked in responses. Artifact paths are validated to prevent directory traversal attacks. Downloaded content includes appropriate security headers to prevent browser-based attacks.
:::

## Delete artifacts

::: basics
Delete an artifact that you no longer need. WAVE frees the space and keeps a record that the file was there.

::: details
Name the artifact by its ID. One request deletes one artifact, so you cannot delete many by accident. Another endpoint deletes all artifacts of one run. WAVE frees the space of the file and leaves a tombstone, which is a record of the deleted artifact.

| Result | Answer |
|---|---|
| WAVE deleted the artifact. | Success, with no content |
| The run is running or paused. | Conflict |
| No artifact has this ID. | Not found |

WAVE does not remove the folders of old runs by itself. The name of each folder holds a time, so a tool of your own can remove folders by age. WAVE does remove the temporary folders of Workbench sessions, when a session ends and when WAVE starts.

::: design
**REQ-5.2.4.12**

**Artifact Deletion**: Artifact removal frees the artifact's bytes and records a tombstone (see [Artifacts](../../guide/11-results/03-artifacts.md)). Deletion requires explicit artifact identifier, with no bulk deletion through this endpoint to prevent accidental data loss. Successful deletion returns no content. Deletion of in-progress execution artifacts is rejected with conflict status. Missing artifacts return not found.

A separate endpoint deletes all artifacts of one run.

**Retention and Cleanup**: Execution artifact directories use timestamped naming that supports operational retention policies (external cleanup by age) without framework involvement. Temporary workbench session directories are cleaned automatically by the session lifecycle and a startup sweep. Manual cleanup is available through the deletion endpoints.
:::

## Files of a Workbench session

::: basics
A run in the Workbench makes files too. You can list, download and delete the files of your own session.

::: details
These endpoints work on the artifacts of your active Workbench session. Use them to see what a run makes while you still build the Test.

- With no active session, the list is empty. It is not an error.
- When the session follows a stored run, WAVE refuses to delete its files with a conflict. [Delete these artifacts](#delete-artifacts) with the artifact endpoints.

A path must stay in the folder of the session. WAVE refuses a path as invalid when its real location is outside that folder, or when it runs into a loop of symbolic links. For a symbolic link that stays inside, a download gives the file that it points to. A delete removes only the link.

::: design
**Workbench Session Artifacts**: Session-scoped endpoints list, stream and delete the artifacts of the current user's active workbench session, letting interactive runs inspect what an execution will produce. A caller with no active session gets an empty list, never a not found. Deleting is refused with a conflict status for a session that tracks a stored execution, whose artifacts are deleted through the artifact endpoints. Session artifact paths are validated for containment within the session's directory. As for test data, a path is refused as an invalid path when its real location, or the real folder its last entry sits in, lies outside the session's directory, or when it runs into a link loop. A link that stays inside is served as its target and deleted as the link.
:::

## Read test data

::: basics
Test data is the set of input files of one Test. You can list these files, download one, or get a whole folder as a zip file.

::: details
Test data belongs to one Test, so the address of each endpoint starts with that Test. These requests also work while the Test runs.

| What you ask for | What you get |
|---|---|
| The list | One entry for each file and each folder, sorted by path. An entry has the path, the kind, the size and the time of the last change. The answer also has the number of files and their total size. |
| One file | The content, as `attachment` (the default) or `inline`, with the same protection as for [artifacts](#find-and-download-artifacts). |
| A zip file | The whole test data folder, or a folder inside it. The zip file has the name of the Test or of the folder. |

A Test with no files gives an empty list. An empty folder is in the list too. Symbolic links and folders with a name that starts with a dot are not.

These rules hold for every path that you send:

- A path is relative to the folder of the Test. It has forward slashes and no slash at the start.
- The empty path stands for the folder of the Test. WAVE refuses `.` as an invalid path.
- An empty part and `..` are not allowed.
- The real location must be in the folder of the Test. WAVE also refuses a path that runs into a loop of links.
- When the path ends at a link, a read follows it. A rename or a delete works on the link itself.
- When the folder of the Test is itself a link, the list is empty and WAVE refuses every path in it.

[Test Data and file paths](../../guide/11-results/04-test-data.md) tells how a Test uses these files.

::: design
Test data belongs to one test, so every test data endpoint lives under that test's own resource, and every path in a request or response is relative to the test's folder - a plain relative path with forward slashes, no leading slash, the empty path standing for the folder itself. There are no root identifiers and no separate test data resource: the test is the address.

**Listing**: The list endpoint returns a flat list of entries, each with its relative path, its kind (file or folder), its size and its modification time. Every folder is its own entry, so empty folders are visible; entries are sorted by path; dot-directories and symbolic links are skipped. A test that has no files yet answers an empty list, never an error. The client builds the tree and computes folder totals from the flat list; the response also carries the test's own file count and byte total, so the sheet's summary line is not summed by the client. Listing, content and zip retrieval are never blocked by a running execution.

**Content and Zip**: Content retrieval serves a file from disk with a caller-selected disposition (attachment by default, inline on request) and the same security headers the artifact endpoints send; the file is streamed, never read into memory. Opened inline, a file a browser shows as a page renders in the same sandbox as an artifact, so its scripts never run with WAVE's origin (see [Find and download artifacts](#find-and-download-artifacts)); a download keeps the file's real type and name. Zip retrieval packages the whole test data folder, or any folder inside it, into an archive named after the test or the folder.

**Containment and Names**: Every relative path is validated with the shared safe-path rule before any file system access: no leading slash, no empty segment, no `..`. The empty path is the only name of the test's folder itself: `.` is refused as an invalid path wherever a test data path is resolved, the upload folder and the zip target included. Every created or renamed name is one path segment of 1 to 255 bytes with no separators, control characters or reserved names. Containment is checked on the real location: a path is refused as an invalid path when its real location, or the real folder its last entry sits in, lies outside the test's folder, or when it runs into a link loop. A link at the end of a path is followed when reading and is renamed or deleted as the link itself. A test folder that is itself a link holds no test data: it lists empty and every path in it is refused.
:::

## Upload test data

::: basics
Send one file with each request. WAVE checks the name before it writes anything, and it always leaves 1 GB of the disk free. You can ask first if a file fits.

::: details
One request carries one file. When you send several files and WAVE refuses one, the others still arrive. A request has these parts, and all of them come before the file:

| Part | Field | What it holds |
|---|---|---|
| Target folder | `path` | The folder where the file goes. It must exist. Without this part, the file goes to the folder of the Test. |
| Replace flag | `replace` | `true` lets the file replace one with the same name. |
| Row | `upload_id` | The ID of the row that shows the upload. The requests to stop the upload or to clear its notice use it. |
| Session | `session` | An ID that your program picks for itself. When it [holds the Workbench](../../guide/13-ai-assistants/03-work-in-the-same-test.md), send the ID that it uses there. A request to stop the upload sends the same value. |
| Size | `size` | The size that you expect the file to have, in bytes. |
| Notice | `retry_of` | Only when you try again: the ID of the notice that the failed upload left. Your new upload then takes its place. |

WAVE refuses the upload with a conflict before it writes anything in these cases:

- A file with this name exists, and the replace flag is not set.
- A folder with this name exists, also when the replace flag is set.

WAVE always leaves 1 GB of the disk free. While a file arrives, it measures the free space, and it stops an upload that would leave less. A separate request takes a name and a size, and tells you if the file fits before you send it. When there is not enough space, the answer to both requests is HTTP 507.

A file shows only when it is complete. When an upload fails, the folder stays as it was. Stored files have no write permission. Several changes to one folder can go on at the same time.

### Follow and stop uploads

An upload belongs to the Test, not to the program or browser tab that started it. Everyone who watches the Test sees the same progress and the same time left. Changes arrive as [live updates](03-runs-and-live-updates.md#live-updates).

| Request | What it does |
|---|---|
| Uploads | Shows which files are on their way, and which did not arrive. |
| Stop | Stops an upload. Send your ID in `session` again. It must be the ID that started the upload, or the ID that holds the Workbench. |
| Clear | Removes the notice of a file that did not arrive. |
| Refusal | Records a file that your program never got to send. |

WAVE removes the parts of an unfinished file five minutes after the last part arrived.

::: design
**Upload**: One request carries one file, so a refusal never ends the others in a batch. It names a target folder (the root when none is given), a replace flag, the identifier of the row it fills, the session sending it, the size it declares and, on a retry, the notice it is answering. Every one of those is read before the first byte of the file, so the request is checked before anything is written: a file whose name already exists is a conflict unless replace is set, a folder of the same name is always a conflict, and the request is refused when storing the file would leave less than 1 GB free. A separate check answers, for a given name and size, whether the file would fit and whether the name is already taken, so a client can be told a transfer cannot succeed before any bytes cross the wire. The free space is measured again while the bytes arrive, so an upload that outgrows the disk is stopped instead of filling it. Each file is written beside its target and renamed into place, so a partially written file is never visible and a failure leaves the folder as it was. Written files carry no write permission. Changes to one folder do not interfere with each other: a file still being written is never locked out by another change to the same folder finishing first (TDATA-19).

The form fields of an upload are `path`, `replace`, `upload_id`, `session`, `size` and `retry_of`. A lack of space answers HTTP 507, and a target folder that does not exist answers HTTP 404.

**Upload State**: An endpoint under the test reports what is on its way in and what did not land, so a session arriving late sees the same rows as everybody else. One endpoint stops an upload in flight, refusing any caller that neither holds the test nor started it; one clears the notice a file left behind; one records a refusal the client never got to send. Naming the notice it answers is what lets a retry displace its own abandoned attempt instead of colliding with it. What is in flight is state of the test rather than of the session that started it, and the progress and the time remaining are computed once on the server, so every session watching reads the same figures. Half-written bytes are swept five minutes after nothing more arrives. Live changes to a test's files and to what is in flight reach every session watching that test over the existing event channel.
:::

## Change test data

::: basics
Create folders, and rename, move or delete files. You cannot change the files of a Test while it runs.

::: details
| Change | What it does |
|---|---|
| Create a folder | Makes one folder. The folder above it must exist. |
| Rename or move | Gives a file or a folder a new path in the same Test. |
| Delete | Removes a file, or a folder with everything in it. |

A new name has 1 to 255 bytes. It has no separators and no control characters, and it is not a reserved name. The answer to a new folder or a new name gives the path. When something is missing or the name is taken, the answer says which one.

While the Test runs, WAVE refuses uploads and all these changes with HTTP 409. The message names the Test, and the answer has the IDs of the runs. The same holds when the Test runs in a Suite, in a Regression or in the Workbench. For an unknown Test, every endpoint answers HTTP 404.

Test data goes with its Test. WAVE deletes, clones, exports, backs up and restores the files together with the Test, as [Test Data and file paths](../../guide/11-results/04-test-data.md#how-the-files-follow-a-test) tells. Links in the folder follow rules of their own:

- A clone gets the content that a link points to. It leaves out a link that leads out of the folder, to nowhere, or back into a folder that WAVE is copying.
- When the folder of a Test is a link, a delete of the Test removes only the link.

An admin can [reset](05-system-and-admin.md#reset-the-data) the test data of all Tests at once. The tools for [AI assistants](../../guide/13-ai-assistants/01-what-an-assistant-can-do.md) follow the same rules and give the same messages.

::: design
**Folder Creation, Rename and Delete**: Folder creation makes one folder whose parent already exists. Rename and move within the test share one operation that takes the entry's new relative path; the interface exposes rename. Delete removes a file, or a folder with everything inside it. Each change answers with the entry's path and reports a missing entry, a missing parent or a name collision by name.

**Running-Test Refusal**: While any execution of the test is in progress - alone or as a child of a suite or regression, tracked or in the workbench - upload, folder creation, rename and delete are refused with a conflict status (409) and a message naming the test, carrying the execution identifiers involved in the same shape the test delete guard uses. An unknown test answers not found (404) on every endpoint.

**Lifecycle and Reset**: Deleting a test removes its test data with it and cloning copies it (see [Tests, Suites and Regressions API](01-tests-suites-and-regressions.md)); export, import, backup and restore carry each test's files with the test document (see [Import and export](../../guide/10-organize-tests/05-import-and-export.md) and [Backup and restore](../../guide/14-settings/06-backup-and-restore.md)). A clone copies what a link inside the folder points at as its content, and leaves out every link whose real location lies outside the test's folder, every link back into a folder the copy is already in, and every link that leads nowhere. Deleting a test whose folder is a link removes only the link and never touches its target. The administrative reset offers a test data scope that empties the whole zone across every test. The MCP test data tools go through the same service as these endpoints, so they answer with the same messages and observe the same refusals.

**Settings Endpoints**

Three settings of this WAVE have endpoints of their own under `/settings`. Each is read and saved at one address, and Settings > General uses all of them. They are settings, not admin features, so they work whether or not admin mode is allowed (see 4.17.1).

**REQ-4.7.18** Log level from the config file

`/settings/log-level` returns the WAVE Log Level and the Run Log Level and saves either one or both in one write. A saved level applies at once and is written to the config file; a run in progress outside the Workbench keeps the Run Log Level it started with. An invalid level refuses the whole save.

**REQ-4.7.17** Shared work and this WAVE's own settings

`/settings/workbench-defaults` returns the defaults of the runtime options and of the console options and saves any part of them in one write, to the config file. Every Test or Function opened after that starts with them.

**REQ-3.1.3.17** System-wide secret reveal controls

`/settings/secret-masking` returns the four reveal controls and saves them; a saved change applies to every surface at once and is written to the config file.
:::

## Reports

::: basics
Ask for the report of a run that has ended, as HTML to read or as JSON for another program. WAVE makes the report when you first ask for it.

::: details
A report shows the stored record of a run, for a person or for another program. It is an artifact of its run, so you list, download and delete it as one. [Reports](../../guide/11-results/02-reports.md) shows what is in it.

| Format | File | Use it for |
|---|---|---|
| HTML | `report.html` | To read in a browser, to keep, or to share outside WAVE. The file needs no other file. |
| JSON | `report.json` | To use in a CI/CD system or in your own analysis. |

Both formats hold the same report, and neither is compressed. Values of secret variables are masked in both.

Text that a run produces never runs as a script in the HTML report. The file blocks any script but WAVE's own.

::: design
**REQ-5.2.4.13** Reporting endpoints

Reporting endpoints transform a finished execution's append-only record into human-readable reports for analysis, sharing, and archival. Reports are artifacts: generation writes them into the source execution's artifact directory through the artifact storage layer, where they are listed, streamed, and deleted by the standard artifact endpoints. There is no separate report store and no report entity; the execution record remains the single source of truth and a report is a presentation of it.

**Format Support**: Every format is an independent rendering of the same canonical model, generated only when requested and only when absent. The HTML report is a fully self-contained document - inline styles, inline behavior, no external references - suitable for browser viewing, archival, and sharing outside WAVE. The JSON report carries the canonical model in machine-readable form for CI/CD integration and custom analysis. Each format is written uncompressed so the artifact content endpoint streams it directly viewable.

**Security Considerations**: Reports contain execution data including variable values. Variables marked as secrets are masked at report build time using the same masking applied by execution data endpoints, and log content is persisted post-masking by the execution engine. Text a run produces never runs as a script in a report. Every value placed in the HTML report is escaped unless it is marked as WAVE's own markup, so escaping is the rule for every value rather than a step at each place. The report file also blocks any script but WAVE's own (REQ-3.7.2.1), and the response that serves it carries security headers that sandbox the page.
:::

### Make a report

::: details
Name the run and the format in your request:

- When the report exists, you get the ID of its artifact at once, and WAVE writes nothing. Use the ID to [download the report](#find-and-download-artifacts).
- When it does not exist, WAVE starts a job that makes it. Ask for the state of the job until it is done.
- When a job for the same run and format goes on, you get that job.

::: details design
```mermaid
flowchart TD
  accTitle: What a request for a report does
  request[Request a format] --> exists{Does the report exist?}
  exists -->|yes| now[Returns the report artifact at once]
  exists -->|no| job{Is a job in flight?}
  job -->|yes| same[Returns the existing job]
  job -->|no| start[Starts a job]
  start --> completed[Completed: the report artifact]
  start --> failed[Failed: the failure reason]
```

::: details
| Part of a job | What it holds |
|---|---|
| Format | The format that you asked for. |
| Status | Pending, running, completed or failed. |
| Progress | How many runs WAVE has processed, out of the total. A Suite or a Regression has many. |
| Result | The ID of the report artifact, or the reason of the failure. |

A restart of WAVE removes the jobs, but not the reports. When WAVE has no job for a run, ask for the report again.

To make a report again, delete its artifact and send a new request. The new file has the same name.

You cannot make a report of a run that is running or paused. The same holds for an old run that has no artifact folder. Both give a conflict.

You can also make a report of the last run in your Workbench session, after it ends. There is no job: the answer comes when the report is ready. When the current run has a report in that format already, you get that one. WAVE writes it to the files of the session, so it goes when they go. A report from before the current run does not count, and WAVE makes a new one. When the session follows a stored run, use the endpoint for that run.

::: design
**REQ-5.2.4.13**

**Generation Model**: Report generation is on demand and per format. A generation request names the desired format; when a report artifact of that format already exists for the execution, the request returns it immediately and nothing is generated or written. Only when the format is absent does the request start an asynchronous job, keyed by the execution identifier and format, that reads the execution record, builds the canonical report model, renders the requested format, and writes it as an unversioned `report.html` or `report.json` artifact. Requesting generation while a job for the same execution and format is in flight returns the existing job unchanged. Regeneration is an explicit act: the report artifact is deleted through the standard artifact deletion endpoint and then requested again; the fresh output is written under the same name.

**Progress Contract**: Job state exposes the requested format, a lifecycle status (pending, running, completed, failed), and determinate progress expressed as runs processed out of total runs, enabling clients to render meaningful progress for large suite and regression executions while small test executions complete near-instantly. Completed jobs reference the produced report artifact by artifact identifier. Failed jobs carry the failure reason. Job state lives in process memory only: it does not survive a backend restart, and a client that finds no job for an execution simply requests the report again - which returns the persisted artifact when it exists. The report artifacts themselves persist independently of job state.

**Eligibility**: Reports are generated only for executions in a terminal state. Generation requests for running or paused executions are rejected with a conflict. Generation for executions that predate artifact directory allocation is rejected with a conflict.

**Workbench Session Reports**: The current workbench session's finished run is reportable on demand through a session-scoped endpoint with the same per-format, exists-first semantics. Session report generation is synchronous - the run's state and logs are in memory - and writes the requested format into the session's artifact directory, where the session artifact endpoints list and stream it and the session lifecycle wipes it. A session report counts as existing only when it was produced during the current run: an artifact inherited from a predecessor session is treated as stale and a fresh version is generated. Only the active session is reportable; sessions viewing a tracked execution are redirected to the execution-scoped endpoint, which owns that execution's record.
:::

### List reports

::: details
The list has one row for each run that is not running or paused, also when it has no report yet. A row holds two things:

- **The run**: its ID, name, type, status, who started it, its start and end, and how long it took.
- **Each format**: the ID, the size and the time of the report, or nothing when there is no report.

You can search by text, and filter by status, type, who started the run, and a range of dates. You can also sort the list, and it comes in pages. The status filter takes `passed`, `failed`, `stopped` and `skipped`. When a filter has an unknown value, WAVE refuses the request and names the valid ones.

::: design
**REQ-5.2.4.13**

**Listing Model**: A report listing endpoint presents the execution-centric report inventory: one row per execution eligible for reporting (every execution not currently running or paused - exactly the set the generation endpoint accepts), joined with the latest report artifact metadata per format. Each row carries the execution summary (identity, entity type, status, trigger attribution, start/end, duration) and, per format, either the report artifact's identity, size, and generation time, or nothing when that format has not been produced. The listing supports the standard list contract - text search, status / entity-type / trigger filters, date range, sorting, and pagination - mirroring the execution listing's conventions, and validates filter values strictly, rejecting unknown values by naming the valid ones; the status filter takes passed, failed, stopped and skipped. Report metadata is resolved from the artifact directories of only the returned page, keeping the join cost proportional to the page size rather than the execution count.
:::

## Errors

::: basics
When a request fails, the answer says why. For example, the file does not exist, or the run has not ended.

::: details
These errors belong to reports and to files on the disk:

| Answer | When you get it |
|---|---|
| Bad request | The ID of the run is not a UUID. |
| Bad request | The format of the report is unknown. The answer names the valid formats. |
| Not found | No run has the ID that you sent. |
| Not found | You ask for the state of a job that WAVE does not have. Ask for the report again. |
| Not found | You ask for the report of a session, but no session is active. |
| Conflict | The run has not ended. The answer names its state. |
| Conflict | The run in your Workbench session still goes on. |
| Server error | WAVE cannot read or write a file. The answer shows no path of the WAVE host. |

::: design
**REQ-5.2.4.12**

**Error Handling**: Invalid key paths return bad request with path parsing details. Artifact operations validate identifiers and access permissions. Missing resources return not found with context. File system errors during artifact operations return internal server error with masked details to prevent path disclosure.

**REQ-5.2.4.13**

**Error Handling**: Invalid execution identifiers return bad request with UUID format details; unknown report formats return bad request naming the valid formats. Unknown executions return not found. Generation requests for non-terminal executions return conflict naming the current state. Status retrieval for an execution without a job in the current process lifetime returns not found, signaling the client to request the report again. Session report requests without an active session return not found; requests while the session run is active return conflict.
:::

## Configuration and settings

::: basics
Read or save the log levels of WAVE, the defaults of the Workbench and the switches that show secrets.

::: details
You read a setting and save it at the same address:

- **`/settings/log-level`**: The two [log levels](../06-run-engine/04-logging.md#set-the-log-level). `level` is 'WAVE Log Level', and `run_level` is 'Run Log Level'. You can save one or both.
- **`/settings/workbench-defaults`**: The [defaults](../../guide/14-settings/index.md#workbench-defaults) of 'Runtime Options' and of the options of the Console. A Test or a Function that you open later starts with them.
- **`/settings/secret-masking`**: The four switches that [show secret values](../../guide/07-secrets/01-masking-and-reveal.md#show-secrets-in-all-of-wave).

WAVE writes each change to its config file. A saved log level works at once, but a run in progress outside the Workbench keeps the level that it started with. WAVE refuses the whole save when a level is not valid. The pages under 'General' in 'Settings' use these endpoints too. They need no [admin mode](05-system-and-admin.md#allow-admin-mode).

::: design
The endpoints of the log levels, the Workbench defaults and secret masking stand at the end of [Change test data](#change-test-data).

**REQ-5.2.4.12**

**Configuration Architecture**: The configuration system exposes a hierarchical key-value store containing runtime settings, feature flags, and operational parameters. Configuration retrieval returns the complete configuration tree or individual values by key path; these endpoints only read. The configuration model supports primitive types (strings, numbers, booleans) and marks the settings that take effect only at the next start.

**Configuration Retrieval**: The full configuration endpoint returns all accessible settings organized by category, excluding sensitive values like credentials which are masked or omitted. Individual key retrieval accepts dot-notation paths for nested values, returning the value along with type information and metadata indicating whether the setting is mutable at runtime. Missing keys return not found responses with suggestions for similar keys when available.

**Caching and Performance**: Configuration retrieval caches the full configuration tree. Individual key lookups use the cached tree avoiding repeated parsing. Artifact content is not cached at the API layer, relying on file system caching.
:::
