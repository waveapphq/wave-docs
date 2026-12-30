# SFTP

::: basics
SFTP moves files between the WAVE host, the machine that WAVE runs on, and a remote host that WAVE reaches over SSH. It can also list, check, move and delete files on the remote host.

Use it when the system that you test reads and writes files there.

::: details
SFTP uploads and downloads files between the WAVE host, the machine that WAVE runs on, and a remote host that WAVE reaches over SSH. It also lists, checks, moves and deletes files on the remote host, and creates folders there. You find the Block in the 'Remote' category of the Tools Palette.

Use it when the system that you test takes its input and leaves its output as files on a remote host.

A typical Test does this:

1. Upload an input file from [Test Data](../../guide/11-results/04-test-data.md) under a temporary name.
2. Move the file to the name that the system watches for. The system then never starts on a half-written file.
3. Wait for the output file, with a Stats operation inside a [Wait Until](../02-controls/08-wait-until.md), until 'Exists' is true.
4. Download the output file.
5. Check it with [File I/O](../06-system/03-file-io.md) or [CSV](../09-data/01-csv.md).
6. Delete the files that the Test left on the remote host.

SFTP does not read or write the text of a file. File I/O does that, before the upload or after the download.

::: design
**REQ-3.4.1.8** SFTP file transfers

The SFTP block moves files between WAVE and a server WAVE reaches over SSH, and manages files on that server: it uploads, downloads, lists, inspects, deletes, moves and creates folders, over a file-transfer channel on an SSH session the test already holds. It is the block a test uses when the system under test takes its input and leaves its output as files on a remote machine.

**Purpose and Test Scenarios**: A file-driven system is tested the way its operators feed it. A typical test uploads an input file from its Test Data under a temporary name, moves it to the name the system watches for, so processing never starts on a half-written file, then waits for the output file with a Stats inside a Wait Until until Exists turns true, downloads the output into the run's files and checks it with File I/O or the CSV block, and finally deletes what it left on the server. The block transfers and manages files; reading or writing a file's text is File I/O's job, on the downloaded file or on the file before it is uploaded (SFTP-2).
:::

## Connect to the remote host

::: basics
Open an SSH session with SSH Session Open first, and give that session to SFTP. SFTP has no login of its own.

::: details
'Session ID' is required. It takes the session that an [SSH Session Open](01-ssh-sessions.md) opened. The login, the host key check, the jump hosts and keep-alive all come from that session. SFTP has no other setting for the connection, and it holds no password or key.

