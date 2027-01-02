# WAVE and its host

::: basics
The WAVE host is the machine that WAVE runs on. WAVE keeps the settings of that machine out of your Tests, so a Test can give the same result on another WAVE host. [A few things](#what-still-comes-from-a-host) still come from the host, such as the environment that a script sees.

::: details
WAVE itself holds what decides the result of a Test, apart from the four things in [What still comes from a host](#what-still-comes-from-a-host). Nothing else of the account that WAVE runs under, the environment variables of the WAVE host or its system files changes a result silently. So a Test that uses none of the four and passes on one WAVE host passes on another one, against the same systems.

In some places, WAVE can also use something of the WAVE host, such as its proxy settings. You turn that on in [Settings](index.md), and Settings shows what it is. The run log says when a Block used it.

Scripts are different. They always get the environment of the WAVE host, and there is no setting for it.

::: design
**REQ-4.6.8** Test outcomes never depend on hidden WAVE host state

WAVE owns everything that can decide a test's result. The account WAVE runs under, the WAVE host's environment variables and its system files never change an outcome silently, so a test that passes on one WAVE host passes on another against the same systems under test. Where WAVE still uses something of the WAVE host, an admin turns it on in Settings, Settings shows what it is, and the run log says when a block used it.
:::

## What WAVE uses instead of the host

::: basics
WAVE has its own list of trusted SSH hosts, and its own settings for certificates and for a proxy. A Block takes its login from its own settings, not from files on the WAVE host.

::: details
| For | WAVE uses | WAVE does not use |
|---|---|---|
| SSH host keys | Its own list of [trusted SSH hosts](02-trusted-ssh-hosts.md) | The known hosts file of the account |
| SSH login and jump hosts | The Block's settings, and the [SSH sessions](../../blocks/04-remote/01-ssh-sessions.md) that you chain in WAVE | The account's SSH config file, default keys and SSH agent |
| Server certificates | The Block's CA Certificate, or the additional [certificates](03-certificates.md) and the public authorities that you chose in Settings | Environment variables that point to other certificates or TLS settings |
| Web proxy | The [proxy](04-proxy.md) in Settings, off by default, or the choice in the [HTTP](../../blocks/03-network/01-http.md) Block | The proxy variables of the WAVE host, unless you pick them in Settings |
| [Helm](../../blocks/08-helm.md) | A clean environment, and the Block's own login for the registry | Helm settings, registry logins and Docker logins on the WAVE host |
| File types | Its own table of file types | The WAVE host's table of file types |
| [SQL](../../blocks/05-databases/01-sql.md) connections | The Block's settings, WAVE's own SQLite, and `WAVE` as the program name | Oracle's network configuration, the time zone and the SQLite library of the WAVE host |
| [Relative paths](../11-results/04-test-data.md#where-a-relative-path-starts) | The Block's Working Directory, or the home folder of the account that the Block runs as | The folder that WAVE was started from |
| The folder where a script works | The Block's Working Directory. When it is empty, the temp folder of the machine where the Block runs. | A fixed temp path |
| [Data folder](01-config-file-and-data-folder.md) | The setting in the config file, written at installation | The folder that WAVE was started from |
| [Config file](01-config-file-and-data-folder.md) | The file in WAVE's installation folder, or the one that an environment variable names by its absolute path | The folder that WAVE was started from |
| Text | UTF-8 | The locale of the WAVE host |

::: design
**REQ-4.6.8**

**Where the WAVE host could reach a run, and what WAVE uses instead**:

| Concern | What WAVE uses | What it never reads |
|---------|----------------|---------------------|
| SSH host keys | WAVE's trusted SSH hosts list (REQ-4.5.14) | the account's known hosts file |
| SSH login and jump hosts | the block's own rows and WAVE's session chain (REQ-4.5.15) | the account's SSH config file, default keys and SSH agent |
| Server certificates | the block's CA, or the Additional Certificates plus the public authorities chosen in Settings (REQ-4.5.16) | environment variables that point the TLS library at other certificates or configuration |
| Web proxy | the Proxy setting, off by default (REQ-4.7.14), or the HTTP block's own choice (REQ-3.4.3.9) | the WAVE host's proxy variables, unless an admin picks them as the Proxy setting's source |
| Helm | a clean environment and the block's own registry credentials (REQ-3.5.3.6) | helm's settings, registry logins and Docker credentials on the WAVE host |
| File types | WAVE's own file-type table (REQ-3.4.3.10) | the WAVE host's file-type table |
| SQL drivers | the block's rows, WAVE's own SQLite and the program name WAVE (REQ-3.4.1.19) | Oracle's network configuration, the WAVE host's time zone and its SQLite library |
| Relative paths | the home folder of the account the block runs as, or the block's Working Directory (REQ-3.4.3.12) | the folder WAVE was started from |
| Script working folder | the temp folder Python reports where the block runs (REQ-3.4.3.11) | a fixed temp path |
| Data folder | the config file setting written at installation (REQ-4.7.13) | the folder WAVE was started from |
| Config file | the file in WAVE's own installation folder, or the one an environment variable names by absolute path (REQ-4.7.15) | the folder WAVE was started from |
| Text | UTF-8 (REQ-4.6.9) | the WAVE host's locale |

A script starts in the Block's Working Directory. Only when that is empty does it start in the temp folder.
:::

## What still comes from a host

::: basics
Scripts see the environment of the WAVE host, as they would in a terminal on that machine. Helm Blocks use the `helm` program that is installed there. A Block that runs on a remote host uses the environment of that host.

::: details
Four things come from a host on purpose:

- **Scripts**: [Shell Script, Shell Exec](../../blocks/06-system/01-shell-script-and-shell-exec.md) and [Python](../../blocks/06-system/02-python.md) get the environment of the WAVE host unchanged, with its proxy variables. The tools that a script calls find what they would find in a terminal there.
- **The `helm` program**: WAVE brings no `helm`. A [Helm Block](../../blocks/08-helm.md) runs the one on the machine where the Block runs, so its version can change the result.
- **Remote hosts**: A Block inside a [Remote Execution](../../blocks/04-remote/04-remote-execution.md) runs with the environment of the remote host. HTTP and Helm also use the proxy settings of that host. So you check a system as that host sees it. The Block checks certificates by your choice in WAVE. When you chose the store of the WAVE host, the remote host [uses its own store](03-certificates.md#blocks-on-a-remote-host).
- **Database connections**: The database sees the real machine name and account. A database administrator can use them to trace a connection.

::: design
**REQ-4.6.8**

**What stays with the WAVE host on purpose**: Scripts (Shell Script, Shell Exec and Python) inherit the WAVE host's environment unchanged, proxy variables included, because the tools a script calls must find what they would find in a terminal on that machine (SHRUN-2). A block running on a remote host inside a Remote Execution body runs with that host's own environment and proxy settings, because giving a check that host's vantage point is the reason to run it there; WAVE's certificate trust still travels with it (REQ-4.5.16). The machine name and account a database driver reports stay as they are, because they are true facts a database administrator uses to trace a connection.

The `helm` program comes from the host too: a Helm Block runs the one on the `PATH` of the machine where it runs, or the one that Helm Path names. When the public authorities come from the store of the WAVE host, a Block on a remote host uses the store of that remote host.
:::

## Text in every language

::: basics
You can use the letters of every language in names and values. WAVE reads and writes all text as UTF-8, so a file is the same on every WAVE host.

::: details
WAVE reads and writes all text as UTF-8, whatever the locale of the WAVE host. This covers:

- What WAVE stores
- The log files of a run
- Exports and imports of Blocks
- Report files
- The output of the programs that WAVE runs, when it reads that output as text

So a Test file, a log or an export is the same, byte for byte, on every WAVE host. A letter such as `ü` or `測` never causes an encoding error on a host with another locale.

::: design
**REQ-4.6.9** UTF-8 text everywhere

WAVE reads and writes all text as UTF-8, whatever the WAVE host's locale: its own storage, the run's log files, block import and export, report files, and the output of the programs it runs whenever it reads that output as text. A test file, a log or an export is therefore the same bytes on every WAVE host, and a name or value outside ASCII never turns into an encoding error on a host with a different locale. The build enforces the rule: code that opens a text file without naming its encoding fails the build's lint check, together with a check that also covers the calls the lint rule cannot see.
:::

## When WAVE does not start

::: details
File names, and the arguments that WAVE gives to the programs it starts, are UTF-8 too. When the WAVE host uses another encoding for file names, WAVE refuses to start. Its message names the setting that turns on UTF-8: `PYTHONUTF8=1`, in the environment that starts WAVE.

WAVE never refuses a host with a UTF-8 locale or with no locale at all. It never refuses macOS or Windows for this reason either.

::: design
**REQ-4.6.9**

**File names and program arguments**: File names and the arguments WAVE passes to the programs it starts are UTF-8 too. A host whose file-name encoding is not UTF-8 would store the same name as different bytes than every other WAVE host, so WAVE refuses to start there, in the way it refuses an unusable config file, and its message names the one setting that turns UTF-8 on. A host with a UTF-8 locale or no locale at all is never refused, and neither is macOS or Windows.

The setting is `PYTHONUTF8=1`, in the environment that starts WAVE.
:::

## Text from remote hosts and pods

::: basics
WAVE reads the output of an SSH session or a container as UTF-8. When a byte does not fit, you see a replacement character, and the Block goes on.

::: details
| Text | What WAVE does |
|---|---|
| Output of a Python Block | It is UTF-8 on every host. |
| Output of an SSH session | WAVE reads it as UTF-8. A byte that is not UTF-8 shows as the replacement character, and never fails the Block. |
| Output of a container, in K8s Exec, K8s Script and K8s Logs | The same as for an SSH session. |
| A script or a command that you send over SSH | WAVE never changes it. When it cannot be written as UTF-8, the Block fails before WAVE sends anything. |
| A path in [SFTP](../../blocks/04-remote/03-sftp.md) | When it cannot be written as UTF-8, the Block fails before WAVE sends anything. The Block can also take a [name that is not UTF-8](#file-names-that-are-not-utf-8), in the form that WAVE shows. |
| File names in a [Kubernetes](../../blocks/07-kubernetes/04-run-and-copy-in-pods.md) copy | WAVE reads and writes them as UTF-8. A [name that is not UTF-8](#file-names-that-are-not-utf-8) keeps its bytes. |

A Remote Execution works in UTF-8 on the remote host, whatever the locale of that host.

::: design
**REQ-4.6.9**

**Remote hosts and blocks**: On a remote host WAVE's own worker runs in UTF-8 whatever that host's locale. A Python block's printed output is UTF-8 on every host. Output read from an SSH session, and from a Kubernetes container by K8s Exec, K8s Script and K8s Logs, is decoded as UTF-8; a byte that is not UTF-8 shows as the replacement character and never fails the block, as with a local program's output. What WAVE sends over an SSH session is never altered that way: a script or command that cannot be written as UTF-8 fails its block before anything is sent, and so does an SFTP path that holds such a character. Archive member names in a Kubernetes copy are UTF-8.
:::

## File names that are not UTF-8

::: basics
A file name can hold bytes that are not UTF-8. WAVE shows each such byte as a code, such as `\xe9`. In the next Block, enter the name as WAVE shows it.

::: details
A file name can hold bytes that are not UTF-8, such as a name written in Latin-1. SFTP, [File I/O](../../blocks/06-system/03-file-io.md) and K8s Copy show each such byte as `\xNN`: a backslash, `x` and two lowercase hex digits. You see this form in every name, path and 'Summary' that they report. It is the same on every host and needs no setting. The command `ls -b` prints the same form.

For example, `caf`, the byte E9 and `.txt` show as `caf\xe9.txt`. A name in valid UTF-8 shows unchanged, with its international letters.

- **In lists**: A list of files goes on over such a name and does not fail.
- **In a path**: Enter the name as the Block showed it. In a path, `\x` and two hex digits from `80` to `ff` stand for that one byte, in upper or lower case. Every other backslash stays as you typed it. The pages of [SFTP](../../blocks/04-remote/03-sftp.md) and [K8s Copy](../../blocks/07-kubernetes/04-run-and-copy-in-pods.md) tell which of their paths read this form.
- **On disk**: A file that such a Block puts on the WAVE host keeps its original name, so other tools there see the real one.
- **In the Workbench**: The list of the session's files, [Session Artifacts](../11-results/03-artifacts.md#see-the-files-of-a-run-in-the-workbench), shows names in the same form. You can open such a file, and a download gets the name that the list shows.

A run that meets such a file name goes on as usual, and keeps the statuses of its Blocks and its variables.

::: design
**REQ-4.6.9**

**File names that are not UTF-8**: A file name on a remote host, in a pod or on the WAVE host can still hold bytes that are not UTF-8, such as a name written in Latin-1. SFTP, File I/O, on WAVE and on a remote host, and K8s Copy show each such byte as `\xNN`, a backslash, `x` and two lowercase hex digits, the form `ls -b` prints, in every name, path and Summary they report: `caf` followed by the byte E9 and `.txt` reads `caf\xe9.txt`, while a name that is valid UTF-8, international letters included, shows unchanged. The form is the same on every host and needs no setting, and a listing keeps going over such a name instead of failing on it. Their path rows read the form back: `\x` followed by two hex digits from 80 to ff, in either case, is that one byte, so a name a block listed works as it is in the next block, and any other backslash stays as typed. A file such a block lands on WAVE keeps its original bytes, so other tools on the WAVE host see its real name. The workbench's session files panel follows the same rule: it lists such a name as `\xNN`, a listed name opens as it is, and a download is saved under the name the panel lists. A run that meets such a name keeps its block statuses and variables like any other.
:::

## Downloads and uploads

::: basics
A file that you download keeps the letters of its name, in every language.

::: details
When you download a file that is named after your own data, the name keeps the letters, digits and marks of every language. For a Test with the name `Grüße 測試`:

- The export is `Grüße-測試.yaml`.
- The archive of its Test Data is `testdata-Grüße-測試.zip`.

WAVE refuses text that cannot be written as UTF-8. This holds for an imported file, a [recipe](../13-ai-assistants/02-recipes.md) and all that a browser or a program sends to WAVE. WAVE refuses the whole of it, before it stores or starts anything, and the answer says where the text is. WAVE also refuses an upload whose form names a charset other than UTF-8.

::: design
**REQ-4.6.9**

**Downloads and incoming text**: A file WAVE hands out under a name taken from the user's data keeps the letters, digits and marks of every language in that name: the export of a Test called `Grüße 測試` is saved as `Grüße-測試.yaml`, and its Test Data archive as `testdata-Grüße-測試.zip`. The name travels in the encoded form of the download header, with a plain stand-in beside it for a client that reads only that form. Text that cannot be written as UTF-8 (half of a character pair) never enters WAVE: a request, an imported file, an MCP recipe or a message sent over the live connection that holds such text is refused whole before anything is stored or started, and the answer says where the text is. An upload whose form names a charset other than UTF-8 is refused the same way.
:::
