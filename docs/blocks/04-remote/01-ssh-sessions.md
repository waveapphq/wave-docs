# SSH sessions

::: basics
An SSH session is a connection from WAVE to a remote host. Use it to run commands and scripts there, for example to read a log. You log in once, and many Blocks can then use the same connection.

::: details
An SSH session is a connection from WAVE to a remote host. You log in once, and many Blocks can then use the same connection. Four Blocks work with sessions:

| Block | What it does |
|---|---|
| SSH Session Open | Connects to a host, logs in and gives you a Session ID. |
| SSH Session Exec | Runs one command on an open session. |
| SSH Session Script | Runs a whole script on an open session. |
| SSH Session Close | Closes a session. |

Use a session for work on another machine, also one that WAVE cannot reach directly:

- Run maintenance commands on a remote host.
- Read the configuration or the logs of several hosts.
- Capture packets on a Kubernetes node behind a master node or a bastion host.

The remote host needs only a standard SSH service. WAVE installs nothing on it. The connection uses SSH protocol version 2 and supports modern encryption, such as AES-256 and ChaCha20-Poly1305.

Three more Blocks can use an open session: [SSH Tunnel Open](02-ssh-tunnels.md), [SFTP](03-sftp.md) and [Remote Execution](04-remote-execution.md).

::: design
**REQ-3.4.1.3** SSH remote execution

WAVE provides SSH remote execution enabling workflows to run commands on remote hosts, reach systems not directly accessible from the WAVE backend, and perform operations that require a specific host context such as Kubernetes node access, administrative tasks, and diagnostic collection.

**Plugin family**: SSH remote execution is delivered as a small family of plugins addressing different workflow needs. A stateful session trio (Session Open, Session Exec, Session Close) manages a connection's lifecycle explicitly, so a single authenticated connection is reused across many workflow nodes. A session-riding Script plugin runs a whole script, in an interpreter of the user's choice, over an open session. A separate tunnel plugin forwards a local port through SSH for service reachability. Every one of these rides the same session transport, so each inherits multi-hop reachability and the session's authentication without redeclaring them.

**Primary use cases**: SSH remote execution serves Kubernetes node access (packet capture and log inspection on worker nodes reached through a bastion or master node), administrative and maintenance commands on remote systems, and configuration and diagnostic retrieval across distributed hosts. The stateful session trio is the right tool when many commands run against the same host, or against a host reached through a chain, because the connection and its authentication are established once and reused. A tunnel complements the trio when a test must reach a network service - a database, an API, a management port - that is accessible from such a host, rather than run a command on the host itself.

**REQ-5.1.5** SSH protocol for node access

