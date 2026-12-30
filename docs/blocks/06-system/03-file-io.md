# File I/O

::: basics
This Block works with files and folders. It can read, write, copy, move or delete a file, check it, list a folder or create one.

Use it to read a file of test data, to save a report with the run, or to check that a program wrote its file.

::: details
This Block has eight operations on files and folders. They do the work of the shell commands `cat`, `tee`, `cp`, `mv`, `rm`, `stat`, `ls` and `mkdir -p`.

The Block works with the files of the machine that it runs on. That is the WAVE host, or the remote host when the Block is inside a [Remote Execution](../04-remote/04-remote-execution.md). The operations work the same way in both places, with one difference: `artifact://` and `testdata://` paths do not work [on a remote host](#on-a-remote-host). On the WAVE host, a large copy or checksum does not hold up other work.

::: design
**REQ-3.4.1.10** File I/O operations (read/write/copy/move)

The File I/O block gives a workflow the file system operations a shell script gets from cat, tee, cp, mv, rm, stat, ls and mkdir -p: one block, eight operations, with the same path rules and the same outcomes wherever it runs.

**Purpose and Locus**: One block with eight operations - Read, Write, Copy, Move, Delete, Stats, List and Create folder - the file counterpart of the shell's cat, tee, cp, mv, rm, stat, ls and mkdir -p. The block runs on WAVE or, when placed inside a Remote Execution body, on the remote host through the pure-Python bundle. Both loci share one execution core and behave identically, with one difference: the `artifact://` and `testdata://` schemes name WAVE's own folders, so on the remote host they are refused at run time.
:::

## Operations

::: basics
Pick what the Block does with 'Operation'. The window then shows only the settings that this operation needs. For example, Read needs a path, and Write needs a path and the text to write.

::: details
'Operation' decides what the Block does. A new Block starts with Read.

| Operation | What it does |
|---|---|
| Read | Returns the text of a file. |
| Write | Writes text to a file. |
| Copy | Copies a file, or a folder with everything inside it. |
| Move | Moves a file or a folder to another path. Use it to rename one too. |
| Delete | Removes a file, or a folder with everything inside it. |
| Stats | Tells whether a path exists and what it is. It can add the size and a checksum. |
| List | Returns the entries of a folder as a table. |
| Create folder | Creates a folder. A folder that already exists is not an error. |

Read and Write work with UTF-8 text only, so there is no setting for the encoding. Read accepts a byte-order mark at the start of a file.

The window shows only the settings of the operation that you picked:

::: design
**REQ-3.4.1.10**

**Operation Model**: The operation is the only always-present setting, and it selects which other settings apply:

::: details design
| Operation | Settings |
|-----------|----------|
| Read | Path |
| Write | Path, Content, If the file exists |
| Copy | Source, Destination, If the file exists |
| Move | Source, Destination, If the file exists |
| Delete | Path, Ignore missing |
| Stats | Path, Size, Checksum, Output format |
| List | Path, RegEx Pattern, Include subfolders, Size |
| Create folder | Path |

::: details
These are the settings, with their defaults:

| Setting | What it does |
|---|---|
| Path | The file or folder to work on. See [Paths](#paths). |
| Content | The text to write. |
| Source | The file or folder to copy or move. |
| Destination | The full path of the result, with its new name. |
| If the file exists | What happens when the file is already there. 'Replace it' by default. See [Files that already exist](#files-that-already-exist). |
| Ignore missing | Lets Delete succeed when there is nothing to delete. Off by default. |
| Size | Adds the size in bytes. The size of a folder is the total of everything inside it, at every depth. Off by default. |
| Checksum | Adds a checksum of the file: MD5, SHA-1, SHA-256 or SHA-512. It is empty for a folder. 'None' by default. |
| Output format | How Stats returns its result: 'Individual' for one output per value, 'Map' for one map, or 'Table' for a table with one row. 'Individual' by default. |
| RegEx Pattern | Keeps only the entries whose name matches a Python [regular expression](../02-controls/04-assert.md#match-text-with-a-pattern), such as `^report-.*\.json$`. Empty, the default, means no filter. |
| Include subfolders | Lists the entries at every depth, not only those directly in the folder. Off by default. |

These rules hold for List:

- The pattern looks at the name of an entry, not at its path. It filters files and folders alike.
- A match in any part of the name is enough. For the whole name, start the pattern with `^` and end it with `$`.
- List leaves out each folder whose name starts with a dot, with everything in it. It also leaves out symbolic links.
- A [slow pattern](../02-controls/04-assert.md#match-text-with-a-pattern) is no error, and holds up only its own run. A Stop of the run ends it at once.

::: design
A single setting, "If the file exists", governs collisions: Write offers Replace it, Append to it and Fail the block (Replace it by default); Copy and Move offer Replace it and Fail the block. Read and Write handle UTF-8 text only, with no mode and no encoding setting; a leading byte-order mark is honored on Read, and a file that is not UTF-8 text fails Read with a message naming the file. Delete removes a file, or a folder with everything inside it, and its Ignore missing switch lets a cleanup step succeed when there is nothing to delete. Stats reports whether a path exists and what it is, adds the size when the Size switch is on (a folder's size is the total of everything inside it, at every depth) and a checksum (MD5, SHA-1, SHA-256 or SHA-512, empty for a folder) when one is chosen, and presents the result as individual outputs, as one map or as a one-row table per Output format. List returns a folder's entries as a table filtered by a regular-expression Pattern matched against each entry name (empty lists everything), at one level or at every depth with Include subfolders, with sizes when the Size switch is on, a folder row carrying the total of everything below it. Create folder makes the folder named by Path together with its missing parents; an existing folder is not an error.

A new block starts with these values: Read as the Operation, Replace it for "If the file exists" on Copy and Move as on Write, None as the Checksum, Individual as the Output format, and Size and Include subfolders off. The Pattern matches in any part of an entry name, unless `^` and `$` pin it to the whole name. List leaves out each folder whose name starts with a dot, with everything in it.
:::

## Files that already exist

::: basics
Choose what happens when the file is already there. The Block can replace it, or it can fail and leave the file as it is. Write can also add its text to the file.

::: details
The setting 'If the file exists' has these choices:

| Choice | Operations | What happens |
|---|---|---|
| 'Replace it' | Write, Copy, Move | The new file takes the place of the old one. This is the default. |
| 'Append to it' | Write | The text goes at the end of the file. |
| 'Fail the block' | Write, Copy, Move | The Block fails when anything exists at that path. |

These rules hold too:

- 'Destination' is always the full path with the new name. To copy `a.txt` into the folder `backup`, set `backup/a.txt`.
- A file never replaces a folder. When a folder has the path of the new file, the Block fails.
- With 'Replace it', a folder that you copy or move onto an existing folder merges with it. Files with the same path are replaced, and all other files stay.
- Move works like Copy and then removes the source.
- Write, Copy, Move and Create folder create the parent folders that are missing.

::: design
**REQ-3.4.1.10**

**Semantics**: Destination is always the full target path including the new name; nothing lands "inside" a folder by default. A file destination that is an existing folder fails, for Write as for Copy and Move. Copying a folder onto an existing folder with Replace it merges: files inside are replaced, other entries are kept; Fail the block refuses whenever the destination exists. Move follows Copy's rules and then removes the source; on one file system it is a rename. Write, Copy, Move and Create folder always create missing parents. Stats never fails on a missing path: it reports that the path does not exist. Pattern matches entry names, not paths, and folders are matched too; Entries are sorted by path, with paths relative to the listed folder. Symbolic links are followed on read and never listed.
:::

## Paths

::: basics
A path says where a file is. Start it with `testdata://` for a file in the Test Data of the Test, or with `artifact://` for a file of this run. You can also type a normal path on the WAVE host.

::: details
'Path', 'Source' and 'Destination' take one of these forms:

| Form | Where it points |
|---|---|
| `artifact://` | The [artifacts](../../guide/11-results/03-artifacts.md) folder of the run. |
| `testdata://` | The [Test Data](../../guide/11-results/04-test-data.md) folder of the Test that runs. You can only read there. |
| Absolute path | That place on the host where the Block runs. |
| Relative path, such as `out.txt` or `~/out.txt` | On the WAVE host, a place under the [home folder](../../guide/11-results/04-test-data.md#where-a-relative-path-starts) of the user that WAVE runs as. |

Click 'Browse' to [pick a file or a folder](../../guide/05-workbench/06-values-in-a-block.md#a-file) instead of typing its path. For the source of a Move, and for a path that the Block writes, 'Browse' offers artifacts only.

A `..` in a path works in every form and can lead out of the folder where the path starts. In an absolute or relative path, it works also after a folder that does not exist. Extra slashes after `artifact://` or `testdata://` change nothing.

Some folders have rules of their own:

- **Test Data** is read-only. WAVE refuses to write, move or delete anything in the Test Data of any Test, in whatever form you give the path.
- **The artifacts folder itself** cannot be deleted or moved, also when you write it as `artifact://.`. The Block then fails with the message `artifact:// is the run's artifacts folder and cannot be deleted or moved`. You can delete and move what is inside it.
- **A path with only `artifact://` or `testdata://`** means the whole folder. List and Stats report on it, and Copy copies all of it. Read and Write fail.

WAVE keeps no list of system folders that the Block cannot use. On the WAVE host, the Block has the file rights of the user that WAVE runs as, like a [Shell Script](01-shell-script-and-shell-exec.md).

The Block follows symbolic links when it reads.

::: design
**REQ-3.4.1.10**

**Path Resolution**: Path, Source and Destination take one of four forms: an `artifact://` reference, resolved from the run's artifact directory; a `testdata://` reference, resolved from the running test's own test data folder (read-only); an absolute path; or a relative path. A plain path resolves where the block runs: on WAVE a relative path starts at the home folder of the operating-system user the WAVE server runs as, the base every WAVE-side block without a working directory setting shares, and on the remote host it starts at the SSH user's home folder, where the worker starts. A `..` segment is accepted in every form and on every locus and is followed wherever it leads, including out of the folder a scheme names; a plain path is made absolute and its `..` segments collapsed before the disk is touched, the same on WAVE and on the remote host, so a `..` after a folder that does not exist still resolves; a scheme reference is resolved on its real location, with symbolic links followed. A scheme reference starts from its own folder however many slashes follow the scheme. A bare `artifact://` - or any `artifact://` reference that resolves to that folder itself, such as `artifact://.` - names the run's artifacts folder: Delete, and Move with it as the Source, refuse it before anything touches the disk, as does every block that deletes or moves a path by reference; every other operation works on the folder, so List and Stats report on it, Copy with it as the Source copies the whole folder, Read fails as it does on any folder and Write fails as it does over any existing folder. A path inside the folder, `..` segments included, is not affected. A bare `testdata://` names the running test's test data folder: List and Stats report on it, Copy with it as the Source copies the whole folder, Read fails as it does on any folder, and a write, move or delete of it is refused as read-only. Test Data is read-only by location: a write, move or delete whose resolved target lies anywhere inside the Test Data storage area - any test's folder, not only the running test's - is refused however it was addressed. There is no system-directory blocklist: on WAVE the block runs with the server's own permissions, exactly as the Shell Script block does; on the remote host it runs with the SSH user's. On the remote host a `testdata://` or `artifact://` path is refused at run time, before anything touches the disk, whether it was typed, read from a variable or an expression, or passed into a Function the body calls; nothing is created on the remote host. The test saves, imports and validates with such a path, and the Browse control is absent inside a Remote Execution body.

A plain path that is `~` or starts with `~/` starts at the same home folder.
:::

## File names with unusual characters

::: details
A file name can hold bytes that are not valid UTF-8, for example a name written in Latin-1. WAVE shows each such byte as `\x` and two hex digits, such as `caf\xe9.txt`. Every other name shows as it is, with its international letters.

The outputs and the messages of the Block use this form, on the WAVE host and on a remote host. 'Path', 'Source' and 'Destination' read it back. So a name that List returned works in a path for Read, Copy, Move, Delete and Stats. A [Log](04-log.md) Block prints the same form.

In a path, only `\x` with two hex digits from `80` to `ff` has this meaning, in uppercase or lowercase. Any other backslash stays as you typed it.

::: design
**REQ-3.4.1.10**

**File Names That Are Not UTF-8**: A folder may hold a file whose name is not valid UTF-8, such as a name written in Latin-1. Each byte of such a name that is not UTF-8 shows as `\xNN`, a backslash, `x` and two lowercase hex digits, the form `ls -b` prints, so `caf` followed by the byte E9 and `.txt` reads `caf\xe9.txt`; a name that is valid UTF-8, international letters included, shows unchanged. This holds in Entries and in every message that names a path, on WAVE and on the remote host alike. Path, Source and Destination read `\x` followed by two hex digits from 80 to ff, in either case, as that one byte, so a path List returned works as it is in Read, Copy, Move, Delete or Stats, and a Log block that prints the name prints the same form; any other backslash stays as typed. The help of those rows says: `A name byte that is not UTF-8 shows as \xNN, and \xNN here reads back as that byte.` (REQ-4.6.9)
:::

## Outputs

::: basics
Read gives you the text of the file. Stats tells you about a file, and List gives you a table of files. The other operations have no output.

::: details
The Block shows only the outputs of the operation that you picked:

| Operation | Output | What it holds |
|---|---|---|
| Read | Content | The text of the file. |
| Stats | Exists | Whether the path exists. |
| Stats | Type | `file` or `folder`. It is empty when the path does not exist. |
| Stats | Modified | The time of the last change, in UTC and in the ISO 8601 format. |
| Stats | Size | The size, when 'Size' is on. |
| Stats | Checksum | The checksum, when you chose one. |
| List | Entries | A table with one row for each entry. Its columns are `name`, `path`, `type` and `modified`, and `size` when 'Size' is on. |
| List | Count | The number of entries. |

With the output format 'Map' or 'Table', Stats has one output instead, 'Stats', with the same values.

The rows of 'Entries' are sorted by path. Each path is relative to the folder that you listed.

Write, Copy, Move, Delete and Create folder have no outputs. No operation has an output for success, because an operation that goes wrong fails the Block.

::: design
**REQ-3.4.1.10**

**Outputs**: Outputs are per operation, and the block exposes only the rows the chosen operation produces. Read yields Content. Stats yields Exists, Type (file, folder, or empty when the path is missing), Modified, Size when the switch is on and Checksum when one is chosen - or the same values as one Stats map or a one-row Stats table. List yields Entries and Count. Write, Copy, Move, Delete and Create folder have no outputs. Modified is ISO-8601 UTC. There is no path output and no success flag: a failed operation fails the block, like every other system block.
:::

## On a remote host

::: basics
Put the Block inside a [Remote Execution](../04-remote/04-remote-execution.md) to work with the files of a remote host. There, use normal paths of that host. `testdata://` and `artifact://` do not work there.

::: details
Inside a [Remote Execution](../04-remote/04-remote-execution.md), the Block works with the files of the remote host:

- A relative path starts at the home folder of the SSH user.
- The Block has the file rights of the SSH user.
- 'Browse' is not there, so type the path.

Test Data and artifacts are folders of WAVE, so the remote host refuses `testdata://` and `artifact://`. You can still save and import a Test with such a path. When the Block runs, it fails before it touches any file, with a message such as this one:

`testdata:// paths are not available on the remote host - use an absolute or relative path on the remote host`

The same happens when the path comes from a variable, an expression or the input of a Function.

::: design
**REQ-3.4.1.10**

**Execution Engine**: A synchronous standard-library core implements every operation and is shared by the WAVE-side plugin and the remote bundle, so both loci apply collision rules, show and read file names that are not UTF-8, and produce results identically. On WAVE the plugin resolves the schemes before the core runs; on the remote host the core refuses a scheme before any other step. On WAVE the plugin runs the core off the event loop so a large copy or checksum never stalls other work. The List pattern follows the matching rules of REQ-3.3.1.2: on WAVE it is matched in a process of its own, on the remote host in the request's own process, with the same engine and the same result in both. A slow pattern therefore holds up only its own run, and a Stop ends it at once (FIO-7).
:::

## When the Block fails

::: basics
When an operation goes wrong, the Block fails, and the message names the path. One check never fails for a missing file: Stats tells you that the file does not exist.

::: details
When an operation goes wrong, the Block fails, and the message names the path.

| Operation | When it fails |
|---|---|
| Read | The file does not exist, 'Path' is a folder, or the content is not UTF-8 text. |
| Write | 'Path' is an existing folder, or the file exists and you chose 'Fail the block'. |
| Copy, Move | The source does not exist, a file would replace a folder, or the destination exists and you chose 'Fail the block'. |
| Delete | There is nothing to delete, and 'Ignore missing' is off. |
| List | The folder does not exist. |
| Create folder | A file already has that path. |

Stats does not fail when the path does not exist. Each operation also fails when it breaks a rule for [paths](#paths) or for [a remote host](#on-a-remote-host).

::: design
**REQ-3.4.1.10**

**Error Handling**: A failed operation fails the block with a message that names the path and, where one exists, the setting that would change the outcome: a file or folder that is not there (Read, List, and the source of Copy and Move); a file that is not UTF-8 text (Read), which is about the file's contents, never its name; a destination that is an existing folder (Write, Copy, Move); a target that exists while "If the file exists" is Fail the block (Write, Copy, Move); a write, move or delete into the read-only Test Data area; nothing to delete while Ignore missing is off (Delete); a Delete or a Move source that names the run's artifacts folder itself; a file where Create folder expects a folder; and, on the remote host, a `testdata://` or `artifact://` path, refused with a message that names the scheme and asks for an absolute or relative path on the remote host.
:::

::: design
## Design decisions

| ID | Decision |
|----|----------|
| FIO-1 | One File I/O block with eight operations in this order - Read, Write, Copy, Move, Delete, Stats, List, Create folder - on a flat form that shows only the chosen operation's rows: Read = Path; Write = Path, Content (the standard string field with its Edit value sheet), If the file exists; Copy = Source, Destination, If the file exists; Move = the same with an artifacts-only Source; Delete = Path, Ignore missing; Stats = Path, Size, Checksum, Output format; List = Path, RegEx Pattern, Include subfolders, Size; Create folder = Path. |
| FIO-2 | Path, Source and Destination accept `artifact://`, `testdata://`, an absolute path or a relative path where the block runs, and each carries Browse in the mode TDATA-10 fixes. A relative path starts at the home folder of the operating-system user the WAVE server runs as on WAVE and at the SSH user's home folder on the remote host. A `..` segment is accepted in every form and followed wherever it leads, including out of the folder a scheme names; a plain path is made absolute and its `..` segments collapsed before the disk is touched, on both loci, so a `..` after a folder that does not exist still resolves; there is no system-directory blocklist: on WAVE the block runs with the server's own permissions, like Shell Script, on the remote host with the SSH user's. Test data is read-only (TDATA-2) |
| FIO-3 | Write's "If the file exists" offers Replace it, Append to it, Fail the block (default Replace it); Copy and Move offer Replace it and Fail the block. Destination is always the full target path including the new name; a file destination that is an existing folder fails; a folder copied onto an existing folder with Replace it merges (files inside are replaced, others kept); Fail the block refuses whenever the destination exists. Write, Copy, Move and Create folder create missing parents |
| FIO-4 | Read and Write are UTF-8 text with no mode or encoding setting; a leading byte-order mark is honored on Read; a file that is not UTF-8 text fails Read with a message naming the file |
| FIO-5 | Delete removes a file, or a folder with everything inside it; Ignore missing (default off) makes a cleanup step succeed when there is nothing to delete. A bare `artifact://`, or any `artifact://` reference that resolves to that folder itself, names the run's artifacts folder: Delete, and Move with it as the Source, refuse it before anything touches the disk with `artifact:// is the run's artifacts folder and cannot be deleted or moved`, and every other operation works on it (List and Stats report on it, Copy copies the whole folder). A bare `testdata://` names the running test's test data folder: List and Stats report on it, Copy with it as the Source copies the whole folder, Read fails as on any folder, and a write, move or delete of it is refused as read-only (TDATA-2) |
| FIO-6 | Stats never fails on a missing path. It reports Exists, Type (file, folder or empty), Modified, Size when the Size switch is on, and a Checksum (MD5, SHA-1, SHA-256 or SHA-512, empty for a folder) when one is chosen, as individual outputs, as one map, or as a one-row table per Output format |
| FIO-7 | List returns Entries, a table with name, path relative to the listed folder, type, modified and size when the Size switch is on, filtered by a Python regular expression matched against each entry name (empty lists everything), at one level or at every depth with Include subfolders, plus Count. A slow pattern holds up only its own run and is no error; Stop ends it at once |
| FIO-8 | Create folder makes the folder named by Path and its missing parents; an existing folder is not an error |
| FIO-9 | Outputs are per operation and the OUTPUT tab hides rows the chosen operation never produces: Content (Read); Exists, Type, Modified, Size, Checksum or the Stats map or table (Stats); Entries, Count (List); nothing for Write, Copy, Move, Delete and Create folder. No path output, no Success output and no failure-handling group, like the other system blocks; Modified is ISO-8601 UTC |
| FIO-10 | The block is remotable: inside a Remote Execution body it runs on the remote host through the pure-Python bundle against the remote host's own paths. The test saves, imports and validates with a `testdata://` or `artifact://` path there; at run time the block refuses it before touching the disk with `testdata:// paths are not available on the remote host - use an absolute or relative path on the remote host` (and the same with `artifact://`), whether the path was typed, came from a variable or an expression, or was passed into a Function, and nothing is created on the remote host. Browse is absent there (TDATA-8) |
| FIO-11 | The block's documentation carries exactly one version, 1.0.0, whose changelog names every operation and every setting, as all plugin documentation does |
:::
