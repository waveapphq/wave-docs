# SSH tunnels

::: basics
An SSH tunnel lets a Test reach a service that WAVE cannot reach by itself, such as a database on a private network. The traffic goes through an SSH session to a remote host that can reach the service.

The tunnel gives you a port on the WAVE host, the machine that WAVE runs on. A Block that connects to that port talks to the service behind the tunnel.

::: details
An SSH tunnel forwards a local port on the WAVE host, the machine that WAVE runs on, to a service on another network. The traffic goes through an open [SSH session](01-ssh-sessions.md). On this page, the SSH host is the remote host of that session.

Two Blocks work with tunnels:

- **SSH Tunnel Open** opens a tunnel through a session and gives you its Tunnel ID and its local port.
- **SSH Tunnel Close** closes a tunnel.

Use a tunnel for a TCP service that the SSH host can reach and WAVE cannot:

- A database behind a bastion host.
- A service inside a Kubernetes cluster, through a master node.
- A web service behind a firewall, for API tests.

A tunnel only forwards traffic. It cannot run commands.

::: basics details
```mermaid
flowchart TD
  accTitle: The way of the traffic through an SSH tunnel
  subgraph W[WAVE host]
    B[SQL Block] --> P[Local port of the tunnel]
  end
  P ==>|SSH session| S[SSH host]
  S --> D[(Database on a private network)]
```

::: design
**REQ-5.1.5** SSH protocol for node access

**SSH Tunnel Plugin**

The SSH Tunnel plugin provides local port forwarding, enabling workflows to access remote services not directly reachable from the WAVE backend by forwarding local ports to remote destinations over open SSH sessions. The plugin exposes two UI elements: tunnel open and tunnel close.

**Plugin Purpose and Port Forwarding Model**: The SSH tunnel plugin forwards a local port over an open SSH session, enabling workflows to access services on remote networks as if they were running locally on the WAVE backend host (SSHTUN-1). Primary use cases include accessing databases on remote networks through SSH bastion hosts, connecting to internal Kubernetes services via master node tunnels, reaching web services behind firewalls for API testing, and enabling connections to any TCP service accessible from the session's host but not directly from WAVE. The tunnel creates a listening socket on the WAVE backend's localhost at the Local Port, forwarding all connections to that port through the session's connection to a destination host and port specified relative to the session's server. This enables blocks such as the SQL or HTTP clients to connect to localhost at the Local Port while traffic flows securely through the session to the actual remote service.

**Tunnel Architecture and UI Elements**: A tunnel builds on an open SSH session rather than opening a connection of its own (SSHTUN-1). The plugin exposes two UI elements, both rendered on the shared schema-driven element config form with no bespoke component (SSHTUN-2): SSH Tunnel Open, which forwards a local port through a named session and returns a tunnel identifier, and SSH Tunnel Close, which closes a named tunnel. Tunnel identifiers are assigned by WAVE and bound to workflow variables, preventing collisions and eliminating manual ID management. A tunnel cannot execute commands and serves solely as a port forwarding conduit. It remains active, forwarding connections, until it is closed, its session is closed or the run ends (SSHTUN-4).

**REQ-3.4.1.3** SSH remote execution

