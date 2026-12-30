# Netcat

::: basics
Netcat finds out whether a port on a host accepts a connection. It can also send data to a port and read the answer. It works like the `nc` command.

Use it to check that a service can be reached before your Test works with it.

::: details
Netcat works like the `nc` command. Use it to check that a service can be reached before your Test works with it. To check a whole machine and not a port, use [Ping](02-ping.md). Netcat does two jobs:

- It checks ports, as `nc -vz` does.
- It talks to a port: it connects, sends data and captures the reply.

Netcat does not listen on a port and does not use TLS. It runs on the WAVE host, or on a remote host inside a [Remote Execution](../04-remote/04-remote-execution.md). It also works [through an SSH tunnel](#ssh-tunnels-and-remote-hosts).

The Block's window shows only the settings that fit your choices. WAVE neither checks nor uses a hidden setting. Every setting that is not a choice list also takes an [expression](../../guide/06-variables/07-expressions.md).

Three groups below the settings start closed: 'Advanced', which shows only in Talk, 'Failure Handling' and 'Secrets'.

::: design
**REQ-3.4.1.9** Network tools (ping, nc)

The Netcat block checks whether ports on a host accept a connection, or connects to a port, sends a payload and captures what the port answers, the way `nc` does.

**Purpose and Locus**: Netcat works like `nc` (NETCAT-1). Every setting maps to an nc flag or argument, is named for it and takes nc's default; the only settings WAVE adds are the Ports switch and Pass when. The block does two jobs: it checks ports, as `nc -vz` does, and it talks to a port, connecting, sending a payload and capturing the reply. It has no listen mode and no TLS. It runs on the WAVE host, on a remote host when placed inside a Remote Execution body, where it is remotable and carries the R badge, and through an SSH tunnel. One core, written against the Python standard library only, runs the block on the WAVE host and travels inside the remote bundle, so the block behaves the same on both (NETCAT-11). The ports of a Range are dialed concurrently, at most 64 at a time. The block's documentation page carries one version, 1.0.0, and explains every port state in plain words (NETCAT-8).

**Sheet Layout**: The top rows stand ungrouped in the order Host, Ports, Port or Port range, Pass when, Protocol, Mode, Send, Text or File, and Timeout (NETCAT-12). Below them come Advanced, collapsed and shown only in Talk, holding CRLF line endings, Close after sending (TCP only, hidden when Protocol is UDP) and Max reply size (bytes); Failure Handling, collapsed, holding the shared On error row; and Secrets, collapsed. Every two- and three-value choice is a select, and every row that is not a select carries the expression toggle. The block carries the Cable glyph and sits in the Network palette category.
:::

## Host and ports

::: basics
Enter the host and a port. For several ports, set 'Ports' to 'Range' and type a list such as `22, 80, 8000-8010`. Pick TCP or UDP in 'Protocol'.

::: details
| Setting | What it does | Default |
|---|---|---|
| Host | The host to reach. It is required. | Empty |
| Ports | 'Single' works with one port, and 'Range' with several. | Single |
| Port | The port, a whole number from 1 to 65535. It shows for 'Single' and is required there. | Empty |
| Port range | The ports, as a list. It shows for 'Range' and is required there. | Empty |
| Pass when | Says [which ports must succeed](#when-the-block-passes). It shows for 'Range'. | One succeeds |
| Protocol | TCP or UDP. | TCP |

A 'Port range' can mix ports and ranges, such as `22, 80, 8000-8010`. It follows these rules:

- A comma separates the entries. Spaces around an entry do not matter.
- An entry is one port, or two ports with a hyphen and no space between them. Leading zeros are allowed.
- Each port is from 1 to 65535, and a range cannot run backward. When an entry breaks both rules, the message is about the limits.
- An empty entry is an error, such as one from two commas in a row or from a comma at the end.
- The entries keep the order that you write, and a range counts up. The rows of the output 'Results' have the same order.
- A port that you name more than once is used once, at its first position.

Netcat works on the ports of a range at the same time, at most 64 at once.

Netcat looks up the address of the host once for the whole Block. When the host has several addresses, the protocol decides:

- With TCP, Netcat tries them in order until one connects. When none connects, the port shows the result of the last try.
- With UDP, Netcat uses the first address.

When the lookup finds no address within the [timeout](#timeout-and-stop), the Block fails, and no port gets a state.

WAVE removes the spaces around 'Host', 'Port range' and 'File'. A value of spaces only counts as empty.

::: design
**REQ-3.4.1.9**

**Ports and Pass Rule**: Host names the host to reach and is required. Ports selects Single, the default, or Range (NETCAT-2). Single shows Port, an integer from 1 to 65535, required. Range shows Port range, a required text that holds nc's range form and a list together, for example `22, 80, 8000-8010`. Port range is read as text and split at its commas, and each entry has the spaces around it removed. An entry is a port number written in the digits 0 to 9, or two such numbers joined by a hyphen with nothing between them; leading zeros are allowed. Anything else is an invalid entry, including an empty one left by two commas in a row or by a trailing comma. Each entry is checked for its shape first, then for both ends lying between 1 and 65535, then for running forward, so an entry that is both out of bounds and backward is reported as out of bounds. A range expands in ascending order, the entries keep the order they are written in, and a port named more than once is checked once, at its first position; the rows of Results follow that order (NETCAT-11). Protocol selects TCP, the default, or UDP. Pass when is shown only for Range (NETCAT-3): One succeeds, the default and nc's own rule, passes when any port succeeds; All succeed passes only when every port succeeds. Single passes when its one port succeeds. Which states count as success is set out under REQ-3.3.4.3 Port connectivity tests, in [When the Block passes](#when-the-block-passes).
:::

## Check or talk

::: basics
'Mode' sets the job. 'Check' only tests whether the port accepts a connection. 'Talk' sends your text or a file to the port and keeps what comes back.

::: details
| Mode | With TCP | With UDP |
|---|---|---|
| Check (the default), as `nc -z` | Connects and sends nothing. | Sends one datagram with the single byte `X`. Then it waits for a reply or a refusal. |
| Talk | Connects, sends your data, and reads the reply while it sends. | Sends your data as one datagram, and joins the replies in the order in which they arrive. |

With a range, Talk opens a connection of its own to each port and sends the same data to each. Each reply is in the row of its port in 'Results'.

Talk has more settings. The last three are in the group 'Advanced':

| Setting | What it does | Default |
|---|---|---|
| Send | What to send: 'Nothing', 'Text' or 'File'. | Text |
| Text | The text to send, as UTF-8. You type it in the 'Edit value' window. It shows for 'Text'. | Empty |
| File | The file to send. It shows for 'File' and is required there. | Empty |
| CRLF line endings | Sends every line ending of the text or the file as carriage return plus line feed, as `nc -C` does. | Off |
| Close after sending | Closes the sending side of the connection once the data is sent, as `nc -N` does. A server that waits for the end of its input then answers at once. It shows for TCP only. | Off |
| Max reply size (bytes) | Stops the reading of a port's reply at this size. WAVE does not read the rest, and the Console shows a warning. It is a whole number and must be more than 0. | 16777216 |

These rules hold for what you send:

- 'Nothing' reads what the server sends on connect, such as a banner. With 'Close after sending', Netcat closes the sending side right after it connects.
- UDP has no 'Nothing', because a UDP port never answers when nothing was sent to it.
- An empty text sends nothing over TCP, and one empty datagram over UDP.
- Over UDP, more than 65507 bytes fail the Block, because one datagram cannot carry more.

For 'File', click 'Browse' to pick a file from [Test Data](../../guide/11-results/04-test-data.md) or [Artifacts](../../guide/11-results/03-artifacts.md), or type one of these:

- A `testdata://` or `artifact://` reference. WAVE reads the file and sends it along, so this works on a remote host too.
- A path. The file is read on the machine where the Block runs. A relative path starts at the home folder of the user that WAVE runs as. On a remote host, it starts at the home folder of the SSH user.

'Browse' does not show when the Block runs on a remote host.

::: design
**REQ-3.4.1.9**

**Check and Talk**: Mode selects Check, the default, or Talk (NETCAT-4). Check is nc's `-z`: over TCP it connects and sends nothing; over UDP, where there is no connection to make, it does what `nc -u -z` does, sending one datagram that holds the single byte `X` and then waiting up to Timeout for a reply or a refusal (NETCAT-13). Talk connects, sends a payload and captures the reply; over TCP it reads the reply while it sends, as nc does. Send, shown only in Talk, selects Nothing, Text, the default, or File. Nothing sends no payload and reads what a server sends on connect, such as a banner. Over UDP, Send offers Text and File only, because a UDP port never answers a datagram that was not sent. Range supports Talk: each port gets a connection of its own, the same payload goes to each, and each port's reply lands in its own Results row. The Talk options sit in an Advanced group, collapsed, that exists only in Talk mode (NETCAT-5). CRLF line endings, nc's `-C`, off by default, sends every line ending in the payload as carriage return plus line feed, whatever the payload's source. Close after sending, nc's `-N`, off by default, shuts down the sending side once the payload is sent, so a server that waits for the end of its input answers at once. It applies to TCP only and is hidden when Protocol is UDP; with Send Nothing it shuts the sending side right after connecting (NETCAT-16). Max reply size (bytes), an integer, 16777216 by default, must be positive: reading stops once a port's reply reaches that many bytes, the rest is not read, and a WARN line says so.

**Payload**: Text is typed in the Edit value sheet and is sent as UTF-8 (NETCAT-16). Over TCP an empty Text sends nothing. Over UDP the payload travels as one datagram, so an empty Text sends one empty datagram, and a payload larger than 65507 bytes, the most one datagram can carry, fails the block with reason StartFailed (NETCAT-16). File is required when Send is File: a Test Data or Artifacts file picked with Browse, or written as a `testdata://` reference, an `artifact://` reference or a path; its value sheet is pinned to plain text. A payload file resolves the way the Python block's script file does (NETCAT-10, PYRUN-2): a `testdata://` or `artifact://` file is read on WAVE and sent along with the request, so it works inside a Remote Execution body; a plain path is read where the block runs, on the WAVE host or, inside a body, on the remote host. Browse is hidden when the block runs on a remote host, under the shared file-row rule (TDATA-8). A payload file failure follows the rules of the Python block's script file (NETCAT-19): the message names the value as written; a missing file, a missing Test Data or Artifacts target and a path that names something other than a file all read as not found; a file that cannot be read is reported with the error's own text; either fails the block with reason StartFailed. A plain relative path starts at the home folder of the user the WAVE server runs as when the block runs on WAVE, and at the SSH user's home folder on a remote host.
:::

## Timeout and stop

::: basics
Netcat waits up to 10 seconds for an answer. 'Timeout' changes that.

::: details
'Timeout' is a whole number of seconds, 10 by default, and must be more than 0. It is the `-w` of `nc`. It limits each of these waits on its own:

- The lookup of the host.
- Each try to connect: a TCP connection, the wait for a UDP reply or refusal, or the opening of a channel through an SSH tunnel.
- In Talk over TCP, each wait for the server to take the next part of your data. When this time runs out, the sending stops there.
- In Talk, the silence of the server after everything is sent.

In Talk, the reply ends at the first of these events:

- The server closes its side of a TCP connection.
- The server is silent for the whole timeout after the sending is over.
- The reply reaches 'Max reply size (bytes)'.

When you stop the run, the Block ends at once, whatever it is doing. No channel through an SSH tunnel stays open.

::: design
**REQ-3.4.1.9**

**Timeout**: Timeout is nc's `-w`, in seconds, 10 by default, and must be positive (NETCAT-6). It bounds resolving the Host (NETCAT-17) and each connection attempt: a TCP connect, a UDP wait for a reply or a refusal, and the opening of an SSH tunnel channel. In Talk over TCP it also bounds each wait for the server to take the next part of the payload, and when a part is not taken in time the send stops there. In Talk the reply ends when the server closes its side over TCP, once the server has been silent for Timeout after the send is over, or when it reaches Max reply size (bytes); over UDP the reply datagrams are joined in the order they arrive (NETCAT-5, NETCAT-16).

**Stopping**: Stop ends the block at once, whatever it is doing: resolving the host, connecting, sending, reading a reply or opening an SSH tunnel channel (NETCAT-6). A tunnel channel that is still opening is never waited on, and none is left open.
:::

## Port states

::: basics
Each port gets a state, such as `open` or `closed`, and the reason for it. A UDP port that does not answer is `open or filtered`: a service chose not to answer, or a firewall dropped the data.

::: details
| State | What it means | Reason |
|---|---|---|
| `open` | The port answered. Over TCP the connection was made, over UDP a reply came back, and through an SSH tunnel the far port accepted the channel. | Empty |
| `closed` | The try ended in an error before the timeout. Usually the port refused it. Another network error, such as `No route to host`, gives this state too. | The words of the operating system or of the SSH server, such as `Connection refused` |
| `timed out` | Over TCP or through an SSH tunnel, no answer came within the timeout. | `No answer within {n} seconds` |
| `open or filtered` | UDP only. No reply and no refusal came within the timeout. | `No reply within {n} seconds` |

UDP has no handshake, so silence can have two causes. A service got the datagram and chose not to answer, or something on the way, such as a firewall, dropped it. Netcat never calls a silent UDP port `open`. The tool nmap calls this state `open|filtered`.

When the timeout is 1, the reasons say `1 second`.

::: design
**REQ-3.3.4.3** Port connectivity tests (nc -vz)

A port connectivity test is the Netcat block in Check mode (REQ-3.4.1.9): for each port it reports whether the port accepts a connection from where the block runs, and the block passes or fails on a stated rule.

**What Each State Means**: A check ends every port in one of four states (NETCAT-8), and the block's documentation page explains each of them:

| State | Meaning |
|-------|---------|
| `open` | Something on the port answered: over TCP the connection was made, over UDP a reply came back, through an SSH tunnel the far port accepted the channel |
| `closed` | The attempt ended in an error before Timeout ran out. Usually the port refused it: a TCP reset, an ICMP port-unreachable message, or the SSH server refusing the tunnel channel. Another network error, such as `No route to host`, also reports `closed`. The reason carries the system's or the SSH server's own words |
| `timed out` | Over TCP or through an SSH tunnel channel, neither an acceptance nor a refusal came back within Timeout |
| `open or filtered` | UDP only: neither a reply nor a refusal came back within Timeout. UDP has no handshake, so that silence has two explanations nobody on the sending side can tell apart: a service received the datagram and chose not to answer, or something on the way, such as a firewall, dropped it. The state names both rather than guess |

**REQ-3.4.1.9**

**Port States**: Each port ends in one of four states, `open`, `closed`, `timed out` and `open or filtered`, and Results carries the state and a reason for every port (NETCAT-8); what each state means is set out under REQ-3.3.4.3 Port connectivity tests, in [Port states](#port-states). The reason for a refusal is the operating system's text for the error, such as `Connection refused`, never a library's wrapper text, or the SSH server's own words (NETCAT-17); `No answer within {n} seconds` for timed out; `No reply within {n} seconds` for open or filtered (singular "second" in both when {n} is 1); and empty for open. The Host is resolved once per block, within Timeout. Over TCP the resolved addresses are tried in the resolver's order until one connects, and the port reports the last attempt's state and reason; over UDP the first address is used (NETCAT-17). A Host that does not resolve, or does not resolve within Timeout, is not a port state: it fails the block (NETCAT-11, NETCAT-17).

**REQ-3.3.4.3**

**UDP Truthfulness**: A UDP check sends one datagram holding the single byte `X`, as `nc -u -z` does, so that a listening service has something to answer and a closed port has something to refuse (NETCAT-13). A UDP port is never reported `open` on silence: `open` needs a reply and `closed` needs an ICMP port-unreachable refusal or another network error, and anything else is `open or filtered`, with the reason `No reply within {n} seconds`, singular "second" when {n} is 1 (NETCAT-8). Because a UDP port never answers a datagram that was not sent, Talk over UDP always sends Text or File, never Nothing (NETCAT-4). A UDP check aimed at an SSH tunnel's Local Port fails the block at run time rather than report a state, because SSH tunnels carry TCP only (NETCAT-9).
:::

## When the Block passes

::: basics
A port succeeds when it is `open` or `open or filtered`. With several ports, choose whether one success is enough or all must succeed.

::: details
A port succeeds when its state is `open` or `open or filtered`. So a UDP port can succeed without an answer.

| Ports | Pass when | The Block passes when |
|---|---|---|
| Single | Does not show | The port succeeds. |
| Range | One succeeds (the default, and the rule of `nc`) | At least one port succeeds. |
| Range | All succeed | Every port succeeds. |

When the Block does not pass, 'On error' decides [what happens next](#outputs-and-failures).

::: design
**REQ-3.3.4.3**

**Pass Rule**: A port succeeds when its state is `open` or `open or filtered`; `open or filtered`, the state nmap calls `open|filtered`, counts as a pass (NETCAT-8). A `closed` or `timed out` port does not succeed. Single passes when its one port succeeds (NETCAT-3). Range passes under Pass when: One succeeds, the default and nc's own rule, when any port succeeds; All succeed when every port does. A failed check fails the block with reason Closed or Timeout for Single, and NoneSucceeded or NotAllSucceeded for Range, with the messages listed under REQ-3.4.1.9 Network tools, in [Outputs and failures](#outputs-and-failures); under Record and continue, Results still carries every port's measured state (NETCAT-7).
:::

## SSH tunnels and remote hosts

::: basics
Netcat can check a port that only an SSH tunnel reaches. Set 'Host' to `localhost` and use the local port of the tunnel. Inside a Remote Execution, Netcat connects from the remote host.

::: details
**Through an SSH tunnel.** On the WAVE host, Netcat knows the [SSH tunnels](../04-remote/02-ssh-tunnels.md) that the run has open. It tests the far end of a tunnel when both of these are true:

- 'Host' is `127.0.0.1` or `localhost`.
- The port is the 'Local Port' of an open tunnel of this run.

A connection to the local port itself shows only that the tunnel listens. So Netcat opens a channel to the far host and port through the SSH connection of the tunnel:

- The state is the real state of the far port. It is `closed` when the SSH server refuses the channel.
- In Talk, your data and the reply go through the channel.
- For each such port, the Console names the far host and port, and the SSH host that they are reached from.

SSH tunnels carry TCP only. With UDP, the Block fails before it contacts any port, and 'Results' stays empty. The message names the first port of your list that belongs to a tunnel.

**Inside a Remote Execution.** The Block shows the badge `R`. It runs on the remote host and connects to the ports from there. It works the same as on the WAVE host, with these differences:

- WAVE checks the settings before it sends the Block to the remote host.
- `127.0.0.1` and `localhost` are the remote host itself, so Netcat does not look for tunnels.
- When WAVE cannot read a `testdata://` or `artifact://` file, 'On error' applies as it does on the WAVE host. With 'Record and continue', the reason is `StartFailed`, and 'Results' and 'Reply' are empty.

::: design
**REQ-3.4.1.9**

**SSH Tunnels**: On the WAVE host Netcat is aware of the run's SSH tunnels (NETCAT-9). When Host is `127.0.0.1` or `localhost` and a port is the Local Port of one of this run's open SSH tunnels, Netcat does not use the local listener: it opens a channel to the tunnel's far host and port through the tunnel's own SSH connection, so the state is the far port's real state, and in Talk the payload and the reply flow through that channel. The console receives one INFO line per tunneled port naming the far host and port and the SSH host they are reached from. SSH tunnels carry TCP only, so UDP to a tunnel's Local Port fails the block at run time with reason Tunnel. That refusal comes after the start line and before any port is dialed, names the first such port in Port range order, and leaves Results empty (NETCAT-18). The check semantics are set out under REQ-3.3.4.3 Port connectivity tests, in [Port states](#port-states).

**REQ-3.3.4.3**

**Ports Behind an SSH Tunnel**: On the WAVE host, a check of `127.0.0.1` or `localhost` on a port that is the Local Port of one of this run's open SSH tunnels tests the tunnel's far port, not the local listener (NETCAT-9). The local listener belongs to the tunnel, so reaching it shows only that the tunnel is listening. Netcat instead opens a channel to the tunnel's far host and port over the tunnel's own SSH connection, so the state is the far port's real state: `open` when the channel opens, `closed` when the SSH server refuses it, with the SSH server's own words as the reason, and `timed out` when the channel does not open within Timeout. One INFO line per tunneled port names the far host and port that were really tested and the SSH host they were reached from. Inside a Remote Execution body no tunnel lookup happens, because loopback there is the remote host.

**REQ-3.4.1.9**

**Remote Execution**: Inside a Remote Execution body Netcat runs on the remote host and carries the R badge (NETCAT-1), with the same core as on the WAVE host (NETCAT-11), so the ports are dialed from the remote host. Validation still runs on WAVE before the request leaves. A `testdata://` or `artifact://` payload is read on WAVE and sent along; a plain path is read on the remote host, a relative one from the SSH user's home folder; Browse is hidden (NETCAT-10). A failure to read a WAVE-side payload file on WAVE follows On error exactly as it does on the WAVE host: Record and continue records it with reason StartFailed and empty outputs (NETCAT-19). No tunnel lookup happens there, because loopback inside a body is the remote host itself (NETCAT-9).
:::

## Outputs and failures

::: basics
Later Blocks can use the result: whether the Block passed, a table with one row for each port, and the reply. Choose in 'On error' whether the Test goes on after a failure.

::: details
Later Blocks can use these [outputs](../../guide/06-variables/10-block-outputs.md):

| Output | Type | What it holds |
|---|---|---|
| Success | Boolean | True when the Block passed. False when it failed and 'On error' is 'Record and continue'. |
| Results | Table | One row for each port. |
| Reply | String | The reply as text. It is there only in Talk with a single port. |
| Error | String | The error message. It is there only with 'Record and continue'. |
| Reason | String | The kind of failure. It is there only with 'Record and continue'. |

'Results' has these columns:

| Column | What it holds |
|---|---|
| `port` | The port. |
| `protocol` | `tcp` or `udp`. |
| `state` | The [state](#port-states) of the port. |
| `reason` | The reason for the state. |
| `time_ms` | The time in milliseconds, from the start of the try to connect until the state is known. In Talk, it runs until Netcat stops reading the reply. |
| `reply` | The reply as text, in Talk only. |

A reply is read as UTF-8. Bytes that are not valid UTF-8 show as the replacement character, U+FFFD.

'On error', in the group 'Failure Handling', decides what a failure during the run does:

- 'Fail the block' (the default): The Block fails with an error.
- 'Record and continue': The Block finishes, and the Test goes on. When the ports did not pass, 'Results' and 'Reply' still hold what Netcat measured.

In the messages below, `payload` means the data that you send. WAVE refuses a wrong setting before the Block runs, whatever you set in 'On error', with one of these messages:

::: design
**REQ-3.4.1.9**

**Outputs and Failure Handling**: Success, a Boolean, and Results, a Table, are always outputs (NETCAT-7). Results holds one row per port, in the Port range order, with the columns `port`, `protocol` (`tcp` or `udp`), `state`, `reason` and `time_ms`, plus `reply` in Talk. `time_ms` counts the milliseconds from the start of the port's connection attempt to its verdict in Check, and to the moment Netcat stops reading the reply in Talk: the server closing its side, the silence Timeout running out, or Max reply size (NETCAT-15). Reply, a String holding the reply as text, is an output only for Single in Talk. A reply becomes text as UTF-8, and any bytes that are not valid UTF-8 appear as the Unicode replacement character, U+FFFD (NETCAT-15). Error and Reason are outputs only while On error is Record and continue, the shared output core. The Failure Handling group's On error setting decides what a run-time failure does. Fail the block, the default, makes the failure a block error. Record and continue lets the block finish: Success reads false, Error carries the message, Reason carries the reason shown below, and a pass-rule failure still fills Results and Reply with what was measured. Only the settings in effect are validated and used: a setting whose row the current Ports, Mode, Send or Protocol hides is ignored, so Send left at Nothing with UDP while Mode is Check is valid (NETCAT-14). Host, Port range and File are read with the spaces around them removed, so a value of spaces only counts as blank. Validation refuses a misconfigured block on WAVE before it runs, wherever it runs and whatever On error says:

::: details design
| Failure | Message |
|---------|---------|
| Host is missing or blank | `Missing required parameter: host` |
| Ports is Single and Port is missing or blank | `Missing required parameter: port` |
| Port is not an integer or is outside 1 to 65535 | `Parameter 'port' must be between 1 and 65535` |
| Ports is Range and Port range is missing or blank | `Missing required parameter: port_range` |
| A Port range entry is neither a port nor a range, an empty entry included; the message shows the entry with its spaces removed | `Parameter 'port_range' has an invalid entry: '{entry}'` |
| A Port range entry has an end outside 1 to 65535 | `Parameter 'port_range' must be between 1 and 65535` |
| A Port range entry runs backward | `Parameter 'port_range' has a range that runs backward: '{entry}'` |
| Ports, Pass when, Protocol, Mode, Send or On error holds a value outside its choices | `Parameter '{name}' must be one of: {values}; Actual value was '{value}'.` |
| Mode is Talk, Send is Nothing and Protocol is UDP | `Parameter 'send' cannot be 'nothing' when protocol is 'udp'` |
| Mode is Talk, Send is File and no file is named | `Missing required parameter: file` |
| Timeout is not a whole number | `Parameter 'timeout' must be an integer` |
| Timeout is zero or negative | `Parameter 'timeout' must be positive` |
| Max reply size (bytes) is not a whole number | `Parameter 'max_reply_bytes' must be an integer` |
| Max reply size (bytes) is zero or negative | `Parameter 'max_reply_bytes' must be positive` |
| CRLF line endings is not true or false | `Parameter 'crlf' must be a boolean` |
| Close after sending is not true or false | `Parameter 'close_after_send' must be a boolean` |

A failure while the block runs follows On error and carries the reason shown:

| Failure | Message | Reason |
|---------|---------|--------|
| Host does not resolve, or does not resolve within Timeout | `Could not resolve host: {host}` | Unresolved |
| The payload file is not there, its Test Data or Artifacts target is missing, or the path names something that is not a file; the message names the value as written | `Payload file not found: {path}` | StartFailed |
| The payload file cannot be read; the message carries the error's own text | `Could not read the payload file: {os error}` | StartFailed |
| Protocol is UDP and the payload is larger than one datagram can carry | `Payload is too large for one UDP datagram: {n} bytes (at most 65507)` | StartFailed |
| Protocol is UDP and a port is the Local Port of one of this run's open SSH tunnels | `SSH tunnel detected on local port {p}: SSH tunnels carry TCP only, so UDP cannot go through one` | Tunnel |
| Single: the port is closed | `Port {port} on {host} is closed: {reason}` | Closed |
| Single: the port timed out | `Port {port} on {host} timed out after {n} seconds` (singular "second" when {n} is 1) | Timeout |
| Range with One succeeds: no port succeeded | `No port on {host} succeeded ({count} checked)` | NoneSucceeded |
| Range with All succeed: some ports did not succeed | `{k} of {count} ports on {host} did not succeed: {list}`, where the list names each such port as `{port} {state}`, joined by `, `, the first 10 followed by ` (+{m} more)` when there are more | NotAllSucceeded |
:::

## Console output

::: basics
The Console says what Netcat checks and what state each port has. It never shows the data that you send or the reply.

::: details
The [Console](../../guide/09-run-and-debug/07-console.md) shows the lines of the table below. The data that you send and the reply never show there. For a range, the result of each port and the count of its bytes have the level DEBUG. To see them, set the [log level of the run](../../guide/09-run-and-debug/07-console.md#filter-by-level) to DEBUG before you run the Test.

::: design
**REQ-3.4.1.9**

**Console Output**: The run console receives these lines; payload and reply bytes are never logged:

::: details design
| When | Level | Line |
|------|-------|------|
| The block starts, Check, Single | INFO | `Checking {host} port {port} over {TCP or UDP}` |
| The block starts, Check, Range | INFO | `Checking {count} ports on {host} over {TCP or UDP}` |
| The block starts, Talk, Single | INFO | `Talking to {host} port {port} over {TCP or UDP}` |
| The block starts, Talk, Range | INFO | `Talking to {count} ports on {host} over {TCP or UDP}` |
| A tunneled port is found | INFO | `SSH tunnel detected on local port {p}: testing {far_host}:{far_port} from {ssh_host}` |
| Single: the port's result | INFO | `Port {port}/{tcp or udp} {state}`, followed by `: {reason}` when the reason is not empty |
| Range: each port's result | DEBUG | The same line as a Single result |
| Range: the summary | INFO | `{open} open, {closed} closed, {timed_out} timed out, {open_or_filtered} open or filtered of {count}`, with every zero count left out |
| Talk: the traffic of each port | INFO for Single, DEBUG for Range | `Sent {n} bytes, received {m} bytes` |
| A reply reached Max reply size (bytes) | WARN | `Reply from port {port} stopped at {n} bytes` |
| A failure recorded under Record and continue | WARN | `Netcat failed ({reason}): {message}` |

The line with the sent and received bytes shows only for a port whose state is `open` or `open or filtered`.
:::

::: design
## Design decisions

| ID | Decision |
|----|----------|
| NETCAT-1 | Netcat works like `nc`: every control maps to an nc flag or argument, is named for it and takes nc's default; nothing WAVE-invented beyond the Ports switch and Pass when. Two jobs: check ports (`nc -vz`) and talk to a port (connect, send, capture the reply). No listen mode, no TLS. Runs on the WAVE host, on a remote host inside a Remote Execution body (remotable, R badge), and through an SSH tunnel |
| NETCAT-2 | Ports selects Single (default) or Range. Single shows Port (integer 1-65535, required). Range shows Port range (text, required) holding nc's range form and a list together, for example `22, 80, 8000-8010`; ranges expand in ascending order, entries keep the order written, a repeated port is checked once at its first position |
| NETCAT-3 | Pass when (Range only): One succeeds (default, nc's own rule: success if any port succeeds) or All succeed. Single passes when its one port succeeds |
| NETCAT-4 | Mode: Check (default, `-z`: connect and send nothing) or Talk. Talk shows Send: Nothing, Text (default) or File. Nothing reads what a server sends on connect (a banner). Text is typed in the Edit value sheet. File is a Test Data / Artifacts file picked with Browse or written as `testdata://`, `artifact://` or a path. Over UDP, Send offers Text and File only, because a UDP port never answers a datagram that was not sent. Range supports Talk: a separate connection per port, the same payload to each, the reply per port |
| NETCAT-5 | Talk options live in a collapsed Advanced group that exists only in Talk mode: CRLF line endings (`-C`, off: every line ending in the payload is sent as carriage return plus line feed, whatever the payload source), Close after sending (`-N`, off: after the payload is sent the sending side is shut down so a server that waits for end of input answers at once), and Max reply size (bytes) (integer, default 16777216, must be positive: reading stops once a port's reply reaches this many bytes, the rest is not read, and a WARN line says so) |
| NETCAT-6 | Timeout (`-w`), seconds, default 10, must be positive: bounds each connection attempt (TCP connect, UDP wait for a reply or a refusal, SSH tunnel channel open) and, in Talk over TCP, each wait for the server to take the next part of the payload, the send stopping when one runs out; in Talk the reply ends once the server has been silent that long after the send is over, or when it reaches Max reply size (NETCAT-5). Stop ends the block at once in every phase |
| NETCAT-7 | Outputs: Success (Boolean, always), Results (Table, always, one row per port: port, protocol, state, reason, time_ms, and reply in Talk), Reply (String, Single + Talk only, the reply as text), Error and Reason (Record and continue only, the shared output core). Under Record and continue a pass-rule failure still fills Results and Reply with what was measured |
| NETCAT-8 | Port states: `open` (TCP connected, or a UDP reply arrived), `closed` (the attempt ended in an error before Timeout: usually a refusal, meaning a TCP reset, ICMP port unreachable, or the SSH server refusing the tunnel channel; another network error such as `No route to host` also reports closed), `timed out` (TCP or tunnel channel: no answer within Timeout), `open or filtered` (UDP: no reply and no refusal within Timeout; the state nmap calls `open|filtered`; counts as a pass). Reason is the system's or the SSH server's own words (`Connection refused`), `No answer within {n} seconds` for timed out, `No reply within {n} seconds` for open or filtered (singular "second" in both when {n} is 1), empty for open. The plugin details page explains every state |
| NETCAT-9 | Tunnel awareness on the WAVE host: when Host is `127.0.0.1` or `localhost` and a port is the Local Port of one of this run's open SSH tunnels, Netcat does not use the local listener; it opens a channel to the tunnel's far host and port through the tunnel's own SSH connection, so the state is the far port's real state and Talk data flows through that channel. One INFO line per tunneled port: `SSH tunnel detected on local port {p}: testing {far_host}:{far_port} from {ssh_host}`. UDP to a tunnel's Local Port fails the block at run time: `SSH tunnel detected on local port {p}: SSH tunnels carry TCP only, so UDP cannot go through one`. Inside a Remote Execution body no tunnel lookup happens (loopback there is the remote host) |
| NETCAT-10 | Payload file resolution follows PYRUN-2: a `testdata://` or `artifact://` File is read on WAVE and sent along, so it works inside a Remote Execution body; a plain path is read where the block runs (WAVE host, or the remote host inside a body). Browse is hidden when the block runs on a remote host (the shared file-row rule) |
| NETCAT-11 | Execution: one standard-library asyncio core shared by the local block and the remote bundle; ports of a Range are dialed concurrently, at most 64 at a time, Results rows in the NETCAT-2 order. A Host that does not resolve fails the block, it is not a per-port state |
| NETCAT-12 | Sheet layout: top rows ungrouped in the order Host, Ports, Port / Port range, Pass when, Protocol, Mode, Send, Text / File, Timeout; then Advanced (collapsed, Talk only: CRLF line endings, Close after sending, Max reply size (bytes)), Failure Handling (collapsed, the shared On error row) and Secrets (collapsed). Selects for every two- and three-value choice; the expression toggle on every non-select row. Title glyph stays Cable, palette stays Network |
| NETCAT-13 | A UDP Check does what `nc -u -z` does: it sends one datagram holding the single byte `X` to the port, then waits up to Timeout: a reply means `open`, an ICMP port-unreachable refusal means `closed`, silence means `open or filtered`. TCP Check sends nothing |
| NETCAT-14 | Only settings in effect are validated and used: a row hidden by the current Ports, Mode, Send or Protocol is ignored (for example Send = Nothing with UDP while Mode is Check is valid) |
| NETCAT-15 | Reply bytes become text as UTF-8, invalid bytes replaced with U+FFFD. `time_ms` is measured from the start of the port's connection attempt to its verdict in Check, and to the end of its reply in Talk |
| NETCAT-16 | Talk payload and reply: Text is sent as UTF-8. Over TCP an empty Text sends nothing. Over UDP the payload goes as one datagram (an empty Text sends one empty datagram); a payload larger than 65507 bytes fails with `Payload is too large for one UDP datagram: {n} bytes (at most 65507)` (StartFailed); reply datagrams are joined in arrival order. Over TCP the reply is read while the payload is sent, as nc does. A reply ends when the server closes its side (TCP), after Timeout seconds of silence once the send is over, or at Max reply size. Close after sending is TCP only and hidden when Protocol is UDP; with Send Nothing it shuts the sending side right after connecting |
| NETCAT-17 | Host resolution and dialing: the Host is resolved once per block, bounded by Timeout (failure or overrun gives `Could not resolve host: {host}`). TCP tries the resolved addresses in resolver order until one connects, reporting the last attempt's state and reason; UDP uses the first address. Reason is the operating system's text for the error number, for example `Connection refused`, never the library's wrapper text |
| NETCAT-18 | UDP to a tunnel's Local Port is detected after the start line and before any port is dialed; the message names the first such port in the NETCAT-2 order; Results stays empty |
| NETCAT-19 | Payload file failures follow the Python Script File rules: the message names the value as written; a missing file, a missing `testdata://` / `artifact://` target and a path that is not a file all read `Payload file not found: {path}`; `Could not read the payload file: {os error}` uses the error's own text; a plain relative path on WAVE starts at the home folder of the user the WAVE server runs as, on a remote host at the SSH user's home folder. Inside a Remote Execution body a failure to read a WAVE-side file on WAVE follows On error exactly as on the WAVE host (Record records it, reason StartFailed, outputs empty) |
:::
