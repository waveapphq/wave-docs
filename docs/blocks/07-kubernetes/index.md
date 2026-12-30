# Kubernetes

::: basics
The Kubernetes Blocks let a Test work with a Kubernetes cluster. They read objects, change them, and run commands in containers.

For example, change a setting, restart a Deployment, and check that your product still works.

::: details
The Kubernetes Blocks work like the command line tool `kubectl`. There is one Block for each action, such as K8s Get or K8s Delete, and you say which kind of object it works on. So the same Blocks work with Pods, ConfigMaps, StatefulSets, Jobs, Ingresses and custom resources.

With them, a Test can read the state of a cluster, change its configuration, manage workloads such as Deployments, run commands inside containers and check the results.

The Blocks need no other tools. You install no `kubectl` and no cloud command line tool, and you put no kubeconfig file on the WAVE host.

You find the Blocks in the category 'Kubernetes' of the [Tools Palette](../../guide/05-workbench/02-tools-palette.md).

::: design
**REQ-3.4.1.5** Kubernetes API operations

WAVE's Kubernetes support is a family of blocks in the Kubernetes palette category modeled on kubectl's verbs rather than on resource types: one block per verb, and every verb kind-agnostic. The author picks the verb, then names the kind, so StatefulSets, Jobs, Ingresses and custom resources are served by the same blocks as Pods and ConfigMaps, and no generic escape-hatch block is needed. Together they let a test read cluster state, change cluster configuration, manage and observe workloads, run commands inside containers, and verify outcomes - the "change config, restart, verify behavior" loop of Kubernetes-deployed products - without any host tooling: no kubectl, no kubeconfig files on the server, no cloud CLIs. Each block versions independently, mirroring the SSH plugin family.
:::

## The Blocks

::: basics
Start with K8s Connect. Then pick the Block for the action: read, change, run a command or copy files.

::: details
| Block | What it does | Its own outputs |
|---|---|---|
| K8s Connect | Connects to a cluster and gives the session. | K8s Session, Cluster Version |
| K8s Get | Reads objects of any kind: one by its name, those that match a selector, or all of them. A selector picks objects by their labels or fields. | Result, Names, Count |
| K8s Events | Reads the events of a namespace, of the whole cluster or of one object. | Result, Count |
| K8s Logs | Reads the log of one container in one pod. | Logs |
| K8s Top | Measures the CPU and memory that pods or nodes use. | Usage, Count |
| K8s Apply | Creates or updates objects, from a manifest or a short form. | Summary, Result, Names, Count |
| K8s Delete | Removes objects by name or by selector. | Summary, Names, Count |
| K8s Scale | Sets the number of replicas, which are the copies of a pod that a workload runs. | Summary |
| K8s Rollout | Restarts a workload, tells the state of its rollout, or rolls it back. A rollout replaces the pods of a workload step by step. | Summary, and Status for the operation 'Status' |
| K8s Exec | Runs one command in a container. | Stdout, Stderr, Exit Code |
| K8s Script | Runs a script in a container. | Stdout, Stderr, Exit Code |
| K8s Copy | Copies files and folders between a pod and the WAVE host. | Summary |

These pages tell more about each group of Blocks:

- [Connect to a cluster](01-connect-to-a-cluster.md): K8s Connect.
- [Read from a cluster](02-read-from-a-cluster.md): K8s Get, K8s Events, K8s Logs and K8s Top.
- [Change a cluster](03-change-a-cluster.md): K8s Apply, K8s Delete, K8s Scale and K8s Rollout.
- [Run commands and copy files in pods](04-run-and-copy-in-pods.md): K8s Exec, K8s Script and K8s Copy.

