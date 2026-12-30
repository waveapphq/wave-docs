# Remote Execution

::: basics
Remote Execution holds other Blocks and runs them on a remote host, which WAVE reaches through an SSH session. A Block that cannot run there runs on the WAVE host, the machine that WAVE runs on.

Use it to check a system as the remote host sees it. For example, check that a port answers from inside a network that WAVE cannot reach directly.

::: details
Remote Execution is a Block that holds other Blocks, its body. Those that can work on another machine run on a remote host. WAVE reaches that host through an [SSH session](01-ssh-sessions.md) or a chain of sessions. All Blocks outside the body run on the WAVE host, the machine that WAVE runs on.

Use it when a check must start from a certain host. A Ping or a port check with Netcat then tests the network from there.

You use the same Blocks in both places. A Ping on the main line of a Test runs on the WAVE host. The same Ping inside a Remote Execution runs on the remote host.

::: basics details
```mermaid
flowchart TD
  accTitle: Where the Blocks of a Remote Execution run
  subgraph W[WAVE host]
    A[SSH Session Open] --> R[Remote Execution]
    R --> T[Block after it]
  end
  subgraph H[Remote host]
    B[Blocks of the body] --> S[(System that this host can reach)]
  end
  R ==>|SSH session| B
```

::: design
**REQ-3.4.1.3** SSH remote execution

Remote Execution is a container element that runs an inner sub-flow of blocks on a remote host reached over an SSH chain, making network and system validations act "from" that host rather than from the WAVE backend. It generalizes single-host operation into location-transparent operation: a plugin author writes one implementation, and the same implementation runs either on the WAVE backend or, when wrapped in a Remote Execution container, on the chosen host. This is the mechanism by which host-anchored network validations - port reachability and ping - execute at the correct vantage point in a distributed topology, where the observation must originate on a node that WAVE cannot reach directly but an SSH chain can.
:::

## Set up a Remote Execution

::: basics
1. Open a session to the remote host with [SSH Session Open](01-ssh-sessions.md).
2. Add a Remote Execution after it, and set its 'Session ID' to the Session ID of that session.
3. Connect the Blocks for the remote host to the lane `body`.
4. Connect the Block that comes afterwards to the lane `then`.

A badge on each Block in the body shows where it runs: `R` for the remote host, `L` for the WAVE host.

::: details
You find the Block at the end of the 'Remote' category of the Tools Palette. It has one setting and one output:

