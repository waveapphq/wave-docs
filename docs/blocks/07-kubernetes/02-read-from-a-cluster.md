# Read from a cluster

::: basics
Four Blocks read from a Kubernetes cluster. K8s Get reads objects, K8s Events reads events, K8s Logs reads the log of a container, and K8s Top measures CPU and memory. Use them to check the state of your system during a Test.

::: details
Four Blocks read from a Kubernetes cluster:

| Block | What it reads | Its main output |
|---|---|---|
| K8s Get | Objects of any kind that the cluster serves, built-in or custom | Result |
| K8s Events | Events of a namespace, of the whole cluster or of one object | Result |
| K8s Logs | The log of one container in one pod | Logs |
| K8s Top | The CPU and memory use of pods or nodes | Usage |

Each Block needs the session of a [K8s Connect](01-connect-to-a-cluster.md) Block. Check what it returns with an [Assert](../02-controls/04-assert.md).

Each Block reads once. To wait for a state, such as a pod that is ready, put the Block in a [Wait Until](../02-controls/08-wait-until.md) or a [loop](../02-controls/05-loops.md). There you set how often it reads and when it gives up.

::: design
**REQ-3.3.5.3** Resource state verification

K8s Get reads any kind the cluster serves, built-in or custom, and returns structured state the Assert control verifies directly. The output format picks the shape the check needs: the parsed object or list for field-level assertions, the cluster's own printed table when the columns are what matters (which is also how a custom resource's operator-defined columns are asserted on), and JSON or YAML text when the response is stored or compared whole.
:::

## Read objects

::: basics
In K8s Get, choose a kind, such as Pod. Then read one object by its name, the objects that match a selector, or all of them. A selector picks objects by their labels or fields. You get data that you can check field by field.

