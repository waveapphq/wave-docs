# Shell Script and Shell Exec

::: basics
Shell Script runs a script on the WAVE host, the machine that WAVE runs on. Shell Exec runs one command line there. Use them for the tools that you would otherwise run by hand on that machine.

Both give you the printed text and the exit code, so the next Blocks can work with them.

::: details
Both Blocks run on the WAVE host, the machine that WAVE runs on, and return the printed text and the exit code. You find them in the 'System' category of the Tools Palette. Use them for the tools that you would otherwise run by hand on that machine.

The Blocks differ in these points:

| | Shell Script | Shell Exec |
|---|---|---|
| What it runs | A script that you type, or a script file | One command line |
| Default shell | `/bin/bash` | `/bin/sh` |
| Arguments | A list of values, `$1` to `$n` | Part of the command line |
| [Variable exports](#variable-exports) | Yes | No |

All other settings are the same in both Blocks. Where this page says 'script', the same holds for the command of a Shell Exec.

The script runs as the user that WAVE runs as, with all the file, network and process rights of that user. WAVE puts no limits around it: no container, no separate user, and no limit on memory, CPU or storage.

Neither Block runs on a remote host. Inside a [Remote Execution](../04-remote/04-remote-execution.md), the Block shows the badge `L` and still runs on the WAVE host. To run a script on a remote host, use [SSH Session Script](../04-remote/01-ssh-sessions.md#run-a-script).

::: design
**REQ-3.4.1.1** Shell script execution

The Shell Script block runs a shell script on the WAVE host and returns what the script printed, its exit code, and the values of the shell variables the author exports, each bound to a WAVE variable.

**Purpose and Locus**: The block runs on the WAVE host only (SHRUN-1). It is not remotable: placed inside a Remote Execution body it carries the L badge and runs on WAVE, under the same mixed-locus rule as every other non-remotable block. Running a script on a remote host is the job of SSH Session Script. There is no sandbox of any kind (SHRUN-2): no resource limits, no container, no separate operating-system user and no locked working directory. The script runs as the WAVE server's own operating-system user, with exactly the file, network and process rights the execution trust model grants that user. The block exists to run the tools the author would otherwise have run by hand on that machine. The block's documentation page carries one version, 1.0.0, whose changelog names every setting (SHRUN-16).

**REQ-3.4.1.18** Shell command execution

The Shell Exec block runs one command line on the WAVE host in a shell the author chooses and returns what the command printed and its exit code.

**Shared Local-Process Behavior**: Shell Exec shares the Shell Script block's local-process behavior, described under REQ-3.4.1.1 Shell script execution, in everything that is not about a script (SHRUN-18). What this page states for these areas holds for Shell Exec unchanged:

| Area | Shell Exec |
|------|-----|
| Input Variables | A map from a variable name to a WAVE value or expression, exported into the command's environment, with the same name and conversion rules as the Shell Script block's Input Variables: an empty entry is empty text, and an entry whose value is null fails the block before the command starts and names the entry |
| Inherited environment | The WAVE server's environment as the server has it, with nothing removed and nothing built up in its place; `WAVE_TESTDATA_DIR` and `WAVE_ARTIFACTS_DIR` added |
| Standard input | Empty, so a command never waits for input |
| Working Directory | empty by default, meaning the temp folder Python reports on the machine the block runs on, with Browse and the same path rules; Browse stays visible inside a Remote Execution body |
| Timeout | 300 seconds by default, must be positive |
| Start line | The same INFO line as the block starts, naming the shell as written and never echoing the command: `Running the command under {shell} on the WAVE host` |
| Log Output | The same checkbox and the same live-line and secret rules |
| Stop on pattern | The same checkbox, Pass pattern and Fail pattern rows and outcomes; a pass match logs the same INFO line, `Output matched the pass pattern: {line}`, the line cut to 200 characters and omitted when the matching stream is marked secret; the command gets the same pattern stop, terminated first, then a short grace, then the group is killed; a slow pattern holds up only its own run, and the block's Timeout or a Stop ends it at once (REQ-3.3.1.2) |
| Failure Handling and outputs | Stdout, Stderr, Exit Code and Success always; Error and Reason while On error is Record and continue; the same Exit Code rules, 137 included; each captured stream keeps its last 16 MiB |
| Process lifecycle | The command and everything it starts run in one process group the block owns, under the same watchdog: ended whole at once on a timeout, a Stop and a shutdown, and terminated, given a short grace, then killed on a pattern match; anything the command left running is ended when it ends on its own, and a Stop reaches a Shell Exec block inside a Parallel branch because it cancels every lane |

**What Shell Exec Lacks**: Shell Exec has no Script Type, no Arguments and no variable exports: the command line carries its own arguments, and there is no script to set variables. Its Reason is therefore one of NonZeroExit, Timeout, FailPattern and StartFailed, never OutputVariable.

**Glyph and Palette**: Shell Exec carries the Terminal glyph, the one glyph every Exec block in the product uses, while every Script block carries FileTerminal; the category color is what keeps the families apart, so Shell Exec and K8s Exec read as the same kind of block in different categories (SHRUN-19). Its display name is "Shell Exec" and it sits in the System category, where the palette order is Shell Script, Shell Exec, Python, File I/O, Log. Its documentation page carries one version, 1.0.0, whose changelog names every setting (FIO-11).
:::

## Script or command

::: basics
Type the script into Shell Script, or pick a script file. In Shell Exec, type the command as you would at a prompt. You can also choose the shell that runs it.

::: details
Shell Script has these settings:

| Setting | What it does | Default |
|---|---|---|
| Script Type | 'Source' runs the script that you type. 'File' runs a script file. | Source |
| Script | The script, as plain text or as a 'Template'. It shows for 'Source' and is required there. | Empty |
| Script File | The file to run. It shows for 'File' and is required there. | Empty |
| Shell | The shell that runs the script. | `/bin/bash` |

For 'Script File', click 'Browse' to pick a file from Test Data or Artifacts, or type a path. The path is a `testdata://` or `artifact://` reference, or an absolute or relative path on the WAVE host. A relative path starts at the [working directory](#working-directory).

Shell Exec has two:

| Setting | What it does | Default |
|---|---|---|
| Command | The command line to run. It is required. Pipes, redirects, wildcards and `&&` work as they do at a prompt. | Empty |
| Shell | The shell that runs the command. | `/bin/sh` |

These rules hold for the shell:

- It can have flags, such as `/bin/bash -o pipefail`.
- A relative path to a shell starts at the working directory.
- The script always runs under the shell that you set, whatever the first line of the script says.
- Shell Script needs a POSIX shell: `sh`, `bash`, `dash`, `zsh` or `ksh`. WAVE checks this on every run, before the script starts. With another program, such as `python3`, the Block fails. Save does not make this check.

The standard input of the script is empty, so it never waits for input.

::: design
**REQ-3.4.1.1**

**Script Source**: Script Type selects where the script comes from (SHRUN-3). Source, the default, is a multi-line script typed into the block. File is a script file chosen with Browse in file mode over Test Data and Artifacts, or typed as a `testdata://` reference, an `artifact://` reference or an absolute or relative path on the WAVE host. Shell names the shell that runs the script, `/bin/bash` by default. The script runs under the shell named there whatever its first line says, and WAVE never works out which shell that is. What WAVE does check, at run and before the script starts, is that the Shell is a POSIX shell: it starts the Shell exactly the way it starts the script, `{shell} -c '. "$0"' {probe file}`, on a probe file that holds `printf ok`. Anything but the exact output `ok` fails the block with reason Validation and `Shell '{shell}' is not a POSIX shell. Shell Script supports only sh, bash, dash, zsh, ksh.`, so a Shell such as `python3` is named plainly instead of failing on the script's first line. The check needs the program to start, so Save and the recipe check do not make it; it runs on every run. Both sources share one launch path: a typed script is first written to a private temporary file, so in both cases the script's own name is a file path. Standard input is empty, so a script never waits for input. The script body's editor shows no format picker and none of the JSON, YAML, XML or Auto choices; Template stays available as the value Kind (PYRUN-15).

**REQ-3.4.1.18**

**Purpose and Locus**: Shell Exec runs one command line on the WAVE host (SHRUN-17). Command is required. Shell names the shell that runs it, `/bin/sh` by default, and may carry flags. The shell is handed the whole of Command as one line to run, so pipes, redirects, globs and `&&` work as they do at a prompt. Shell Exec is not remotable: inside a Remote Execution body it carries the L badge and runs on WAVE, under the same mixed-locus rule as every other non-remotable block.
:::

## Arguments and input variables

::: basics
Give your script values from the Test. Arguments arrive as `$1`, `$2` and so on. Input variables arrive under the names that you choose.

::: details
**Arguments** is a setting of Shell Script only. Each row is a value or an expression, and the script gets the rows in their order as `$1` to `$n`. Expand the field to open the list. There you add a row with '+ Add argument', move it with the arrows and remove it with the trash icon. WAVE knows no named flags, so a script that takes flags reads them itself.

**Input Variables** is a setting of both Blocks. Each entry has a name and a value or an expression. The script sees it as an environment variable, and so does every program that the script starts. A name has letters, digits and underscores, starts with a letter or an underscore, and must not start with `WAVE_`.

| Value | What the script gets |
|---|---|
| Text or a number | Its text |
| Boolean | `true` or `false` |
| Array, map or table | JSON text, with `null` for an item, a map value or a cell that is null |
| Empty | Empty text |
| [Null](../../guide/06-variables/09-null.md) | Nothing: the Block fails before the script starts, and the message names the row or the entry |

The script also gets the environment of WAVE itself, with nothing removed. No login shell runs. The proxy variables of the WAVE host are part of that environment. The [Proxy](../../guide/14-settings/04-proxy.md) setting of WAVE does not change them.

WAVE adds two variables:

- `WAVE_TESTDATA_DIR` holds the Test Data folder of the Test.
- `WAVE_ARTIFACTS_DIR` holds the artifacts folder of the run.

When the run has no such folder, as for a Function outside a Test, the variable is there and empty.

::: design
**REQ-3.4.1.1**

**Arguments**: An ordered list of rows, each a value or an expression (SHRUN-4). The script receives them as its positional parameters `$1` to `$n`, in exactly the row order. Rows are reordered with the same up and down arrow pair the If-Else, Switch and Parallel branch rows use, removed with the row's delete button, and added with "+ Add argument". An empty row is passed as an empty string, because a row is an argument; a row whose value is null fails the block before the script starts and names the row (see REQ-3.1.3.22). There is no named-flag handling: a script that takes flags parses them itself. The list is the same for Source and File.

**Input Variables**: A map from a shell variable name to a WAVE value or expression, the alias pattern of the JSON parser's queries (SHRUN-5). Each entry is exported into the script's environment, so the script and every program it starts see it. Scalars arrive as text, with booleans as `true` or `false`; arrays, maps and tables arrive as JSON text, with `null` inside where an item, map value or cell is null. A shell has no null, so an entry whose value is null fails the block before the script starts and names the entry (see REQ-3.1.3.22). A name must be a shell identifier - a letter or underscore followed by letters, digits or underscores - and must not start with `WAVE_`, the prefix WAVE keeps for the folder variables it sets.

**Environment**: The script inherits the WAVE server's environment as the server has it (SHRUN-2). Nothing is removed, nothing is built up in its place and no login shell runs, so the tools the script calls find the settings they would find if the author had run them on that machine by hand. That includes the WAVE host's proxy variables: the Proxy setting in Settings governs only the web requests WAVE itself makes and never changes a script's environment (REQ-4.7.14). The Proxy Blocks page in Settings therefore lists the script blocks under "Blocks that do not use this proxy" (REQ-3.4.2.10). Two folder variables are added (SHRUN-11): `WAVE_TESTDATA_DIR`, the running test's own Test Data folder that `testdata://` resolves against, and `WAVE_ARTIFACTS_DIR`, the run's artifacts folder. The Input Variables are exported on top of these. When the run has no such folder, for example a Function run outside a test, the variable is still present and empty.
:::

## Working directory

::: basics
The script starts in the system's temp folder. To start it in another folder, set the working directory.

::: details
'Working Directory' is empty by default and shows 'System temp folder'. The script then starts in the temp folder of the WAVE host. To use another folder, click 'Browse' to pick one from Test Data or Artifacts, or type one of these:

- A `testdata://` or `artifact://` reference.
- An absolute path on the WAVE host.
- A [relative path](../../guide/11-results/04-test-data.md#where-a-relative-path-starts). It starts at the home folder of the user that WAVE runs as.

A `..` in a path works, wherever it leads. When the folder is not there, the Block fails before the script starts.

Files and folders in Test Data are read-only for a script. A script that writes there gets the error `Permission denied` from the operating system.

::: design
**REQ-3.4.1.1**

**Working Directory, Test Data and Artifacts**: Working Directory, left empty, is the temp folder Python reports on the machine the block runs on (SHRUN-10). It takes a folder chosen with Browse in folder mode over Test Data and Artifacts, a `testdata://` or `artifact://` reference, or an absolute or relative path on the WAVE host. A relative Working Directory starts at the home folder of the operating-system user the WAVE server runs as; a relative Script File, and a relative program path in Shell, start at the Working Directory; a `..` segment is followed wherever it leads. A folder that is not there fails the block before the script starts, with reason StartFailed. Browse stays visible on this row inside a Remote Execution body, because the block runs on WAVE there; Browse is hidden inside a body only for remotable blocks (TDATA-8). Test Data keeps its own protection: its files and folders are read-only on disk and only WAVE's own changes lift that, so a script's write into Test Data fails with the operating system's "Permission denied", and WAVE adds no detection of its own (SHRUN-11, TDATA-2).

**REQ-3.4.3.11** Empty Working Directory

A Shell Script, Shell Exec or Python block whose Working Directory is empty, left blank in the form or absent from a recipe, starts in the temp folder Python reports on the machine the block runs on: the WAVE host, or the remote host for a Python block inside a Remote Execution body. No temp path is fixed anywhere in WAVE: the empty field shows the placeholder System temp folder, the block catalog publishes no default value for the row, and a blank value is accepted rather than refused, so a test built in the canvas and one built from a recipe start in the same place (SHRUN-10). A Working Directory that is set follows the relative-path rule of REQ-3.4.3.12.
:::

## Timeout and stop on pattern

::: basics
A script can run for 300 seconds unless you set another timeout. You can also stop it early, as soon as a line of its output shows that it passed or failed.

::: details
| Setting | What it does | Default |
|---|---|---|
| Timeout | The number of seconds that the script can run, the matching of its output included. It must be more than 0. When the time runs out, WAVE stops the script and the Block fails. | 300 |
| Stop on pattern | Stops the script when a line of its output matches a pattern. | Off |
| Pass pattern | A match stops the script, and the Block passes. | Empty |
| Fail pattern | A match stops the script, and the Block fails. | Empty |

With 'Stop on pattern' on, set at least one of the patterns. Both are [regular expressions](../02-controls/04-assert.md#match-text-with-a-pattern) in the syntax of Python. WAVE searches for them in each whole line of stdout and stderr. WAVE matches the lines one after another, in the order they arrived, and the first match wins. A line that matches both patterns fails the Block. When the script ends before any match, its exit code decides as usual.

Some patterns take long to match. This is no error, and [only the run of the Block waits](../02-controls/04-assert.md#match-text-with-a-pattern):

- With 'Log Output' on, a line shows in the Console before its match ends.
- When the script has ended on its own, the Block still waits for the matching, up to the timeout.
- When the time runs out during a match, the Block ends at once with the usual timeout failure. A Stop of the run ends it at once too.

A stop ends the script and every program that it started:

- A timeout, a Stop of the run and a shutdown of WAVE end them at once. This also holds inside a branch of a [Parallel](../02-controls/07-parallel.md).
- A pattern match first asks the script to end and gives it a short time to do so. Then WAVE ends what is left.
- When WAVE itself dies, the script and its programs end too.

When the script ends on its own, WAVE also ends the programs that it left running. Only a program that detaches into a session of its own goes on. WAVE reads its output for a short time more, and then the Block ends.

::: design
**REQ-3.4.1.1**

**Stop on Pattern**: Stop on pattern is a checkbox, off by default, with a Pass pattern row and a Fail pattern row (SHRUN-13). Both are regular expressions in Python's syntax, searched for in each line of stdout and stderr; a line that arrives in pieces is matched as a whole line. While it is ticked at least one pattern is required, and both may be set. A Pass match stops the script and the block passes, and the run console receives one INFO line, `Output matched the pass pattern: {line}`, the line cut to 200 characters; when the matching stream is marked secret the line is omitted and the message is just `Output matched the pass pattern`. A Fail match stops the script and the block fails with reason FailPattern; a line that matches both fails. Stopping is the pattern stop described under Process Lifecycle: WAVE terminates the group, gives the shell a short grace to run WAVE's exit handler, then kills the group, so the variable exports are read after a pass match and after a fail match. A script that ends on its own before any match is judged by its exit code as usual. After a Pass match the block passes with its exports bound. A Fail match under Record and continue records the failure and still binds the exports that converted; it reads as a warning the test continues past.

**Slow Patterns**: A slow pattern holds up only its own run, under the matching rules of REQ-3.3.1.2 (SHRUN-13). The lines of stdout and stderr are matched one after another in the order they arrived, the first match wins, and a line shows in the console before its match ends. A script that ended on its own waits until the lines already read are matched, up to the block's Timeout. A Timeout that passes during a match ends the block at once with reason Timeout and the ordinary Timeout message, and a Stop during a match ends it at once too.

**Timeout**: Timeout is the number of seconds the script may run, the matching of its output included, 300 by default, and must be positive (SHRUN-14). When it runs out the whole process group is ended at once, with no exports read, and the block fails, or records, with reason Timeout.

**Process Lifecycle**: A block owns every process it starts, and a stop ends them (SHRUN-15). The script and everything it starts run in one process group of their own, so a stop always reaches the whole group, never only the shell, and nothing the script started is left behind. A timeout, a user Stop and a server shutdown end the group at once. A pattern stop terminates the group, lets the shell run WAVE's exit handler for a short grace, then kills the group. The Exit Code reads 137 for every WAVE stop. When the script ends on its own, anything it left running in the group is ended too: a leftover would otherwise hold the output open until the timeout. A Stop reaches a block running inside a Parallel branch the same way, because a Stop cancels every lane. WAVE starts the script through a small watchdog of its own that holds a lifeline to the WAVE server: while WAVE is alive WAVE ends the group itself, and if WAVE dies without the chance to clean up, including being killed or running out of memory, the broken lifeline makes the watchdog end the group by itself, on Linux and macOS alike. The watchdog reports the shell's exit code back. The same ownership holds on an execution host, where the Remote Execution worker plays the watchdog's part for whatever it started there. A program that deliberately detaches into a session of its own has left the group and is its own: once the script has ended or been stopped, WAVE reads what it still prints for a short grace and then closes the output, so it never holds the block.
:::

## Console output

::: basics
The Console says when the script starts. Turn on 'Log Output' to see each line that the script prints while it runs.

::: details
Each Block writes one INFO line to the [Console](../../guide/09-run-and-debug/07-console.md) as it starts. The line names the shell and what runs, with secret values masked. It never shows a script that you typed, or a command:

- `Running the script under /bin/bash on the WAVE host`
- `Running testdata://setup.sh under /bin/bash on the WAVE host`
- `Running the command under /bin/sh on the WAVE host`

A Shell Script whose shell is not a POSIX shell does not write this line.

'Log Output' does not change that line, and is off by default. While it is on, each line of stdout shows at INFO and each line of stderr at WARN, as it arrives. WAVE masks secret input values in these lines. When you mark the output 'Stdout' or 'Stderr' as secret, its lines never show live.

The Console can also show these lines:

| Line | Level | When |
|---|---|---|
| `Output matched the pass pattern: {line}` | INFO | A line matched the pass pattern. The line is cut to 200 characters, and left out when its stream is secret. |
| `Script failed ({reason}): {message}` or `Command failed ({reason}): {message}` | WARN | The Block failed, and 'On error' is 'Record and continue'. |
| `Stdout truncated: {n} bytes dropped` or `Stderr truncated: {n} bytes dropped` | WARN | The script printed more than WAVE keeps. |

::: design
**REQ-3.4.1.1**

**Console Output**: As the block starts, whatever Log Output says, the run console receives one INFO line naming what runs, under which shell and where (SHRUN-12): `Running the script under {shell} on the WAVE host` for a typed script, whose body is never echoed, or `Running {script file} under {shell} on the WAVE host` for a script file, named as the author wrote it. The shell is the Shell row as written, flags included. The line is written once the Shell passes the POSIX shell check, before the script starts, so it still precedes a start failure, and secret values in it are masked as in every console line. The one exception is a Shell that fails the POSIX shell check: then no script starts and the line is not written. Log Output is a checkbox, off by default. While it is ticked, each stdout line goes to the run console at INFO and each stderr line at WARN as it arrives. A stream whose Secret box is ticked on its Output Variables row (Stdout or Stderr) is never written live, because WAVE cannot mask a value it has never seen; secret input values are masked in live lines as they are everywhere else.

The run console also receives WARN lines of its own:

| Situation | Console line |
|-----------|--------------|
| A failure recorded under Record and continue | `Script failed ({reason}): {message}` |
| A captured stream dropped earlier output | `Stdout truncated: {n} bytes dropped` or `Stderr truncated: {n} bytes dropped` |
| The script replaced WAVE's exit handler, so no export was read | `Variable exports were not read: the script replaced WAVE's exit handler` |
| The shell did not end within the grace after a pattern match, so no export was read | `Variable exports were not read: the script did not end after the pattern match` |

**REQ-3.4.1.18**

The run console also receives two WARN lines of its own:

| Situation | Console line |
|-----------|--------------|
| A failure recorded under Record and continue | `Command failed ({reason}): {message}` |
| A captured stream dropped earlier output | `Stdout truncated: {n} bytes dropped` or `Stderr truncated: {n} bytes dropped` |
:::

## Outputs and failures

::: basics
Later Blocks can use the printed text, the error text and the exit code. When the script ends on its own, an exit code other than 0 is a failure. Choose whether a failure ends the Block with an error or the Test goes on.

::: details
The outputs arrive when the Block ends, and never while the script runs:

| Output | What it holds |
|---|---|
| Stdout | What the script wrote to standard output. WAVE keeps the last 16 MiB. |
| Stderr | What the script wrote to standard error. WAVE keeps the last 16 MiB. |
| Exit Code | The exit code of the script. It is `137` when WAVE stopped the script, and `-1` when the script never started. |
| Success | True when the Block passed, and false when it failed. |
| Error | The error message. It is there only with 'Record and continue'. |
| Reason | The kind of failure. It is there only with 'Record and continue'. |

An exit code other than 0 is a failure when the script ends on its own. After a match with the pass pattern, 'Exit Code' is `137` and 'Success' is true. So check 'Success' then.

'On error', in the group 'Failure Handling', decides what a failure does:

- 'Fail the block' (the default): The Block fails with an error. No output gets a value, and no variable export does.
- 'Record and continue': The Block ends with a warning, and the Test goes on. Every output gets what WAVE captured until the failure.

When you stop the run while the script runs on the WAVE host, 'Stdout', 'Stderr' and 'Exit Code' still go into their variables. The variable exports do not.

A wrong setting, such as an empty 'Shell', fails the Block before the script starts, whatever you set in 'On error'. [Error messages](#error-messages) lists these cases first.

Shell Exec has no variable exports, so its 'Reason' is never `OutputVariable`. 'Reason' holds one of these values:

::: design
**REQ-3.4.1.1**

**Outputs and Failure Handling**: Stdout, Stderr, Exit Code and Success are always outputs; Error and Reason are outputs only while On error is Record and continue, the output core shared with the K8s family (SHRUN-8). Every output lands only when the block ends; nothing is published while the script runs. A non-zero exit code is a failure. The Failure Handling group's On error setting decides what a failure does (SHRUN-9). Fail the block, the default, makes the failure a block error and binds nothing. Record and continue lets the block finish: every output binds with whatever was captured, Success reads false, Error carries the message, and Reason carries one of:

::: details design
| Reason | When |
|--------|------|
| NonZeroExit | The script exited with a non-zero code |
| Timeout | The script, or the matching of its output, was still running when Timeout ran out |
| FailPattern | An output line matched the fail pattern |
| StartFailed | The script file, the working directory or the shell itself was not found, a path was refused, or the script could not be started |
| OutputVariable | An exported value is not readable as its bound type |

::: design
Under Record and continue a failed conversion binds the exports that did convert, leaves the failed one's WAVE variable untouched, still binds Stdout, Stderr and Exit Code, and turns the block amber with reason OutputVariable. A fail-pattern stop under Record and continue also binds the exports that converted, because the shell ran WAVE's exit handler during the grace before the kill. Exit Code is always present: the script's own code; 137 when WAVE ended the script, which is 128 plus the number of the kill signal and the same code a shell, Docker and Kubernetes report for it; -1 when it never started. Each captured stream keeps its last 16 MiB; a stream that had to drop earlier output logs one WARN naming the stream and how many bytes were dropped.
:::

## Variable exports

::: basics
A Shell Script can hand values back to the Test. Name a shell variable that your script sets, and pick the WAVE variable that gets its value.

::: details
Variable exports are a part of Shell Script only. Each export is a row at the end of 'Output Variables'. Click 'Add variable export' to add one:

| Column | What you set |
|---|---|
| Script Variable | The name of a shell variable that the script sets. |
| Type | The type of the WAVE variable, 'String' by default. For a variable that exists, WAVE sets the type and locks it. |
| Secret | Marks the value as secret. |
| WAVE Variable | The one variable that gets the value. When it does not exist yet, WAVE creates it when you save the window. It is null until the script sets it. |

A wrong name shows its error under the row as you type. An empty name shows it when you leave the field or click 'Save':

| Error under the row | What is wrong |
|---|---|
| `Name is required` | The name is empty. |
| `Name must start with a letter or underscore, and contain only letters, numbers, and underscores` | The name has a character that is not allowed, or starts with a digit. |
| `A block output already has this name` | The name belongs to an output, such as `stdout` or `exit_code`. |
| `Another variable export has this name` | Two rows have the same name. |

WAVE reads each value as the type of its WAVE variable:

::: design
**REQ-3.4.1.1**

**Variable Exports**: The author names the shell variables the script sets, and each one becomes an output of the block that binds to exactly one WAVE variable through the ordinary output binding (SHRUN-6). They appear in the Output Variables section as rows of the output table, under the columns Script Variable, Type, Secret and WAVE Variable, and are added with "Add variable export"; a row is marked secret the way every other output row is. The Type cell is the Variable Setter's type select (VARSET-5): when the WAVE Variable cell names a variable that exists, the select is locked to that variable's type; otherwise (an empty cell, or a name that is not a variable yet) it is a free select, String by default, and a variable that does not exist yet is created with the chosen type when the sheet is saved, holding null until the script sets it. Picking an existing variable in the WAVE Variable cell sets the row's type to that variable's type. A name error on a row follows the one error rule of every Block window (FIELDERR-3): a just-added row, whose name field takes focus, stays quiet, an empty name shows `Name is required` once the field is left or Save is pressed, and a name typed that is wrong shows its message at once, on the keystroke. The captured value is read as the bound variable's type:

::: details design
| Bound type | Captured value it accepts |
|------------|---------------------------|
| Integer | A whole number |
| Float | A decimal number, kept exact |
| Boolean | true, false, 1, 0, yes or no, in any letter case |
| String | Any text, as captured |
| Array | A shell array, or JSON array text |
| Map | A shell associative array where the shell has them, or JSON object text |
| Table | JSON array-of-objects text |

::: details
The first row of a table sets the names and types of the columns, and every later row must match it. The items of a shell array arrive as text. An associative array works in a shell that writes its keys as bash and ksh do. In another shell, write the map as JSON.

- When a value does not fit the type, the Block fails. With 'Record and continue', the other exports still get their values, and this variable keeps its old value.
- When the script never sets an export, the Block does not fail. The WAVE variable keeps its value, and the Console gets a DEBUG line.
- When an export has no WAVE variable, WAVE drops its value.

::: design
Structured values are JSON only: nothing else is read as an array, a map or a table. A table's first row fixes the column names and their types, and every later row must match it. A value that does not fit its bound type fails the block with reason OutputVariable, and the message names the syntax the value should have used. An export the script never set is not a failure: the WAVE variable it is bound to keeps the value it already had, and a DEBUG line records that the export was never set. An export left unbound is captured and discarded. A name follows the shell identifier rule, may not reuse the name of a fixed output (stdout, stderr, exit_code, success, error, reason) and may not be listed more than once.

**REQ-3.4.2.2** Plugin parameter definition

**Variable exports** (SHRUN-6): the Output Variables section of a Shell Script block lists its fixed outputs first and ends with a table of variable exports. Its columns are Script Variable, Type, Secret and WAVE Variable: an editable shell variable name, the Variable Setter's type select (VARSET-5: locked to the variable's type when the WAVE Variable cell names a variable that exists; otherwise, for an empty cell or a name that is not a variable yet, a free select, String by default, and a variable that does not exist yet is created with the chosen type when the sheet is saved; picking an existing variable in that cell sets the row's type to that variable's type), the Secret checkbox every output row carries, and the ordinary binding picker; a remove button closes the row and the table's footer row is the "Add variable export" button. A name must be a shell identifier - a letter or underscore followed by letters, digits or underscores - may not take the name of one of the block's fixed outputs (stdout, stderr, exit_code, success, error, reason) and may not repeat another row's name. A name error follows the one error rule (FIELDERR-3): an empty name shows its error once the name field has lost focus or Save is pressed, so a just-added row, whose name field takes focus, stays quiet until the author leaves it; a name typed that is wrong shows its error on the keystroke, before the author leaves the field; once shown, the error follows the value; the error sits on its own line under the row, so it never moves the row's other fields, and it does not repeat the name the field shows: "Name is required" (empty), "Name must start with a letter or underscore, and contain only letters, numbers, and underscores" (not a shell identifier), "A block output already has this name" (the name of a fixed output), "Another variable export has this name" (a repeated name). The canvas issue and the validation message for a repeated name carry the name: "Script variable '{name}' is listed more than once". The captured value is read as the bound variable's type, a row left unbound is read and discarded, and an export the script never set leaves its WAVE variable with the value it had.
:::

### When WAVE reads the exports

::: details
WAVE reads the exports when the script ends on its own, also after `exit`, `set -e` or an exit code other than 0. It also reads them after a pattern match. It reads none after a timeout, a Stop of the run or a shutdown of WAVE.

In two cases WAVE cannot read the exports. The Block then ends with a warning, every variable keeps its value, and the Console shows one of these lines at WARN:

- `Variable exports were not read: the script replaced WAVE's exit handler`: The script has an exit trap of its own, or handed its process over to another program.
- `Variable exports were not read: the script did not end after the pattern match`: The script took too long to end after the match.

::: design
**REQ-3.4.1.1**

**Reading the Exports**: Exports are read whenever the script ends on its own: normally, with a non-zero exit code, through set -e or through exit. A script that installs its own exit trap replaces WAVE's, so its exports are not read (SHRUN-7). The read is one piece of POSIX shell code used with every shell, and it never asks which shell it is in. It probes each named variable itself, so a shell that has arrays hands back the elements and a shell without them hands back the value as text; an associative array comes back as a map from the shells whose key syntax the probe can read, and from any other shell a map is written as JSON by the script. Each variable is written separately, with its kind, into a WAVE-owned file outside the working directory, so no value is misread whatever characters it contains. When the exit hook never ran at all, because the script replaced it or handed its process over to another program, the block ends amber with one WARN line, `Variable exports were not read: the script replaced WAVE's exit handler`, and every bound variable keeps its value. A script that WAVE stops on timeout, on Stop or on shutdown returns Stdout, Stderr and Exit Code but no exports, because immediate termination leaves the shell no chance to run its handler. A pattern stop is not an immediate kill: WAVE terminates the process group first, gives the shell a short grace to run WAVE's exit handler, then kills the group, so the exports are read after a pass match and after a fail match. When the shell does not end within that grace, the block turns amber with one WARN line, `Variable exports were not read: the script did not end after the pattern match`, and every bound variable keeps its value. The private temporary folder holding the script copy and the capture file is removed when the block ends.
:::

## Error messages

::: details
These messages mean that a setting is wrong. The script does not start:

| Message | What is wrong |
|---|---|
| `Missing required parameter: script` | 'Script' is empty. |
| `Missing required parameter: script_file` | 'Script File' is empty. |
| `Missing required parameter: command` | 'Command' is empty. |
| `Parameter 'shell' cannot be empty` | 'Shell' is blank. |
| `Shell '{shell}' is not a POSIX shell. Shell Script supports only sh, bash, dash, zsh, ksh.` | 'Shell' names a program that is not a POSIX shell. |
| `Parameter 'timeout' must be positive` | 'Timeout' is 0 or less. |
| `Set a pass pattern, a fail pattern or both` | 'Stop on pattern' is on, and both patterns are empty. |
| `Invalid pass pattern: {reason}` or `Invalid fail pattern: {reason}` | The pattern is not a valid regular expression. |
| `Invalid variable name: '{name}'` | The name of an input variable has a character that is not allowed, or starts with a digit. |
| `Variable names may not start with WAVE_: '{name}'` | The name of an input variable starts with `WAVE_`. |
| `Invalid script variable name: '{name}'` | The name of an export has a character that is not allowed, or starts with a digit. |
| `Script variable '{name}' has the name of a block output` | An export has the name of an output, such as `stdout`. |
| `Script variable '{name}' is listed more than once` | Two exports have the same name. |

These failures follow 'On error'. For Shell Exec, the messages about the start, the exit code and the timeout say 'command' instead of 'script':

| Message | Reason | What happened |
|---|---|---|
| `Script file not found: {path}` | StartFailed | The script file is not there. |
| `Path is the root folder: {path}` | StartFailed | 'Script File' has only `testdata://` or `artifact://`, with no file name. |
| `Working directory not found: {path}` | StartFailed | The folder is not there. |
| A message such as `artifact:// scheme requires artifacts directory, but none configured in context` | StartFailed | WAVE refused the path of the script file or of the working directory. |
| `Shell not found on the WAVE host: {shell}` | StartFailed | The shell is not installed on the WAVE host. |
| `Could not start the script: {os error}` | StartFailed | The operating system refused to start it. |
| `Script exited with code {code}: {line}` | NonZeroExit | The exit code is not 0. The line is the last one of stderr that is not blank, cut to 200 characters. It is left out when stderr is empty or secret. |
| `Script timed out after {n} seconds` | Timeout | The time ran out. |
| `Output matched the fail pattern: {line}` | FailPattern | A line matched the fail pattern. The line is cut to 200 characters, and left out when its stream is secret. |
| `Script variable '{name}' is not a valid {type}` | OutputVariable | The value of an export does not fit its type. For an array, a map or a table, the message also names the JSON form that it needs. |

::: design
**REQ-3.4.1.1**

**Error Handling**: Validation refuses a misconfigured block before it runs, whatever On error says; a setting given the wrong shape, or a value outside the choices a setting offers, is refused the same way, before the script starts. A failure while the block runs follows On error and carries the reason shown:

| Failure | Message | Reason |
|---------|---------|--------|
| Script Type is Source and the script is empty | `Missing required parameter: script` | Validation |
| Script Type is File and no file is named | `Missing required parameter: script_file` | Validation |
| Shell is blank | `Parameter 'shell' cannot be empty` | Validation |
| Shell does not run the probe file and print exactly `ok`, because it is not a POSIX shell | `Shell '{shell}' is not a POSIX shell. Shell Script supports only sh, bash, dash, zsh, ksh.` | Validation |
| Timeout is zero or negative | `Parameter 'timeout' must be positive` | Validation |
| Stop on pattern is ticked with both patterns empty | `Set a pass pattern, a fail pattern or both` | Validation |
| A pattern is not a valid regular expression | `Invalid pass pattern: {reason}` or `Invalid fail pattern: {reason}` | Validation |
| An input variable name is not a shell identifier | `Invalid variable name: '{name}'` | Validation |
| An input variable name starts with WAVE_ | `Variable names may not start with WAVE_: '{name}'` | Validation |
| An exported variable name is not a shell identifier | `Invalid script variable name: '{name}'` | Validation |
| An exported variable reuses a fixed output's name | `Script variable '{name}' has the name of a block output` | Validation |
| An exported variable is listed more than once | `Script variable '{name}' is listed more than once` | Validation |
| The script file is not there | `Script file not found: {path}` | StartFailed |
| The working directory is not there | `Working directory not found: {path}` | StartFailed |
| The shell is not installed on the WAVE host | `Shell not found on the WAVE host: {shell}` | StartFailed |
| The operating system refuses to start the script | `Could not start the script: {os error}` | StartFailed |
| The shared path resolver refuses the script file or the working directory | The resolver's own message, passed through unchanged, for example `artifact:// scheme requires artifacts directory, but none configured in context` | StartFailed |
| Script File names only a testdata:// or artifact:// root | `Path is the root folder: {path}` | StartFailed |
| The script exits with a non-zero code | `Script exited with code {code}: {line}`, where the line is the last line of Stderr that is not blank, trimmed and cut to 200 characters; just `Script exited with code {code}` when Stderr is empty or marked secret | NonZeroExit |
| Timeout runs out | `Script timed out after {n} seconds` (singular "second" when {n} is 1) | Timeout |
| A line matches the fail pattern | `Output matched the fail pattern: {line}`, the line cut to 200 characters; without the line when the matching stream is marked secret | FailPattern |
| A captured scalar does not fit its bound type | `Script variable '{name}' is not a valid {type}`, never echoing the value | OutputVariable |
| A captured value is not valid JSON for its bound type | `Script variable '{name}' is not a valid array: the value must use valid JSON array syntax`, `Script variable '{name}' is not a valid map: the value must use valid JSON object syntax` or `Script variable '{name}' is not a valid table: the value must use valid JSON array-of-objects syntax` | OutputVariable |

**REQ-3.4.1.18**

**Error Handling**: Shell Exec's messages name the command where the Shell Script block's name the script. The failures the two blocks share (Timeout not positive, the pattern rules, variable names, the working directory, a fail-pattern match) carry the Shell Script block's messages. A setting given the wrong shape, or a value outside the choices a setting offers, is refused before the command starts, as it is for the Shell Script block. The ones specific to Shell Exec are:

| Failure | Message | Reason |
|---------|---------|--------|
| Command is empty | `Missing required parameter: command` | Validation |
| Shell is blank | `Parameter 'shell' cannot be empty` | Validation |
| The shell is not installed on the WAVE host | `Shell not found on the WAVE host: {shell}` | StartFailed |
| The operating system refuses to start the command | `Could not start the command: {os error}` | StartFailed |
| The shared path resolver refuses the working directory | The resolver's own message, passed through unchanged, for example `artifact:// scheme requires artifacts directory, but none configured in context` | StartFailed |
| The working directory is not there | `Working directory not found: {path}` | StartFailed |
| The command exits with a non-zero code | `Command exited with code {code}: {line}`, where the line is the last line of Stderr that is not blank, trimmed and cut to 200 characters; just `Command exited with code {code}` when Stderr is empty or marked secret | NonZeroExit |
| Timeout runs out | `Command timed out after {n} seconds` (singular "second" when {n} is 1) | Timeout |
:::

::: design
## Design decisions

| ID | Decision |
|----|----------|
| SHRUN-1 | Shell Script runs on the WAVE host only and is not remotable. Inside a Remote Execution body it carries the L badge and runs on WAVE, as every block that is not remotable does. Running a script on a host is SSH Session Script's job |
| SHRUN-2 | There is no sandbox of any kind: no resource limits, no container, no separate user and no locked working directory, so there are no CPU, memory or storage limit rows and no run-as-user setting. The script runs as the WAVE server's own user and inherits the server's environment as it stands - nothing is stripped, nothing is built and no login shell is involved - because the block exists to run the tools the author would have run themselves |
| SHRUN-3 | Script Type selects the source: Source (typed into the block, the default) or File (a script file chosen with Browse in file mode over Test Data and Artifacts, or typed as `testdata://`, `artifact://` or an absolute or relative path on the WAVE host; a relative Script File starts at the block's Working Directory). A Shell row, default `/bin/bash`, names the program that runs the script, whatever the script's first line says; a relative program path in it also starts at the Working Directory. Nothing detects which shell is in use, but at run, before the script starts, WAVE checks that the Shell is a POSIX shell by starting it the way it starts the script, `{shell} -c '. "$0"' {probe file}`, on a probe file holding `printf ok`. Any output other than exactly `ok` fails the block as Validation with "Shell '{shell}' is not a POSIX shell. Shell Script supports only sh, bash, dash, zsh, ksh.", and the "Running the script under {shell}" line of SHRUN-12 is not written. Save and the recipe check do not make this check, because it starts a program |
| SHRUN-4 | Arguments is an ordered list of values, each a plain value or an expression, shown on the Block window as a one-line list field whose expand opens the shared list editor (FIELD-10): there each row is labeled with its position, moved with the up/down arrow pair, removed with its delete button, given {x} or ∅, and added with "+ Add argument". The script receives them as `$1` to `$n` in exactly the row order. There is no named-flag handling: a script that takes flags parses them itself. Source and File share the same list. A row is an argument, so an empty row is passed as an empty string; a row whose value is null fails the block before the script starts and names the row |
| SHRUN-5 | Input Variables maps a shell variable name to a WAVE value or expression, the alias pattern of the JSON parser's queries. Each entry is exported into the script's environment, so the script and every program it starts see it. Scalars arrive as text (booleans as `true` or `false`); a null value fails the block before the script starts and names the entry; arrays, maps and tables arrive as JSON text, keeping `null` items. A name must be a shell identifier - a letter or underscore followed by letters, digits or underscores - and must not start with `WAVE_` |
| SHRUN-6 | The Output Variables section ends with the variable exports: a table whose columns are Script Variable, Type, Secret and WAVE Variable, whose footer row is the "Add variable export" button, aligned to the Script Variable column. Script Variable is an editable name of a shell variable the script sets; WAVE Variable is the ordinary output binding, exactly one variable per export; Type is the Variable Setter's type select (VARSET-5): when the WAVE Variable cell names a variable that exists, the select is locked to that variable's type; otherwise (an empty cell, or a name that is not a variable yet) it is a free select, String by default, and a variable that does not exist yet is created with the chosen type when the sheet is saved. Picking an existing variable in the WAVE Variable cell sets the row's type to that variable's type, and the Type cell holds only the select. Secret is the checkbox every output row carries. A shell array bound to an array variable becomes a list whose elements are text. A shell associative array bound to a map variable becomes a map, in the shells that write their keys the way bash and ksh do; where the key syntax differs the script hands the map over as JSON. Every other value converts from its text to the bound variable's type, and a structured value is JSON only: an array needs JSON array syntax, a map JSON object syntax and a table a JSON array of objects, each named in its own message ("Script variable 'X' is not a valid array: the value must use valid JSON array syntax" and the map and table forms of it). A table takes its column names and types from its first row, and every later row must match them. An export left unbound is read and discarded, and a name listed more than once is refused, the canvas issue and backend validation reading "Script variable '{name}' is listed more than once". A name may not reuse the name of a fixed output (stdout, stderr, exit_code, success, error, reason), refused with the canvas issue and backend validation message "Script variable '{name}' has the name of a block output". A name error in the sheet follows the error rule (FIELDERR-3): an empty name shows its error once the name field has lost focus or Save is pressed, so a just-added row, whose name field takes focus, stays quiet until the author leaves it; a wrong name shows its error on the keystroke, before the author leaves the field; once shown, the error follows the value; the error sits on its own line under the row, so it never moves the row's other fields, and it does not repeat the name the field shows: "Name is required" (empty), "Name must start with a letter or underscore, and contain only letters, numbers, and underscores" (not a shell identifier), "A block output already has this name" (the name of a fixed output), "Another variable export has this name" (a repeated name) |
| SHRUN-7 | Variable exports are read when the script ends on its own: normally, with a non-zero exit code, through `set -e` or through `exit`. A script that installs its own EXIT trap replaces WAVE's, so its exports are not read; that is the amber case below. The exit hook is one piece of POSIX shell code used with every shell: it never asks which shell it is in, and it probes each exported variable itself, so a shell that has arrays hands back the elements and a shell without them hands back text. Each export is written separately, delimited so any value arrives intact, with its kind (scalar, indexed array, associative array or unset), to a WAVE-owned file outside the working directory. An export the script never set is not a failure: the WAVE variable keeps the value it had and a DEBUG line records it. When the exit hook never ran at all, because the script replaced it or handed its process to another program, the block turns amber with one WARN line, "Variable exports were not read: the script replaced WAVE's exit handler", and the bound variables keep their values. A script WAVE stops on timeout, Stop or shutdown returns Stdout, Stderr and Exit Code but no exports, because immediate termination leaves the shell no chance to run its handler. A pattern stop is not an immediate kill: WAVE terminates the process group first, gives the shell a short grace to run WAVE's exit handler, then kills the group, so the exports are read after a pass match and after a fail match; when the shell does not end within the grace, the block turns amber with one WARN line, "Variable exports were not read: the script did not end after the pattern match", and the bound variables keep their values |
| SHRUN-8 | Outputs are Stdout, Stderr, Exit Code and Success always, and Error and Reason only while On error is Record and continue - the K8s family's output core. A non-zero exit code is a failure. Every output lands only when the block ends; nothing is published while the script runs |
| SHRUN-9 | The Failure Handling group carries On error: Fail the block (default) or Record and continue. Under Fail the block a failed script binds nothing. Under Record and continue every output binds with whatever was captured, Success reads false, Error carries the message and Reason is one of `NonZeroExit`, `Timeout`, `FailPattern`, `StartFailed` (the script file, the working directory or the shell not found, a path refused, or the process could not be started) and `OutputVariable` (an export that cannot be read as the type of the variable it is bound to). Under Record and continue a conversion failure still binds the exports that converted, leaves the failed one's variable untouched, binds Stdout, Stderr and Exit Code, and turns the block amber with reason OutputVariable. Exit Code is always present: the script's own code; 137 when WAVE killed it, which is 128 plus the kill signal, the number a shell, Docker and Kubernetes all report for that end; and -1 when it never started |
| SHRUN-10 | Working Directory has no fixed default: left empty, the block starts in the temp folder Python reports on the machine it runs on, and the empty field shows the placeholder System temp folder. It carries Browse in folder mode over Test Data and Artifacts; it also takes `testdata://`, `artifact://`, or an absolute or relative path on the WAVE host; a relative Working Directory starts at the home folder of the operating-system user the WAVE server runs as, every other relative path on the block (Script File, a program path in Shell) starts at the Working Directory, and a `..` segment is followed wherever it leads. A directory that is not there fails the block before the script starts, with reason StartFailed. Browse stays on this row inside a Remote Execution body, because the block runs on WAVE there (TDATA-8) |
| SHRUN-11 | Every script and every Shell Exec command gets two WAVE variables in its environment: `WAVE_TESTDATA_DIR`, the running test's own Test Data folder that `testdata://` resolves against, and `WAVE_ARTIFACTS_DIR`, the run's artifacts folder. When the run has no such folder, for example a Function run outside a test, the variable is still present and empty. A Python Block on a remote host gets neither variable. Test data stays protected by its file permissions (files 0400, folders 0500, lifted only by WAVE's own changes): a script's write into it fails with the operating system's "Permission denied", with no further detection (TDATA-2) |
| SHRUN-12 | As the block starts, whatever Log Output says, one INFO line names what runs, under which program and where: "Running the script under {shell} on the WAVE host", or "Running {script file} under {shell} on the WAVE host" for a script file named as written; a typed script and a Shell Exec command ("Running the command under {shell} on the WAVE host") are never echoed. Log Output is a checkbox, off by default. While it is ticked, each stdout line goes to the run console at INFO and each stderr line at WARN as it arrives. A stream whose Secret box is ticked on its Output Variables row (Stdout or Stderr) is never written live, because a value WAVE has not yet seen cannot be masked; secret input values are masked in live lines as they are everywhere else |
| SHRUN-13 | Stop on pattern is a checkbox, off by default, with Pass pattern and Fail pattern rows: Python regular expressions searched for in each line of stdout and stderr. While it is ticked at least one pattern is required ("Set a pass pattern, a fail pattern or both") and both may be set. A Pass match stops the script and the block passes, with one INFO line in the run console, "Output matched the pass pattern: {line}", the line cut to 200 characters and omitted when the matching stream is marked secret; a Fail match stops it and the block fails with reason FailPattern; a line matching both fails. Stopping is the pattern stop of SHRUN-15: the group is terminated, the shell gets a short grace to run WAVE's exit handler, then the group is killed, so the exports are read after either match (SHRUN-7). A script that ends on its own before any match is judged by its exit code as usual. After a Pass match the block passes with its exports bound; a fail match under Record and continue binds the exports that converted. A slow pattern holds up only its own run and is no error; Stop ends it at once, and so does the Timeout of SHRUN-14, with its own reason and message |
| SHRUN-14 | Timeout is the number of seconds the script may run, default 300, and must be positive. When it expires the block fails, or records under Record and continue, with reason Timeout |
| SHRUN-15 | A block owns every process it starts, and a stop ends them: the same rule on the WAVE host and on an execution host. Locally WAVE starts a small watchdog, which starts the shell in a fresh process group. The watchdog holds a lifeline from WAVE and kills the whole group if WAVE dies without a chance to clean up; while WAVE is alive WAVE ends the group itself; and it reports the shell's exit code back. Timeout, Stop and a server shutdown end the whole group at once; a pattern stop terminates the group, gives the shell a short grace to run WAVE's exit handler, then kills the group. The Exit Code reads 137 for every WAVE stop. Remotely the Remote Execution worker plays the same middle role: it keeps listening while it works, and a stop request over the session, or the session closing, makes it kill the process group of whatever it started and exit. The launcher and the group kill are one mechanism, used by the local core and carried into the host bundle the way the file and Kubernetes cores are, so a local Helm run ends the same way and K8s, HTTP and File I/O inherit the remote half through the worker. When the script ends on its own, anything it left running in its group is killed too, because a leftover would otherwise hold the output open until the timeout. A Stop reaches blocks running inside Parallel branches the same way, because it cancels every lane. A program that deliberately detaches into its own session has left the group and is its own: once the script has ended or been stopped, WAVE reads what it still prints for a short grace and then closes the output, so it never holds the block. |
| SHRUN-16 | The block's documentation (Details page) carries exactly one version, 1.0.0, whose changelog names every setting (FIO-11). A saved Shell Script block is read only in the shape these decisions describe; no other shape is converted |
| SHRUN-17 | Shell Exec runs one command line on the WAVE host in a shell of the author's choice. Shell (default `/bin/sh`; it may include flags, for example `/bin/bash -o pipefail`) runs Command through its `-c` option, so pipes, redirects, globs and `&&` work. Shell Exec is not remotable: inside a Remote Execution body it carries the L badge and runs on WAVE |
| SHRUN-18 | Shell Exec shares Shell Script's local-process core and everything that is not about a script: Input Variables, under that same label, mapping a name to a value or expression with the name and conversion rules of SHRUN-5; Working Directory (SHRUN-10); Timeout (SHRUN-14); Log Output (SHRUN-12); Stop on pattern (SHRUN-13); Failure Handling and the output core (SHRUN-8, SHRUN-9; its messages say Command where Shell Script's say Script); termination (SHRUN-15); and `WAVE_TESTDATA_DIR` and `WAVE_ARTIFACTS_DIR` (SHRUN-11). It has no Script Type, no Arguments and no variable exports: the command line carries its own arguments and there is no script to set variables |
| SHRUN-19 | A glyph follows the role rather than the family: every Script block carries FileTerminal and every Exec block carries Terminal, so Shell Script sits beside K8s Script and SSH Session Script, and Shell Exec beside K8s Exec and SSH Session Exec, while the category color keeps the families apart. Display names "Shell Script" and "Shell Exec", category System, palette order Shell Script, Shell Exec, Python, File I/O, Log. SSH Session Exec is named to match; its plugin id is separate from the display name |
:::