| Field | Kind | What it holds |
|---|---|---|
| Session ID | Setting, required | The Session ID of an open SSH session. It comes from SSH Session Open. It can be the last session of a [chain](01-ssh-sessions.md#go-through-a-jump-host). |
| Remote Session ID | Output | An ID that names the work of this Block on the remote host. You can read it after the body is done. No other Block needs it, and it is not a Session ID. |

When 'Session ID' is empty, you cannot save. The field shows `Session ID is required`.

The Remote Execution itself has no timeout. Set a timeout on the Blocks in the body instead. There is no setting for the Python interpreter either. WAVE checks [the one on the remote host](#what-the-remote-host-needs) when the Test runs.

### The two lanes

Like a loop, the Block has two lanes:

- `body` leads to the Blocks inside.
- `then` leads to the Block that runs after the body is done.

### Where each Block runs

WAVE decides for each Block in the body where it runs. A badge on the Block shows the place:

- `R`: The Block runs on the remote host. These are [HTTP](../03-network/01-http.md), [Ping](../03-network/02-ping.md), [Netcat](../03-network/03-netcat.md), [SQL](../05-databases/01-sql.md), [OpenSearch](../05-databases/02-opensearch.md), [Python](../06-system/02-python.md) and [File I/O](../06-system/03-file-io.md). All [Kubernetes](../07-kubernetes/index.md) and [Helm](../08-helm.md) Blocks run there too.
- `L`: The Block runs on the WAVE host. These are all other Blocks, with the Functions and the controls, such as a [loop](../02-controls/05-loops.md) or a [Parallel](../02-controls/07-parallel.md).

Shell Script and Shell Exec show `L`. To run a command on the remote host, use [SSH Session Exec](01-ssh-sessions.md#run-a-command).

The Blocks inside a control or a Function follow the same rule, at every depth. So a Block in a loop in the body can run on the remote host, while the loop itself runs on the WAVE host. When you open a Function from the body on the canvas, its Blocks show the badges too.

Branches of a Parallel in the body work on the remote host at the same time.

### One Remote Execution inside another

An inner Remote Execution has its own 'Session ID', so it can use another remote host. The `R` Blocks in its body run on that host. When its body ends, its work on that host ends too.

### Run only a part of the body

You can [run a part of a Test](../../guide/09-run-and-debug/06-run-one-block.md) that starts in the body. Use 'Run Current' or 'Run from Here' on a Block there, or open a Function from the body and use 'Run Scope'. The part runs as it does in a full run, and uses the session of the innermost Remote Execution around it.

Open that session first. When it is closed or not connected, the Blocks with the badge `L` run as usual until the run reaches a Block with the badge `R`. The run fails there and tells you why. A part with no `R` Block needs no session.

A Block with the badge `R` never runs on the WAVE host instead.

::: design
**REQ-3.4.1.3**

**Container Model and Body Semantics**: The element is a container in the visual builder, presented like the loop controls: an ingress, a body path whose sub-flow runs on the remote host, and a continuation path taken after the sub-flow completes. Each block in the body is routed by whether it can run remotely: remotable blocks execute on the remote host, while blocks that are not remotable execute on the WAVE backend, and every body block carries a locus indicator showing where it runs. Blocks outside the container always execute on the WAVE backend. The routing reaches every depth of the body: a block inside a control in the body (a loop, a branch, a Parallel lane, a Try/Catch path, a Wait Until) or inside a Function Block in the body is routed the same way, while the controls and the Function boundary themselves run on the WAVE backend. Every remotable block in the body runs through the one worker the container opened for its Execution Host, and Parallel lanes in the body run on that worker at the same time. A Remote Execution placed inside another's body is a container of its own: it opens its own worker on its own Execution Host, the remotable blocks in its body run there, and it closes that worker when its body ends. The container carries a single required input, the Session ID of an open SSH session (produced by SSH Session Open, optionally the tail of a multi-hop chain), and a single output, a Remote Session identifier that references the remote execution context for the duration of the run. The container has no execution timeout of its own (each body block owns its timeout) and no interpreter selection input (interpreter compatibility is verified on the host at run time). A run that starts inside a body on its own - Run Current or Run from Here on a block or a control in the body, or Run Scope of a Function whose instance sits in the body, at any depth - runs the way the full run does: it uses the Execution Host session of the innermost Remote Execution whose body holds its starting point and routes every remotable block through a worker on that remote host. That worker opens when the run first reaches a block that runs on the remote host and stays open until the run ends, so a run that reaches no such block needs no session and opens no worker. When that session is closed or not connected, the blocks before the first block that runs on the remote host run as usual and the run fails at that block with that reason, so a block marked as running on the remote host never runs on the WAVE backend. A body that never starts, because the worker never opens, paints skipped, like any lane a container did not run.

The Remote Session ID output gets its value when the body is done. No block takes it as an input, and it is not the Session ID of an SSH session.

The blocks that can run on a remote host are HTTP, Ping, Netcat, SQL, OpenSearch, Python, File I/O and every Kubernetes and Helm block.
:::

## What the remote host needs

::: basics
The remote host needs Python 3.10 or newer, with its `ssl` module. A Helm Block also needs `helm` there. You install nothing from WAVE there. WAVE brings what it needs and removes it at the end.

::: details
The remote host needs Python 3.10 or newer, with its `ssl` module, under the name `python3`. A Block that needs special rights for its work needs them there too. A Helm Block also needs the `helm` program there.

Before WAVE sends anything, it checks the Python version, the `ssl` module, the CPU and the C library of the host. When the Python does not fit, the Remote Execution fails before any Block in the body runs:

| Message | What is wrong |
|---|---|
| `Remote Execution: no compatible Python interpreter on the host` | The host has no `python3` that runs. |
| `Remote interpreter 'python3' is Python {version}; Remote Execution needs Python 3.10 or newer` | The Python is too old. |
| `Remote interpreter 'python3' has no ssl module; Remote Execution needs Python with ssl` | The Python has no `ssl` module. |

When the host passes the check, this happens:

1. WAVE sends its files over the SSH session that is already open.
2. The Python of the host runs them, and WAVE collects the results.
3. At the end, WAVE removes the files. It installs nothing, and nothing from WAVE stays on the host.

The files are in the temp folder of the host. When programs cannot run from that folder, WAVE uses a hidden folder in the home folder of the SSH user, and removes that too.

Some Blocks bring more with them:

- **A Block with a compiled driver, such as [SQL](../05-databases/01-sql.md) for some databases**: WAVE sends the build of the driver that fits the Python, the CPU and the C library of the host.
- **HTTP and Kubernetes Blocks**: WAVE sends an encryption library that fits the host, so a large transfer is as fast as on the WAVE host. When no build fits or loads, these Blocks still work and send the same data.

The host can have a copy of the same driver or library. The Block then uses the one from WAVE.

::: details design
```mermaid
flowchart TD
  accTitle: How a Remote Execution runs
  A([The run reaches the Remote Execution]) --> B{Is the session open, and does the host have a compatible Python with ssl?}
  B -->|no| C([The Block fails, and its body shows as skipped])
  B -->|yes| D[WAVE sends its files to the remote host]
  D --> E{Can the next Block in the body run there?}
  E -->|yes| F[It runs on the remote host]
  E -->|no| G[It runs on the WAVE host]
  F --> H{Is the body done?}
  G --> H
  H -->|no| E
  H -->|yes| I[WAVE removes its files]
  I --> J([The Test goes on at the lane then])
```

::: design
**REQ-3.4.1.3**

**Agentless Execution**: Remote Execution is agentless. The only standing requirement on a target host is a compatible Python interpreter that includes its ssl module (plus elevated capability where an operation inherently needs it). The host check that runs before anything is sent reads the interpreter's version, the host's CPU and C library with its version, and whether the ssl module is present; a host whose interpreter has no ssl module fails the Remote Execution block there, before any body block runs, with `Remote interpreter '<interpreter>' has no ssl module; Remote Execution needs Python with ssl`. The framework packages the body's execution logic and its pure-Python dependencies as source in a self-contained bundle, transfers it over the SSH session's existing connection, runs it under the host's own interpreter, collects structured results, and removes the bundle - leaving nothing WAVE-authored on the host. Where a block needs a driver that exists only compiled, the run carries the prebuilt build that fits the host's Python, CPU and libc into the same scratch directory and removes it with the rest; nothing is ever installed on the host. HTTP Client and Kubernetes blocks get the same treatment for speed: before the first request of such a block, the run carries the `cryptography` build that fits the host, with the `cffi` build it needs, once per worker, so the bulk encryption of their HTTPS traffic runs on compiled ciphers and a large transfer runs as fast as it does on WAVE (REQ-3.4.1.4, REQ-5.1.1). The carried builds come first on the worker's import path, ahead of any copy the host may hold. A host where no carried build fits, or where it fails to load, runs those blocks on the pure-Python ciphers with the same bytes on the wire; nothing is refused and nothing is logged. The scratch directory sits in the host's temp folder; when that folder is mounted so that programs cannot run from it, the worker uses a hidden folder in the SSH user's home folder instead, which it also removes when it exits. Because the bundle must run under an unmodified host interpreter, the remotable execution path is decoupled from the validation framework's data-modeling layer, exchanging plain structured data in and out.

The interpreter is `python3` on the host, and it must be Python 3.10 or newer. A host without a `python3` that runs fails the block with `Remote Execution: no compatible Python interpreter on the host`. An older one fails it with `Remote interpreter 'python3' is Python {version}; Remote Execution needs Python 3.10 or newer`. A Helm block also needs the `helm` program on the host.
:::

## When a Block or a run stops

::: basics
When you stop the run, WAVE also stops the work on the remote host. No program and no file from WAVE stays there.

::: details
WAVE can stop a Block on the remote host in the middle of its work.

It ends all work of the Remote Execution within a short time in these cases:

- You stop the run.
- The SSH session closes.
- The body ends.

It ends only the Block that it cuts off, with every program that this Block started, in these cases:

- A time limit of a [Parallel](../02-controls/07-parallel.md) or of one of its branches runs out.
- A Parallel ends with its first branch.
- A [Wait Until](../02-controls/08-wait-until.md) reaches its timeout.

The other Blocks on the remote host then go on, and later Blocks in the body still run there. WAVE does not wait for a Block that it cut off, and never uses its result.

::: design
**REQ-3.4.1.3**

**Stopping Work on the Host**: A block owns every process it starts, on the WAVE backend and on an execution host alike, and the worker running the bundle is what holds that ownership on the remote host. The worker keeps nothing in memory between requests: it runs every request in a process of its own on the remote host, in a process group of its own, so the network calls a request makes and every program it starts belong to that one group. Each request carries an identifier and its answer carries the same identifier, so the worker serves several requests at once and the framework matches every answer to the request that asked for it. The worker keeps listening on the session while it works, so it can be reached in the middle of an operation rather than only between operations. When the framework cuts off one remotable block before it answers (a Parallel lane or section time limit, a Parallel that finishes with its first lane, a Wait Until timeout), it cancels that one request: the worker ends that request's process group, writes no answer for it, and keeps serving every other request, so the remotable blocks that follow in the same body still run on the remote host. The framework never waits for or uses the answer of a canceled request. A stop request carried over the session, the session closing under the worker, and the body ending all end the process group of every request the worker is serving and then the worker itself within a short grace. A stopped run therefore leaves the remote host as it was found, with nothing WAVE-authored still running and nothing WAVE-authored left on disk.
:::

## Environment, results and errors

::: basics
A Block that runs on the remote host uses the network and the files of that host. Its results and log lines show in the run like those of any other Block. When its failure stops the body, the message of the Remote Execution names the host.

::: details
### What the Blocks use

| Part | What a Block on the remote host uses |
|---|---|
| Network | The network and the interfaces of the remote host. |
| Proxy | The proxy settings of the remote host, for HTTP and Helm. The Kubernetes Blocks and OpenSearch [connect directly](../../guide/14-settings/04-proxy.md#what-uses-the-proxy). |
| Files | A path, such as that of a client certificate, names a file on the remote host. Paths with `testdata://` or `artifact://` work there only in [a few settings](../../guide/11-results/04-test-data.md#use-a-file-in-a-block). |
| Trusted certificates | WAVE's built-in list and the Additional Certificates of WAVE. When you chose the store of the WAVE host in [Settings](../../guide/14-settings/03-certificates.md#blocks-on-a-remote-host), the remote host uses its own store and the Additional Certificates. |

Each SSH session of the chain has its own login and its own [host key check](01-ssh-sessions.md#check-the-host-key).

### Results

Results, outputs and log lines of the Blocks in the body show in the run as they do for a Block on the WAVE host. Secret values stay masked in the log, the Console and the reports.

### Errors

When a Block fails on the remote host and the failure stops the body, the Remote Execution fails too. Its message names the host: `Remote Execution failed on host '{host}': {cause}`. A [Try / Catch](../02-controls/06-try-catch.md) in the body can catch the failure first.

The Remote Execution itself fails when its session is missing or closed, or when the [Python of the host](#what-the-remote-host-needs) does not fit. Then no Block in the body runs, and all of them show as skipped.

::: design
**REQ-3.4.1.3**

**Runtime Fidelity and Observability**: Running on the host, rather than merely tunneling egress to it, gives validations the host's own environment - its client certificates, its proxy configuration, its network stack and interfaces, and true end-client fidelity. Certificate trust follows WAVE's rule there too: WAVE's built-in list and the Additional Certificates travel with the run, and when Settings chooses the WAVE host's store, the remote host uses its own store plus the Additional Certificates (REQ-4.5.16). The SSH chain that carries the worker checks host keys and authenticates on every hop only as REQ-4.5.14 and REQ-4.5.15 state. Results, output bindings, and logs from body blocks surface in the run exactly as they would for local execution, and secret values remain masked across the remote boundary in logs, console, and reports. A missing or closed session, an incompatible interpreter, or a failure inside the remote sub-flow surfaces as a clear, host-attributed error.

A file path in a block on the remote host names a file on that host. Paths with `testdata://` and `artifact://` work there only in the settings whose file WAVE reads and sends along.

When a block that runs on the remote host fails and stops the body, the container fails with `Remote Execution failed on host '{host}': {cause}`.
:::

::: design
## Design decisions

| ID | Decision |
|----|----------|
| REMEX-1 | Remote Execution is a container block rendered like the For Loop: an input handle, a cyan `body` handle whose sub-flow hangs below, and a `then` handle for the continuation. The body is mixed: each block in it runs on the remote host when it can run there, and on WAVE otherwise. It reuses the container/body-handle infrastructure, not a bespoke block |
| REMEX-2 | Remote Execution is filed in the palette Remote section (8th, after SFTP) with the `ServerCog` icon; the section color stays cyan |
| REMEX-3 | Config carries exactly one input, Session ID (required - an open SSH session bound from an SSH Session Open Session ID output), and one output, Remote Session ID. There is no Inputs, Interpreter, or Timeout parameter: interpreter compatibility is validated on the host at run time, and each body block owns its own timeout |
| REMEX-4 | The body executes on the Execution Host session via an agentless pushed pure-Python bundle worker (nothing WAVE-authored persists on the host); each body block's output binds as usual and its logs replay into the run with secret masking. A missing Session ID disables Save with the inline reason "Session ID is required" |
| REMEX-5 | Body routing reaches every depth: a remotable block inside a control in the body, or inside a Function Block in the body, runs on the Execution Host through the body's worker and carries the R badge (on the drilled Function body canvas too); the controls themselves run on WAVE. Parallel lanes in the body run on that one worker at the same time, and a lane the section cuts off cancels only its own request there, so the remotable blocks after it still run on the Execution Host |
| REMEX-6 | A Remote Execution inside another Remote Execution's body opens its own worker on its own Execution Host; the remotable blocks in its body run there, and its worker closes when its body ends |
| REMICON-1 | The six SSH plugins and Remote Execution each get a cyan lucide glyph (Set A): Session Open=`log-in`, Session Exec=`terminal`, Session Script=`file-terminal`, Session Close=`log-out`, Tunnel Open=`cable`, Tunnel Close=`unplug`, Remote Execution=`server-cog`. A glyph follows the role rather than the family (SHRUN-19), so Session Exec shares `terminal` with Shell Exec and K8s Exec, and Session Script shares `file-terminal` with Shell Script and K8s Script. Category color stays cyan, and SFTP, which keeps its own glyph, carries the same cyan Remote color as the rest of the section (SFTP-10); palette order is Open, Exec, Script, Close, Tunnel Open, Tunnel Close, SFTP, Remote Execution |
:::
