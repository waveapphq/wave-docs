# About Blocks

::: basics
A Block is one item on the canvas of a Test. Each Block has one job. For example, one Block sends an HTTP request, the next one checks the answer.

There are three kinds:

- **Plugins** do the work, such as running a script or reading a file.
- **Controls** decide what runs next, such as a choice, a loop or a wait.
- **[Functions](../guide/08-functions/index.md)** are Blocks that you build yourself from other Blocks.

::: details
Every item on the canvas is a Block, and there are three kinds:

- **[Plugins](#plugins)** do the work: they send requests, run commands, and read files and databases.
- **[Controls](#controls)** steer the flow: they choose a branch, repeat Blocks, wait, or run branches at the same time.
- **[Functions](../guide/08-functions/index.md)** are Blocks that you build yourself from other Blocks.

You find plugins and controls in the [Tools Palette](../guide/05-workbench/02-tools-palette.md). You set up every Block in the same [Block window](../guide/05-workbench/05-block-window.md).

::: design
A Block is one item on the canvas of a Test: a plugin, a control or a Function. A Function is a Block that a user builds from other Blocks.
:::

## Plugins

::: basics
Plugins come in seven groups: Network, Remote, Database, System, Kubernetes, Helm and Data. The Tools Palette shows the same groups, so look there for the Block that you need.

::: details
The Tools Palette shows the plugins in seven groups:

| Group | Plugin | What it does |
|---|---|---|
| Network | [HTTP](03-network/01-http.md) | Sends HTTP and HTTPS requests. |
| Network | [Ping](03-network/02-ping.md) | Checks if a host answers. |
| Network | [Netcat](03-network/03-netcat.md) | Checks if a port accepts a connection. |
| Remote | [SSH Session Open, Exec, Script and Close](04-remote/01-ssh-sessions.md) | Open an SSH session, run commands and scripts in it, and close it. |
| Remote | [SSH Tunnel Open and Close](04-remote/02-ssh-tunnels.md) | Start and stop the forwarding of a port. |
| Remote | [SFTP](04-remote/03-sftp.md) | Uploads, downloads and manages files over an open SSH session. |
| Remote | [Remote Execution](04-remote/04-remote-execution.md) | Runs the Blocks inside it on a remote host, through an SSH session. |
| Database | [SQL](05-databases/01-sql.md) | Works with SQL databases. |
| Database | [OpenSearch](05-databases/02-opensearch.md) | Reads data from an OpenSearch cluster. |
| System | [Shell Script and Shell Exec](06-system/01-shell-script-and-shell-exec.md) | Run a script, or one command line in the shell that you choose, on the WAVE host. |
| System | [Python](06-system/02-python.md) | Runs a Python script. |
| System | [File I/O](06-system/03-file-io.md) | Reads, writes, copies, moves, deletes and lists files. |
| System | [Log](06-system/04-log.md) | Writes a message to the run log. |
| Kubernetes | [K8s Connect](07-kubernetes/01-connect-to-a-cluster.md) | Signs in to a [cluster](07-kubernetes/index.md) for the other K8s Blocks. |
| Kubernetes | [K8s Get, Events, Logs and Top](07-kubernetes/02-read-from-a-cluster.md) | Read from the cluster. |
| Kubernetes | [K8s Apply, Delete, Scale and Rollout](07-kubernetes/03-change-a-cluster.md) | Change the cluster. |
| Kubernetes | [K8s Exec, Script and Copy](07-kubernetes/04-run-and-copy-in-pods.md) | Run commands and scripts in containers, and copy files. |
| Helm | [Helm Install, Upgrade, Rollback, Uninstall, Test and Status](08-helm.md) | Manage a release with the `helm` program that is installed where the Block runs, through the K8s session. |
| Data | [CSV](09-data/01-csv.md) | Turns CSV text into a table, and a table into CSV text. |
| Data | [Excel](09-data/02-excel.md) | Reads a table from an Excel file, or writes one to it. |
| Data | [XML](09-data/04-xml.md) | Takes values out of XML. |
| Data | [JSON](09-data/03-json.md) | Takes values out of JSON. |

The Kubernetes, Helm and SSH Blocks offer only what `kubectl`, `helm` and `ssh` offer, under the same names and with the same defaults. Where a Block can be stricter than the tool, you turn that on yourself.

::: design
Plugins organize into seven categories matching frontend palette grouping and backend metadata.

**System Plugins**
- Shell Script / Shell Exec (a script, or one command line in a chosen shell, on the WAVE host)
- Python script execution
- File I/O operations
- Logging

**Network Plugins**
- HTTP/HTTPS client
- Ping connectivity checks
- Netcat port connectivity

**Remote Plugins**
- SSH Session Open/Exec/Script/Close (persistent session lifecycle with remote scripting)
- SSH Tunnel Open/Close (port forwarding lifecycle)
- SFTP file transfer (upload, download and file operations over an open SSH session)
- Remote Execution (runs the Blocks placed in its body on an execution host reached through an SSH session)

**Database Plugins**
- SQL database operations
- OpenSearch operations

**Kubernetes Plugins**
- K8s Connect (cluster context: authentication, verification, run-token acquisition)
- K8s Get / K8s Events / K8s Logs / K8s Top (kind-agnostic read verbs)
- K8s Apply / K8s Delete / K8s Scale / K8s Rollout (kind-agnostic write verbs)
- K8s Exec / K8s Script / K8s Copy (command, script and file transfer in containers)

**Helm Plugins**
- Helm Install / Helm Upgrade / Helm Rollback / Helm Uninstall / Helm Test / Helm Status (release lifecycle through the machine's own helm, riding the K8s Session)

**Data Plugins**
- CSV parsing
- Excel parsing
- XML parsing
- JSON parsing

File I/O reads, writes, copies, moves, deletes and lists files. OpenSearch only reads from its cluster. CSV turns text into a table and back, and Excel reads and writes a table in a file. XML and JSON take values out of a document.
:::

## Controls

::: basics
Controls come in five groups: Conditionals, Loops, Flow, Timing and Misc. Use them to choose a path, repeat Blocks, handle an error or wait.

::: details
The Tools Palette shows the controls in five groups:

| Group | Control | What it does |
|---|---|---|
| Conditionals | [If / Else](02-controls/02-if-else.md) | Picks one branch, and the Test goes on there. |
| Conditionals | [Switch](02-controls/03-switch.md) | Runs the cases that are true, and then goes on from one place. |
| Conditionals | [Assert](02-controls/04-assert.md) | Checks that values are what you expect. |
| Loops | [For Loop, For Each and While Loop](02-controls/05-loops.md) | Repeat the same Blocks. |
| Loops | [Break and Continue](02-controls/05-loops.md#break-and-continue) | End a loop early, or skip to its next iteration. |
| Flow | [Parallel](02-controls/07-parallel.md) | Runs branches at the same time. |
| Flow | [Try / Catch](02-controls/06-try-catch.md) | Lets the Test go on after an error. |
| Flow | [Halt](02-controls/10-halt.md) | Stops the run on purpose. |
| Flow | [Variable Setter](02-controls/11-variable-setter.md), 'Var Setter' in the palette | Gives values to variables. |
| Timing | [Delay](02-controls/09-delay.md) | Waits for a set time. |
| Timing | [Wait Until](02-controls/08-wait-until.md) | Waits until a condition is true. |
| Misc | [Note](02-controls/12-note.md) | Holds a text on the canvas. It does nothing in a run. |

::: design
The palette shows the controls in five groups. Conditionals has If / Else, Switch and Assert. Loops has For Loop, For Each, While Loop, Break and Continue. Flow has Parallel, Try / Catch, Halt and Var Setter, which is the Variable Setter. Timing has Delay and Wait Until, and Misc has Note.
:::

## Set up a control

::: basics
A control has fields like any other Block. Some controls also have rows or cards in their window, such as one card for each branch of an If / Else.

One 'Save' keeps all of them. WAVE does not save a control that the run would refuse, and it tells you why.

::: details
A control has fields like every other Block, and 'Save' and its messages work the same way as in every [Block window](../guide/05-workbench/05-block-window.md#save-and-errors). Some controls also have rows or cards:

| Control | What you add in its window |
|---|---|
| If / Else | A card for each branch, with its [conditions](02-controls/01-conditions.md) |
| Switch | A card for each case, with its conditions |
| Assert, While Loop, Wait Until | Conditions |
| Parallel | A card for each branch |
| Variable Setter | A row for each variable that you set |

The windows of these controls open wider than the others, so that a row fits on one line.

A value in a row or a card works like the value of any other field. It has the same expand button and the same '{x}' button. These parts work differently:

- **Names**: The name of a branch, a case or a lane is plain text. It takes no expression and no template.
- **Options**: 'Branching Mode', 'Wait Mode', 'Join Mode' and 'Fail Current Scope' are at the bottom of the window of an Assert, a Wait Until or a Parallel. Each has a value from the start and takes no expression.
- **Target Loop**: Break and Continue have a list of the loops around them, and you pick one.

One 'Save' keeps every field, row and card. WAVE stores only what you set. It refuses to save what the run would refuse, with the same message that the run would show.

An open window follows the canvas. When you rename or delete a variable on the canvas, the rows in the open window change too.

::: design
A control Block opens the one Block window (REQ-3.1.1.5) and keeps, edits, checks and runs its fields through the same shared code a plugin or Function Block uses. What a control adds is structure the plain rows table cannot hold - condition rows joined by AND / OR and nested in groups, If/Else branch cards and Switch case cards, Parallel lane cards, the Variable Setter's rows - and that structure keeps the look that [Conditions](02-controls/01-conditions.md) and each control's own page describe: badges, labels, Break switches, AND / OR pills, group frames, and the add, move and delete buttons. Every value box inside it is the one value field, with the same expand and {x} columns as a row of the table (FIELD-14).

**Names and choices**: Branch labels, case names and lane names name a path; they are not values, so they are plain text boxes with no {x}, no Template and no expand. The option choices of Assert, Wait Until and Parallel - Branching Mode, Wait Mode, Join Mode and Fail Current Scope - keep their option section at the bottom of the window, hold a value from the moment the Block is created (FIELD-8) and take no {x}. Break and Continue keep their Target Loop select of the enclosing loops (REQ-3.5.1.2, REQ-3.5.1.3).

**One path**: A control's fields are stored where every Block field is stored, with the same expression and template marks and the same element-type record. One Save writes them and stores only what the user set, one change check decides whether the window holds unsaved edits, and one save check refuses what the run would refuse, with the run's own messages (REQ-3.5.0.3). While a window is open it follows the canvas: a variable renamed or deleted on the canvas reaches the open window's condition rows and Setter rows, as it reaches a plugin's fields.

**Window width**: The windows of If/Else, Switch, Assert, While, Wait Until, the Variable Setter and Parallel open 880 pixels wide, so a condition row, a Setter row or a lane row fits on one line with its value whole. The CSV Parser and Excel windows keep the standard width: their filter row has no variable box and no type pill, so it fits there (FIELD-16).
:::

## When the lanes of a Block change

::: basics
A lane is a way out of a Block. Some settings add or remove a lane. When a lane goes away, its connection goes away with it.

::: details
A change that keeps a lane keeps its connection. A change that removes a lane also removes its connection:

- **A branch, a case or a lane that you delete**: Its connection goes away with it.
- **A path of a Try / Catch that you turn off**: The lane goes away, and 'Save' removes its connection.

Two controls get other lanes when you change their mode. See [Assert](02-controls/04-assert.md#choose-one-lane-or-two) and [Wait Until](02-controls/08-wait-until.md#lanes-on-the-canvas).

::: design
**Handles that change**: A switch of an Assert's Branching Mode or a Wait Until's Wait Mode keeps the Block's main connection: Assert's pass connection and Wait Until's exit, `then` (WAIT-13). Assert Split to Single moves the pass connection to the single output and removes the fail connection; Single to Split moves the single output's connection to pass. Wait Until Retry to Watch removes the retry lane's connection; Watch to Retry keeps the exit's. When the switch would remove a connection, Save asks first in the `Remove links?` dialog (Switching modes in [Wait Until](02-controls/08-wait-until.md), under REQ-3.5.4.3). Turning a Try/Catch path off removes that one handle, and Save removes the connection it carried. Deleting a branch, a case or a lane removes its connection with it. A change that keeps a handle keeps its connection.
:::

::: design
## Design decisions

| ID | Decision |
|----|----------|
| GEN-7 | K8s, Helm and SSH Blocks offer only the controls the real tool has (kubectl, helm, ssh), under the tool's own names and with the tool's own defaults. Behavior stricter than the tool's is opt-in, never the default |
:::
