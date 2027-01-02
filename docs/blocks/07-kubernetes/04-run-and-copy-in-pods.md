# Run commands and copy files in pods

::: basics
Three Blocks work inside a container of a pod. K8s Exec runs a command, K8s Script runs a script, and K8s Copy copies files into the pod or out of it.

::: details
Three Blocks work inside a running container of a pod: K8s Exec, K8s Script and K8s Copy. Each one needs these settings:

- **K8s Session**: The session of a [K8s Connect](01-connect-to-a-cluster.md) Block.
- **Pod**: The name of the pod.
- **Container**: The name of the container, also when the pod has only one. There is no default, because WAVE never picks a container for you.

They share [settings](index.md#shared-settings) and [outputs](index.md#errors) with the other Kubernetes Blocks, such as 'Namespace', 'On error' and 'Success'.

'Timeout' is how long the Block waits without any answer or output from the pod. It is 60 seconds by default. A command that prints nothing for that long fails the Block, so raise 'Timeout' for a long, silent command. A command that keeps printing can run longer.

::: design
**REQ-5.1.1** Kubernetes API

**Streaming Channel**: Command execution in containers uses the Kubernetes exec subprotocol: an HTTP connection upgraded to a WebSocket, with the standard streams and an error/status stream multiplexed as prefixed channels. WAVE's WebSocket client implements the handshake and framing over the same TLS engine as the REST client, honors deadlines, and surfaces the exit status carried on the error channel. API servers have served WebSocket exec across the entire supported version range; WAVE always negotiates at least the protocol version that carries structured exit codes, and uses the newer stream-close-capable version where the server offers it. Closing a single stream mid-session (finishing standard input without aborting the command) exists only in that newer version, served from Kubernetes 1.30, so the one block that feeds content on standard input requires 1.30 or newer and says so plainly when the server does not offer it, while every other block over this channel uses no standard input and runs across the whole supported range. File copying between a pod and the WAVE side rides this same channel rather than an API of its own: it drives the container's own archiving tools over an exec session and, like command execution, needs nothing of the channel beyond the standard streams and the status the error channel carries.
:::

## Run a command or a script

::: basics
K8s Exec runs one command, and K8s Script runs a script of many lines. Both give you what the command wrote and its exit code, so that later Blocks can check them.

For example, run a command that prints a setting of your application, and check that it is right.

::: details
K8s Exec and K8s Script differ in these points:

| | K8s Exec | K8s Script |
|---|---|---|
| What it runs | One command line. | A script of many lines, through the program in 'Interpreter'. The default is `/bin/sh`. |
| How it runs | Directly, not through a shell. Quotes group words into one argument, as in a shell. | The interpreter reads the script from its standard input. WAVE writes no file in the container. |
| Standard input | None. You cannot send input to the command. | Holds the script. |
| Cluster | Every cluster that the [Kubernetes Blocks](index.md) support. | Kubernetes 1.30 or newer. |

Both have the same outputs:

| Output | What it holds |
|---|---|
| Stdout | What the command or the script wrote to standard output. |
| Stderr | What it wrote to standard error. |
| Exit Code | The exit code that it returned. |

An exit code other than 0 fails neither of the two Blocks. Check the code with an [Assert](../02-controls/04-assert.md), or pick a branch by it with an [If / Else](../02-controls/02-if-else.md).

With 'Record and continue', check 'Success' before 'Exit Code'. When the cluster refuses the call, 'Success' is false, and 'Exit Code' is 0.

These rules hold for a script:

- 'Interpreter' takes a program that reads a script from its standard input, such as `bash`, `python3` or `perl`. It can have options, such as `bash -e`.
- The script is plain text, so its editor shows no format picker. You can write the script as a [template](../../guide/06-variables/08-templates.md).
- The limit for the length of a command line does not apply to the script.
- K8s Script has no setting for a working directory. Change the directory in the first line of the script.
- On a cluster older than 1.30, the Block fails, and the message says that it needs 1.30 or newer. With 'Record and continue', 'Reason' is `UnsupportedVersion`. To run a script there, copy it into the container with K8s Copy, and then run it with K8s Exec.

WAVE reads the output of both Blocks as UTF-8. A byte that is not UTF-8 shows as the replacement character `U+FFFD`. This is the same in the outputs, in the [Console](../../guide/09-run-and-debug/07-console.md) and in the saved run.

To run WAVE's own Blocks from another machine, use [Remote Execution](../04-remote/04-remote-execution.md).

::: design
**REQ-3.4.1.5** Kubernetes API operations

The execution split mirrors the SSH family deliberately. K8s Exec runs one command line in a running container and returns its streams and its exit code. The command is written as a single line and split the way a shell splits one, so quotes group arguments, and it is then run directly rather than through a shell, which is how the Kubernetes exec API runs it. Exec has no standard input at all - one command line in, the two streams and the exit code out, on every cluster the family supports - and a non-zero exit code is data the workflow branches on, not a block failure. K8s Script hands a multi-line script to a chosen interpreter by writing the script to the interpreter's standard input and then finishing it, so nothing is written to the container's filesystem and the script's length is not bounded by a command-line argument limit. The script body's editor shows no format picker and none of the JSON, YAML, XML or Auto choices; Template stays available as the value Kind (PYRUN-15). Finishing standard input without aborting the command exists only from Kubernetes 1.30, so K8s Script requires 1.30 or newer; on an older cluster it is an ordinary block failure carrying Error and Reason, and a script reaches such a cluster by being copied in and then executed. Nothing on the block's configuration surface states the requirement: it is stated on the block's own reference page. K8s Script has no working directory, because the Kubernetes exec API has no such notion. Both ride the Kubernetes exec channel: a WebSocket stream negotiated with the API server, multiplexing the standard streams and a status channel that carries the exit code. Their output is read as UTF-8, and a byte that is not UTF-8 shows as the replacement character U+FFFD, as it does in K8s Logs and SSH, in the outputs, the run console and the saved run alike; K8s Copy's error text follows the same rule, while the file copy itself stays byte-exact and is not affected. Richer WAVE-native logic running from a pod belongs to the Remote Execution model, which owns "WAVE plugins act from another vantage point".

K8s Script treats an exit code other than 0 as data too. When the cluster refuses the call and 'On error' is 'Record and continue', 'Exit Code' is 0 and 'Success' is false. 'Interpreter' is `/bin/sh` by default and can carry options. 'Timeout' is 60 seconds by default on K8s Exec, K8s Script and K8s Copy. It limits each wait for an answer or output from the pod, so a command that keeps printing can run longer. On a cluster older than 1.30, 'Reason' of K8s Script is `UnsupportedVersion`.
:::

## Copy files and folders

::: basics
K8s Copy copies files and whole folders between a pod and the WAVE host, the machine that WAVE runs on. Pick 'From Pod' to get files out of a pod, or 'To Pod' to put files into it.

On the WAVE host, the files can be [artifacts](../../guide/11-results/03-artifacts.md) of the run, or files at any path. A copy to a pod can also take a file from [Test Data](../../guide/11-results/04-test-data.md).

::: details
K8s Copy copies files and whole folders between a pod and the WAVE host, the way `kubectl cp` does. You set what to copy and which way:

| Setting | What it does |
|---|---|
| Direction | 'From Pod', the default, copies from the pod to the WAVE host. 'To Pod' copies from the WAVE host to the pod. |
| Source Path | The file or folder to copy. It is a path in the pod with 'From Pod', and a path on the WAVE host with 'To Pod'. |
| Target Path | Where the copy goes, with the name that it gets there. It is a path on the WAVE host with 'From Pod', and a path in the pod with 'To Pod'. |
| No Preserve | Leaves the permissions and the ownership of the files behind in a copy to the pod. It is off by default, as in `kubectl`. |
| Max size (MiB), Max files | The [limits of a copy from the pod](#results-and-limits-of-a-copy). |

The path on the WAVE host can have these forms:

- **Artifacts**: `artifact://` and a path names a file of the [run](../../guide/11-results/03-artifacts.md). Use it to save what you copy from a pod, and to send a file that an earlier Block of the same Test wrote.
- **Test Data**: `testdata://` and a path names a file in the [Test Data](../../guide/11-results/04-test-data.md) of the Test. It works only for 'Source Path', because Test Data is read-only.
- **A path on the machine**: An absolute or a [relative path](../../guide/11-results/04-test-data.md#where-a-relative-path-starts) works too.

Inside a [Remote Execution](../04-remote/04-remote-execution.md), use only a path on the machine. It names a place on the remote host. You can save the Test with a path to artifacts or Test Data there, but the Block refuses it in the run, before it copies anything.

The container must have the programs that do the copy:

| Direction | What the container needs |
|---|---|
| From Pod | `tar` |
| To Pod | `tar`, a shell and `base64` |

For a copy to the pod, the folder that the copy goes into must already exist in the container. It needs free space of about two and a half times the size of the files. WAVE puts an encoded archive in a new folder beside the target, and removes that folder when the copy ends.

A copy never changes the content of a file. A copy from the pod brings files only, so it leaves out symbolic links and empty folders. K8s Copy uses no standard input, so it does not need Kubernetes 1.30 as K8s Script does.

::: design
**REQ-3.4.1.5**

K8s Copy moves files and whole directories between a pod and the WAVE host over the same exec channel, the way kubectl cp does: it drives the container's own archiving tools rather than an API the cluster serves for the purpose, so a pull needs tar present in the container and a push additionally needs a shell and base64, and stages its encoded archive in a directory it creates beside the target and removes once the copy finishes, so the space it needs there falls on the filesystem the copy is landing on. It uses no standard input in either direction, so unlike K8s Script it carries no cluster-version requirement of its own. Direction is an explicit choice of From Pod or To Pod, and the two path rows keep fixed names whose meaning follows that choice, so a path row never silently changes sides and each row states plainly whether it is a pod path or a WAVE path. The path a copy takes outside the pod is the run's artifacts, and because the path row takes the vocabulary the file-handling blocks share, an absolute or relative path also resolves; artifacts are the route that works end to end. K8s Copy grows no upload path of its own: a push sources a file an earlier block in the same test wrote.

'Source Path' of a copy to the pod also takes a file or folder of Test Data, with `testdata://`. 'Target Path' is the path of the copy itself, and the folder that holds it in the container must exist. A copy from the pod leaves out symbolic links and empty folders. The free space that a copy to the pod needs is about two and a half times the size of the files.
:::

## Results and limits of a copy

::: basics
The output 'Summary' lists each file that was copied: where it came from, where it is now, and its size.

A copy from a pod has a limit for its size and for its number of files, so it cannot fill the disk of the WAVE host. You can change both.

::: details
'Summary' is a table with one row for each file. Its columns are `SOURCE`, `TARGET` and `SIZE`. The number of rows is the number of files that were copied.

A copy from the pod has two limits, under 'Advanced':

| Setting | What it limits | Default |
|---|---|---|
| Max size (MiB) | The size of the whole copy. `0` means no limit. | 256 |
| Max files | The number of files. `0` means no limit. | 10,000 |

A copy that goes over a limit stops at that moment. WAVE removes what the copy wrote, and puts back each file that it replaced. The choice in 'On error' then decides what happens. With 'Record and continue', 'Reason' tells what stopped the copy:

| Reason | What happened |
|---|---|
| `ArchiveTooLarge` | The copy went over 'Max size (MiB)'. |
| `ArchiveTooManyEntries` | The copy went over 'Max files'. |
| `NonZeroExitCode` | A program in the container failed, for example because the file does not exist. |

WAVE writes the files to disk as they arrive. So the memory that WAVE uses does not grow with the size of the copy or with the limits.

A copy to the pod has no size limit, because its files come from the WAVE host.

K8s Copy has no setting to try again after a broken transfer. Handle that failure in the Test, for example with a [Try / Catch](../02-controls/06-try-catch.md).

::: design
**REQ-3.4.1.5**

What was copied is reported as a Summary table, one row per file carrying where it came from, where it landed, and its size. There is no separate count and no list of paths: the table's own row count carries that. Of kubectl cp's own options K8s Copy carries the container choice and the option not to carry permissions and ownership across, which by default do carry across, as kubectl carries them. It has no retry option: a broken transfer is what the test's own error handling is for. A copy from the pod is written to disk as it arrives, so WAVE's memory does not grow with the size of the copy or with its limits. For From Pod the Advanced group carries Max size (MiB), 256 by default, and Max files, 10,000 by default, where 0 means no limit; the limits guard the disk on the WAVE host, and a copy that crosses either one is stopped at that moment, what it had written is removed and any file it had replaced is put back as it was, so a runaway path in a container cannot fill the WAVE host. To Pod carries no size limit, because the files it copies come from the WAVE host. The stop reads as a cluster-side failure and follows the block's On error choice. The Advanced group's footer reads "Namespace and identity in place of what the session provides, and size limits for copies from the pod" (K8SEXEC-10).

'Reason' is `ArchiveTooLarge` for a copy over 'Max size (MiB)', `ArchiveTooManyEntries` for one over 'Max files', and `NonZeroExitCode` when a program in the container failed.
:::

## File names that are not UTF-8

::: details
A file in a pod can have a name that is not valid UTF-8, such as a name in Latin-1. K8s Copy copies it like any other file, and the copy on the WAVE host keeps the original name. 'Summary' shows the name in the form that [every Block uses](../../guide/14-settings/05-wave-and-its-host.md#file-names-that-are-not-utf-8), such as `caf\xe9.txt`.

With 'From Pod', you can use this form in 'Source Path' and 'Target Path'. [File I/O](../06-system/03-file-io.md#file-names-with-unusual-characters) reads it too. With 'To Pod', the Block reads both paths as you typed them.

::: design
**REQ-3.4.1.5**

A file in the pod whose name is not valid UTF-8, such as a name written in Latin-1, is copied like any other. Each byte of such a name that is not UTF-8 shows as `\xNN`, a backslash, `x` and two lowercase hex digits, the form `ls -b` prints, so `caf` followed by the byte E9 and `.txt` reads `caf\xe9.txt` in the Summary; a name that is valid UTF-8 shows unchanged. A copy from the pod lands the file on the WAVE host under its original bytes, so other tools on the WAVE host see its real name, and the Summary's form leads back to it: for a copy from the pod, Source Path and Target Path read `\x` followed by two hex digits from 80 to ff, in either case, as that one byte, as every File I/O path does, so a File I/O Read of the path the Summary shows reads that file; any other backslash stays as typed. A copy to the pod reads its rows as typed. The help of the rows that read the form says: `A name byte that is not UTF-8 shows as \xNN, and \xNN here reads back as that byte.` (REQ-4.6.9)
:::

::: design
## Design decisions

| ID | Decision |
|----|----------|
| K8SEXEC-1 | K8s Exec has no stdin row. The command travels in the request URL, not over stdin, so nothing about running a command needs one; stdin serves only a command that reads input while it runs, and SSH Session Exec has no such row either. One command line in, stdout, stderr and exit code out, on every cluster at or above the family floor |
| K8SEXEC-2 | K8s Script streams the script body to the interpreter's standard input, as SSH Session Script does, and therefore needs Kubernetes 1.30 or newer. Nothing on the sheet says so - no warning row, no banner, no notice. The requirement is stated on the plugin's Details page, and an older cluster is an ordinary block failure carrying Error and Reason |
| K8SEXEC-3 | K8s Script has no working-directory row even though SSH Session Script carries one, because kubectl exec has no such flag (GEN-7) |
| K8SEXEC-4 | The path a K8s Copy takes outside the pod is the run's artifacts, and K8s Copy grows no upload path of its own. The path row takes the vocabulary the shipped file-handling blocks share, so an absolute or relative path also resolves, but artifacts are the route that works end to end: a push sources a file an earlier block in the same test wrote. Inside a Remote Execution body the test saves with either scheme, the remote host refuses a scheme on the local side at run time, and a plain path names a path on the remote host |
| K8SEXEC-5 | K8s Copy expresses direction with a Direction row offering From Pod and To Pod, and keeps two fixed path rows, Source Path and Target Path, whose meaning follows the direction. The labels never move. Each label is two rows gated on Direction sharing one field, so each info badge states truthfully whether the row is a pod path or a WAVE path |
| K8SEXEC-6 | K8s Copy reports what it copied as a Summary table and nothing else: one row per file, columns SOURCE, TARGET and SIZE, named so they read correctly in both directions. There is no list-of-paths output and no Count; the table's own row count carries it |
| K8SEXEC-7 | Of kubectl cp's three own options K8s Copy carries Container and No Preserve and drops Retries. No Preserve is a tick, default unticked, which is kubectl's default (GEN-7) and means permissions and ownership carry over. Retries retries a broken transfer, which the test's own error handling already covers, and the flag exists for long copies over flaky links rather than for a cluster a test talks to |
| K8SEXEC-8 | Glyphs for the three exec-channel blocks: Exec = Terminal, Script = FileTerminal, Copy = ArrowRightLeft. A glyph follows the role rather than the family (SHRUN-19), so K8s Script shares FileTerminal with Shell Script and SSH Session Script, and K8s Exec shares Terminal with Shell Exec and SSH Session Exec; the category color keeps the families apart |
| K8SEXEC-9 | Container is a required row on all three exec-channel blocks, with no default and nothing to leave empty. Naming the container is part of naming the target: a pod with more than one container makes the cluster refuse a call that does not name one, and WAVE does not pick a container on the author's behalf the way kubectl does. A deliberate exception to the kubectl-parity rule, alongside the dropped Retries option |
| K8SEXEC-10 | K8s Copy From Pod: Advanced carries Max size (MiB) (default 256) and Max files (default 10,000); 0 means no limit. The copy is written to disk as it arrives, so WAVE's memory does not grow with the limit; crossing a limit stops the copy and removes what it had written. The Advanced footer reads `Namespace and identity in place of what the session provides, and size limits for copies from the pod` |
:::