**Service reachability by tunnel**: A tunnel makes a service that is reachable from an SSH host reachable from wherever a plugin runs, by forwarding a local port over an established session. SSH Tunnel Open references an open session by the same identifier the session trio uses and forwards a chosen local port, bound to the loopback interface, to a destination host and port reachable from that session's host. Because the forward rides the session's connection, a destination reachable only through a chain of intermediary hosts is served by opening the tunnel on the last session in the chain - the tunnel carries no hop, credential, or host-key configuration of its own, inheriting all of it from the session. The local port is chosen explicitly or auto-assigned; the resolved port is published as an output alongside the tunnel's own identifier, so downstream nodes address the forwarded service. SSH Tunnel Close tears a named tunnel down and is idempotent on an unknown or already-closed tunnel. A Tunnel ID whose value resolves to empty text fails Tunnel Close with `Parameter 'tunnel_id' is set but what it points at is empty: check it names the variable an SSH Tunnel Open block assigns its 'tunnel_id' output to, and that Tunnel Open ran before this block`, and one whose variable was never written keeps `'tunnel_id' is null`; an empty Session ID on Tunnel Open fails as on the session blocks. A tunnel is a child of its session: closing that session, cascading a session chain, or the end of a run tears down the tunnels opened on it, so a tunnel never outlives its session; when the session's connection drops while the session stays open, as it does with keep-alive off, each connection to the tunnel fails with a run-log warning until the session is closed or the run ends. Forwarding is fixed local port-forwarding and by default behaves like plain `ssh -L`: opening binds the local port and checks nothing else, every connection reaches for the destination afresh, and a connection the SSH host refuses or cannot complete fails alone and writes a run-log warning carrying the host's reason. An opt-in Validate Target setting checks the destination at open, bounded by the session's connection timeout, fails the node when the SSH host refuses to forward or cannot reach the destination, and hands the connection that proved it to the tunnel's first client. Optional reachability is expressed by wrapping the node in a Try-Catch control, as with the session plugins.
:::

## Open a tunnel

::: basics
First open an SSH session with SSH Session Open. Then add SSH Tunnel Open, give it the session, and type the host and the port of the service. WAVE can pick a free local port for you.

::: details
The group 'Forwarding' of SSH Tunnel Open holds the first four settings and is open at first. The group 'Advanced' holds the last one and is closed.