The [Helm](../08-helm.md) Blocks use the same session and have the same setting 'On error'. There, the setting covers [more kinds of errors](../08-helm.md#time-limits-and-errors).

::: design
**REQ-3.4.1.5**

| Block | What it does | Notable outputs |
|-------|--------------|-----------------|
| K8s Connect | Establishes the cluster context | K8s Session (secret, kubeconfig-shaped), Cluster Version |
| K8s Get | Reads any kind: one object by name, a filtered set by selector, or the whole list | Result, Names, Count |
| K8s Events | Lists events for a namespace, the whole cluster, or one named object | Result, Count |
| K8s Logs | Reads one container's log from one pod | Logs |
| K8s Top | Reads pod or node CPU and memory usage from the metrics API | Usage, Count |
| K8s Apply | Creates or updates objects from a manifest or from a per-kind form | Summary, Result, Names, Count |
| K8s Delete | Removes objects by name or by selector | Summary, Names, Count |
| K8s Scale | Sets the replica count of any scalable kind | Summary |
| K8s Rollout | Restarts a workload, reports the state of its rollout, or rolls it back to an earlier revision | Summary, Status (Status operation only) |
| K8s Exec | Runs one command in a running container | stdout, stderr, exit code |
| K8s Script | Runs a script through an interpreter in a container | stdout, stderr, exit code |
| K8s Copy | Copies files and directories between a pod and the WAVE host, in either direction | Summary |

Every operational block - every block except Connect - shares three outputs on top of its own: Success, Error, and Reason. Error carries the exact human message, Reason carries the cluster's stable machine enum (NotFound, AlreadyExists, Forbidden, Conflict and the rest), so a workflow branches on Reason and never matches on error text. Every operational block also shares the session input, the request timeout, the namespace override, impersonation, and the failure-handling control. The Helm blocks - Helm Install, Helm Upgrade, Helm Rollback, Helm Uninstall, Helm Test and Helm Status - share this family's session, core outputs and Failure Handling control, and are described in [Helm](../08-helm.md).
:::

## Connect to a cluster

::: basics
K8s Connect takes the address of the cluster and your credentials. It gives you a session, which every other Kubernetes Block needs.

::: details
[K8s Connect](01-connect-to-a-cluster.md) takes the address of the cluster and your credentials, and gives the session that every other Kubernetes Block needs.

To work with two clusters in one Test, use two K8s Connect Blocks. Each one gives its own session.

::: design
**REQ-3.4.1.5**

K8s Connect is the single entry point to a cluster. It takes the API server URL, credentials, server CA, and a default namespace - typically bound from a Kubernetes profile - verifies reachability and version, and emits the cluster context as its K8s Session output: a kubectl-compatible kubeconfig document carried in a secret-protected variable. Every other K8s block requires that context as an input, referenced by expression.

The context is a value, not a live connection: Kubernetes API access is stateless HTTPS, so there is nothing to hold open and no Close block. Because the context travels as a value, it goes wherever the block runs, and two Connect blocks yield two independent contexts, so a single workflow drives multiple clusters side by side.

Connect authenticates as a ServiceAccount - the machine identity every automation product uses - with a bearer token, a client certificate and key, both, or neither. A CA certificate, when set, is the only certificate the session trusts, and with it blank the session trusts the Additional Certificates and the public authorities chosen in Settings (REQ-4.5.16); a TLS server-name override keeps verification honest when the server is reached through a tunnel or by IP; verification can be explicitly disabled for lab clusters. Interactive login mechanisms (cloud CLI plugins, OIDC browser flows) are out of the model: they are human-login machinery, and their tokens expire mid-run.

Connect optionally acquires a run token: it asks the cluster's own token-issuing API to mint a ServiceAccount token with a chosen lifetime, and embeds that token in the emitted context instead of the supplied credential. A short-lived organization token then only needs to be valid at the moment Connect runs; the rest of the run uses the cluster-minted token. Where the cluster or the caller's permissions do not allow minting, Connect fails with the cluster's own explanation.
:::

## Pick a kind

::: basics
Many Blocks ask for a kind of object, such as a Pod. Pick it from a list or type it.

::: details
Where a Block can work with any kind, it has two settings for it: where the kind comes from, and the kind itself. The first one is 'Resource Type', or 'Object Type' in K8s Events. It has these choices:

- **'Default'** shows a list of the kinds that a standard Kubernetes cluster serves. You can search the list. It has the groups Workloads, Networking, Config, Storage and Cluster, and it shows the short name of `kubectl` beside a kind that has one.
- **'Custom'** shows a text field for any kind that the cluster serves, custom resources included.

The cluster itself finds the kind, so upper and lower case, plural forms and short names all work. When the cluster does not serve the kind, the Block fails. The message names the kind, and tells you to check the spelling or whether the CRD is installed.

Two Blocks offer fewer kinds:

- K8s Scale lists under 'Default' only the kinds that can be scaled.
- K8s Rollout offers the three workload kinds that have a rollout, and no 'Custom'.

::: design
**REQ-3.4.1.5**

**Naming the kind.** Where a block reads or writes any kind the cluster serves, the kind is named through a pair of rows: a source selector offering Default or Custom, then the kind itself. Default renders a grouped, searchable list of the kinds a stock Kubernetes install serves, ordered Workloads, Networking, Config, Storage, Cluster, with kubectl's short names beside the entries that have one. Where a verb only applies to a fixed few kinds the pair narrows or disappears: Scale's Default list is the kinds a cluster serves a scale endpoint for, and Rollout offers the three workload kinds that have a rollout with no Custom alternative at all, because a kind without one has nothing to roll. Custom replaces the list with a plain text field that takes anything the cluster serves, custom resources included. WAVE keeps no list of its own: the cluster's live discovery resolves case, plural forms and short names to the endpoint that serves them, and a kind the cluster does not serve fails the block, naming the kind and telling the author to check the spelling or whether the CRD is installed. A frozen WAVE-side catalog would go stale the moment an operator is installed, so discovery is the only authority. K8s Events names the kind of the object an event is about rather than a kind it reads, and it resolves that name the same way: discovery turns whatever the author typed - the singular, the plural or the short name - into the canonical kind the event's involved-object field carries, so every spelling kubectl accepts matches, and a kind the cluster does not serve fails the block instead of answering with no events at all.
:::

## Read, change and wait

::: basics
K8s Get reads objects, and K8s Apply creates or changes them. To wait until something is ready, use a [Wait Until](../02-controls/08-wait-until.md).

::: details
- **Read**: K8s Get finds one object by its name, the objects that match a selector, or all objects of a kind. A name that does not exist fails the Block. To check for an object that can be missing, read with a selector or read all objects, and look at 'Count'. See [Read from a cluster](02-read-from-a-cluster.md#read-objects).
- **Change**: K8s Apply takes a manifest, or a short form for a few kinds. When the object already exists, the Block merges your fields into it, unless you tell it to fail. See [Change a cluster](03-change-a-cluster.md#create-or-update-objects).
- **Wait**: No Block waits until a workload is ready. Put a Block that reads in a [Wait Until](../02-controls/08-wait-until.md) or a [loop](../02-controls/05-loops.md). Only K8s Delete waits by itself, until the object is gone or its timeout runs out. You can turn this wait off.

::: design
**REQ-3.4.1.5**

**Reading.** K8s Get offers three explicit ways to find objects, with no combinations: by Name, which reads exactly one object and fails when it is absent; by Selector, which filters on labels and fields; and as a List, which reads them all. Selector and List return a list, where nothing matching is a legitimate result with a count of zero - which is why an existence check that tolerates absence is a list read and never a name read. The response shape is chosen by the output format: the parsed structure, the cluster's own printed table with every column the cluster provides, or the same objects as JSON or YAML text for storing or comparing whole. Every read that hands back objects strips Kubernetes' own field-management bookkeeping from them, as kubectl does by default, so a result carries the object's content and not the record of which controller last wrote each field; the JSON and YAML forms are re-serialized from the parsed objects rather than being the bytes the cluster sent.

**Writing.** K8s Apply takes either a manifest the author pastes or a short form for the few kinds worth one, and both paths converge on the same write. An object that is already there is merged field by field by default, and the block can instead be told to treat an existing object as a failure. A field the cluster does not recognize is refused rather than dropped, so a misspelled key fails the test instead of passing it quietly, which is the strictness kubectl applies to every write. A multi-document manifest applies in order and does not roll back: a later failure leaves the earlier objects applied, and the count reports how many landed. A manifest is written as YAML or as JSON, and the engine normalizes it to one canonical form before the block reads it, so the same text applies identically wherever the block runs; a scalar that merely looks like a date stays text, and a stream that declares no document at all is refused before anything is written.

**Waiting is not an operation.** Readiness and rollout waits compose from the Wait Until control or a loop around read blocks and assertions, keeping polling policy in the workflow where it is visible and debuggable. The one wait a block owns is Delete's: kubectl's own delete waits for the object to be gone, so Delete does too, bounded by the block's timeout and switchable off.
:::

## Shared settings

::: basics
Every Block has a timeout and a namespace. All but K8s Connect also ask for the session and what to do on an error. An empty namespace means the one set in K8s Connect.

::: details
Every Block except K8s Connect has its settings in the same four groups, in this order:

| Group | What it holds | When you open the window |
|---|---|---|
| Connection | 'K8s Session' and 'Timeout', the time for a request in seconds. | Open |
| The group of the Block's own action | What the Block does. | Open |
| Advanced | The namespace, and the user to act as. | Closed |
| Failure Handling | What the Block does when the [cluster refuses a request](#errors). | Closed |

- **Timeout** is 30 seconds by default. In K8s Exec, K8s Script and K8s Copy it is 60, and it limits [each wait for the pod](04-run-and-copy-in-pods.md).
- **Namespace** is optional. Leave it empty to use the namespace of the session.
- **All namespaces** is in some of the [Blocks that read](02-read-from-a-cluster.md#namespace-user-and-errors). It works on every namespace at once, and hides 'Namespace' while it is on.
- **Impersonate user** and **Impersonate groups** send the request as [another user](01-connect-to-a-cluster.md#act-as-another-user).

::: design
**REQ-3.4.1.5**

Every block is schema-driven: the standard element-configuration table renders every parameter, and the blocks introduce no bespoke configuration components. Mode selectors gate which parameters are visible - the kind source swaps the kind row between the grouped searchable picker and a plain text field, and the read mode decides whether a name row, the selector rows, or neither appears. Outputs are gated only where a mode makes one meaningless: Error and Reason belong to Record and continue, which is the only setting that lets a refusal reach them, and Rollout's Status belongs to the Status operation. Success is deliberately never gated, so a workflow can bind one outcome check on every block regardless of its setting.

Parameters group in the same order on every operational block: Connection (the session and the request timeout), the block's own verb group, Advanced, and Failure Handling. Advanced holds the per-block overrides of what the session already provides - the namespace field, All namespaces where the block has it, and impersonation - with All namespaces above the namespace field, hiding it while it is ticked because the two are mutually exclusive. On K8s Copy, Advanced also holds the From Pod size limits, Max size (MiB) and Max files, after the impersonation rows and only while Direction is From Pod (K8SEXEC-10). The namespace field is plain, always visible and optional: no control reveals it, and leaving it empty means the namespace the session carries, the way an omitted kubectl flag does. All namespaces appears only where it can apply: never on a block reading one named object, never when Top measures whole nodes, and not at all on Logs, whose namespace field is therefore unconditional, matching kubectl in each case. Connection and the verb group open expanded, so the sheet opens on the rows an author has to fill in; Advanced and Failure Handling open collapsed. Connect, which takes no session, groups instead into Connection, Authentication (which carries the Get SA Token toggle and the Service Account, SA Namespace and Duration (s) fields it reveals), and TLS / Certificates.

'Timeout' is 30 seconds by default, and 60 seconds in K8s Exec, K8s Script and K8s Copy.

UI components follow the [Design System](../../ui-design/03-design-system/03-components.md). The config sheets are schema-only renderings of the standard parameter table. Design decisions: K8SCON-1 through K8SCON-7, K8SREAD-1 through K8SREAD-20, K8SWRITE-1 through K8SWRITE-8 and K8SEXEC-1 through K8SEXEC-10.
:::

## Errors

::: basics
When the cluster refuses a request, the Block fails. You can also let the Test go on and read the error from the outputs.

::: details
The setting 'On error' in the group 'Failure Handling' decides what happens when the cluster refuses a request:

- **'Fail the block'** is the default. The Block fails, and a [Try / Catch](../02-controls/06-try-catch.md) can handle the error.
- **'Record and continue'** lets the run go on. The Block finishes with a warning that shows on the canvas and in the Console. Its own outputs are empty, and a number such as 'Count' or 'Exit Code' is 0. Only K8s Apply still reports the objects that it applied before the error.

Every Block except K8s Connect has these outputs for the result:

| Output | What it holds | When you can use it |
|---|---|---|
| Success | Whether the Block did what you asked. | Always |
| Error | The full message. | With 'Record and continue' |
| Reason | A short reason that stays the same, such as `NotFound`, `AlreadyExists`, `Forbidden` or `Conflict`. | With 'Record and continue' |

To act on an error in the Test, compare 'Reason' and not the text of 'Error'.

Some errors do not come from the cluster, and they always fail the Block:

- The session is missing, or WAVE cannot read it.
- The connection or TLS fails, or a request takes longer than the timeout.
- WAVE itself refuses a setting or a manifest.

There is one exception. When K8s Delete waits until an object is gone and the time runs out, 'On error' decides. See [Delete objects](03-change-a-cluster.md#delete-objects).

The message tells you which kind of problem you have:

| Problem | What the message says |
|---|---|
| The object does not exist | The name of the object and its namespace. |
| You create an object that already exists | `already exists`, with the kind and the name of the object. |
| The credentials are wrong | `authentication failed` |
| The identity has no right to do this | `permission denied`, with the explanation of the cluster. |
| The change conflicts with the state of the object | `Kubernetes refused the change:` and the text of the cluster. |
| The connection or TLS fails | `Could not connect to the Kubernetes API` or `Could not verify the TLS certificate`, with the address and the cause. |
| The time runs out | `timed out after`, with the time. |

K8s Connect has [messages of its own](01-connect-to-a-cluster.md#errors).

::: design
**REQ-3.4.1.5**

Failures carry exact, distinguishable messages: missing objects name the object and namespace; authentication and authorization failures are separate ("authentication failed" versus "permission denied", the latter carrying the cluster's RBAC explanation); transport, TLS, and timeout failures are attributed to the connection, not the operation. A write the cluster refuses as a conflict, HTTP 409, reads `Kubernetes refused the change: <cluster message>`: the cluster's own text already names the object and the conflict, so the message names neither again, the same way the authentication and permission rows carry the cluster's text. A 409 that carries no text reads `Kubernetes could not <verb> <Kind> '<name>'<scope> (HTTP 409)`, and a create of an object that already exists keeps `K8s <Kind> '<name>' already exists<scope>`. Reading one object by name and not finding it is a failure, never a silent default - the tolerant form of that check is a list read, which answers with an empty list and a count of zero. Deleting a name that is already gone is an error, exactly as it is in kubectl; ticking Ignore not found turns it into a pass with a count of zero, which is what a teardown flow that tolerates absence uses.

What a cluster's refusal then does is the author's choice, made once per block in its Failure Handling control. Fail the block is the default: the refusal becomes a block error and the Try / Catch control handles it. Record and continue is the alternative: the block finishes, Success is false, Error and Reason carry the message and the cluster's reason, the block's own outputs hold their empty defaults, and one warning line names what the cluster refused, so the outcome stays visible on the canvas and in the console without stopping the run. The choice governs cluster answers only. A missing or unreadable session, a transport, TLS or timeout failure, and parameters or manifests WAVE itself rejects are dependency errors rather than results, and they fail the block under either setting.

A failed connection reads `Could not connect to the Kubernetes API` or `Could not verify the TLS certificate`, and a request that takes too long reads `timed out after` with the time. After a recorded error, an output that is a number, such as 'Count' or 'Exit Code', is 0. When K8s Delete waits until an object is gone and the time runs out, 'On error' decides.
:::

## Secrets in the cluster

::: basics
A Test can read a password from a Kubernetes Secret and use it in later Blocks. K8s Get gives the value in base64, so decode it first, such as in a Python Block. WAVE hides it in logs and reports.

::: details
To use credentials that the cluster holds, read the Secret with K8s Get. Then refer to its values in later Blocks, like any other variable. K8s Get returns the Secret as the cluster holds it, with its values in base64. When a Block needs the plain text, decode the value first, for example in a [Python](../06-system/02-python.md) Block.

When a Block reads a Secret, WAVE masks each of its values in logs, the Console, reports and exports, wherever the value shows up later. See [Secrets](../../guide/07-secrets/index.md).

To write a Secret, see [Change a cluster](03-change-a-cluster.md#secrets).

::: design
**REQ-3.4.1.5**

The family treats cluster secrets as credentials end to end. The wire-level base64 encoding is invisible in both directions, so an author never types or reads an encoded value, and every value a block reads from or writes to a cluster Secret registers with the run's secret registry the moment the block touches it. Registration is by kind, not by field name or by guesswork, and it is what protects a value a block reads back: once a value is registered it is masked in logs, console, reports, and exports wherever it later appears, regardless of which output it arrived in or what the author does with it next. On the write side the Apply form's Secret Data is additionally a declared credential: readable while the author is typing it, sealed in the saved test, masked on the block's input line, and protected in the sheet once stored, where reopening it clears it for re-entry. The ConfigMap form's key-value data carries no such treatment and stays readable. A Secret's type is chosen from Opaque, kubernetes.io/tls and kubernetes.io/dockerconfigjson, with Opaque as the default; the two typed forms offer the key names the cluster requires for them, and the cluster rejects a typed Secret that is missing one. Reading a cluster Secret with K8s Get is therefore the supported way to load credentials held in Kubernetes for use by downstream blocks.

**REQ-4.5.6** Load credentials from K8s secrets

Reading a cluster Secret with K8s Get is the supported path for loading credentials held in Kubernetes: every value registers with the run's secret registry as the block reads it, so it is masked in logs, console, reports and exports wherever it later appears, and it feeds downstream blocks by ordinary variable reference.
:::

## Where the Blocks run

::: basics
The Blocks run on the WAVE host, so it must reach the cluster. If only another machine can, use a Remote Execution there.

::: details
A Block runs on the WAVE host, or on a remote host when it is inside a Remote Execution. The API server of the cluster must be reachable from that machine. For a private cluster, you have two ways:

- **Through a tunnel**: Open an [SSH tunnel](../04-remote/02-ssh-tunnels.md), and use its local port in the server address of K8s Connect. Set 'TLS Server Name', so that the check of the certificate still works.
- **On a remote host**: Put the Blocks inside a [Remote Execution](../04-remote/04-remote-execution.md) on a host that reaches the cluster. K8s Connect then takes the normal address of the server.

A Block does the same work in both places, with the same results and the same error handling. When an error stops the Remote Execution, the [message of the Remote Execution](../04-remote/04-remote-execution.md#errors) names the host. Inside a Remote Execution, a badge on each Block shows where it runs.

A session from one place also works in the other. For example, a K8s Connect on the WAVE host can give its session to a K8s Get on a remote host.

[Connect to a cluster](01-connect-to-a-cluster.md#proxy-and-remote-hosts) tells when a Block goes through the proxy. [Copy files and folders](04-run-and-copy-in-pods.md#copy-files-and-folders) tells which paths K8s Copy takes on a remote host.

::: design
**REQ-3.4.1.5**

Every K8s block runs wherever it is placed: on the WAVE host, or inside a Remote Execution container on that container's host, so the API server has to be reachable from wherever the block sits, and a private API server has two routes to it. From WAVE, reachability composes with the SSH Tunnel plugin: the tunnel's local port feeds Connect's server URL by expression, and the TLS server-name override keeps certificate verification strict across the loopback rewrite. From inside a Remote Execution container on a host that already sees the cluster, Connect takes the server's own URL and nothing is rewritten. On the WAVE host, when the Proxy setting is on, every K8s block, over REST and over the exec stream, goes through the proxy or directly as the setting's route decision says for the API server's address; a server URL on a local address, the tunnel's local port included, connects directly unless the setting sends local addresses through the proxy too; inside a container a block never uses the proxy (REQ-4.7.14). The same implementation runs in both places, because the verb logic of every block lives in a self-contained, standard-library-only core that the remote bundle carries unchanged - a block inside a container is the block, not a subset of it - and the canvas locus badge on every block reflects true routing.

Only structured data crosses the boundary, and WAVE reconstitutes it on return: a table comes back a table, a result that renders as YAML text is rendered on WAVE, and every secret value a block discovered is registered with the run's secret registry before any line the block logged is replayed and before any output is bound, so the credential treatment of [Secrets in the cluster](#secrets-in-the-cluster) holds regardless of locus. Input validation and Record and continue behave identically on both sides: a bad input is refused with the same message wherever the block sits, and a refusal under Record and continue yields the same Success, Error and Reason, the same warning line and the same warning status on the canvas. An API refusal reads the same on both sides, the remote one additionally carrying the host attribution [Remote Execution](../04-remote/04-remote-execution.md) defines. A session opened on one side is usable on the other, because the context is a self-contained value: a Connect on WAVE feeds a Get inside a container, and the reverse.

K8s Copy inside a container works against the remote host's own filesystem: its path row outside the pod names a path on the remote host, absolute or relative to the SSH user's home folder, made absolute with its `..` segments collapsed before use as on WAVE, which is what a copy staged from a bastion needs. The test saves with an artifact or test-data reference there, but the remote host refuses such a reference on the local side at run time, before any exec, because on the remote host there are no run artifacts or test data to read or write.
:::

## Versions and permissions

::: basics
The Blocks can do only what the cluster allows for your credentials. See also which [versions of Kubernetes](01-connect-to-a-cluster.md#cluster-versions) you can use.
:::

### Supported versions

::: details
[Connect to a cluster](01-connect-to-a-cluster.md#cluster-versions) tells which versions of Kubernetes work with WAVE.

You set no API version for a kind: the cluster uses the version that it prefers. Only a manifest states a version, and WAVE writes the object at that version. When the cluster does not serve it, the Block fails, and the message names the kind and the version.

::: design
**REQ-3.4.1.5**

The verbs speak only generally-available Kubernetes APIs, which Kubernetes guarantees stable, so one implementation covers every supported cluster from 1.19 up without version-specific code. Connect reads the cluster version at connect time and refuses clusters below the 1.19 floor. The one block that does not cover that whole range is K8s Script, which feeds the interpreter on standard input and so needs the mid-session stream finishing the API server serves from Kubernetes 1.30; every other block in the family runs on the whole supported range. There is no version pin to set: a kind is named on its own, and the cluster's live discovery resolves it to the group and the version that cluster prefers, so one workflow stays correct across clusters that serve the same kind at different versions. A manifest is the one place a version is stated, because a manifest carries its own, and there the stated version is the one the object is written at; a cluster that does not serve it fails plainly, naming the kind and the version. That is the same mechanism kubectl uses to stay version-correct.

**REQ-4.6.3** Kubernetes 1.19+ compatibility

Satisfied by the version-alignment model of [Supported versions](#supported-versions): generally-available endpoints only, live-discovery resolution of every kind to the version its cluster prefers, and a connect-time floor check that refuses clusters below 1.19 with a plain message.
:::

### Permissions

::: details
WAVE has only the rights of the identity that K8s Connect signs in with. When the cluster denies a request, the message carries its explanation, so you can see that a right is missing.

To test the rights of another role, let a Block send its request [as another user](01-connect-to-a-cluster.md#act-as-another-user). One session is enough for several roles.

::: design
**REQ-4.5.5** K8s RBAC compliance

WAVE operates entirely within the RBAC grants of the identity it is given and adds no privilege of its own. Authorization denials are first-class, distinguishable block errors carrying the cluster's explanation, so a permissions problem reads as exactly that - never as a product failure. Every operational block can also send its request as another user, with optional group memberships, through the cluster's own impersonation mechanism: what that identity may do is decided by the cluster against that identity, never simulated by WAVE, so a test can prove a role's limits from one connected session. Impersonating without the right to impersonate is itself an ordinary authorization denial.
:::