The SSH plugins realize WAVE's SSH-protocol integration for node access. The transport is a pure SSH client so any host exposing a standard SSH service is reachable without WAVE installing anything on it. Reaching a host that is only accessible through intermediary hosts is handled by chaining SSH connections (a session established through a parent session's connection), which generalizes bastion and Kubernetes-master access patterns to chains of any depth. This SSH-protocol channel is the foundation on which the tunnel (service port forwarding) and remote-execution (running a plugin's logic from a chosen host) capabilities build.

**SSH Remote Session Plugin**

The SSH Remote Session plugin provides explicit connection lifecycle management for complex workflows requiring multi-command sequences on one connection, nested SSH connections via jump hosts, and precise control over when connections open and close. The plugin exposes three related operations as separate UI elements: session open, command execution, and session close.

**Plugin Architecture and UI Elements**: The remote session plugin implements a stateful session management model where test designers explicitly open connections, execute multiple commands on those connections, and explicitly close connections when done. The plugin exposes three UI elements in the visual workflow designer: SSH Session Open (establishes connection with optional jump host and returns session identifier), SSH Session Exec (runs commands on an open session), and SSH Session Close (terminates session and closes connection). These elements work together through session identifiers that test designers reference across workflow steps, enabling complex multi-hop SSH scenarios including jump host access patterns.
:::

## Open a session

::: basics
In SSH Session Open, set the host, the username, and a password or a private key. Save its 'Session ID' output in a variable, so the other SSH Blocks can find the session.

::: details
SSH Session Open has two groups of settings. 'Connection' is open at first, and 'Advanced' is closed.

| Setting | Group | What it does | Default |
|---|---|---|---|
| Host | Connection | The host to connect to. | - |
| Port | Connection | The SSH port of the host, from 1 to 65535. | `22` |
| Username | Connection | The user to log in as. | - |
| Password | Connection | The password of that user. | - |
| Private Key | Connection | The [key to log in with](#log-in), in place of a password. | - |
| Via parent session | Connection | Connects [through another session](#go-through-a-jump-host), and shows the setting 'Parent Session'. | Off |
| Parent Session | Connection | The open session to connect through. | - |
| Passphrase | Advanced | Unlocks a private key that has a passphrase. | - |
| Host Key Verification | Advanced | How WAVE [checks the host](#check-the-host-key). | Disabled |
| Connect Timeout | Advanced | How long WAVE tries to connect. | 30 seconds |
| Keep-Alive Interval | Advanced | How often WAVE checks that the connection still works, in seconds. This also keeps an idle connection open. `0` turns keep-alive off. | `0` |
| Keep-Alive Max Count | Advanced | How many checks can go without an answer before the connection counts as lost. | `3` |
| Compression | Advanced | Compresses the traffic of the connection. | Off |

The Block needs a host, a username, and a password or a private key. When you leave 'Port' empty, it uses `22`. An expression or a variable can also set the port. If it gives null, the Block fails, and the message names the field. If it gives text, even empty text, WAVE refuses it before the Block runs.

The timeouts and 'Keep-Alive Max Count' start at 1. WAVE checks the limits in the Block's window and again when the Block runs.

The Block has four outputs:

| Output | What it holds |
|---|---|
| Session ID | The ID that WAVE gave the session. |
| Connected | True while the session is open, and false after it closes or after [keep-alive](#lost-connections-and-errors) finds that the connection is lost. |
| Server Banner | The text that the server sent to identify itself. It is empty when the server sends none. |
| Hop Count | The number of connections in the chain: 1 for a direct connection, and one more for each parent session. |

Save 'Session ID' in a variable, and use that variable in the 'Session ID' setting of the other Blocks. A Test can have several sessions open at once, each with its own variable.

::: design
**REQ-3.4.1.3**

**Stateful sessions**: SSH Session Open establishes one connection and records it in a per-run session registry, returning a session identifier. SSH Session Exec runs a single command on a named session and returns its standard output, standard error, and exit code; each execution is independent (no shell state such as working directory or environment carries between executions, so a sequence that must share shell state combines its steps in one command). Remote output is read as UTF-8, and a byte that is not UTF-8 shows as the replacement character. Text WAVE sends is never replaced: a command or script that cannot be written as UTF-8 fails its block before anything is sent. SSH Session Close tears a session down. The session identifier flows the same way every other value does in WAVE: Session Open publishes it as an output bound to a workflow variable, and Session Exec and Session Close reference that variable, so a single test can hold several concurrent sessions and address each explicitly.

**Connection configuration**: The connection's host, port, username, and authentication are parameters of the Session Open node. Credentials are typically drawn from a bound SSH connection profile, referenced field by field in expression mode (an alias to the profile resolves each field), which keeps host and credential definitions centralized and reusable while leaving the node in full control of how they are composed; literal values are also accepted. Authentication supports password and private key (with an optional passphrase for an encrypted key, in every format ssh-keygen writes, including its default OpenSSH format; SSH-7). Host Key Verification offers Strict, trust-on-first-use (Accept New) and Disabled (the default), always against WAVE's trusted SSH hosts list (REQ-4.5.14); the sheet shows these three labels, as Settings does, while the saved test, the Code view, recipes and MCP keep the values `strict`, `accept-new` and `disabled` (SSH-2). The connection authenticates only with what the block names and reaches jump hosts only through the session chain; the SSH config file, default keys and SSH agent of the account WAVE runs under are never used, and WAVE needs no user name for that account on the WAVE host, so a WAVE host that has none connects the same way (REQ-4.5.15).

**REQ-5.1.5**

**Session Open Operation**: The session open element establishes an SSH connection to a target host and returns an auto-generated session identifier for use in subsequent operations. Configuration parameters are the target host and port, the login user, either a password or a private key with an optional passphrase, the host key policy, a connection timeout, keep-alive settings to maintain connections during idle periods, and compression. A port left empty takes the default 22 when the block runs, a null value fails the block and names the field (see REQ-3.1.3.21), and any text, empty text included, is refused before the block runs (SSH-10). Credentials are normally drawn field by field from an SSH connection profile, and literal values are accepted as well. An optional setting routes the new connection over an already-open session, which makes that session's host the jump host; the connection fails when the referenced session is not open. WAVE does not compare the target against the hosts already in the chain, so a chain that revisits a host is accepted and simply adds another hop. The element returns four values: a session identifier, a connected flag that reads true while the session is open and flips to false when it closes or keepalive detects the connection dropped, the identification string the server announced (empty when it sends none), and the number of hops in this session's chain, which is one for a direct connection and grows by one per parent. Session identifiers are assigned by WAVE rather than typed by the test designer, which eliminates manual ID management and prevents collisions; the designer binds the identifier to a workflow variable and later session elements reference that variable. The Session ID help shared by the SSH blocks names every block that references a session: SSH Session Exec, SSH Session Script, SSH Session Close, SSH Tunnel Open, SFTP, Remote Execution, and a chained SSH Session Open's Parent Session (SSH-11).

By default, Connect Timeout is 30 seconds, Keep-Alive Interval is 0, which turns keep-alive off, Keep-Alive Max Count is 3 and Compression is off. Port takes a number from 1 to 65535, Keep-Alive Interval takes 0 or more, and the timeouts and Keep-Alive Max Count take 1 or more.

**Session State Management**: The plugin maintains a registry of the sessions open in the current run. Each session represents a single SSH connection to a target host, optionally reached by chaining through a parent session. Session identifiers uniquely identify connections and remain valid until the session is closed, whether explicitly, through a cascade from its parent (SSH-3), or by the automatic cleanup when the run ends. Test designers reference session IDs throughout their workflow to execute multiple commands on the same connection without repeated connection establishment overhead.
:::

## Log in

::: basics
Log in with a password or a private key. Keep them in an SSH connection profile to share them between Tests. WAVE hides them in logs and reports.

::: details
SSH Session Open logs in with a password or with a private key. You can type the values in the Block, but an SSH [connection profile](../../guide/12-connection-profiles.md#use-a-profile-in-a-block) keeps them in one place for many Tests. Add the profile to the Block, then set each field to an expression such as `bastion.password`. It holds the alias of the profile and the name of the value.

'Private Key' takes one of these:

- The text of the key.
- The path of a key file on the WAVE host, the machine that WAVE runs on. A relative path starts at the home folder of the account that WAVE runs under.

RSA keys of 2048 bits or more and Ed25519 keys work. For a key with a passphrase, also set 'Passphrase'. Every format that `ssh-keygen` writes works, also its default OpenSSH format.

WAVE logs in only with what the Block names. It never uses these parts of the account that it runs under:

- The SSH config file, with its host names, users, keys, jump hosts and proxy commands.
- The default key files.
- The SSH agent, even when one is running.
- The known hosts file.

WAVE uses no Kerberos or certificates either. So a Test connects the same way from every WAVE host. This also holds for every Block that uses the session.

WAVE masks the password, the private key and the passphrase in logs, in the Console, in reports and in artifacts. When a login fails, the message tells you if the credentials are wrong or if the network does not reach the host.

::: design
**REQ-3.4.1.3**

**Authentication and security**: Credentials are never written to logs or exposed in output. Secret parameters register their values with the run's secret registry so every outbound surface (logs, console, reports, artifacts, serialization) masks them. Authentication failures produce clear messages distinguishing credential problems from network reachability.

**REQ-5.1.5**

**Authentication and Security**: The SSH plugins use identical authentication mechanisms supporting password-based and key-based authentication. A private key is supplied either as key content or as the path of a key file on the WAVE host, where a relative path starts at the home folder of the account WAVE runs under (REQ-3.4.3.12), with support for RSA and Ed25519 key types, and is normally held as a secret field of a connection profile. A connection authenticates only with what its block names: the default keys and the SSH agent of the account WAVE runs under are never tried (REQ-4.5.15). Credentials are never logged or exposed in output variables: a secret parameter registers its value with the run's secret registry, so every outbound surface masks it, logs and console included. Host key verification is what keeps those credentials from reaching an impostor: the server's key is checked while the connection is still being established and before anything is sent, so under the two verifying modes a host that offers a key WAVE did not expect is refused rather than authenticated against. A command line, and a script, reach the remote host exactly as the workflow composed them, with workflow values already substituted into the text, and the remote shell or interpreter parses the whole of it; WAVE adds no quoting around a substituted value, so a workflow that builds a command out of values it does not control is the one that quotes them.

**REQ-4.5.4** Secure SSH key management

A private key reaches SSH Session Open as key content or as the path of a key file on the WAVE host, and is normally held as a secret field of an SSH profile, so it is masked on every outbound surface like any other secret. A key file is read by WAVE itself, a relative path starting at the home folder of the account WAVE runs under as the Private Key help says, so only that key is offered: neither the files beside it, nor the account's default keys, nor its SSH agent take part (REQ-4.5.15). Session Open unlocks a passphrase-protected private key in every format ssh-keygen writes, including the OpenSSH format that is ssh-keygen's default, with the passphrase taken from the Passphrase row, and the passphrase is a secret in the same way (SSH-7).

**REQ-4.5.15** SSH login and routing sources

An SSH connection authenticates only with the host, port, username, password, private key and passphrase its block names, and reaches a jump host only through WAVE's session chain. Nothing of the account WAVE runs under takes part: its SSH config file is not read, so no host alias, user, port, identity, jump host or proxy command there applies; its default key files are not tried when the block names no private key; and its SSH agent is not asked, even when one is running. Kerberos login and certificate-based host trust are not used either. A private key named by path is read by WAVE itself, so only that key is offered (REQ-4.5.4). WAVE needs no user name for its own account on the WAVE host either and never sends one, so a WAVE host that has no name for that account, and no login name in its environment, connects exactly as any other.

The rule holds on every SSH path: SSH Session Open, direct and chained, and everything that rides a session (Session Exec, Session Script, SSH Tunnel, SFTP and the Remote Execution transport), as well as the key read in Settings > Network > SSH Hosts. A test therefore connects the same way from every WAVE host, and a key that happens to sit in an account's agent can never make a test pass.
:::

## Check the host key

::: basics
Every SSH server has a key that identifies it. 'Host Key Verification' checks this key before WAVE sends your password. It is off by default.

::: details
Every SSH server has a host key that identifies it. 'Host Key Verification' sets how WAVE checks that key against its own list of [trusted SSH hosts](../../guide/14-settings/02-trusted-ssh-hosts.md):

| Choice | What it does |
|---|---|
| Strict | Connects only when the key of the host is already in the list. |
| Accept New | Adds the key of an unknown host to the list at the first connection. Later connections must meet the same key. |
| Disabled | Does not check the key. Use it for test systems that change often. |

'Disabled' is the default. You can set [another default for new Blocks](../../guide/14-settings/02-trusted-ssh-hosts.md#set-the-check-for-new-blocks) in 'Settings > Network > SSH Hosts'. A later change there does not reach the Blocks that you already have. You can also [lock the list](../../guide/14-settings/02-trusted-ssh-hosts.md#lock-the-list). 'Accept New' then works like 'Strict'.

WAVE checks the key before it sends the password or the private key. When it refuses the host, the Block fails. The message names the host and the port, and says if the key changed or if the host is unknown. It also points to 'Settings > Network > SSH Hosts'.

When WAVE cannot read its list, 'Strict' and 'Accept New' do not connect. A connection accepts only the key that it started with, so a long session can never add a new key to the list.

You can also open a session through the local port of an [SSH tunnel](02-ssh-tunnels.md) of the same run. WAVE then checks and records the host key under the host and port at the far end of the tunnel.

In the Code view, in recipes and over MCP, the three choices are `strict`, `accept-new` and `disabled`.

::: design
**REQ-5.1.5**

The SSH plugins implement the SSH protocol using standard Python SSH libraries providing secure encrypted transport for remote command execution and system access. The implementation supports SSH protocol version 2 with modern encryption algorithms (AES-256, ChaCha20-Poly1305) and MAC algorithms (HMAC-SHA2-256, HMAC-SHA2-512) for message authentication. Connection establishment follows standard SSH handshake: TCP connection, protocol version exchange, key exchange using Diffie-Hellman or Elliptic Curve methods, server authentication via host key verification against WAVE's trusted SSH hosts list (REQ-4.5.14), and client authentication via password or public key (RSA-2048+, Ed25519). Host key verification supports strict mode (the host key must already be on record), accept-new mode (trust on first use, where an unrecorded host has its key written to the record the first time WAVE connects and every later connection is checked against that record), and disabled mode (no verification, for dynamic test environments). Disabled is SSH Session Open's own default, used when a block holds no host key action, and while trusted hosts are locked in Settings accept-new acts as strict. The record is WAVE's own trusted SSH hosts list, kept in WAVE's data folder, so it survives restarts, never depends on a person having logged in on the WAVE host, and is part of backup and restore. It is the only source of host keys: the host keys recorded for the account WAVE runs under are never read (REQ-4.5.14). Trust on first use is decided once per connection: the key accepted when a connection is established is the only key that connection will accept, so the periodic re-keying SSH performs on a long-lived connection can neither introduce a new key nor add one to the record. Verification happens during the handshake, before any credential is sent, so a host presenting an unexpected key is refused while the password or key is still unsent, and the refusal names the host, states whether the key changed or the host was never recorded, and points to Settings > Network > SSH Hosts. A record that cannot be read stops the connection instead of being treated as empty, so verification is never silently skipped. A session opened on the Local Port of an SSH Tunnel open in the same run checks and records the server's host key under the tunnel's far host and port, never under the loopback address, so strict and accept-new mode behave exactly as they do for a direct connection (SSH-8). The protocol implementation supports essential SSH features for test automation including remote command execution, script delivery to an interpreter over standard input, working directory selection for a script, exit code retrieval, and separate stdout/stderr stream capture.
:::

## Run a command

::: basics
SSH Session Exec runs one command on an open session. The next Blocks can use the printed text, the error text and the exit code.

::: details
SSH Session Exec has three settings:

| Setting | What it does |
|---|---|
| Session ID | The session to use, as the variable that holds the output of SSH Session Open. |
| Command | The command line to run on the remote host. |
| Timeout | How long the command can run, 300 seconds by default. |

It gives you three outputs: 'Stdout' with the printed text, 'Stderr' with the error text, and 'Exit Code'. An exit code other than 0 does not fail the Block. Check 'Exit Code' with an [Assert](../02-controls/04-assert.md) after the Block.

- **Each command starts fresh**: A working directory or an environment variable that one command sets is gone for the next one. When commands must share them, put them in one command line, or use a [script](#run-a-script).
- **The session**: A command cannot end the session that it runs on.
- **Values in a command**: WAVE puts the values of your variables into the command and adds no quotes around them. The remote shell reads the whole text, so quote a value that you do not control.
- **Text**: WAVE reads the output as UTF-8. A byte that is not UTF-8 shows as the replacement character. A command that UTF-8 cannot write fails the Block, and WAVE sends nothing.

When the timeout runs out, the Block fails with a message such as `Command execution timed out after 300 seconds`. WAVE also asks the remote host to stop the command, as it does when you stop the run. It does not wait for an answer, so the run stops without delay. The session stays open, and later Blocks can use it.

::: design
**REQ-5.1.5**

**Session Exec Operation**: The session execute element runs commands on an open SSH session identified by session ID. Configuration parameters are the session identifier, which the test designer supplies as the workflow variable the opening element bound it to, the command string to execute, and an optional timeout that defaults to five minutes. Return values include stdout, stderr, and exit_code providing complete execution results. The element validates that the referenced session exists and is open, producing clear error messages when attempting to use closed or invalid sessions. When a running command is abandoned, either because its timeout expired or because the run was stopped, the element asks the remote system to stop the command and then closes that command's channel regardless of the answer, giving back the session capacity the command held. When a command is abandoned while its channel is still being opened, the close happens as soon as that channel exists, so the capacity comes back a moment later rather than at once, and a channel whose opening never completes is never closed. Stopping a run is never delayed by this: WAVE sends the stop request and frees the channel without waiting for the remote system to reply. The session itself survives both cases and stays usable by later elements; only an explicit close or automatic cleanup ends it. Every numeric row on the SSH blocks - Session Open's port, connection timeout and keep-alive rows, Session Exec's and Session Script's timeout, Tunnel Open's local and remote ports - declares its bounds once, and they are enforced both in the form and when the block runs, as on every other block (SSH-9).

An exit code other than 0 does not fail SSH Session Exec. When Timeout runs out, SSH Session Exec and SSH Session Script fail with a message such as `Command execution timed out after 300 seconds`.
:::

## Run a script

::: basics
SSH Session Script runs a whole script. Type it and name the program that reads it, such as a shell or Python.

::: details
SSH Session Script has these settings:

| Setting | What it does |
|---|---|
| Session ID | The session to use, as for a command. |
| Script | The script, as plain text or as a 'Template'. |
| Interpreter | The program that reads the script. The default is `/bin/sh`, a POSIX shell. You can name any other that the remote host has, such as Python, Perl or Node. |
| Working Directory | The folder on the remote host where the interpreter runs. It is optional. |
| Timeout | How long the script can run, 300 seconds by default. |

WAVE sends the script to the standard input of the interpreter and writes no file on the remote host. The Block needs no file transfer, and it leaves nothing to clean up.

The outputs are 'Stdout', 'Stderr' and 'Exit Code'. An exit code other than 0 does not fail the Block. An interpreter that the host does not have also shows only in 'Exit Code' and 'Stderr'.

The rules for a [command](#run-a-command) about values, text and the timeout hold for a script too.

::: design
**REQ-3.4.1.3**

**Script execution**: where Session Exec runs a single command line, SSH Session Script runs an entire script against a named session. The script is authored inline and delivered to an interpreter named on the node - a POSIX shell by default, but any interpreter the host provides (a shell, Python, Perl, Node) - so a host is served by whatever it actually has rather than by assuming a particular interpreter is installed. The script body shows no format picker and none of the JSON, YAML, XML or Auto choices; Template stays available as the value Kind (PYRUN-15). The script reaches the interpreter through its standard input rather than being written to the host's filesystem, so a run needs nothing beyond the SSH connection and the chosen interpreter: no file-transfer channel, no writable working area, and no cleanup, which keeps the plugin usable against the most minimal hosts. Standard output, standard error, and the exit code are returned; a non-zero exit is reported rather than raised, and a missing interpreter surfaces through the exit code and standard error for a downstream assertion to act on, while a session that is not open, or whose connection is already lost, fails the block. Remote output is read as UTF-8, and a byte that is not UTF-8 shows as the replacement character. An optional working directory sets where the interpreter runs. Because it rides an open session, a script executes equally on a directly connected host or on one reached through a chain of intermediary hosts, inheriting the session's host-key policy, credentials, and hops; optional execution is expressed by wrapping the node in the Try-Catch control, as with the rest of the family. Every numeric row on the SSH blocks - Session Open's port, connection timeout and keep-alive rows, Session Exec's and Session Script's timeout, Tunnel Open's local and remote ports - declares its bounds once, and they are enforced both in the form and when the block runs, as on every other block (SSH-9). A Port on Session Open or a Local Port on Tunnel Open left empty takes its default, 22 and 0, when the block runs; a null value, from an expression or a variable, fails the block and names the field (see REQ-3.1.3.21), while any text, empty text included, is refused before the block runs (SSH-10).

Interpreter is `/bin/sh` by default, and Timeout is 300 seconds.
:::

## Go through a jump host

::: basics
You can reach some hosts only through another host, a jump host. Open a session to the jump host first. Then open one to the far host, with the first session as its parent.

::: details
A jump host is a host that you must go through to reach another one, such as a bastion host. Each host on the way gets its own SSH Session Open:

1. Open a session to the jump host and save its Session ID in a variable.
2. Add another SSH Session Open for the next host.
3. Turn on 'Via parent session', and set 'Parent Session' to that variable.
4. Do the same again for each further host.

A chain can have any number of hosts. Each Block in it has its own login and its own host key check. Every session of the chain is a full session, so you can also run commands and open tunnels on the hosts in between. When the parent session is not open, SSH Session Open fails and its message says so. WAVE accepts a chain that comes back to a host that is already in it.

For example, capture packets on a Kubernetes worker node that only the master node reaches:

1. Open a session to the master node.
2. Open a session to the worker node, with the session of the master node as its parent.
3. Run `tcpdump` on the worker node with SSH Session Exec.
4. Copy the capture file with `scp` to a place that the master node can read.
5. Download the file with [SFTP](03-sftp.md), on the session of the master node.
6. Close the session of the master node. This closes the session of the worker node too.

To reach a service behind a host, such as a database or an API, open an [SSH tunnel](02-ssh-tunnels.md) on the last session of the chain.

::: design
**REQ-3.4.1.3**

**Multi-hop by parent linkage**: A chain to a host reached only through one or more intermediary hosts is expressed by linking sessions rather than by configuring a jump list inside a single node. A Session Open node carries an optional reference to a parent session; when set, the new connection is established through the parent session's live connection, making the parent the jump host. Chains of arbitrary depth are assembled by opening parent-linked sessions across nodes, each hop a session in its own right that can also be the target of an Execute. Because a child's transport rides on its parent, closing a session cascades to every session opened through it, and the engine closes any session left open when a run reaches its own end.

**REQ-5.1.5**

**Jump Host Integration**: A host that is not directly reachable from the WAVE backend but is reachable from an intermediary host is accessed by chaining sessions. An SSH Session Open element may reference an already-open Parent Session; when it does, the new connection is carried over that parent's live connection, which makes the parent's host the jump host and routes all traffic to the target through it transparently. This avoids manual nested SSH commands, shell state tracking complexity, and command escaping challenges. Chains of any depth are expressed by chaining Open elements, so an ordered chain (WAVE to A to B to target) is one Open element per hop, and every hop is a session in its own right that can also run commands and carry tunnels. This is the proxy-jump behavior standard SSH libraries provide and it covers Kubernetes node access patterns (master to worker) and bastion host scenarios. Jump hosts come only from this chain: a jump host or proxy command named in the SSH config file of the account WAVE runs under is never used (REQ-4.5.15).

SSH Session Open shows Parent Session when its checkbox Via parent session is on. The checkbox is off by default.

**Use Case: Kubernetes Node Access via Jump Host**: A primary use case demonstrates accessing Kubernetes worker nodes through master nodes for packet capture and diagnostics. The workflow opens a session to the master node, then opens a second session to the worker node that references the master session as its parent, executes tcpdump on the worker node capturing network traffic (SSH Session Exec), transfers the packet capture file from worker to a shared location accessible to the master using scp commands, closes the worker session (SSH Session Close), downloads the packet capture file from the master to WAVE with the SFTP block, which rides the master session's own connection rather than opening one of its own (SFTP-1), and closes the master session. This pattern extends WAVE's Kubernetes testing beyond API-level operations to include low-level node diagnostics and network traffic analysis essential for comprehensive event processing pipeline validation.
:::

## Close a session

::: basics
Close a session with SSH Session Close when you are done. If you do not, WAVE closes it at the end of the run.

::: details
SSH Session Close takes a 'Session ID'. It closes that session, every session that was opened through it, and the tunnels on all of them. The output 'Closed Session IDs' is an array with the IDs of the sessions that it closed.

A session that is unknown or already closed is not an error. The array is then empty, so you can add an SSH Session Close to be safe. After the close, the Session ID no longer works.

When a run ends by itself, passed or failed, WAVE closes every session and tunnel that is still open. In two cases the sessions stay open, so that you can run another Block on them without a new login:

- You stop the run with 'Immediate Stop'.
- You [run one Block or a part of a Test](../../guide/09-run-and-debug/06-run-one-block.md).

WAVE closes these sessions when you close or reset the Test.

::: design
**REQ-5.1.5**

**Session Close Operation**: The session close element terminates an SSH session, performing graceful connection closure. The operation accepts a session identifier and closes that session together with every session chained through it, child before parent, and it closes the tunnels opened on each of them. It returns the identifiers of the sessions it actually closed. Closing a session that is unknown or already closed (due to server disconnect, idle timeout, or an earlier close) returns an empty list rather than an error, so a workflow can close defensively. After closure, the session identifier becomes invalid and subsequent operations referencing it report that the session is not open.

**Automatic Session Cleanup**: The plugin closes sessions the workflow left open, so a forgotten close does not leak a connection. When a run reaches its own end, whether it passed or failed, every session still open is closed, child before parent, along with the tunnels on them. Two cases deliberately keep sessions alive instead: an Immediate Stop, and running a single element or a partial flow on its own, both of which exist so the author can point another element at the same live session without reconnecting. Closing or resetting the test closes whatever those cases left behind. Test designers may add explicit SSH Session Close elements for clarity and explicit lifecycle management, but automatic cleanup provides a safety net preventing resource leaks from forgotten close operations or error conditions.
:::

## Lost connections and errors

::: basics
SSH Session Open fails when WAVE cannot connect. When the connection breaks later, the next Block that uses it fails. To go on after an error, use a Try / Catch.

::: details
| What happens | Result |
|---|---|
| SSH Session Open cannot connect or log in | The Block fails. In a chain, a wrong login fails the Block that holds it, and the message names the host. |
| A Block other than SSH Session Close uses a session that is closed or unknown | The Block fails at once, and the message names the Session ID. |
| The connection breaks while a command or a script runs | When WAVE notices it, the Block ends with the output so far and no error. 'Exit Code' is null. |
| The connection breaks with keep-alive on | WAVE closes the session, writes a warning to the log and sets 'Connected' to false. Later Blocks fail because the session is not open. |
| The connection breaks with keep-alive off | The session still counts as open, and 'Connected' stays true. The next Block that uses it fails on the lost connection. |

A network failure in one session leaves the other sessions as they are.

To go on after an error, put the Block in a [Try / Catch](../02-controls/06-try-catch.md). The SSH Blocks have no setting that ignores a failure.

With keep-alive on, you can read 'Connected' during a run to see if the connection still holds. It changes only after WAVE misses the answers to its checks, so it can be late.

These messages about the Session ID come from every Block with the setting 'Session ID', before it connects:

| Message | What is wrong |
|---|---|
| `Parameter 'session_id' is set but what it points at is empty: check it names the variable an SSH Session Open block assigns its 'session_id' output to, and that Session Open ran before this block` | The variable is empty. The setting often names the wrong variable, or SSH Session Open did not run yet. |
| `'session_id' is null` | Nothing wrote the variable. |

When 'Parent Session' of SSH Session Open is empty, the message is `Parent SSH session is not open or not connected`.

::: design
**REQ-3.4.1.3**

**Liveness and failure semantics**: A connection failure raises, failing the node; optional connectivity is expressed by wrapping the node in the Try-Catch control rather than by a per-node soft-fail mode. When keep-alive is enabled, a session exposes a liveness signal that is true while the connection holds and flips to false, with a warning logged, when a missed keep-alive reveals the connection has dropped; a subsequent Execute against a dropped session fails. The liveness signal is therefore a coarse, keep-alive-paced indicator suitable for periodic connectivity checks, not an instantaneous probe. Session Open also surfaces the remote server's identification banner and the number of hops used to reach the host.

**A Session ID that points at nothing**: A Session ID whose value resolves to empty text is set but names no session, which most often means it names the wrong variable or the Session Open that fills it has not run yet. Every block that takes a Session ID (SSH Session Exec, SSH Session Script, SSH Session Close, SSH Tunnel Open, SFTP and Remote Execution; SSH-11) fails before any connect with `Parameter 'session_id' is set but what it points at is empty: check it names the variable an SSH Session Open block assigns its 'session_id' output to, and that Session Open ran before this block`, the same pattern the Kubernetes blocks use for an empty session. A Session ID whose variable was never written keeps the shared null message, `'session_id' is null` (REQ-3.1.3.21).

**REQ-5.1.5**

**Error Handling for Session Operations**: Session operations implement comprehensive error handling specific to connection lifecycle management. Attempting to execute commands on closed or invalid sessions produces immediate errors with clear messages identifying the problem session ID. Network failures during session operations trigger connection-specific errors while leaving other sessions unaffected. Every hop in a chain authenticates in its own Session Open element, so a credential problem is reported by the element that carries those credentials and names the host it was reaching; a chained Open whose parent session is not open reports the missing parent instead of a connection failure. A command cannot end the session from inside it: every execute opens its own channel and its own process on the connection, so nothing a command does to its own shell reaches the next one. Keep-alive is what detects a dropped connection: with it on, when the server disconnects or keepalive gives up on the connection, the session is dropped and later operations report that it is not open. With keep-alive off, a lost connection does not drop the session by itself, so it still counts as open and a later operation on it fails on the lost connection. Session close operations handle already-closed connections gracefully as idempotent operations.

An SSH Session Open with an empty Parent Session fails with `Parent SSH session is not open or not connected`.
:::

::: design
## Design decisions

| ID | Decision |
|----|----------|
| SSH-1 | The SSH Session plugins (Open, Execute, Close) render on the existing schema-driven element config form with no bespoke component. Connection details are ordinary parameters; credentials come from a bound SSH profile referenced per-parameter as `alias.field` in expression mode, or typed as literals - the same model as the HTTP plugin |
| SSH-2 | SSH Session Open groups its parameters into a Connection section (expanded by default: Host, Port, Username, Password, Private Key, Parent Session) and an Advanced section (collapsed: Passphrase, Host Key Verification, Connect Timeout, Keep-Alive Interval, Keep-Alive Max Count, Compression). A group header carries a short one-line description of the section rather than enumerating its parameters. Host Key Verification offers Strict, Accept New and Disabled, checked against WAVE's trusted hosts list (SSH-12); a relative Private Key path starts at the home folder of the account WAVE runs under, and the Private Key help says so |
| SSH-3 | A multi-hop chain is expressed by parent linkage across canvas blocks, not an in-block hop list: the Parent Session parameter (a String bound to another Open block's Session ID output) makes this hop connect through that session, and Close cascades to every session opened through it |
| SSH-4 | SSH Session Open outputs Session ID, Connected, Server Banner, and Hop Count, each with an `(i)` tooltip stating purpose and possible values. Connected is a keepalive-refreshed liveness boolean (true at open; flips to false with a WARN log when a keepalive is missed past the max count) and is meaningful only while Keep-Alive is enabled |
| SSH-5 | A connection failure raises (hard fail); optional connectivity is expressed by wrapping the block in a Try-Catch control. There is no soft-fail / continue-on-failure toggle |
| SSH-6 | SSH Session Exec takes Session ID + Command + Timeout and outputs Stdout, Stderr, Exit Code; SSH Session Close takes Session ID and is an idempotent no-op on an unknown or already-closed session. Execute against an unknown or closed session raises |
| SSH-7 | SSH Session Open unlocks a passphrase-protected private key in every format ssh-keygen writes, including the OpenSSH format that is ssh-keygen's default |
| SSH-8 | A session opened on the Local Port of an SSH Tunnel open in the same run checks and records the server's host key under the tunnel's far host and port, never under the loopback address, so Strict and Accept New behave as they do for a direct connection |
| SSH-9 | Every numeric row on the SSH blocks (Session Open's Port, Connect timeout and keepalive rows, Session Exec's and Session Script's Timeout, Tunnel Open's Local Port and Remote Port) declares its bounds once, and they are enforced both in the form and when the block runs, as on the newer blocks |
| SSH-10 | A Port on SSH Session Open or a Local Port on SSH Tunnel Open left empty takes its default (22 and 0) when the block runs; a null value fails the block and names the field; text is not a number, so any text, empty text included, is refused before the block runs; the range check applies only to a value that is present |
| SSH-11 | The shared Session ID help names every block that references a session: Execute, Script, Close, Tunnel Open, SFTP, Remote Execution, and a chained Open's Parent Session |
| SSH-12 | Host Key Verification on a newly placed SSH Session Open takes the Default block action from Settings > Network > SSH Hosts (Disabled unless an admin changed it), stamped into the block when it is placed from the palette, from Quick Add or by an MCP recipe that does not set it; it is never looked up at run time, and existing blocks keep their value. The block's own default is Disabled. While trusted hosts are locked, Accept New acts as Strict; Disabled is not affected. An unknown-host or changed-key refusal names the host and port and points to Settings > Network > SSH Hosts, and the row's help speaks of WAVE's trusted hosts list. Login uses only the host, port, username, password, private key and passphrase on the block, and jump hosts come only from the session chain: the SSH config file, default keys and SSH agent of the account WAVE runs under are never used. |
:::
