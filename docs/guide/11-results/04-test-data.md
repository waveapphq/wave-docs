# Test Data and file paths

::: basics
Test Data is the set of files that a Test reads, such as sample requests or expected results. You upload them in the Workbench, and they stay with the Test.

A Block finds such a file by its path, such as `testdata://inputs/order.json`.

::: details
Each Test has its own folder for the files that it reads. The folder is called Test Data. You manage it in the Workbench, in a window that opens from the bar under the toolbar.

A Block names a file by its path. The start of the path says where the file is:

| Path | What it names |
|---|---|
| `testdata://folder/name` | A file in the Test Data of the Test that runs. Blocks can read it and never change it. |
| `artifact://folder/name` | A file among the [artifacts](03-artifacts.md) of the run. |
| Any other path | A file on the machine where the Block runs. See [Where a relative path starts](#where-a-relative-path-starts). |

::: design
The Workbench surfaces a test's own input files beside its artifacts, so the files a test reads and the files it writes are managed from the same bar without leaving the canvas. Test data has no page of its own: the sheet is its only surface.
:::

## Add and manage files

::: basics
Save the Test, then click 'Test Data' in the bar under the toolbar. Click 'Upload' to add files, or drag them into the window. You can put files in folders, and rename, download or delete them.

::: details
The button 'Test Data' is in the bar under the toolbar, left of 'Artifacts'. The canvas of a past run does not have it. A Function that you open on its own does not have it either, because only a Test has Test Data. When you open the Function from inside a Test, the button is there. Until you save a new Test, the window shows `Save the test first to add files.` and you cannot upload files or make folders.

Before the first upload, the window shows 'No test data yet' and the button 'Upload files'. After that, it lists the files and folders of the Test, with their sizes. An icon shows the type of a file, such as spreadsheet, code, text, image or archive. A line at the top gives the number of files and their total size. Type in 'Filter files…' to find a file.

| To do this | Do this |
|---|---|
| Upload files | Select a folder and click 'Upload'. With nothing selected, the files go to the top level. |
| Upload by dragging | Drop the files on a folder. To put them at the top level, drop them elsewhere in the list with nothing selected. |
| Make a folder | Click 'New folder' and type a name. It goes into the selected folder, or to the top level. |
| Copy the path of a file or folder | Click the copy button in its row. A check mark shows for two seconds. |
| Download | Click the download button in the row. A folder comes as a zip file. |
| Rename or delete | Open the `⋮` menu in the row, then pick 'Rename' or 'Delete'. WAVE asks before it deletes. |
| Update the list | Click the refresh button. The list then shows the files as they are on the disk. |

These rules hold for the files:

- **Same name**: When a file with the name is there already, WAVE asks first. Click 'Replace all' to replace it, or 'Cancel'.
- **Size**: The free space on the disk is the only limit. WAVE refuses an upload that would leave less than 1 GB free.
- **Names**: A name has at most 255 characters, and no `/` or `\`. No two entries of a folder have the same name.
- **A new name**: The Blocks that use the old path do not change, so they no longer find the file. Correct the path in each of them.

Folders are your choice. These are common ones:

| Folder | What people keep in it |
|---|---|
| `testdata://inputs/` | Sample requests and event data |
| `testdata://reference/` | Expected outputs to compare with |
| `testdata://schemas/` | XSD, JSON Schema and other files for validation |
| `testdata://templates/` | Parts of configuration files that you use again |
| `testdata://fixtures/` | Data to fill a database, and mock responses |

An [AI assistant](../13-ai-assistants/01-what-an-assistant-can-do.md) can list, write, rename and delete these files too, and make folders. The same rules hold for it. WAVE warns the assistant when its [recipe](../13-ai-assistants/02-recipes.md) names a file that the Test does not have.

::: design
**Chip** (TDATA-3): a "Test Data" chip with a folder icon sits on the canvas breadcrumb bar left of the Artifacts chip, the same size, with no count badge and the same visibility gating (absent on historical and read-only canvases). It opens the Test Data sheet.

**Sheet** (TDATA-4): a floating sheet of the Workbench's draggable-sheet family, 480 px wide. The header carries a folder icon, the title "Test Data", Upload and New folder as small text buttons, then Refresh and Close icon buttons. A filter row holds "Filter files…" and a "N files - size" summary. The tree starts directly under it with no section headers: folders collapse and show their aggregate size; file rows show the type tile, a monospaced name and the size. Upload and New folder act on the selected folder, or on the root when none is selected; files dropped on the tree upload to the root, and files dropped on a folder row upload into it.

**REQ-3.4.3.2** Read test data files from configured paths (workbench surface)

The Test Data sheet lists the open test's own files as a folder tree with sizes, uploads files and creates folders, renames and deletes entries, downloads a file or a folder as a zip, and copies any entry's testdata:// reference for pasting where a block reads a file. It always reflects the test's folder as it is on disk. Changes are refused while any execution of the test is in progress, and the refusal is shown on the row that asked for it, so the files a running test reads never change underneath it.

**Rows and Actions** (TDATA-5, TDATA-7): every file row and folder row carries Copy path, Download and a kebab. Copy path copies the row's testdata:// reference, swaps to a check icon for two seconds with a screen-reader announcement and never toasts, matching the copy idiom used across the app; the same control appears before Download on every row of the Artifacts drill and the Session Artifacts sheet, where it copies the artifact:// reference. The kebab of a file and of a folder offers Rename and Delete. Delete asks a simple confirmation; an upload over an existing name asks Replace or Cancel; New folder and Rename share one Name field. A refusal because the test is running shows the server's message inline, at the row that asked, naming the test.

**Empty State, Footer and Unsaved Test** (TDATA-6): before any file is uploaded the sheet reads "No test data yet" over "Upload the files this test reads. Reference them as testdata:// paths where a block reads a file." with an "Upload files" button. The footer of the populated sheet reads "Reference a file as testdata://folder/name. Blocks read test data; they never change it." An unsaved new test has no folder to upload into, so the sheet reads "Save the test first to add files." with Upload and New folder disabled.

A file or folder name has at most 255 characters and no `/` or `\`. A rename does not change the blocks that reference the old name. The free disk space is the only size limit: WAVE refuses an upload that would leave less than 1 GB free.

**Test Data Organization**: Inside the test's own folder, authors organize files by purpose and type. Common patterns are input data (testdata://inputs/) holding sample payloads, requests and event data; reference data (testdata://reference/) holding expected outputs and golden files; schema definitions (testdata://schemas/) holding XSD, JSON Schema and validation files; configuration templates (testdata://templates/) holding reusable configuration fragments; and fixture data (testdata://fixtures/) holding database seeds and mock responses. Folders are the author's choice; the scheme imposes none.
:::

## Follow an upload

::: basics
A file on its way shows in the list, under the folder that it goes to. If it does not arrive, its row stays and tells you why, so you can send it again.

::: details
A short upload shows only a spinner in its row. After three seconds, the row shows the progress, the time left and 'Cancel'. Everyone who has the Test open sees the same rows and the same figures. A closed folder opens while a file arrives in it.

The 'Test Data' button shows the state of the uploads too:

| Sign on the button | What it means |
|---|---|
| Spinner | At least one file is on its way. |
| Red exclamation mark | At least one upload did not finish. The mark stays until its notice is gone. |
| Both | One file is on its way, and another one did not arrive. |

An upload ends when it finishes, when someone stops it, or when the connection drops. A slow upload has no time limit, and an upload goes on when its network comes back. It also goes on when you leave the Test, but it stops when you close the browser tab.

To stop an upload, click 'Cancel' in its row. Two sessions can do this: the one that holds the Test, and the one that started the upload. The session that holds the Test is the browser tab or the AI assistant that [edits it now](../13-ai-assistants/03-work-in-the-same-test.md#who-can-edit).

What you see next depends on why the file did not arrive:

| Why it ended | What you see | What you can do |
|---|---|---|
| Someone stopped it | An amber row, only for the sessions that watch at that time. It is gone when you close the window. | Upload the file again. |
| Any other reason | A row with the reason. It stays after a refresh, and other sessions see it too. | Click 'Retry' if this browser tab still has the file. Otherwise, click 'Choose file' and pick the file again. |

Only the session that holds the Test has 'Retry' and 'Choose file'. WAVE sends the file to the same folder, under the same name. A file that you choose must have the name that the row shows. With another name, WAVE does not upload the file and says so in the row. The row goes away when you dismiss it, or when the same file arrives.

A file that arrived only in part keeps its name in use for five minutes after the last data.

When you close the Test or switch to another one, the warning says how many uploads still go on. On the Tests page, a click on 'New Test' or on another Test can show a notice that a Test is running. That notice gives the number too. The number changes when a file arrives or is stopped.

::: design
A file on its way into a test is state of the test, not of one browser tab, and changing a test's files is the holder's right alone (TDATA-13 through TDATA-18).

**One shared view of what is arriving** (TDATA-14): every session watching a test sees the same in-flight rows, with the same progress and the same time remaining, because the server works both out once and tells everyone the same figures. An arriving file's row sits in the tree under the folder it is going to, and a closed folder opens while a file lands in it, so where a file is going is never in doubt.

**Chip state** (TDATA-16): the Test Data chip carries a spinner while anything is arriving and a red exclamation mark when something did not land; it can carry both.

**A file that did not land** (TDATA-14, TDATA-17): it leaves a notice. The notice offers Retry where the tab still holds the file and Choose file where it does not. A cancellation is a disposable row; an interruption is kept until it is dismissed or the same file lands.

**Stopping an upload** (TDATA-15, TDATA-18): a cancellation is announced the moment it is asked for, not when the transfer finally stops, and the sending session stops pushing as soon as it hears. Taking the test over never kills a transfer that is already running, and only the holder and the session that started an upload can cancel it. Half-written bytes stop holding their name after five minutes.

For the first three seconds, the row of an arriving file shows a spinner only. After that it shows the progress, the time remaining and Cancel. Leaving the test does not stop an upload. Closing the browser tab that sends the file does.

**REQ-3.4.3.2**

**What a File That Did Not Land Leaves Behind**: A file that was stopped on purpose leaves nothing: an amber row for whoever was watching at the time, gone once Test Data is closed. Any other reason a file did not land is kept with the test, with the reason, until it is dismissed or the same file lands, and it survives a refresh, a reopen and a different session. The session that still holds the bytes sends them again; the one that does not is asked for the file, under the name the row expects. Half-written bytes stop holding their name five minutes after nothing more arrives, and every change to a folder lifts its write bit under a shared count so two changes never lock each other out.

**REQ-3.4.3.2** Uploads Named in the Close and Switch Warnings

Every warning about leaving a test reads the same live count of the open test's uploads that the Workbench shows (TDATA-14): the Workbench's close and switch questions, and the Tests page notice that a test is running when New Test or another test is opened from the list. The count is never a copy taken earlier, so a file that lands or is canceled while the warning is open is no longer counted.
:::

## Who can change the files

::: basics
Only the person or AI assistant who [edits the Test now](../13-ai-assistants/03-work-in-the-same-test.md) can change its files, and only while the Test does not run. When you work alone, that is you. Blocks can read the files, but they cannot change them.

::: details
Three rules keep the files safe:

- **One session**: Only the session that holds the Test can upload, rename or delete files and make folders. A session that watches can still copy paths and download files. A line in its window says why it cannot change them.
- **No change during a run**: WAVE refuses each change while the Test runs. This holds for a run of the Test alone, in a Suite or in a Regression. The message names the Test.
- **Blocks only read**: A Block that writes, moves or deletes a file in Test Data fails. This holds for the files of every Test, and for every way to write the path. A script of Shell Script, Shell Exec or Python gets `Permission denied` from the system.

When another session [takes over](../13-ai-assistants/03-work-in-the-same-test.md#take-over) the Test, an upload that already runs goes on. The session that lost the Test cannot start a new one.

::: design
**Who may change the files** (TDATA-13): only the session holding the test can change its files. A session that is watching keeps Copy path and Download and loses upload, folder creation, rename and delete.

**REQ-3.4.3.2**

**One Session Changes, Every Session Watches**: Changing a test's files is workbench work and follows the same rule as the canvas and the variables, so only the session holding the test changes them and every other session reads them. What is on its way in is state of the test, not of the tab, so a session that follows the holder sees the same rows live, including uploads it did not start. A take-over does not stop an upload in flight, and the session that loses the test starts no new ones. An upload is stopped by the session holding the test or by the one that started it.

**Read-Only in Three Layers**: Blocks read test data and never change it. First, a write, move or delete whose target is testdata://, or whose resolved path lies anywhere inside the test data zone - any test's folder, not only the running test's - however it was addressed, is refused - for File I/O, Excel, K8s Copy, SFTP downloads and HTTP downloads alike. Second, files are stored without write permission; only WAVE's own upload, rename, delete, folder creation, clone, restore and reset lift it, and only for the duration of that act. Third, while any execution of the test is in progress - alone or inside a suite or regression, tracked or in the workbench - upload, rename, delete and folder creation are refused with a message naming the test, so a running test never sees its inputs change underneath it.
:::

## How the files follow a Test

::: basics
The files belong to one Test. They go along when you copy, export or back up the Test, and WAVE deletes them with it.

::: details
Tests do not share Test Data. WAVE makes the folder at the first upload, and then the files follow the Test:

| When you | What happens to the files |
|---|---|
| Make a copy of the Test | The copy gets the files too. |
| [Export](../10-organize-tests/05-import-and-export.md) the Test | You get an archive with the Test and its files. A Test with no files exports as one document. |
| Import a Test | WAVE takes both forms, the archive and the document. |
| [Back up or restore](../14-settings/06-backup-and-restore.md) Tests | The files are part of the backup. |
| Delete the Test | WAVE deletes the files. |

::: design
**REQ-3.4.3.2**

**Test Data Belongs to One Test**: Test data belongs to exactly one test. It lives in a per-test folder in a test data zone beside the artifacts, created on the first upload, removed when the test is deleted, copied when the test is cloned, and carried by test export and import (a test with files exports as an archive holding the document and the files, and import accepts that archive as well as the bare document) and by backup and restore inside the tests entity. There is no shared library, no configured root and no server-side configuration of test data: the zone is a fact of the storage base.
:::

## Use a file in a Block

::: basics
Copy the path of the file in the 'Test Data' window and paste it where a Block reads a file. In a Suite, each Test uses its own files.

::: details
Write `testdata://`, then the folder and the name of the file, such as `testdata://inputs/order.json`. You can paste a path that you copied, or [pick the file](#pick-a-file).

- In a Suite or a Regression, each Test reads its own Test Data.
- A Function that runs without a Test has no Test Data. A `testdata://` path then fails with a message that says so.
- `testdata://` alone names the whole folder. A Block can list it, read its details and copy it.
- When the file is not there, the error names the path that you wrote and the place where WAVE looked.
- WAVE follows a `..` in the path wherever it leads. Such a path can read the files of another Test.
- Shell Script, Shell Exec and Python also get the path of the folder in the environment variable `WAVE_TESTDATA_DIR`. Python gets it only on the WAVE host.

Test Data is on the WAVE host. A Block that runs on the remote host inside [Remote Execution](../../blocks/04-remote/04-remote-execution.md) refuses a `testdata://` path when it runs. In these settings the path works there too, because WAVE reads the file and sends it along:

- HTTP: 'File Source', and the files of a multipart body
- Python: 'Script File'
- Netcat: 'File'
- SQL: 'SQL File', and a file in 'Table'

::: design
**REQ-3.4.3.2** Read test data files from configured paths

File-addressed blocks (File I/O, HTTP file bodies and downloads, Excel, K8s Copy, SFTP uploads and downloads, Helm charts, Shell Script and Shell Exec) read a test's own input files through the testdata:// scheme, so sample payloads, reference files, schemas and templates travel with the test instead of being embedded in the workflow definition. Shell Script and Shell Exec also receive the running test's own folder as WAVE_TESTDATA_DIR; their writes into it fail on the file permissions (TDATA-2). An SFTP Upload reads its Source from Test Data or from the run's files; the SFTP block never writes Test Data (SFTP-4). Beside the two schemes these blocks take a plain path. On WAVE a relative one starts at the Working Directory on Shell Script, Shell Exec and Python, whose own relative Working Directory starts at the home folder of the operating-system user the WAVE server runs as, and at that home folder on every other block; on the remote host inside a Remote Execution body it starts at the SSH user's home folder.

Python also receives `WAVE_TESTDATA_DIR` when it runs on the WAVE host.

**Test Data Path Scheme**: testdata://folder/name resolves against the running test's own folder. A test run as a suite or regression child resolves against its own test's folder, never a sibling's; a Function run without a test has no test data, and a testdata:// reference in that run fails with a message saying so. The scheme is a single-root lookup with no search order and no layering; a `..` segment is followed wherever it leads, including into another test's folder, which such a reference can read. A bare testdata:// names the test's folder itself: blocks list, inspect and copy it through that reference, and a write, move or delete of it is refused as read-only. The scheme names a folder on WAVE, so a block running on the remote host inside a Remote Execution body refuses a testdata:// path at run time, except in a setting whose file WAVE reads and sends along: HTTP File Source and multipart file parts, Python Script File, Netcat File, SQL File and the Table of SQL Load table. When a reference names a file that is not there, the error names the reference and the path that was searched, so the author sees at once which file the test expected and where it was looked for.
:::

## Pick a file

::: basics
You do not have to type a path. Click 'Browse' beside the field, pick a file from Test Data or Artifacts, and click 'Select'.

::: details
'Browse' opens a window with the files of the Test and the artifacts of this session. [Values in a Block](../05-workbench/06-values-in-a-block.md#a-file) tells how to pick a file there. These rules help you to get the right path:

- The window opens on the tab of the path that the field holds, and each tab keeps its own path.
- For a file that a Block writes, the window shows only 'Artifacts', because Blocks cannot write to Test Data. For the destination of a copy or a move, 'Name' starts with the name of the source.
- The list of artifacts shows the files that this session already wrote. For a file that does not exist yet, type the path that the earlier Block writes.
- A path that is in neither place goes into the field itself. If you click 'Browse' while the field holds such a path, the field keeps it until you click 'Select'.

These settings have 'Browse':

| Block | Settings |
|---|---|
| [File I/O](../../blocks/06-system/03-file-io.md) | 'Path', 'Source' and 'Destination'. For Move, 'Source' shows only Artifacts. |
| [HTTP](../../blocks/03-network/01-http.md) | 'File Source', the files of a multipart body, and 'File Path' for a download |
| [Excel](../../blocks/09-data/02-excel.md) | 'Workbook' |
| [SQL](../../blocks/05-databases/01-sql.md) | 'SQL File', 'File' for SQLite, and 'Table' for Load table |
| [Shell Script](../../blocks/06-system/01-shell-script-and-shell-exec.md) and [Python](../../blocks/06-system/02-python.md) | 'Script File' and 'Working Directory' |
| Shell Exec | 'Working Directory' |
| [Netcat](../../blocks/03-network/03-netcat.md) | 'File' |
| [SFTP](../../blocks/04-remote/03-sftp.md) | 'Source' of an upload and 'Destination' of a download |
| [K8s Copy](../../blocks/07-kubernetes/04-run-and-copy-in-pods.md) | 'Source Path' for a copy to a pod, and 'Target Path' for a copy from one |
| [Helm](../../blocks/08-helm.md) Install and Upgrade | 'Chart' |

All other settings that take a path have no 'Browse', so you type the path there. Examples are the certificates, the paths on an SFTP server and the paths in a pod. In HTTP, SQL and OpenSearch, the CA certificate, the client certificate and the client key can be a `testdata://` or an `artifact://` path.

When 'File Path' of HTTP is empty, WAVE picks the name and the place of the download. When you set it, the download replaces a file that is already there.

::: design
**REQ-3.4.3.2**

**Discoverability**: Every file-taking setting offers a picker over the test's files and the session's artifacts (see [Values in a Block](../05-workbench/06-values-in-a-block.md)), so a reference is chosen rather than typed, and every file row in the Test Data sheet and on the artifact surfaces offers its reference for copying, so a path seen in one place can be pasted where a block reads it.
:::

## Where a relative path starts

::: basics
A path such as `out.txt` starts at the home folder of the account that runs the Block. On your WAVE host, that is the account that WAVE runs as.

::: details
A relative path, such as `out.txt` or `data/out.txt`, starts at the home folder of the account that runs the Block:

- On the WAVE host, that is the account that WAVE runs as.
- On a remote host inside Remote Execution, that is the SSH user.

This table shows where the path starts for each kind of setting:

| Setting | A relative path starts at |
|---|---|
| Files of File I/O, Excel, HTTP, Netcat, K8s Copy, SFTP and SQL, and a local Helm chart | The home folder |
| The CA certificate, client certificate and client key of HTTP, SQL and OpenSearch | The home folder |
| 'Working Directory' of Shell Script, Shell Exec and Python | The home folder |
| 'Script File', 'Shell' and 'Interpreter' of those Blocks | The 'Working Directory', or the temp folder when 'Working Directory' is empty |
| 'Private Key' of SSH Session Open | The home folder of the account that WAVE runs as |
| 'Helm Path' of the Helm Blocks | The home folder. The system looks up a name without a folder on its `PATH`. |

You can write the home folder as `~`. So `~/out.txt` and `out.txt` name the same file. In 'Script File', 'Shell' and 'Interpreter', a path with `~` starts at the home folder too, and not at the 'Working Directory'.

WAVE reads `~` in this way only at the start of a path, alone or before a slash. It takes `~name/x` and `a/~/b` as you wrote them.

::: design
**REQ-3.4.3.12** Relative paths start at the home folder

Every relative path a block takes starts at the home folder of the account the block runs as, or at the block's Working Directory where its design says so; nothing starts at the folder WAVE was started from. On the WAVE host that is the home folder of the account WAVE runs under; on a remote host inside a Remote Execution body it is the SSH user's home folder.

| Path | A relative value starts at |
|------|----------------------------|
| File I/O and Excel files, HTTP file bodies and multipart file parts, Netcat payload files, K8s Copy's path outside the pod, SFTP's WAVE side, SQL script files, Load table sources and SQLite databases, a Helm local chart | the home folder |
| The CA, client certificate and client key rows of the HTTP, SQL and OpenSearch blocks | the home folder |
| Working Directory on Shell Script, Shell Exec and Python | the home folder |
| Script File, Shell and Interpreter on those blocks | the Working Directory (SHRUN-3, SHRUN-10, PYRUN-3) |
| SSH Session Open's Private Key | the home folder of the account WAVE runs under |
| Helm Path on every Helm block | the home folder of the account the block runs as; a bare name is looked up on the PATH (HELM-1) |

Each path row's help says where a relative value starts. Rows that take certificate text rather than a path, K8s Connect's CA and Helm's repository CA, have no base. helm itself runs inside its per-call folder, so even a chart name helm would treat as a path never resolves against the folder WAVE was started from (REQ-3.5.3.6).

**The Home Folder as `~`**: A path that is exactly `~` or starts with `~/` names the home folder a relative path starts at, in every row of the table above: on the WAVE host the home folder of the account WAVE runs under, on a remote host inside a Remote Execution body the SSH user's home folder. `~/out.txt` and `out.txt` therefore name the same file. On Script File, Shell and Interpreter, where a relative value starts at the Working Directory, a `~` path still means the home folder and never the Working Directory. Only a leading `~` alone or followed by a slash counts: `~name/x` and a `~` later in the path, such as `a/~/b`, are taken as written. The rule is stated in the recipe guide served over MCP and on the File I/O in-app page; a path row's own help does not repeat it.
:::

## When there is no home folder

::: details
The account that WAVE runs as can have no home folder. Either the system names none, or the folder does not exist. A Block on the WAVE host then fails when its path is relative or starts with `~`. It fails before it reads or writes anything.

A relative 'Script File', 'Shell' or 'Interpreter' still works, because it does not start at the home folder.

You find this message in the Console, in the result of the Block and in the failure report that an AI assistant reads:

`A relative path needs a home folder, and the user WAVE runs as has none: {path}. Use an absolute path, artifact:// or testdata://.`

`{path}` is the path as you typed it. To fix it, use one of the three kinds of path that the message names.

This rule is for the paths in Blocks. It does not cover paths in WAVE's own settings, such as the folder of the periodic backup.

::: design
**REQ-3.4.3.12**

**When There Is No Home Folder**: On the WAVE host, a path that needs the home folder fails when the account WAVE runs as has none: no home folder is named for the account, or the named folder does not exist. A path needs it when it is relative or starts with `~`; a relative Script File, Shell or Interpreter starts at the Working Directory, or at the temp folder when the Working Directory is empty (REQ-3.4.3.11), so it does not need it, while a `~` one does. The check comes before the block reads or writes anything, and it covers every block path on the WAVE host, the TLS rows, Helm Path and SSH Session Open's Private Key included, so no path falls back to the folder WAVE was started from. The block fails, and the message shows in the run console, in the block's result and in the MCP failure report:

`A relative path needs a home folder, and the user WAVE runs as has none: {path}. Use an absolute path, artifact:// or testdata://.`

`{path}` is the value as typed. The rule covers block paths only: paths that WAVE's own settings and tools take, such as the periodic backup's save directory, are not block paths.
:::

::: design
## Design decisions

| ID | Decision |
|----|----------|
| TDATA-1 | Test data belongs to exactly one test. It lives in a per-test folder in a storage zone beside the artifacts, created on the first upload, removed when the test is deleted, copied when the test is cloned, carried by test export and import (a test with files exports as an archive holding the document and the files, and import accepts that archive as well as the bare document) and by backup and restore inside the existing tests entity. A block references a file as `testdata://folder/name`, relative to the running test's own folder; a suite or regression child resolves against its own test's folder; a Function run without a test has no test data. There is no shared library, no configured root and no page |
| TDATA-2 | Test data is read-only to blocks, in three layers: a write, move or delete whose target is `testdata://` or whose resolved path lies anywhere inside the test data zone - any test's folder, not only the running test's - is refused however it was addressed (File I/O, Excel, K8s Copy, SFTP Download, HTTP download alike); files are stored without write permission and only WAVE's own upload, rename, delete, folder creation, clone, restore and reset lift it; and while any execution of the test is in progress (alone or inside a suite or regression, tracked or in the workbench) upload, rename, delete and folder creation are refused with a message naming the test. A Shell Script or Shell Exec process that writes into test data is refused by the same file permissions and fails with the operating system's "Permission denied" |
| TDATA-3 | A "Test Data" chip with a folder icon sits on the canvas breadcrumb bar left of the Artifacts chip, the same size, with no count badge and the same visibility gating; it opens the Test Data sheet. A Function opened on its own has no chip, since it has no test data (TDATA-1); a Function opened from inside a Test keeps it |
| TDATA-4 | The Test Data sheet is a floating sheet of the DraggableSheet family, 480 px wide: header with a folder icon, the title "Test Data", Upload and New folder as small text buttons, then Refresh and Close icon buttons; a filter row ("Filter files…" and "N files - size"); the tree directly under it with no section headers - folders collapse and show their aggregate size, file rows show the type tile, a mono name and the size; every row carries Copy path, Download and a kebab; a footer note. Upload and New folder act on the selected folder, or the root when none is selected; files dropped on the tree upload to the root, dropped on a folder row upload into it |
| TDATA-5 | Row actions: the kebab of a file and of a folder offers Rename and Delete; Delete asks a simple confirmation; an upload over an existing name asks Replace or Cancel; New folder and Rename share one Name field; a refusal because the test is running shows the server's message inline. Artifact rows offer Download, Delete and Copy path |
| TDATA-6 | Empty state: "No test data yet" over "Upload the files this test reads. Reference them as testdata:// paths where a block reads a file." with an "Upload files" button. The footer reads "Reference a file as testdata://folder/name. Blocks read test data; they never change it." An unsaved new test shows "Save the test first to add files." with Upload and New folder disabled |
| TDATA-7 | Copy path is an inline copy button placed before Download on every file row and folder row in the Artifacts drill, the Session Artifacts sheet and Test Data. It copies `artifact://path` or `testdata://path`, swaps to a check icon for two seconds with a screen-reader announcement, and never toasts, matching the app's copy idiom |
| TDATA-8 | A parameter descriptor marks a value as a file reference in one of four modes fixed per field: file, file-or-folder, folder, save-as. The row gains a Browse icon button between the value field and the expression toggle, hidden in expression mode and on read-only canvases. Inside a Remote Execution body Browse is hidden only for a block that runs on the execution host; a block that runs on WAVE inside a body (the L badge) keeps it, because its paths are WAVE paths. Browse opens one floating picker sheet of the config sheet's sub-editor family (the value editor and cipher picker shell, 520 px), whose primary button reads Select in every mode: file is titled "Choose a file" and selects files; file-or-folder is titled "Choose a file or folder" and selects whichever of the two is picked; folder is titled "Choose a folder" and shows files muted, selecting folders; save-as is titled "Save as" and lists the session's artifacts only under the hint "Folders and files in this session's artifacts" |
| TDATA-9 | Picker body: tabs Test Data and Artifacts (save-as has no Test Data tab; a field marked artifacts-only drops it too); the Test Data tab lists this test's files with a filter and Upload; single click selects, double click chooses, Enter confirms; save-as has a Name field under the tree - picking a folder keeps the Name, picking a file takes its name, and for Copy and Move the Name is preset to the source's file or folder name; every mode ends with a Reference line showing the exact value that will be written - the scheme of the tab in front, fixed (`testdata://` on Test Data, `artifact://` on Artifacts, the only tab of save-as and of an artifacts-only field), then the path under it, which can be typed - and Cancel; each tab keeps its own path, the picker opens on the tab of the scheme the field holds, a field value under neither scheme opens with an empty path and stays until Select, and a path outside both schemes is typed in the field itself, not through Browse. The Artifacts tab states that a block reads only what an earlier block in the same run wrote; its empty state reads "Files this session wrote appear here. Type a path an earlier block writes." |
| TDATA-10 | Fields with Browse: File I/O Read Path (file); Write Path, Copy and Move Destination, Create folder Path (save-as); Copy Source, Delete Path, Stats Path (file-or-folder); Move Source (file-or-folder, artifacts only); List Path (folder); HTTP File Source and multipart file parts (file) and File Path, the download target, with no separate file-name setting (save-as; empty keeps the automatic name and location, an explicit path replaces an existing file, an automatic name keeps its numbered suffix); Excel Workbook on Read (file) and on Write (save-as); K8s Copy's path outside the pod, Source when To Pod (file-or-folder) and Target when From Pod (save-as); Helm Install and Upgrade Chart (file-or-folder; a WAVE-side file or folder is resolved before helm is invoked when the block runs on WAVE, and helm's single-argument model of name, path or OCI reference is kept); Shell Script's Script File (file); Python Script File (file); Netcat File (file); SFTP Upload Source (file-or-folder) and Download Destination (save-as); SQL File, the File of SQLite and the Table of SQL Load table (file); Shell Script, Shell Exec and Python Working Directory (folder). Not Browse: SSH Script working directory, SFTP server-side paths, pod-side paths, certificates and keys (the CA Certificate, Client Certificate and Client Key rows of the HTTP, SQL and OpenSearch blocks still take a typed `testdata://` or `artifact://` reference, REQ-4.5.16), K8s Apply manifest, CSV and Excel schema source |
| TDATA-11 | File-type tiles cover spreadsheet (csv, xlsx, xlsm, xls), code (xml, yaml, yml, py, sh, js, ts), text (txt, log, md), image (png, jpg, jpeg, gif, svg) and archive (zip, tar, gz, tgz) in addition to json, html and the error summary; anything else is the document tile |
| TDATA-12 | The MCP surface lists a test's files, writes a file (text or base64), creates a folder, renames and deletes through the same service with the same messages and the same running-test refusal; recipe validation, creation and amendment warn when a `testdata://` literal names no file in the target test (creation warns for every literal, since files come after the test); the recipe guide documents the file forms with a worked example |
| TDATA-13 | Changing a test's files requires holding that test in the workbench, the same rule that governs the canvas and the variable manager. A session that follows the holder reads the files and cannot change them: it keeps Copy path and Download, loses Upload, New folder, drag and drop and the row menu, and carries a line saying only the session holding the test can change its files |
| TDATA-14 | An upload belongs to the test rather than to the tab that started it, so every session watching sees the same rows live: the files on their way in, and the files that did not land. A cancellation is disposable - it leaves an amber row for the sessions watching when it happens, never returns after the sheet is closed, and is never reported to a session that was not there. Anything else that stops a file landing leaves a notice that is kept with the test until it is dismissed or the same file lands. The close and switch warnings, and the Tests page notice that a test is running when New Test or another test is opened, name the uploads that are still going, from the same live count the Workbench shows |
| TDATA-15 | A take-over never stops an upload already in flight - the bytes exist only in the tab that started it, so nothing that cannot be redone is thrown away. A session that has lost the test may not start another upload. An upload is stopped by the session holding the test or by the one that started it; everyone else watches |
| TDATA-16 | The Test Data chip carries the state of the test's files: a spinner while anything is on its way in, a red exclamation mark inside the spinner when at least one upload did not finish, and the exclamation mark alone once the uploads are over, until the notice is cleared |
| TDATA-17 | A file that did not land offers the way back that the session can actually take. The tab that still holds the bytes offers to send them again, to the same folder under the same name, and that retry may displace its own abandoned attempt rather than refuse itself. Where the bytes are gone - after a refresh, a reopen, or in another session - the row asks for the file instead, keeping the destination and the expected name, and a file offered under a different name is reported on the row rather than uploaded silently |
| TDATA-18 | An upload ends because it finished, because somebody stopped it, or because the connection dropped. There is no stall timeout: a silent network loss cannot be told apart from a slow upload, the holder can always stop it, and an upload whose network returns carries on. Half-written bytes stop holding their name five minutes after nothing more arrives, and only the notice outlives them |
| TDATA-19 | Every change to a test's files lifts the folder's write bit under a count shared by all of them, so two changes to one folder never restore it under each other and a file being written is never locked out midway |
:::