| Setting | What it does | Default |
|---|---|---|
| Session ID | The session that carries the traffic. Use the 'Session ID' output of [SSH Session Open](01-ssh-sessions.md). | - |
| Local Port | The port on the WAVE host where the tunnel listens, up to `65535`. `0` picks a free port. | `0` |
| Remote Host | The host of the service, as the SSH host sees it. | - |
| Remote Port | The port of the service, from `1` to `65535`. | - |
| Validate Target | [Checks the service](#check-the-service-when-the-tunnel-opens) once when the tunnel opens. | Off |

'Local Port' takes a number. An empty field counts as `0` when the Block runs. A null value fails the Block, and the message names the field. WAVE refuses any text, also empty text, before the Block runs.

One tunnel forwards one local port to one remote host and port. When you can reach the service only through several hosts, open the tunnel on the last session of the [chain](01-ssh-sessions.md#go-through-a-jump-host).

::: design
**REQ-5.1.5**

**Tunnel Open Operation**: The tunnel open element forwards a local port through an open SSH session rather than opening a connection of its own, and returns a tunnel identifier assigned by WAVE (SSHTUN-1). Its rows sit in a Forwarding group, expanded by default: Session ID, bound to an SSH Session Open's Session ID output; Local Port, the port on the WAVE backend where the tunnel listens, where 0 picks a free port automatically and a field left empty takes 0 when the block runs, a null value fails the block and names the field (see REQ-3.1.3.21), and any text, empty text included, is refused before the block runs (SSH-10); Remote Host, the destination as seen from the session's server; and Remote Port. A collapsed Advanced group follows with a single checkbox, Validate Target, off by default. The listener binds to the loopback interface (127.0.0.1) only, and there is no bind-address row (SSHTUN-2). By default opening binds the Local Port and checks nothing else, matching plain `ssh -L`: every connection accepted on the Local Port asks the session's server to connect to the destination afresh, so a destination that comes up after the tunnel opened is reached by later connections, and a connection that fails fails only itself (SSHTUN-6). The element returns two values: the Tunnel ID, and the Local Port actually in use, which is the resolved port when 0 was given, so downstream blocks address the forwarded service through it. The remote destination is not an output, since it would only echo Remote Host and Remote Port (SSHTUN-3). The local port becomes available to other blocks as soon as the element completes, with all traffic forwarded through the session to the remote destination.

Local Port takes 0 to 65535, and Remote Port takes 1 to 65535.
:::

## Use the tunnel in other Blocks

::: basics
In the Block that needs the service, such as SQL or HTTP, connect to `localhost` and the port of the tunnel. The Block then works as if the service ran on the WAVE host.

::: details
SSH Tunnel Open has two outputs. Save them in variables, so that later Blocks can use them:

| Output | What it holds | Where you use it |
|---|---|---|
| Tunnel ID | The ID that WAVE gave the tunnel. | In SSH Tunnel Close. |
| Local Port | The port that the tunnel listens on. With `0` as the setting, this is the port that WAVE picked. | In the Block that connects to the service. |

The port is ready as soon as SSH Tunnel Open is done. For example, test a database behind a bastion host:

1. Open a session to the bastion host with SSH Session Open.
2. Open a tunnel on that session to the host and port of the database, with 'Local Port' set to `0`.
3. In the [SQL](../05-databases/01-sql.md) Block, connect to `localhost` and the 'Local Port' output.

A service inside a Kubernetes cluster works the same way. Open the session to a master node, and the tunnel to the cluster address and port of the service. Then send requests with [HTTP](../03-network/01-http.md) to `localhost` and the local port.

The port exists only on the WAVE host. A Block that runs on the remote host of a [Remote Execution](04-remote-execution.md) cannot connect to it.

::: design
**REQ-5.1.5**

**Tunnel State**: A tunnel is a child resource of the session it rides and is known by its Tunnel ID, which stays valid until the tunnel is closed, its session is closed or the run ends (SSHTUN-4). Test designers bind the Tunnel ID and Local Port outputs to workflow variables and reference them in later blocks (SSHTUN-3).

**Use Case: Database Access Through Bastion Host**: A common use case is validating data in a database that is reachable only through a bastion host. The test opens an SSH session to the bastion (SSH Session Open), opens a tunnel on that session to the database host and port with Local Port 0 (SSH Tunnel Open), and points the SQL block at localhost and the returned Local Port, so its traffic flows through the session to the database server. The tunnel lasts until it is closed, its session is closed or the run ends. This pattern gives secure access to internal services without exposing them directly to the WAVE backend host.

**Use Case: Kubernetes Service Access**: Another use case is API testing against an internal Kubernetes service. The test opens an SSH session to a Kubernetes master node, opens a tunnel on that session to the service's cluster address and port, and sends HTTP requests to localhost at the tunnel's Local Port, reaching the internal service through the session. This gives controlled access to cluster-internal services without ingress configuration or external exposure.
:::

## Check the service when the tunnel opens

::: basics
A tunnel can open while the service behind it is down. Turn on 'Validate Target' to check the service first. SSH Tunnel Open then fails when the session cannot reach the service.

::: details
With 'Validate Target' off, SSH Tunnel Open only opens the local port, like `ssh -L`. It does not check the service. Each connection to the local port makes a new connection to the service. So you can open the tunnel first and start the service later.

With 'Validate Target' on, SSH Tunnel Open also connects to the service once. The Block fails when the SSH host refuses to forward, or when it cannot reach the service. It waits no longer than the 'Connect Timeout' of the session.

WAVE keeps the connection of this check and gives it to the first Block that uses the tunnel:

- The service sees no extra connection. A service that accepts only one connection still works.
- The first Block gets everything that the service sent on that connection since the tunnel opened, even if the service closed it since.
- If the service closed the connection before its first use and sent nothing, the first Block gets a new connection.
- If no Block uses the connection, WAVE closes it together with the tunnel.

::: design
**REQ-5.1.5**

**Target Validation**: With Validate Target on, opening the tunnel also asks the session's server to connect to the destination once, and Tunnel Open fails when the server refuses to forward or cannot reach the destination, waiting no longer than the session's connection timeout. The connection that proved the destination is kept rather than closed and becomes the first connection of the tunnel's first client, whether that is a block connecting to the Local Port or a Netcat block addressing it, so the destination sees no connection beyond those the test makes and a listener that accepts a single connection stays usable. If the destination closed that connection before its first use without sending anything, the first client gets a fresh one instead. Otherwise the first client receives everything the destination sent on that connection since the tunnel opened, even if the destination has closed it since (SSHTUN-7).
:::

## Close a tunnel

::: basics
A tunnel stays open until you close it, until its session closes, or until the run ends. To close it earlier, use SSH Tunnel Close.

::: details
A tunnel has no setting for how long it lives. It closes at the first of these:

- SSH Tunnel Close closes it.
- Its session closes. This also happens when you close a session that its session goes through.
- The run ends.

In the [two cases where a session stays open after a run](01-ssh-sessions.md#close-a-session), a tunnel that is still open closes with its session.

SSH Tunnel Close takes a 'Tunnel ID', stops the tunnel and frees the local port. The session stays open. Connections that already go through the tunnel keep working until the session closes.

The output 'Closed' is true when the tunnel was open and is now closed. It is false when the tunnel was unknown or already closed. The Block does not fail then.

An SSH connection can drop while its session stays open, as it does with keep-alive off. The local port then stays in use until the session closes or the run ends. Each connection to it fails, and a warning in the run log says that the SSH connection is closed.

::: design
**REQ-5.1.5**

**Tunnel Lifetime**: A tunnel has no lifetime setting of its own; there is no per-tunnel scope. A tunnel is a child resource of the session it rides: it stays open until SSH Tunnel Close closes it, until its owning session is closed, directly or through a cascade along a session chain, or until the run ends, whichever comes first, and each of these tears it down automatically, so a tunnel never outlives its session. When the session's connection drops while the session stays open, as it does with keep-alive off, the Local Port stays bound until the session is closed or the run ends, and each connection to it fails with a run-log warning that the SSH connection is closed (SSHTUN-6). Each of these also closes a connection that Validate Target is still holding because no client used it (SSHTUN-7). SSH Tunnel Close takes a Tunnel ID and is an idempotent no-op on an unknown or already-closed tunnel (SSHTUN-4).

An Immediate Stop, or a run of one block or of a part of a Test, keeps the session and its tunnels open until the Test is closed or reset.

**Tunnel Close Operation**: The tunnel close element takes a Tunnel ID and closes that tunnel, stopping its listener and releasing the local port; the session the tunnel rode is not affected. Connections already in progress through the tunnel keep running until the session closes. Closing an unknown or already-closed tunnel is a no-op rather than an error (SSHTUN-4).

SSH Tunnel Close has one output, Closed: true when the tunnel was open and is now closed, and false when it was unknown or already closed.
:::

## Errors and warnings

::: basics
SSH Tunnel Open fails when its session is not open or when its local port is in use. Once the tunnel is open, a connection that fails does not close it. The run log then shows a warning with the reason.

::: details
SSH Tunnel Open fails in these cases:

- Its session is not open.
- Another branch closes the session while the tunnel opens. The local port is then free again.
- The local port is already in use, or WAVE cannot open it.
- 'Validate Target' is on, and the check of the service fails.

To let the Test go on without the tunnel, put the Block in a [Try / Catch](../02-controls/06-try-catch.md). Problems with the login, the host key or the SSH host itself show earlier, in SSH Session Open.

### The check of the service fails

The message starts with `SSH tunnel to {host}:{port} failed:` and ends with the cause:

| Cause in the message | What it means |
|---|---|
| `{ssh_host} refused to forward (administratively prohibited)` | The rules of the SSH host do not allow it to forward to the service. |
| `{ssh_host} could not connect ({reason})` | The SSH host could not reach the service. The reason is its own text, such as `Connection refused` or `No route to host`. |
| `{ssh_host} did not connect within {n} seconds` | No answer came within the 'Connect Timeout' of the session. |
| `{ssh_host} refused the connection ({reason})` | The SSH host refused for another reason. |
| `the SSH connection to {ssh_host} is closed` | The SSH connection of the session is gone. This cause can also show with 'Validate Target' off, when another branch closes the session. |

### A connection fails later

A connection that the SSH host refuses or cannot complete fails alone. The tunnel stays open for the next connections. The run log shows a warning, with 'Validate Target' on or off. It starts with `Connection through SSH tunnel 127.0.0.1:{local_port} to {host}:{port} failed:` and ends with the same kind of cause, such as `bastion could not connect (Connection refused)`.

Two cases differ:

- A [Netcat](../03-network/03-netcat.md#ssh-tunnels-and-remote-hosts) Block that uses the local port shows a refusal in its own results. The run log gets no tunnel warning.
- When the session of the tunnel goes through the local port of another tunnel, the messages name the far host behind that other tunnel.

### An ID is empty

SSH Tunnel Close fails when its 'Tunnel ID' points at a variable with no value:

- `'tunnel_id' is null`: Nothing wrote the variable.
- `Parameter 'tunnel_id' is set but what it points at is empty`: The variable holds empty text. The message goes on with what to check: that the setting names the variable of the 'Tunnel ID' output, and that SSH Tunnel Open ran before this Block.

SSH Tunnel Open does the same for an empty [Session ID](01-ssh-sessions.md#lost-connections-and-errors).

::: design
**REQ-5.1.5**

**Connection Lifecycle**: A tunnel holds no connection of its own: its forwarded traffic rides the session's live connection, so multi-hop reach, authentication and host-key policy all come from the session (SSHTUN-1). Forwarding is fixed local port-forwarding, one local port to one remote host and port. Opening fails only when its session is not open, when the Local Port cannot be bound or, with Validate Target on, when the check of the destination fails; a connection refused later fails that connection alone, is reported as a run-log warning and leaves the tunnel open for the connections that follow (SSHTUN-5, SSHTUN-6). Optional reachability is expressed by wrapping the block in a Try-Catch control, as with the SSH Session blocks (SSHTUN-5).

**Error Handling for Tunnel Operations**: Tunnel Open fails when its Local Port is already in use or cannot be bound, and when another branch closes its session while the tunnel opens; that error reads that the SSH connection is closed, and no Local Port stays bound. With Validate Target on, it also fails when the SSH host refuses to forward to the destination, when the SSH host cannot connect to it, or when no answer arrives within the session's connection timeout; each of these errors names the destination and the SSH host, with the host's own reason when it gave one. Optional reachability is expressed by wrapping the block in a Try-Catch control, consistent with the SSH Session plugins (SSHTUN-5, SSHTUN-8). Every connection accepted on the Local Port that the SSH host refuses or cannot complete writes a warning to the run log naming the Local Port, the destination, the SSH host and the host's reason, whether or not Validate Target is on (SSHTUN-6). A refusal by the host's forwarding policy is reported as administratively prohibited, the standard name for it, because the text OpenSSH sends with it says nothing about the cause; a connect that fails on the host carries the host's own text, such as Connection refused or No route to host (SSHTUN-8). The SSH host is named as the session identifies it, so for a session opened on another tunnel's Local Port it is the far host (SSH-8). A Netcat block that addresses a tunnel's Local Port reports a refusal in its own results and adds no tunnel warning (SSHTUN-6, NETCAT-8). Credential, host-key and reachability problems of the SSH host itself belong to the session the tunnel rides and are reported by the SSH Session Open element that carries them (SSHTUN-1). Closing an unknown or already-closed tunnel is not an error (SSHTUN-4).
:::

## Security

::: basics
Only programs on the WAVE host can use the local port of a tunnel. The traffic is encrypted inside the SSH session.

::: details
The tunnel listens only at `127.0.0.1`, so only programs on the WAVE host can use its local port. Other machines on the network cannot connect to it. No setting changes this address.

A tunnel has no login, jump hosts or host key settings of its own. They all come from the session. The traffic travels inside the encrypted connection of the session.

::: design
**REQ-5.1.5**

**Security Considerations**: A tunnel carries no credentials, jump configuration or host-key settings of its own: authentication and host-key verification are those of the session it rides (SSHTUN-1). The local port listener binds only to localhost (127.0.0.1), and there is no bind-address row, so only processes on the WAVE backend host can use the forwarded port and a tunneled service is never exposed to the network by accident (SSHTUN-2). Forwarded traffic travels inside the session's encrypted connection.
:::

::: design
## Design decisions

| ID | Decision |
|----|----------|
| SSHTUN-1 | SSH Tunnel builds on an open SSH Session rather than opening its own connection: SSH Tunnel Open takes a Session ID (a String bound to an SSH Session Open's Session ID output) and forwards a local port through that session's live connection, the same referencing model Execute and Close use. Multi-hop reach, authentication, and host-key policy are inherited from the session; the tunnel carries no credential or jump configuration of its own |
| SSHTUN-2 | SSH Tunnel Open renders on the shared schema-driven element config form with no bespoke component: a Forwarding group (expanded by default) with Session ID, Local Port, Remote Host, Remote Port, then a collapsed Advanced group holding one checkbox, Validate Target, off by default. The forward listens on the loopback interface only (127.0.0.1); there is no bind-address parameter |
| SSHTUN-3 | Local Port accepts 0 to auto-assign a free local port; the resolved port is surfaced as the Local Port output so downstream blocks address the tunnel. Outputs are Tunnel ID and Local Port, each with an `(i)` tooltip stating purpose. Remote Destination is not an output - it would only echo the Remote Host and Remote Port inputs |
| SSHTUN-4 | A tunnel is a child resource of its session: SSH Tunnel Close takes a Tunnel ID and is an idempotent no-op on an unknown or already-closed tunnel, and closing the owning session - or the end of the run - tears the tunnel down automatically. There is no per-tunnel lifetime scope |
| SSHTUN-5 | SSH Tunnel provides fixed local port-forwarding (one local port to one remote host and port through the session). Tunnel Open fails (hard fail), consistent with the SSH Session plugins, only when its session is not open, when the Local Port cannot be bound or, with Validate Target on, when the check of the destination fails (SSHTUN-7); a connection refused later fails only that connection and is reported per SSHTUN-6. Optional reachability is expressed by wrapping the block in a Try-Catch control |
| SSHTUN-6 | By default Tunnel Open matches plain `ssh -L` (GEN-7): opening binds the loopback Local Port and checks nothing else, and every connection accepted on the Local Port asks the session's server to connect to the destination afresh, so a destination that comes up later is reached by later connections and a connection that fails fails only itself. Every connection the SSH host refuses or cannot complete writes a warning to the run log naming the Local Port, the destination, the SSH host and the host's own reason, whether or not Validate Target is on. The SSH host is named as the session identifies it, which for a session opened on another tunnel's Local Port is the far host (SSH-8). A Netcat block that addresses a tunnel's Local Port reports a refusal in its own results (NETCAT-8) and adds no tunnel warning |
| SSHTUN-7 | Validate Target (checkbox in the collapsed Advanced group, off by default): at open the session's server is asked to connect to the destination once, and Tunnel Open fails if the server refuses to forward or cannot reach the destination, waiting no longer than the session's connection timeout. The connection that proved the destination is kept and becomes the first connection of the tunnel's first client (a block connecting to the Local Port, or a Netcat block addressing it), so the destination sees no connection beyond those the test makes and a listener that accepts a single connection stays usable. If the destination closed that connection before first use without sending anything, the first client gets a fresh one. Otherwise the first client receives everything the destination sent on it since open, even if the destination has closed it since. Tunnel Close, closing the session and the end of the run also close a held connection no client used. Help text: `Connects to the target once when the tunnel opens and fails if the SSH host refuses or cannot reach it. That connection is handed to the first block that uses the tunnel.` |
| SSHTUN-8 | Tunnel messages. A failed Validate Target check fails Tunnel Open with `SSH tunnel to {host}:{port} failed: {ssh_host} refused to forward (administratively prohibited)`, `SSH tunnel to {host}:{port} failed: {ssh_host} could not connect ({reason})` or `SSH tunnel to {host}:{port} failed: {ssh_host} did not connect within {n} seconds` (singular "second" when {n} is 1). Any other refusal code reads `SSH tunnel to {host}:{port} failed: {ssh_host} refused the connection ({reason})`, and a session whose SSH connection is gone reads `SSH tunnel to {host}:{port} failed: the SSH connection to {ssh_host} is closed`. The per-connection warning is `Connection through SSH tunnel 127.0.0.1:{local_port} to {host}:{port} failed: ` followed by the same cause phrase, for example `bastion could not connect (Connection refused)`. A policy refusal reads administratively prohibited, the standard name for it, because OpenSSH's own text for it ("open failed") says nothing; a failed connect carries the host's own text, for example Connection refused or No route to host |
:::