::: details
**Choose the kind.** Pick a kind from the list, or set 'Resource Type' to 'Custom' and type one, such as the kind of a custom resource. [Kubernetes](index.md#pick-a-kind) tells which names work. You set no API version: the Block uses the version of the kind that the cluster prefers.

**Choose the objects.** 'Select by' has three modes, and you use one at a time:

| Select by | What it reads | When nothing is there |
|---|---|---|
| Name (the default) | One object | The Block fails. |
| Selector | The objects that match a label selector, such as `app=web`, a field selector, such as `status.phase=Running`, or both | An empty array, with 'Count' 0. |
| List | All objects of the kind | An empty array, with 'Count' 0. |

To check for an object that can be missing, use 'Selector' or 'List', and look at 'Count'.

**Choose the format.** 'Output Format' sets what 'Result' holds:

| Output Format | What 'Result' holds | Use it to |
|---|---|---|
| Map (with 'Name') or Array (with 'Selector' and 'List') | The object, or an array of the objects. This is the default. | Check single fields. |
| Table | The table that the cluster prints, with all its columns. A custom resource has the columns that its operator defined. | Check the columns. |
| JSON or YAML | The same objects as text. | Store or compare the whole answer. |

The outputs 'Names' and 'Count' are there in every format. You can give 'Names' to a [For Each](../02-controls/05-loops.md) loop.

These rules hold for the formats:

- **Table**: The columns keep the types that the cluster gives. When a cell does not fit the type of its column, the whole column becomes text. Some clusters cannot print a table for a kind. The Block then fails, and the message names the formats that work.
- **JSON and YAML**: WAVE writes the text itself, from the same objects that the data holds. So it is not the exact text that the cluster sent.
- **Every format**: Kubernetes keeps a record in each object of who last wrote each field. K8s Get and K8s Events leave it out, as `kubectl` does.

When the answer is not JSON or YAML, the Block fails and names the likely cause: a proxy or a gateway answered in place of the cluster.

For a pod, one read brings its phase, its readiness conditions, its node and its IP address.

::: design
**REQ-3.3.5.1** Pod status monitoring

K8s Get over the Pod kind returns the object as the cluster holds it, so phase, readiness conditions, node placement and pod IP arrive together in one result; every read adds the names and the count. Polled by the Wait Until control or by a loop, it implements status monitoring with the workflow in control of cadence and timeout.

**REQ-5.1.1** Kubernetes API

**Response Shapes**: A read asks for one of three wire shapes. The default is the JSON the API returns, parsed into structure. A read can instead ask the API server to print the objects as a table - the same server-side rendering that produces kubectl's columns - which means the server owns the column set and a custom resource's operator-defined columns arrive with no WAVE knowledge of that resource; the printed columns and rows become a WAVE table, keeping the column types the server declares and falling back to text for a column whose cells contradict it. A server that will not print a table for a kind says so, and that refusal is reported as exactly that, with the formats that do work named. The third shape is raw: the body is carried as received. Log text is handed on undecoded, because a log is not JSON. For the JSON and YAML formats of an object read, WAVE parses the body and writes the objects again as text. A body that should be JSON or YAML and is not is reported with its likely cause - a proxy or gateway answering instead of the cluster - rather than as an empty result. Writes carry the reverse contract: a manifest reaches the operation core as canonical JSON, parsed there and nowhere else, so the core needs no YAML reader of its own and stays vendorable unchanged.
:::

## Find out why a container restarted

::: basics
Read the pod with K8s Get before and after your check, and compare the number of restarts. Events and logs then tell you why the container stopped.

::: details
1. Read the pod with K8s Get. The status of each container holds its restart count and how it ended the last time.
2. Compare the count at the start and at the end of your check. A higher count shows a restart that you did not expect, or a container that crashes again and again.
3. Read the events of the same pod with K8s Events. They hold the reason that the cluster gave for the restart.
4. Read the log with K8s Logs and turn on 'Previous Instance'. It shows what the container printed before it stopped.

::: design
**REQ-3.3.5.2** Container restart detection

A pod read returns the container statuses, each carrying that container's restart count and its last terminated state, so asserting on the count across a scenario detects crash loops and unexpected restarts. K8s Events over the same pod names the reason the cluster gave for the restart, and K8s Logs with the previous-instance option reads what the container printed before it died.
:::

## Read events

::: basics
Events tell what the cluster did and what went wrong, such as an image that it could not pull. K8s Events returns the newest ones first. You can filter them.

::: details
K8s Events reads the events of a namespace, and returns the newest first. To read those of the whole cluster, turn on 'All namespaces' in the group 'Advanced'. These settings make the list shorter:

| Setting | What it does |
|---|---|
| Scope to object | Reads only the events about one object, and shows the next three settings. |
| Object Type, Object Kind | The kind of that object. You choose it [as in K8s Get](index.md#pick-a-kind). |
| Object Name | The name of that object. |
| Event Type | Keeps only the events of the type 'Warning' or 'Normal'. The default is 'Any'. |
| Event Reason | Keeps the events with this reason, such as `BackOff`. |
| Max Age (s) | Keeps the events that are not older than this, in seconds. |
| Max Events | The highest number of events to return. |

'Max Age (s)' and 'Max Events' are empty at first. K8s Events then returns every event that the cluster still has and that your other settings keep.

When the cluster does not serve the kind, the Block fails. It does not return an empty result, because that could look like a good one.

Each event has a reason that the cluster wrote, for example for a scheduling failure, an image that the cluster could not pull or a failed probe. Use the reason in your checks.

'Output Format' offers 'Array', 'Table', 'JSON' and 'YAML'. The default is 'Array', which gives an array of the events. The output 'Count' is the number of events.

::: design
**REQ-3.3.5.4** Event monitoring

K8s Events is a first-class block, not a list read over the Event kind. It reads events for a namespace, for the whole cluster, or about one named object, filters them by type, by reason and by age, caps how many come back, and returns them newest first. Scheduling failures, image pull errors and probe failures surface with the cluster's own reason string, which is what an assertion branches on.

'Event Type' is 'Any' by default, and can keep only 'Warning' or only 'Normal' events. 'Count' is the number of events that the Block returns. 'Max Age (s)' and 'Max Events' are empty by default, and the Block then sets no limit of its own.
:::

## Read logs

::: basics
K8s Logs reads the log of one container. Name the pod and the container. You can read only the last lines, or only the lines of the last seconds.

::: details
| Setting | What it does |
|---|---|
| Pod | The pod to read from. |
| Container | The container to read from. It is required and has no default, also when the pod has one container. |
| Previous Instance | Reads the log of the instance that ran before the last restart. The Block fails when the container never restarted. |
| Tail Lines | Reads only this many lines from the end. |
| Since (s) | Reads only the lines from this many seconds back until now. |
| Max Bytes | Reads no more than this many bytes. |
| Timestamps | Puts the time in front of each line. |
| Output Format | Sets the form of the log. 'String' is the default. |

'Tail Lines', 'Since (s)' and 'Max Bytes' are empty at first. K8s Logs then returns the whole log.

WAVE never chooses a container for you. This differs from `kubectl logs`, which takes a default one.

The choices of 'Output Format' follow 'Timestamps', so you turn 'Timestamps' on or off and cannot use an expression for it:

| Output Format | Timestamps | What you get |
|---|---|---|
| String | On or off | The text of the log, as the cluster returns it |
| Array | Off | An array with one entry for each line |
| Table | On | A table with the columns `TIME` and `MESSAGE` |

::: design
**REQ-3.3.2.1** Collect logs from pod containers

K8s Logs reads one container's log from one pod through the cluster's log subresource - container selection, a tail limit, a since window, a byte cap, optional per-line timestamps, and the previous-instance flag - into a variable for assertion, storage, or downstream parsing. The container is named on every read, including on a pod that declares only one, so every block in the family that addresses a container addresses it the same way. WAVE chooses no container on the author's behalf, which is a deliberate divergence from kubectl's own client-side choice of a default container.

'Previous Instance' fails the Block when the container never restarted. The columns of the format Table are `TIME` and `MESSAGE`. 'Tail Lines', 'Since (s)' and 'Max Bytes' are empty by default, and the Block then returns the whole log.
:::

## Measure CPU and memory

::: basics
K8s Top measures how much CPU and memory pods or nodes use. It measures all of them until you choose one by name or some by a selector.

::: details
K8s Top reads the metrics API of the cluster, as `kubectl top` does. 'Measure' sets what it measures:

| Measure | Columns of 'Usage' |
|---|---|
| Pods (the default) | `NAME`, `CPU` and `MEMORY`. With 'Include containers' on, there is a row for each container, and a column `CONTAINER`. |
| Nodes | `NAME`, `CPU` and `MEMORY`, then `CAPACITY CPU`, `CAPACITY MEMORY`, `ALLOCATABLE CPU` and `ALLOCATABLE MEMORY`. |

- **Which ones**: 'Select by' offers 'All', 'Name' and 'Selector'. The default is 'All'.
- **Units**: CPU is in cores and memory is in bytes, never a percentage. For a share, divide by the number that you need, such as the capacity of the node.
- **Pods**: The figure of a pod is the sum of its containers.
- **Nodes without a reading**: A node that the metrics API does not cover still has a row and counts in 'Count'. It shows its capacity and its allocatable amount, and its CPU and memory cells are [null](../../guide/06-variables/09-null.md).
- **No metrics API**: When the cluster does not serve this API, the Block fails, also with 'Record and continue'. The message names the missing API.

'Usage' is a table. To check one figure, read its cell.

::: design
**REQ-3.4.1.5** Kubernetes API operations

K8s Top reads CPU and memory usage from the cluster's aggregated metrics API, the separate API group a metrics component serves alongside the object API - the same source kubectl top reads. Figures come back in raw units, cores and bytes, never percentages, so the workflow picks its own denominator: a pod's figure is the sum over its containers, with an optional per-container breakdown, and a node row also carries that node's capacity and allocatable so a ratio can be computed where one is wanted. A node the cluster has but the metrics API does not cover is still a row of its own: its capacity and allocatable come from the node itself, it carries no cpu or memory reading, and it counts toward the returned count, so a gap in metrics coverage is visible instead of a node quietly missing from the answer. Targets are chosen the same three ways as elsewhere in the family: all of them, one by name, or a label selector, and all of them is the default, so a Top block measures everything until it is narrowed - what the equivalent kubectl command does with no arguments. A cluster that does not serve the metrics API is a configuration fact rather than a cluster answer, so Top fails the block whichever failure-handling setting it carries, and says which API is missing.

The column names of 'Usage' are in uppercase, such as `NAME`, `CPU` and `CAPACITY MEMORY`, and 'Measure' is 'Pods' by default.
:::

## Namespace, user and errors

::: basics
Each Block reads from the namespace of the session. Type another one to change that. When the cluster refuses a read, the Block fails, or it records the error and the Test goes on. You choose which.

::: details
The groups 'Advanced' and 'Failure Handling' hold the [settings that all Kubernetes Blocks share](index.md#shared-settings), and they are closed at first. For the Blocks that read, two of them do not always show:

| Setting | What it does | When you do not see it |
|---|---|---|
| Namespace | Reads from this namespace. When it is empty, the Block uses the namespace of the session. | While 'All namespaces' is on, and when K8s Top measures nodes |
| All namespaces | Reads from every namespace. | When you read one object by its name, when K8s Top measures nodes, and in K8s Logs |

When the cluster refuses a read, ['On error'](index.md#errors) decides what happens. With 'Record and continue', the Test goes on, the Block turns amber, and one `WARN` line in the Console tells what the cluster refused. The outputs 'Error' and 'Reason' tell it too. The output 'Success' is always there, so the same check works on each of these Blocks.

::: design
| ID | Decision |
|----|----------|
| K8SREAD-8 | The Advanced group holds the per-block overrides of the session's context defaults: a plain always-visible Namespace field, All namespaces where the block has one, and the impersonation rows Impersonate user and Impersonate groups. All namespaces sits above the Namespace field and hides it when ticked, because they are mutually exclusive. There is no API version override: the cluster's live discovery resolves a kind to the version that cluster prefers. All namespaces is offered only where it can apply, matching kubectl each time: it is absent in Get's Name mode and in Top's Name mode, because a named object is read from one namespace; absent whenever Top measures nodes, which are cluster-scoped; and absent from Logs entirely. Advanced opens collapsed; Connection and the block's own verb group open expanded, so the sheet opens on the rows an author has to fill in |
| K8SREAD-9 | A read block's own outputs are unconditional, and so is Success. Error and Reason are the one gate: they belong to Record and continue, the only setting under which a cluster refusal can reach them, so the default sheet is not carrying two rows that can never be filled. Names and Count ride on Get because the response always carries names when no column selection is happening, and feeding a following for-each block is the case that justifies them |
| K8SREAD-10 | Failure Handling renders as its own quiet group at the foot of every operational block: one On error row, Fail the block as default, Record and continue as the alternative. On Top it carries its own wording, because a cluster with no metrics API hard-fails in both modes. The group opens collapsed, like Advanced. Record and continue finishes the block amber, not green, and writes one WARN line naming what the cluster refused, so a recorded failure stays visible on the canvas and in the console without stopping the run |
| K8SREAD-12 | There are no reveal ticks. A control whose only job is to reveal the field beneath it does not exist: the field is always visible and optional, and its emptiness carries the meaning, exactly as an omitted kubectl flag does (GEN-7). Namespace is one plain optional row on every block in the family, empty meaning the namespace the session carries. A tick that genuinely changes behavior rather than merely revealing a row is untouched by this and stays |
| K8SREAD-14 | Error and Reason render only when On error is Record and continue; Success renders under both settings. The reason is mechanical rather than stylistic: a block's outputs are bound only after its call returns, so under Fail the block a cluster refusal unwinds past the binding and those two never receive a value at all, not even an empty one, leaving a variable bound to them holding whatever it held before or, inside a loop, a stale value from an earlier pass. Success is the deliberate exception, visible under both settings even though it shares the same mechanism and is only ever written true, so that one outcome check binds on every block whatever its setting; it is recorded as an exception on purpose so nobody later reads it as an oversight |
:::

::: design
## Design decisions

| ID | Decision |
|----|----------|
| K8SREAD-1 | Select by is an explicit three-way mode - Name, Selector, List - with no combinations. Name reads one object and fails when it is missing; Selector and List return a list that may legitimately be empty with Count 0. A name is never folded into the field selector: that would silently change the response type, change the required RBAC verb from get to list, change cardinality, and turn a missing object into a passing check |
| K8SREAD-2 | Resource Type is a Default / Custom selector sitting before Kind. Default renders Kind as a grouped searchable dropdown of the kinds a stock Kubernetes install serves; Custom replaces it with a plain string field. WAVE does not gate the value against a frozen list, because live discovery is the only authority that is right for custom resources and a list goes stale the moment an operator is installed; a kind the cluster does not serve fails the block on WAVE's own discovery message |
| K8SREAD-3 | Kind is singular. Kind is singular by definition in Kubernetes; the plural is the resource name, a different thing. List modes do not pluralize it |
| K8SREAD-4 | Kind short names render as inline muted secondary text to the right of the label on the same row, matching the one shipped precedent (the HTTP block's body_mode). Not a second line: rows stay single-height so the list does not double in height. Kinds without a short name render plain with no reserved gap |
| K8SREAD-5 | Kind picker groups are delimited by a tinted heading band spanning the list width. Groups are ordered Workloads, Networking, Config, Storage, Cluster; members are alphabetical within each group. A search field sits at the top of the list |
| K8SREAD-6 | Output Format is Map (default), Table, JSON, YAML, driving a single Result output whose type follows the format. JSON and YAML are strings, not parsed structures, so a workflow that only wants to store the response as an artifact can store it as it is. Map is the default because it is the most usable without a further parsing step |
| K8SREAD-7 | Table returns every column the cluster provides. There is no -o wide switch: wide is kubectl hiding lower-priority columns to fit a terminal, which is not a constraint a workflow has. This is a response-shape decision with no config-sheet surface |
| K8SREAD-11 | Events names the involved object's kind through the same Default / Custom pair and the same grouped searchable Kind picker as Get, under a selector labeled Object Type. What the value names differs and the copy says so: Get names a kind to read, while Events names the kind of the object an event is about. Both resolve it the same way - through the cluster's live discovery, which turns the singular, the plural or the short name into the canonical kind - and Events then puts that canonical kind into the involved-object field selector. A kind the cluster does not serve fails the block rather than answering with zero events, because a silent empty list would read as a passing check |
| K8SREAD-13 | There is no API version override. No row pins a kind to a chosen version: kubectl has no such flag (GEN-7), it disambiguates a kind through the resource argument itself, and the cluster's own live discovery resolves a kind to the group and version that cluster prefers, which is what keeps one workflow correct across clusters serving the same kind at different versions. |
| K8SREAD-15 | A format option is named after the type it yields. Where the mode changes the shape of Result, Output Format is two rows sharing one label, identical but for the first option's word, so exactly one of them renders and the label can never disagree with the type the output declares: on Get the first option reads Map for a read by name and Array in Selector and List modes. Events returns a list whatever the mode, so it carries a single row whose first option simply reads Array. Both rows store the same value, so nothing downstream changes. A single Map option that sometimes hands back an array is exactly the defect the rule prevents |
| K8SREAD-16 | K8s Logs offers a structured shape and not only text. Output Format sits under the Timestamps tick with String as the default, the text exactly as the cluster returns it. The second option follows the tick: Array, one entry per line, while Timestamps is off, and Table, the time and the message in separate columns, while it is on, because the cluster prefixes the timestamp itself and that prefix is the only thing a line can safely be split on. Offering Table in both states is rejected: with nothing to split on it would be an array wearing a table's clothes. Timestamps therefore decides which row renders, which is why it takes a literal and carries no expression toggle |
| K8SREAD-17 | K8s Top's Usage is a table rather than a list of maps. Its columns follow the measurement, which is data and not schema: pods give name, cpu and memory, plus a container column when the per-container breakdown is on; nodes give name, cpu, memory, capacity cpu, capacity memory, allocatable cpu and allocatable memory. Capacity and allocatable each carry a cpu and a memory figure while a table cell holds one scalar, so each becomes two columns; teaching cells to hold a map is declined, because it would change a shared core model and the variable editor would save such a cell back as text. The trade is stated rather than hidden: a table is for reading, so anything asserting on a single figure reads a cell |
| K8SREAD-18 | Every read that hands back objects strips Kubernetes' own field-management bookkeeping out of them, the way kubectl does by default, so a result carries the object's content and not the record of which controller last wrote each field. It is unconditional and has no control on the sheet: that bookkeeping is never what a test asserts on, and left in it would dominate the size of every stored result |
| K8SREAD-19 | Get's JSON and YAML are WAVE's own re-serialization of the parsed objects, not the bytes the cluster sent. The stripping above runs first, so the text and the structured result describe exactly the same objects and the two forms cannot disagree; asking for text is a choice of encoding, never a different read |
| K8SREAD-20 | Container is a required row on K8s Logs too, with no default and nothing to leave empty, and WAVE never picks a container itself the way kubectl logs does - reading the pod first, then taking the container a cluster author annotated as its default, or else the first one the pod declares. Leaving that client-side defaulting out means every block in the family that names a container names it the same way (K8SEXEC-9), which is worth more here than parity with kubectl's own client-side choice |
:::