The Block fails when 'Session ID' points at [empty text](01-ssh-sessions.md#lost-connections-and-errors), and it sends nothing.

Some remote hosts need more than one step to reach:

| Where the remote host is | What to do |
|---|---|
| Behind other hosts | Open a session to each host in turn, each [through the one before it](01-ssh-sessions.md#go-through-a-jump-host). Give the last session to SFTP. The files pass through the hosts in between without landing on them. |
| Behind an [SSH tunnel](02-ssh-tunnels.md) | Open a session on the local port of the tunnel, and give it to SFTP. When the session checks the host key, WAVE uses the name of the far host behind the tunnel. |

To move a file between two of these hosts, download it with one session and upload it with the other. No host gets the login of another host.

The Block always runs on the WAVE host, because the session is there. Inside a [Remote Execution](04-remote-execution.md), it shows the badge `L`. References to Test Data and artifacts work there too.

::: design
**REQ-3.4.1.8**

**Session Model and Multi-Hop**: The block has no connection rows. Its Session ID row names an SSH session that SSH Session Open opened, and the block opens a file-transfer channel on that session's live connection, the same way SSH Session Exec and SSH Tunnel Open ride a session. Login, host-key checking, jump hosts and keepalive therefore all come from the session, and the block adds none of its own: host keys are checked against WAVE's trusted SSH hosts list, and the login uses only what SSH Session Open names (REQ-4.5.14, REQ-4.5.15). A server reachable only through other hosts is reached by opening the session through them with Parent Session; every hop is a session WAVE holds, so a transfer always runs between WAVE and the server of the session it names. In a chain A (WAVE) > B > C > D, a transfer on the session to D goes from A to D directly, carried through B and C without landing on them. Moving a file between two hops is a Download on one session followed by an Upload on the other, and no hop ever receives another hop's credentials. There is no SFTP profile type: the SSH profile bound on SSH Session Open carries the connection (SFTP-1). A Session ID that resolves to empty text fails the block before anything is sent, with the sentence every SSH block gives for it, `Parameter 'session_id' is set but what it points at is empty: check it names the variable an SSH Session Open block assigns its 'session_id' output to, and that Session Open ran before this block` (REQ-3.4.1.3).

**Where the Block Runs**: The block always runs on WAVE, because the session it rides lives on WAVE. Inside a Remote Execution body it carries the L badge and still runs on WAVE, as every block that is not remotable does there, so its Test Data and artifact references keep resolving on WAVE. A server behind a jump chain is reached through the session opened along the chain, and a server behind an SSH Tunnel through a session opened on the tunnel's Local Port, whose host key is checked and recorded under the tunnel's far host (SSH-8). In both cases the block itself needs nothing beyond the session.

**Secrets**: The block holds no credentials. The login, the password, the private key and its passphrase belong to SSH Session Open and its SSH profile, which seal and mask them on every outbound surface; nothing the block does can reveal them, and no hop in a chain ever receives another hop's credentials.
:::

## Choose an operation

::: basics
Pick what the Block does in 'Operation': upload, download, list, check, delete, move, or create a folder. The window then shows only the settings of that operation.

::: details
'Session ID' and 'Operation' come first, and both are there for every operation. You pick 'Operation' from a list, so it takes no expression. These are the settings:

| Setting | What it does | Default |
|---|---|---|
| Operation | Picks what the Block does. | 'Upload' |
| Source, Destination | [Where the file is, and where it goes](#paths-and-wildcards). | - |
| Path | The file or folder on the remote host to work on. | - |
| If the file exists | Decides what happens when [the destination is taken](#copy-move-and-delete). | 'Replace it' |
| Include subfolders | Lists the entries inside subfolders too. | Off |
| Ignore missing | Lets a Delete pass when the path is not there or the wildcard matches nothing. With it off, the Block fails. | Off |

'Advanced' holds the [time limit and the limits of a download](#limits). 'Failure Handling' decides what happens [when the Block fails](#when-the-block-fails). The [secret](../../guide/07-secrets/01-masking-and-reveal.md) settings are the same as in every Block.

The next table shows the settings and the outputs of each operation. In the table and in the Block's window, 'server' means the remote host. 'WAVE side' means the WAVE host.

::: design
**REQ-3.4.1.8**

**Operations and Rows**: One Operation row, with no expression toggle and Upload by default, picks one of seven operations named as the File I/O block names them, and each operation shows only its own rows (SFTP-2):

::: details design
| Operation | Rows | Outputs besides Success |
|-----------|------|---------|
| Upload | Source (a file or folder on the WAVE side, with Browse), Destination (on the server), If the file exists | Summary |
| Download | Source (on the server), Destination (on the WAVE side, with Browse, may be left empty), If the file exists; Advanced adds Max size (MiB) and Max files | Summary |
| List | Path, Include subfolders | Entries, Count |
| Stats | Path | Exists, Type, Size, Modified |
| Delete | Path, Ignore missing | - |
| Move | Source, Destination, If the file exists | - |
| Create folder | Path | - |

::: design
Session ID, required, and Operation open the sheet on every operation. Advanced holds Timeout, 300 seconds by default, on every operation, and Failure Handling and Secrets work as on every block. If the file exists offers Replace it, the default, or Fail the block; Include subfolders and Ignore missing start off.
:::

## Paths and wildcards

::: basics
For a path on the WAVE host, click 'Browse' to pick a file or folder. For a path on the remote host, type it. Use `*` to take several files at once.

::: details
| Path | Where it is | What you can give |
|---|---|---|
| Source of an Upload | WAVE host | A file or folder. Click 'Browse' to pick it from Test Data or the files of the run. You can also type a Test Data reference, an artifact reference, or an absolute or [relative path](../../guide/11-results/04-test-data.md#where-a-relative-path-starts). |
| Destination of a Download | WAVE host | A place to save to. Click 'Browse' to pick it in the files of the run, or type it. Leave it empty to save in the files of the run, under the name of the source. |
| All other paths | Remote host | Plain text, with no 'Browse'. |

The files of the run are its [artifacts](../../guide/11-results/03-artifacts.md). SFTP never writes to Test Data.

The paths of Upload, Download, List and Delete take the wildcards `*`, `?` and `[...]`. When nothing matches, the result depends on the operation:

| Operation | When nothing matches |
|---|---|
| Upload, Download | The Block fails, and the message names the pattern. |
| Delete | 'Ignore missing' decides if the Block fails or passes. |
| List | The Block passes with no entries and a 'Count' of 0. |

So a [Wait Until](../02-controls/08-wait-until.md) can wait for a file with a List as well as with a Stats.

A wildcard matches a name that starts with a dot only when the pattern starts with a dot too. When 'Path' is a folder, List leaves out symbolic links, and folders whose names start with a dot.

::: design
**REQ-3.4.1.8**

**Paths, Browse and Wildcards**: The WAVE side of a transfer is a file-taking row like any other. Upload's Source is a file or folder picked with Browse, over the test's Test Data and the run's files, or typed as a Test Data reference, an artifact reference, or an absolute or relative path. Download's Destination is a save-as target on the WAVE side, picked with Browse over the run's files or typed; left empty, the download lands in the run's files under the source's own name. The server side is plain text with no Browse: Upload's Destination, Download's Source and every path of the other operations are paths on the server. The block never writes Test Data (SFTP-4). The paths of Upload, Download, List and Delete accept the sftp wildcards `*`, `?` and `[...]`, and there is no separate pattern row. When nothing matches, Upload and Download fail with a message naming the pattern, Delete follows Ignore missing, and List returns no entries and a Count of 0, so a Wait Until around a List can poll for a file's arrival as well as a Stats can. A wildcard matches a name that starts with a dot only when the pattern starts with a dot, and List, at one level or with Include subfolders, leaves out symbolic links and folders whose names start with a dot (SFTP-3).
:::

## File names that are not UTF-8

::: details
A remote host can hold a file whose name is not valid UTF-8, such as a name in Latin-1. The Block shows it in the form that [every Block uses](../../guide/14-settings/05-wave-and-its-host.md#file-names-that-are-not-utf-8), such as `caf\xe9.txt`. You see this form in 'Entries', in 'Summary' and in every path that the Block reports.

You can use a name in this form in a later Block. It works in the 'Source' of Download and Move, in the 'Destination' of Move, and in every 'Path'. Upload reads its paths as you typed them.

A path on the remote host with a character that UTF-8 cannot write fails the Block before it sends anything. The message names the setting and the place of the character: `Path has a character at line 1, column 5 that cannot be encoded as UTF-8, so nothing was sent to the remote host: remove or replace it`.

::: design
**REQ-3.4.1.8**

**File Names That Are Not UTF-8**: A server may hold a file whose name is not valid UTF-8, such as a name written in Latin-1. Each byte of such a name that is not UTF-8 shows as `\xNN`, a backslash, `x` and two lowercase hex digits, the form `ls -b` prints, so `caf` followed by the byte E9 and `.txt` reads `caf\xe9.txt`; a name that is valid UTF-8, international letters included, shows unchanged, so `café.txt` stays `café.txt`. The form is the same on every server and needs no setting. It holds in Entries, in Summary and in every path the block reports, and List, a folder Download and every wildcard match keep going over such a name instead of failing on it. The way back is the same rule: in Download's and Move's Source, Move's Destination and the Path of List, Stats, Delete and Create folder, `\x` followed by two hex digits from 80 to ff, in either case, reads as that one byte, so a name the block listed works as it is in the next block; any other backslash stays as typed. Upload reads its rows as typed. A server-side path that holds a character UTF-8 cannot write is refused before anything is sent, with the sentence SSH Session Exec gives for such a command: `<Label> has a character at line 1, column <n> that cannot be encoded as UTF-8, so nothing was sent to the remote host: remove or replace it`, naming Source, Destination or Path (REQ-4.6.9). The help of each of those rows says: `A name byte that is not UTF-8 shows as \xNN, and \xNN here reads back as that byte.`
:::

## Copy, move and delete

::: basics
Upload and Download copy files, and Move renames them on the remote host. Each takes a whole folder too. When a file with the same name is already there, SFTP replaces it, or fails if you choose that. Delete removes a file, or a folder with everything in it.

::: details
Upload, Download and Move read the destination in the same way:

- An existing folder, or a path that ends with `/`, receives the files under their own names.
- Any other path is the new name. This works only when exactly one file or folder matches the source.

A folder goes with everything inside it. An Upload or a Download leaves out the symbolic links in the folder, and the run log names each one. WAVE creates the folders that are missing on the receiving side.

'If the file exists' decides what happens when the destination is taken:

| Operation | 'Replace it' | 'Fail the block' |
|---|---|---|
| Upload, Download | Overwrites each file that is already there. | Stops before it writes anything. |
| Move | Removes the file or the whole folder that has the target name. The source takes its place. | Stops when anything has the target name. |

An Upload or a Download merges a folder into a folder of the same name. Whatever you choose, it never puts a file in the place of a folder, or a folder in the place of a file. A Move never merges folders.

Delete removes a file or a whole folder tree. Create folder makes the folder and all missing folders above it. It passes when the folder is already there, and fails when a file has that name.

SFTP refuses these before it removes anything:

- A Delete or a Move of the home folder of the account, a folder above it, or the root of the remote host. Examples are an empty path, `.`, `..`, `~` and `/`. A wildcard such as `*` is allowed.
- A Move whose target is the source itself, or a folder that holds the source.

::: design
**REQ-3.4.1.8**

**Transfer Rules**: A destination that is an existing folder, or that ends with `/`, receives the files under their own names; any other destination is the new name, and it is valid only when exactly one file matches. A folder is transferred with everything inside it, and folders missing on the receiving side are created. If the file exists decides what happens when the destination is taken. Upload and Download copy: a folder merges into a folder of the same name, and for each file already there Replace it overwrites it while Fail the block stops before anything is written; a file never lands on a folder, nor a folder on a file, whatever the choice. Move renames: Replace it removes whatever already holds the target name, a file or a whole folder tree, and the source takes its place, so folders are never merged; Fail the block stops when anything holds that name. A Move whose target is the source itself or a folder holding it is refused before anything is removed, and Move refuses a Source that names the account's home, a folder above it or the server root, like Delete. Delete removes a file or a whole folder tree; with Ignore missing off, a path that is not there fails the block, and with it on, the block passes. A path that names the account's home, a folder above it or the server root (for example empty, `.`, `..`, `~` or `/`) is refused before anything is deleted; a wildcard such as `*` is allowed. Create folder creates the folder together with any missing parent folders (SFTP-5).

Create folder passes when the folder is already there, and fails when a file has that name.
:::

## Limits

::: basics
The Block can run for 300 seconds. A download also has a limit for its size and its number of files. You can change all three.

::: details
These limits are under 'Advanced':

| Setting | What it limits | Default |
|---|---|---|
| Timeout | The time of the whole Block, with every file of a folder. It is there for every operation, and must be at least 1 second. | 300 seconds |
| Max size (MiB) | The total size of a download. `0` means no limit. | 1024 |
| Max files | The number of files in a download. `0` means no limit. | 10,000 |

WAVE checks 'Timeout' in the Block's window and again when the Block runs.

Before a download writes anything, WAVE adds up the size and the number of the files that match. When the match is over a limit, the Block fails, and the message names the limit.

::: design
**REQ-3.4.1.8**

**Limits**: A download is bounded so that a runaway match on the server cannot fill the WAVE host's disk. Advanced carries Max size (MiB), 1024 by default, and Max files, 10,000 by default, shown for Download only; 0 means no limit. The block works out the total size and file count of the match before it writes anything, and refuses a match over either limit with a message naming the limit. The Advanced group's footer reads "Limits for this block" (SFTP-6).

**Timeout, Stop and Failure Handling**: Timeout bounds the whole block, every file of a folder transfer included; its bounds are declared once and enforced both in the form and when the block runs. Timeout and Stop end the transfer at once, with the partial-file rule above. On error is Fail the block, the default, or Record and continue: Success is always an output, and Error and Reason appear under Record and continue, as on every block with Failure Handling (SFTP-8).

Timeout must be at least 1 second.
:::

## When the Block fails

::: basics
When a transfer fails or stops, WAVE removes the half-written file if it can. With 'On error', you choose if the Test goes on after a failure.

::: details
When the time runs out, or when you stop the run, the transfer ends at once. WAVE cleans up after a transfer that fails, times out or stops:

- A download has a temporary name until it is complete. Then it gets its real name. WAVE removes a partial download from the WAVE host.
- WAVE removes a partial upload from the remote host. When the SSH connection breaks during the upload, the partial file can stay there.

Files of a folder that were already complete stay where they are.

A folder download fails when the name of an entry could reach outside the destination folder. When 'If the file exists' stops the Block, the message names the path and the setting to change.

'On error' has two choices:

- 'Fail the block': The Block fails. This is the default.
- 'Record and continue': The Test goes on. The outputs 'Success', 'Error' and 'Reason' tell what happened. 'Summary' lists the files that were complete before the failure.

'Reason' holds one of these:

::: design
**REQ-3.4.1.8**

**Safety and Partial Files**: A folder download walks the server tree itself rather than trusting names the server hands back: symbolic links are skipped, and an entry name that could reach outside the destination folder fails the block. An entry whose name is not UTF-8 is transferred like any other, and the folder lands whole. A failed, timed-out or stopped transfer leaves no partial file behind: a download lands under a temporary name and takes its real name only when it is complete, and a partial upload is removed from the server. Collisions are checked before the block acts, so a refusal names the path and the setting that would change the outcome rather than repeating the server's generic failure (SFTP-7).

When the SSH connection breaks during an upload, WAVE cannot reach the remote host to remove the partial file, so the file can stay there.

When a transfer of several files fails, the files that were already complete stay, and Summary lists them under Record and continue. An upload of a folder skips symbolic links as a download does, and the run log names each link that was skipped.

Under Record and continue, Reason holds one of these:

::: details design
| Reason | What happened |
|---|---|
| `SessionClosed` | The SSH session is not open. |
| `ConnectionLost` | The SSH connection broke during the work. |
| `SftpUnavailable` | The remote host does not offer SFTP. |
| `NotFound` | The source is not there, or a Delete finds nothing to delete. |
| `NoMatch` | Nothing matches the wildcard of an Upload or a Download. |
| `Exists` | Something has the target name, and 'If the file exists' is 'Fail the block'. |
| `Conflict` | A file would take the place of a folder, or a folder that of a file. Or a Move has itself, or a folder that holds it, as its target. |
| `NotAFolder` | Several files match, and the destination is not a folder. Or a file has the name of the folder to create. |
| `Refused` | A Delete or a Move names the home folder or a folder above it. |
| `ReadOnly` | The destination of a Download is in Test Data. |
| `PermissionDenied` | The account has no right to the path, on the remote host or on the WAVE host. |
| `TooManyFiles`, `TooLarge` | The download is over 'Max files' or 'Max size (MiB)'. |
| `UnsafeEntry` | The name of an entry could reach outside the destination folder. |
| `Timeout` | The Block ran longer than 'Timeout'. |
| `ServerFailure` | The remote host refused the work for another reason. |
| `LocalFailure` | WAVE could not read or write a file on the WAVE host. |
:::

## Outputs and Console

::: basics
Upload and Download list the files that they copied. A List gives a table of the files that it found, and Stats tells if a file is there.

::: details
Every operation gives 'Success'. With 'On error' set to 'Record and continue', you also get 'Error' and 'Reason'. The other outputs depend on the operation:

| Output | Operation | What it holds |
|---|---|---|
| Summary | Upload, Download | A table with one row for each file: its source, its destination and its size. |
| Entries | List | A table with the name, path, type, modified time and size of each entry. |
| Count | List | The number of entries. |
| Exists | Stats | True when the path is there, and false when it is not. |
| Type | Stats | `file` or `folder`. |
| Size | Stats | The size in bytes. It is 0 for a folder. |
| Modified | Stats | The time of the last change, in ISO-8601 and UTC. |

For a path that is not there, Stats does not fail. 'Type' and 'Modified' are then empty, and 'Size' is 0.

A downloaded file keeps the original bytes of its name on the WAVE host, also when the name is not UTF-8.

The [Console](../../guide/09-run-and-debug/07-console.md) shows one line that sums up the operation. It also shows the name, path and size of each file that the Block saves in the files of the run. It never shows what is in a file.

::: design
**REQ-3.4.1.8**

**Outputs and Console**: Upload and Download give Summary, a table with one row per file transferred, carrying its source, its destination and its size. List gives Entries, a table with the name, path, type, modified time and size of each entry, and Count; with Include subfolders on, the listing walks into subfolders. Stats gives Exists, Type, Size in bytes and Modified in ISO-8601 UTC; a missing path is not a failure and gives Exists false, an empty Type and a Size of 0, which is what lets a Wait Until poll on it. Delete, Move and Create folder give only Success. A name that is not UTF-8 shows in Summary and Entries in its `\xNN` form, while a downloaded file lands on WAVE under its original bytes, so other tools on the WAVE host see its real name. The run console shows one summary line per operation, and every file written into the run's files is logged with its name, path and size; file contents never appear in the console (SFTP-9).

Type reads `file` or `folder`, and Size is 0 for a folder. For a missing path, Modified is empty too.
:::

::: design
## Palette and recipes

**REQ-3.4.1.8**

**Palette and Catalog**: SFTP belongs to the Remote category everywhere, together with the six SSH blocks and Remote Execution: it sits in the palette's Remote section beside the SSH blocks, and the block catalog the assistant reads lists it under Remote. It keeps its existing FolderSync glyph and carries the cyan Remote category color like the rest of the section (SFTP-10, REMICON-1).

**Recipe Surface**: The block is catalog-driven like every block: a recipe step names it and provides its rows, which are validated against the block's own declared rows (REQ-5.2.7.3), so the block is expressible in recipes with no format change. Its WAVE-side file rows, Upload's Source and Download's Destination, follow the recipe file rules: a Test Data reference, an artifact reference or a plain path, with both schemes kept inside a Remote Execution body because the block runs on WAVE there. Server-side paths are plain text.

## Design decisions

**REQ-3.4.1.8**

**Design System Reference**: UI components follow the Design System. Design decisions: SFTP-1 through SFTP-10. The K8s Copy sheet's From Pod limit rows match the SFTP download limits (K8SEXEC-10). Related decisions: SSH-7 for the private keys a session opens with, and SSH-8 for sessions opened through a tunnel.

| ID | Decision |
|----|----------|
| SFTP-1 | The SFTP block has no connection rows. It names an SSH session that SSH Session Open opened (Session ID) and opens a file-transfer channel on it, so login, host-key checking, jump hosts and keepalive all come from the session. A server reachable only through other hosts is reached by opening the session through them; every hop is a session WAVE holds, so a transfer always runs between WAVE and that session's server (in A(WAVE) > B > C > D, a transfer on the session to D goes from A to D directly). Moving a file between two hops is a Download from one session and an Upload to the other; no hop ever receives another hop's credentials. The block always runs on WAVE, including inside a Remote Execution body. There is no `sftp` profile type: the `ssh` profile on SSH Session Open carries the connection |
| SFTP-2 | One Operation row, with no expression toggle and Upload by default, picks one of seven operations named as the File I/O block names them: Upload, Download, List, Stats, Delete, Move, Create folder. Reading or writing a file's text is File I/O's job, on the downloaded file or on the file before it is uploaded |
| SFTP-3 | The paths of Upload, Download, List and Delete accept the sftp wildcards `*`, `?` and `[...]`; there is no separate pattern row. When nothing matches, Upload and Download fail naming the pattern, Delete follows Ignore missing, and List returns no entries and a Count of 0, so a Wait Until can poll for a file's arrival. A wildcard matches a name that starts with a dot only when the pattern starts with a dot, and List, at one level or with Include subfolders, leaves out symbolic links and folders whose names start with a dot |
| SFTP-4 | Upload's Source is a file or folder on the WAVE side, picked with Browse (Test Data or the run's files) or typed (a Test Data reference, an artifact reference, an absolute or a relative path). Download's Destination is a save-as target on the WAVE side, picked with Browse (the run's files) or typed; left empty, the download lands in the run's files under the source's own name. Server-side paths (Upload's Destination, Download's Source and every path of the other operations) are plain text with no Browse. Test Data is never written |
| SFTP-5 | A destination that is an existing folder, or ends with `/`, receives the files under their own names; any other destination is the new name and is valid only when one file matches. A folder is transferred with everything inside it, and missing folders on the receiving side are created. If the file exists offers Replace it (default) or Fail the block. Upload and Download copy: a folder merges into a folder of the same name, and for each file already there Replace it overwrites it while Fail the block stops before anything is written; a file never lands on a folder, nor a folder on a file, whatever the choice. Move renames: Replace it removes whatever already holds the target name, a file or a whole folder tree, and the source takes its place, so folders are never merged; Fail the block stops when anything holds that name. A Move whose target is the source itself or a folder holding it is refused before anything is removed, and Move refuses a Source that names the account's home, a folder above it or the server root, like Delete. Delete removes a file or a whole folder tree, with Ignore missing (off); a path that names the account's home, a folder above it or the server root (for example empty, `.`, `..`, `~` or `/`) is refused, while a wildcard such as `*` is allowed. Create folder creates any missing parent folders |
| SFTP-6 | Advanced carries Max size (MiB) (default 1024) and Max files (default 10,000), shown for Download only; 0 means no limit. The block works out the total before it writes anything and refuses a match over either limit, naming the limit. The Advanced group footer reads `Limits for this block` |
| SFTP-7 | A folder download walks the server tree itself: symbolic links are skipped, and an entry name that could reach outside the destination fails the block. A failed, timed-out or stopped transfer leaves no partial file: a download lands under a temporary name and takes its real name only when complete, and a partial upload is removed from the server. Collisions are checked before acting, so a message names the path and the setting instead of the server's generic failure |
| SFTP-8 | Timeout (Advanced, default 300 seconds, bounds declared once and enforced on both sides) bounds the whole block; Timeout and Stop end the transfer at once. Failure Handling works as on the newer blocks: On error is Fail the block (default) or Record and continue, with Success always and Error and Reason under Record and continue |
| SFTP-9 | Outputs: Upload and Download give Summary, one row per file (source, destination, size). List gives Entries (name, path, type, modified, size) and Count; Include subfolders (off) walks into subfolders. Stats gives Exists, Type, Size (bytes) and Modified (ISO-8601, UTC); a missing path gives Exists false, an empty Type and Size 0. The run console shows one summary line per operation, and each file written into the run's files is logged with its name, path and size; file contents never appear in the console |
| SFTP-10 | SFTP, the six SSH blocks and Remote Execution belong to the Remote category everywhere: the palette's Remote section and the block catalog the assistant reads. SFTP keeps its existing glyph |
:::
