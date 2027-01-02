# Helm

::: basics
Helm is a program that installs applications in a Kubernetes cluster from packages called charts. An installed chart is a release.

Six Blocks install, upgrade, roll back, remove, test and read releases. Use them to check that a chart works as it should.

::: details
Helm is a program that installs applications in a [Kubernetes](07-kubernetes/index.md) cluster from packages called charts. An installed chart is a release. Six Blocks work with releases, one for each action. You find them in the category 'Helm' of the [Tools Palette](../guide/05-workbench/02-tools-palette.md).

| Block | What it does |
|---|---|
| Helm Install | Installs a chart as a release with a name. |
| Helm Upgrade | Moves a release to a version of a chart. It can install the release when it is not there. |
| Helm Rollback | Takes a release back to an earlier revision. |
| Helm Uninstall | Removes a release. It can keep the history of the release. |
| Helm Test | Runs the tests that a chart brings, its test hooks, and reports the result of each one. |
| Helm Status | Reads a release, as it is now or at a revision. |

The Blocks run the real `helm` program, so a Test checks a chart with the same tool that your product ships with. WAVE brings no `helm` of its own. It runs the one that it [finds where the Block runs](#the-helm-program).

::: design
WAVE's Helm support is six blocks in a palette category of their own, Helm, one per helm verb: Helm Install, Helm Upgrade, Helm Rollback, Helm Uninstall, Helm Test and Helm Status. They sit beside the Kubernetes category and share its session, its outputs and its failure handling. They drive the real helm command rather than a reimplementation of it: charts are Go templates, and a chart under test has to be rendered by the same tool the product ships with, or the result says nothing about the product. WAVE ships no helm of its own; a block calls the helm found where the block runs. The blocks follow helm parity, the same rule the K8s verbs follow for kubectl: every control is a real helm flag, named as helm names it, carrying helm's own default, and a control that would exist only because of how WAVE drives helm never reaches the sheet.

| Block | What it does | Notable outputs |
|-------|--------------|-----------------|
| Helm Install | Installs a chart as a named release | Result, Status |
| Helm Upgrade | Upgrades a release to a chart version, optionally installing it when absent | Result, Status |
| Helm Rollback | Rolls a release back to an earlier revision, or to the one before the current | Result, Status |
| Helm Uninstall | Removes a release, optionally keeping its history, tolerating an absent one and choosing how its resources are reclaimed | Shared core only |
| Helm Test | Runs the chart's test hooks and reports each one's Phase | Result, Logs |
| Helm Status | Reads a release, current or by revision | Result, Status |
:::

## Set up a Helm Block

::: basics
Connect to the cluster with K8s Connect first, and give its session to the Helm Block. Then type the name of the release.

::: details
Every Helm Block needs the session of a [K8s Connect](07-kubernetes/01-connect-to-a-cluster.md) in 'K8s Session', and the name of the release in 'Release Name'. Helm has no connection profile of its own.

Most settings are options of the `helm` command, with the same names and defaults. 'Cleanup Timeout' and 'On error' are additions of WAVE. Every checkbox is off at first, except 'Verify Server Certificate'.

The settings have the same groups in every Block:

| Group | What it holds | When you open the window |
|---|---|---|
| Connection | 'K8s Session' and 'Timeout'. | Open |
| The action, such as 'Install' or 'Upgrade' | 'Release Name' and the settings of the action. | Open |
| Auth & TLS | The [login and the certificates](#private-charts-and-certificates) for the source of the chart. Only Helm Install and Helm Upgrade have it. | Closed |
| Advanced | 'Namespace', 'Helm Path', 'Impersonate user' and 'Impersonate groups'. | Closed |
| Failure Handling | What happens [when something fails](#time-limits-and-errors). | Closed |

'Namespace' replaces the namespace of the session for this Block. The two 'Impersonate' settings send the request [as another user](07-kubernetes/01-connect-to-a-cluster.md#act-as-another-user).

Helm Install also has 'Create Namespace', under 'Namespace', which creates the namespace for the release. In Helm Upgrade, it shows only while 'Install if missing' is on, because Helm uses it only then.

::: design
Every Helm block shares the K8s family's Success, Error and Reason outputs, its session input, its Failure Handling control, and its namespace override and impersonation rows. Every block takes the K8s Session that K8s Connect emits; there is no Helm connect block, no Helm profile of its own, and no kubeconfig on disk beyond the life of one helm call.

Every block is schema-driven and introduces no bespoke configuration components. Parameters group in the same order on every block: Connection, the block's own verb group, Auth & TLS where a chart is fetched, Advanced, and Failure Handling; Connection and the verb group open expanded, the rest open collapsed. Reuse Values and Reset Values uncheck each other; Create Namespace on Upgrade renders only while Install if missing is on; Error and Reason render only under Record and continue; Test's Logs output renders only while its Logs toggle is on.

Every checkbox of the Helm Blocks is off by default, except 'Verify Server Certificate'.
:::

## Choose a chart and its values

::: basics
In 'Chart', give the name, the address or the folder of a chart. Use 'Values' or 'Set' to change its values.

::: details
'Chart' takes what `helm` itself takes:

| What you enter | Where the chart comes from |
|---|---|
| A name | The repository in 'Repository URL'. |
| A reference to an OCI registry | That registry. |
| A URL | The packaged chart at that address. |
| A path | The machine where the Block runs. |
| `testdata://` or `artifact://` and a path | The [Test Data](../guide/11-results/04-test-data.md) of the Test, or the [artifacts](../guide/11-results/03-artifacts.md) of the run. This works only on the WAVE host. |

What you enter is a path when a file or folder with that name exists on the machine, or when it starts with a dot. If not, it is the name of a chart. A relative path starts at a home folder:

- On the WAVE host, it is the home folder of the user that WAVE runs as.
- Inside a [Remote Execution](04-remote/04-remote-execution.md), it is the home folder of the SSH user on the remote host.

These settings go with the chart:

| Setting | What it does |
|---|---|
| Version | Picks one version or a range of versions. Empty takes the latest one that Helm finds. |
| Values | Takes the values as a YAML document. Helm gets them as a values file. |
| Set | Takes single values as pairs of a key and a value. Helm decides the type of each one by its own rules. A dot leads to a nested key, such as `image.tag`. |

A local chart folder can depend on charts that are not downloaded yet. Run `helm dependency update` on the same machine before the Helm Block. Use a [Shell Script](06-system/01-shell-script-and-shell-exec.md) on the WAVE host, and an [SSH Session Exec](04-remote/01-ssh-sessions.md) with the session of the Remote Execution for a Block inside it.

::: design
The Chart row takes what helm's own chart argument takes: a chart name resolved against the Repository URL row, a reference into an OCI registry, a URL to a packaged chart, or a path on the machine where the block runs. As in helm, a value is a local path when it names something that exists there or starts with a dot, and a chart name otherwise; a relative local path starts at the home folder of the operating-system user the WAVE server runs as when the block runs on WAVE, and at the SSH user's home folder inside a Remote Execution container. Version pins a version or a range; empty means the latest helm finds. Values takes a YAML document that reaches helm as a values file; Set takes key-value pairs that reach helm one by one under helm's own typing rules. Repository credentials and trust live in an Auth & TLS group of their own: a username, a password that is a declared credential, a CA certificate for the repository, and server-certificate verification, on by default. They concern the chart repository only; the cluster's trust travels in the session. Repository trust follows WAVE's certificate trust rule: a repository CA certificate, when set, is the only certificate trusted for the repository, and with it blank the repository is checked against the Additional Certificates and the public authorities chosen in Settings (REQ-4.5.16). A private chart, in a classic repository or an OCI registry, is pulled with the block's own username and password; logins stored on the WAVE host are ignored (REQ-3.5.3.6). A local chart directory whose dependencies are not yet downloaded is prepared ahead of the Helm block with helm's own dependency update, run on the same machine - from a Shell Script block when the Helm block runs on WAVE, or from SSH Session Exec on the container's session when it runs inside a Remote Execution container.

'Chart' also takes a file or a folder from Test Data, with `testdata://`, or from the artifacts of the run, with `artifact://`, on the WAVE host only. A key in 'Set' uses dots for nested values, such as `image.tag`.
:::

### Private charts and certificates

::: details
The group 'Auth & TLS' is only about the source of the chart. The session holds the certificates for the cluster.

| Setting | What it does |
|---|---|
| Repository Username, Repository Password | Log in to a private repository or OCI registry. The password is a [secret](../guide/07-secrets/index.md). |
| Repository CA Certificate | The only certificate that the Block trusts for the repository, as PEM text and not as a file path. When it is empty, the Block trusts the 'Additional Certificates' and the public authorities that you chose in the [certificate settings](../guide/14-settings/03-certificates.md). |
| Verify Server Certificate | Checks the certificate of the repository. It is on by default. |

WAVE ignores each registry login that is stored on the WAVE host or on a remote host, from Helm or from Docker. A private chart always needs the username and the password in the Block.

::: design
**REQ-3.5.3.6** Helm environment and registry credentials

**Registry credentials**: Logins stored on the WAVE host - helm's registry configuration, the Docker configuration and its credential helpers - are ignored, because helm's registry configuration lives in the per-call folder. A private chart, in a classic repository or an OCI registry, is pulled with the block's own repository username and password, and the repository is trusted by WAVE's certificate trust rule (REQ-4.5.16).

'Repository CA Certificate' takes PEM text, not a file path.
:::

## Install or upgrade a release

::: basics
Helm Install creates a release with the name that you give. Helm Upgrade changes a release that is already there. It can also install a release that is missing.

::: details
Helm Install needs a name that is not in use. Turn on 'Atomic' to [remove a release that failed to install](#time-limits-and-errors), so that its name is free for the next try.

Helm Upgrade fails when the release is not there. With 'Install if missing' on, it installs the release.

An upgrade follows the rules of Helm for the values of the release:

| What you set | What happens to the values |
|---|---|
| No 'Values' and no 'Set' | The values of the previous release stay. |
| 'Values' or 'Set' | The previous values are gone. |
| 'Values' or 'Set', and 'Reuse Values' on | The previous values stay as the base for yours. |
| 'Reset Values' on | The previous values are gone, also when you set no new ones. |

When you turn on 'Reuse Values' or 'Reset Values', the other one turns off. Both can be off.

::: design
**REQ-3.5.3.1** Chart installation

Helm Install installs a chart as a named release from any source helm's own chart argument accepts - a name resolved against the Repository URL row, a reference into an OCI registry, a URL to a packaged chart, or a path where the block runs - with Version pinning a version or a range, Values passing a YAML document as a values file, and Set passing key-value pairs under helm's typing rules. Atomic waits for the release to come up within Timeout and removes a failed install, so the name is free for the next attempt. The release lands in Result, shaped by the Output Format row, and in the scalar Status output. A private chart is pulled with the block's own repository username and password, OCI registries included (REQ-3.5.3.6); the repository and the cluster are both trusted by WAVE's certificate trust rule (REQ-4.5.16); and a relative Helm Path starts at the home folder of the account the block runs as (REQ-3.4.3.12).

**REQ-3.5.3.3** Chart upgrade

Helm Upgrade moves a release to a chart version under helm's own values rules: with nothing passed the previous values stay, with values passed they are forgotten unless Reuse Values keeps them as the base, and Reset Values forgets them even when nothing is passed; the two are exclusive and the sheet keeps them so. Install if missing turns the upgrade of an absent release into an install, and only then does Create Namespace apply. Atomic rolls a failed upgrade back to the previous revision within Timeout, and Cleanup on Fail removes the resources the failed upgrade newly created, which the rollback alone would leave behind.

On upgrade the values in effect follow helm's rules, stated plainly on the sheet. With nothing passed, the previous release's values stay. With values passed, the previous values are forgotten unless Reuse Values keeps them as the base. Reset Values forgets them even when nothing is passed. The two are exclusive, and the sheet enforces it by unticking one when the other is ticked; both may be off. Install if missing turns an upgrade of an absent release into an install, and only then does Create Namespace apply, as in helm.
:::

## Roll back or uninstall a release

::: basics
Helm Rollback takes a release back to an earlier revision. Helm Uninstall removes a release, and can keep its history for a later rollback.

::: details
In Helm Rollback, set the revision to go back to in 'Revision'. Leave it empty to go back to the one before the current revision.

Helm Uninstall has these settings:

| Setting | What it does |
|---|---|
| Keep History | Keeps the history of revisions, so that you can still roll the release back. |
| Ignore Not Found | Lets the Block pass when the release is not there, so you can repeat an uninstall. |
| Cascade | Decides what happens to the resources of the release. |

'Cascade' has three choices:

- 'Background': The cluster removes the resources in the background. This is the default.
- 'Foreground': The removal waits for the dependent resources.
- 'Orphan': The dependent resources stay in the cluster.

::: design
**REQ-3.5.3.5** Rollback capability

Helm Rollback rolls a release back to a named revision, or with no revision to the one before the current. helm prints only text for a rollback, so the block's Result is the release read back after it, in the shape the Output Format row picks, with Status alongside. Cleanup on Fail removes the resources a failed rollback newly created. Helm Uninstall with Keep History keeps the release's revision history instead of removing it, which is the way to keep a rollback target across an uninstall. It carries the same two rows K8s Delete does where helm has the flag: Ignore Not Found makes an absent release a pass rather than a failure, so an uninstall is safe to repeat, and Cascade picks how the cluster reclaims the release's resources - background by default, foreground to wait for the dependents, orphan to leave them.
:::

## Check and test a release

::: basics
Helm Test runs the tests that come with a chart. By default, a Helm Block does not wait until a release is ready. To wait, read its pods with a K8s Get in a Wait Until.

::: details
Helm Status reads a release into 'Result' and 'Status'. It reads the current revision, or the one in 'Revision'.

**Wait for a release.** A Helm Block does not wait until the release is ready. Only ['Atomic'](#time-limits-and-errors) waits, so that Helm can undo a failure. To wait for its pods, put a [K8s Get](07-kubernetes/02-read-from-a-cluster.md) in a [Wait Until](02-controls/08-wait-until.md). To wait for a state of the release, put a Helm Status there. Its output 'Status' is a single value, such as `deployed`, `failed` or `pending-upgrade`, so the Wait Until can check it directly.

**Check that a release exists.** Set 'On error' to 'Record and continue'. When the release is not there, the run goes on, 'Success' is false and 'Reason' is `NotFound`. A release that 'Atomic' removed gives the same result.

**Run the tests of a chart.** Helm Test runs the test hooks of the release. 'Result' has one row for each hook. Turn on 'Logs' to also get the log of every test pod in the output 'Logs'. Helm puts its own header above each log.

- A chart with no tests gives an empty table, and the Block passes.
- When a hook fails, 'On error' decides what happens. With 'Record and continue', the Block still fills 'Result' and 'Logs'.

::: design
**REQ-3.5.3.4** Status monitoring

Helm Status reads a release, current or by revision, into Result and into the scalar Status output. Polled under the Wait Until control, Status is the readiness signal for a release, with the workflow in control of cadence, and Timeout on this block is WAVE's bound on the read, honored exactly: helm status takes no timeout of its own, so the block's number is the only clock on it. Under Record and continue a release that is not there reads as absent, with Success false and Reason NotFound, instead of stopping the run, which is how a workflow checks whether a release exists - including one that Atomic removed.

'Status' is the state that Helm reports, such as `deployed`, `failed` or `pending-upgrade`.

**REQ-3.5.3.2** Chart testing

Helm Test runs the chart's test hooks and reports them as one row per hook - Name, Kind, Phase, Started, Completed - read back from the release record rather than parsed from helm's text. With Logs ticked, every test pod's log comes back under helm's own per-pod headers. A chart with no tests reports an empty table and succeeds, as helm does. A failed hook is a block failure under Fail the block; under Record and continue the block still fills Result and Logs, because they are what the test is for.
:::

## Outputs

::: basics
'Result' holds the details of the release, such as its revision and its chart. 'Status' holds its state as one value.

::: details
| Output | Blocks | What it holds |
|---|---|---|
| Result | All but Helm Uninstall | The release, or the test hooks for Helm Test. |
| Status | Install, Upgrade, Rollback, Status | The state of the release. |
| Logs | Helm Test | The logs of the test pods. It shows only while the setting 'Logs' is on. |
| Success | All | Whether the action worked. |
| Error, Reason | All | What went wrong. They show only while 'On error' is 'Record and continue'. |

'Output Format' sets the form of 'Result':

| Output Format | What 'Result' holds |
|---|---|
| Table (the default) | One row with the columns Name, Namespace, Revision, Updated, Status, Chart and App Version. For Helm Test, one row for each hook, with the columns Name, Kind, Phase, Started and Completed. |
| Map | The whole release document that Helm reports. |
| JSON, YAML | The same document as text, with the notes and the manifest. |

After a rollback, WAVE reads the release again, so 'Result' shows it as it is then. When WAVE reads a release, it takes Chart and App Version from the history of the release. When it cannot read the history, these two cells are empty, but the Block passes.

::: design
Install, Upgrade, Rollback and Status report the release through one Result output whose shape follows the Output Format row. Table is one row carrying helm's own list columns - Name, Namespace, Revision, Updated, Status, Chart, App Version; Map is the release document helm reports; JSON and YAML are that document as text, notes and rendered manifest included. Status is also a scalar output, so Wait Until polls it directly, and a release removed by Atomic reads as absent. Rollback prints only text, so its result is the release read back after the rollback. helm's release record carries no chart on a read, so the Table row of a read composes that record with the release history, matched on the revision the read returned, to fill Chart and App Version; the Map, JSON and YAML forms stay the record helm reports, and a history that cannot be read leaves the two cells empty rather than failing the block. Test reports one row per test hook - Name, Kind, Phase, Started, Completed - read from the release record rather than parsed from helm's text, and with Logs ticked it returns every test pod's log under helm's own per-pod headers; a chart with no tests reports an empty table and succeeds, as helm does. Uninstall reports the shared core outputs only.

Helm Test has 'Output Format' too: Table gives the rows of the hooks, and Map, JSON and YAML give the release document.
:::

## Time limits and errors

::: basics
A Helm Block stops when its 'Timeout' runs out. Turn on 'Atomic' in Helm Install or Helm Upgrade, and Helm undoes its work after a failure.

::: details
'Timeout' is the time that Helm has for its work, in seconds. It is 30 for Helm Status and 300 for every other Block. The Block stops at the moment when the time runs out. The same limit holds for each read that the Block makes after its action.

Under 'Failure Handling', you can let Helm clean up after a failure:

| Setting | Blocks | What it does |
|---|---|---|
| Atomic | Install, Upgrade | Helm waits until the release comes up, for as long as 'Timeout' allows. On a failure, Helm removes a new release, or takes an upgraded one back to its previous revision. |
| Cleanup on Fail | Upgrade, Rollback | Helm removes the resources that the failed action created. A rollback alone leaves them there. |
| Cleanup Timeout | Install, Upgrade, Rollback | The extra time to undo the failed action, 300 seconds by default. It shows only while 'Atomic' or 'Cleanup on Fail' is on. |

With 'Cleanup Timeout', the Block can take as long as both times together.

When Helm refuses or fails, cannot connect to the cluster or runs out of time, 'On error' decides what happens:

- 'Fail the block': The Block fails with the message of Helm.
- 'Record and continue': The Test goes on, with the message in 'Error' and the kind of failure in 'Reason'.

In the [Kubernetes Blocks](07-kubernetes/index.md#errors), a failed connection always fails the Block.

'Reason' is always one of these:

| Reason | What happened |
|---|---|
| `NotFound` | Helm does not find the release or the chart. |
| `AlreadyExists` | The name of the release is already in use. |
| `Forbidden` | The cluster denies a permission, or the source of the chart refuses the login. |
| `Timeout` | The time ran out. |
| `Unreachable` | Helm cannot reach the cluster or the source of the chart. |
| `Invalid` | Helm refuses the chart, the values or an option. |
| `Failed` | Any other failure, such as a failed test hook. |

Let your Test [branch](02-controls/02-if-else.md) on 'Reason', not on the text of 'Error'.

These failures always fail the Block, whatever 'On error' says:

- WAVE finds no `helm`.
- WAVE cannot read the session.
- WAVE itself refuses a setting.

When you stop the run, WAVE stops Helm and everything that Helm started, also on a remote host. The same happens when the time runs out and when WAVE shuts down.

::: design
As in the K8s family, readiness is composed from Helm Status or K8s Get under the Wait Until control, so no Helm block carries a wait row and helm's own default of not waiting is kept. Two flags that need a wait to deliver a state guarantee stay, in Failure Handling. Atomic waits for the release to come up within Timeout and on failure removes a fresh install or rolls an upgrade back to the previous revision, so a failed install never blocks the next use of its name. Cleanup on Fail removes the resources a failed upgrade or rollback newly created, which a rollback alone would leave behind. Timeout is helm's own operation timeout, 300 seconds by default, on every block but Status, where it is WAVE's bound on the read. It is also the wall-clock bound on the block: the run is stopped the moment it runs out, and every call a block makes - the write, the release read-back, the history read that fills the chart cells - is bounded by that same number. Atomic and Cleanup on Fail are the one exception, because helm has to keep working after its timeout fires to undo what failed. A block carrying one of them offers a Cleanup Timeout, 300 seconds by default, which is the room helm gets for that repair, and the block's whole bound is the two added together. The row appears only while the flag that earns it is ticked, so a block with nothing to undo is bounded by Timeout alone.

A refusal from helm is a block failure carrying helm's own message: the release not found, a name still in use, a chart the repository does not have, a hook or test pod that failed, the operation timing out, a permission the cluster denied. Reason carries one of a small fixed set derived from that wording - NotFound, AlreadyExists, Forbidden, Timeout, Failed, Invalid, Unreachable - so a workflow branches on Reason and never on text. The Failure Handling control decides what the refusal then does, exactly as in the K8s family, with one deliberate difference on Helm Test: a failed test under Record and continue still fills Result and Logs, because each hook's Phase and the logs exist and are what the test is for. A missing helm, an unreadable session, a transport or timeout failure before helm runs, and inputs WAVE itself rejects fail the block under either setting.

'Reason' is `NotFound` when Helm does not find the release or the chart, and `AlreadyExists` when the name of the release is in use. It is `Forbidden` when the cluster denies a permission or the source of the chart refuses the login. `Timeout` means that the time ran out, and `Unreachable` that Helm cannot reach the cluster or the source of the chart. `Invalid` means that Helm refuses the chart, the values or an option, and `Failed` is any other failure. 'On error' decides for all of them.
:::

## The Helm program

::: basics
WAVE uses the `helm` program of the machine where the Block runs. It must be Helm 3.13 or newer. If WAVE does not find it, set 'Helm Path'.

::: details
'Helm Path', under 'Advanced', names the program to run:

| Helm Path | What runs |
|---|---|
| Empty (the default) | The program `helm` on the `PATH` of the machine where the Block runs. |
| A name | The program with that name on the same `PATH`. |
| An absolute path | The program at that path. |
| A relative path | The program at that path, from the home folder of the account that the Block runs as. |

There is no setting for all Tests together. To set the path once for a team, use an [environment](../guide/09-run-and-debug/02-environments.md) variable or a global variable in 'Helm Path'. When WAVE finds no `helm`, the message tells what it tried and where.

::: design
Every Helm block carries a Helm Path row in its Advanced group, empty by default. Empty means the executable named helm on the PATH of wherever the block runs - the WAVE host, or the execution host inside a Remote Execution container. A bare name is looked up on the same PATH, an absolute path is called as given, and a relative path starts at the home folder of the account the block runs as, like every other relative path a block takes (REQ-3.4.3.12); the row's help says so. There is no system-wide setting: a team sets the row once by binding it to an environment or global variable. A missing helm is a plain block failure naming what was tried and where. WAVE never asks helm for its version on its own initiative. Only when helm rejects a flag as unknown does WAVE read the version once and report that the helm it found is older than 3.13, the oldest helm whose flag surface matches what the blocks emit.
:::

### Versions

::: details
The Blocks work with Helm 3.13 and later, and with every Helm 4. WAVE reads the version only when Helm does not know an option. The message then says that the `helm` it found is older than 3.13.

- Each version of Helm supports four minor versions of Kubernetes, up to the one that it was built for. WAVE does not check this.
- Helm 4 installs charts for Helm 3, and upgrades releases that Helm 3 created. Helm 3 may not be able to manage a release that Helm 4 created. This matters when the WAVE host and a remote host have different versions.

::: design
The blocks emit only flags that behave the same on Helm 3.13 and later and on every Helm 4, so one block works against whichever helm a machine carries. Which Kubernetes versions a given helm supports is helm's own policy - the four minors up to the one it was built against - and WAVE adds no check of its own. Helm 4 installs charts written for Helm 3 and upgrades releases Helm 3 created; a release Helm 4 created may not be manageable by Helm 3, which matters when a release installed from the WAVE host is later handled from a bastion whose helm is older. The blocks' reference pages state both facts.
:::

### Remote hosts and private clusters

::: details
Inside a [Remote Execution](04-remote/04-remote-execution.md), the Block runs the `helm` of the remote host. That host needs `helm`, and what every [Remote Execution](04-remote/04-remote-execution.md#what-the-remote-host-needs) needs. The outputs come back to WAVE as from any other Helm Block. From the WAVE host, you reach a private cluster through an [SSH tunnel](04-remote/02-ssh-tunnels.md).

::: design
Every Helm block runs wherever it is placed, as the K8s verbs do. The session is handed to helm as a kubeconfig written for the duration of one call and removed after it; the server URL, credentials, CA, server-name override and verification choice carry across, a blank CA carrying WAVE's certificate trust set instead (REQ-4.5.16), while the session's cipher-suite and TLS-version pins cannot bind a helm process and do not. helm starts with a clean environment that WAVE builds for the call: its configuration, cache, data, registry and repository locations point at a directory that lives only as long as the call, helm runs inside that directory, and nothing else from the WAVE host reaches it except the proxy of the Proxy setting when that is on, so nothing of the run persists on the WAVE host or on the execution host and no login stored there is used (REQ-3.5.3.6). From WAVE a private API server is reached through the SSH Tunnel, as for every K8s block. Inside a Remote Execution container the same logic runs on the execution host and calls that host's helm, so the host needs a Python interpreter and helm. Only structured data crosses the boundary: the Result table, the parsed release and every secret registration are reconstituted on WAVE. A helm run on WAVE is owned by the block that started it: helm and anything it starts run in one process group of their own, and a Stop, a timeout or a server shutdown ends that group, so a stopped block never leaves a helm running behind it. Inside a Remote Execution container the execution host's worker holds that same ownership over the helm it started.
:::

### What Helm gets from the machine

::: details
Helm starts with a clean environment for each call. It does not see the Helm settings, the stored logins or the proxy variables of the WAVE host. Its working files are gone after the call.

Helm takes the address of the cluster, the credentials, the CA certificate, the TLS server name and the choice to check the certificate from the session. When the session has no CA certificate, Helm trusts the certificates that you chose in the [certificate settings](../guide/14-settings/03-certificates.md). The cipher suites and the TLS versions that you set for the session do not apply to Helm.

On the WAVE host, Helm follows the proxy settings of WAVE for the cluster and for the source of the chart. The run log says when Helm used the proxy. In two cases, the source of the chart always connects directly. See [Helm and the proxy](../guide/14-settings/04-proxy.md#helm-and-the-proxy).

On a remote host, Helm uses the proxy variables of that host.

::: design
**REQ-3.5.3.6**

Helm starts with a clean environment that WAVE builds for each call, never with the WAVE host's: the session's cluster settings as a kubeconfig written for that one call, WAVE's own per-call folders for helm's configuration, cache, data, registry logins and repositories, the PATH helm needs to find itself, and the proxy route WAVE decides for the call. Nothing else from the WAVE host reaches helm: no helm overrides of the cluster connection, the storage driver or the history limit, no discovery cache from the account's home folder, and none of the WAVE host's own proxy variables. helm runs inside its per-call folder, so a chart name never resolves against the folder WAVE was started from.

**Proxy**: Helm is a separate program that makes its own connections, so WAVE decides the route by the Proxy setting's one route decision (REQ-4.7.14) for the two addresses it knows, the cluster and the chart source (a chart repository, a chart URL or an OCI registry), and hands helm the result. When the chart source goes through the proxy, the clean environment carries the proxy variables. The cluster's route is written into the kubeconfig WAVE generates for the call; when the cluster connects directly while the chart source is proxied, the cluster's host is the one NO_PROXY entry helm is given. Any other host helm contacts during a download takes the chart source's route. helm cannot keep the two routes apart when the cluster connects directly and the chart source's host is the cluster's host, or a name under it, on the same port: the chart source then connects directly too, and the run log says so. A chart source on a local address is never proxied by helm, whatever "Use the proxy for local addresses too" says, and the run log says so. A block run on the WAVE host whose chart or cluster traffic went through the proxy says so in the run log.

**Remote hosts**: Inside a Remote Execution container the same clean environment is built on the execution host, keeping only that host's own proxy variables, because a remote host keeps its own proxy settings.
:::

::: design
## Design decisions

| ID | Decision |
|----|----------|
| HELM-1 | Helm blocks call the machine's own helm. Helm Path (Advanced, empty by default) names the executable; empty means `helm` on the PATH of wherever the block runs, a bare name is looked up on that PATH, an absolute path is called as given, and a relative path starts at the home folder of the account the block runs as, as the row's help says. Nothing is shipped, nothing else is searched, no system-level setting exists |
| HELM-2 | No Helm block carries a wait row. Readiness composes from Helm Status or K8s Get under Wait Until; helm's own default of not waiting is kept |
| HELM-3 | Atomic and Cleanup on Fail live in Failure Handling above On error: they are helm's own repair after a failure, and the group reads "what helm does on failure, then what WAVE does with it". Rollback has Cleanup on Fail only; Install has Atomic only |
| HELM-4 | Reuse Values and Reset Values uncheck each other: ticking one clears the other, both stay enabled, both may be off, never both on. No disabled state, no hidden row |
| HELM-5 | Chart-repository credentials and trust (Repository Username, Repository Password, Repository CA Certificate, Verify Server Certificate on) sit in their own collapsed Auth & TLS group on Install and Upgrade, separate from the cluster trust the session carries. A Repository CA Certificate set is the only certificate trusted for the repository; left blank, the repository is checked against the Additional Certificates and the public authorities chosen in Settings > Network > Certificates. A private chart, OCI registries included, is pulled with these credentials only: registry logins stored on the WAVE host are ignored |
| HELM-6 | Release blocks report one Result whose type follows Output Format (Table default: Name, Namespace, Revision, Updated, Status, Chart, App Version; Map / JSON / YAML: the full release document) plus a Status scalar. There is no Revision output |
| HELM-7 | Helm Test reports one Result row per test hook (Name, Kind, Phase, Started, Completed) and a Logs output shown only while its Logs toggle is on; a failed test under Record and continue still fills both |
| HELM-8 | Create Namespace sits in Advanced directly under Namespace; on Upgrade it renders only while Install if missing is on, as helm applies it only then |
| HELM-9 | Timeout is helm's own operation timeout, 300 by default, on every block but Status, whose Timeout is WAVE's request bound at 30. On every block it is also the wall-clock bound: the block is stopped the moment it runs out, with no hidden grace |
| HELM-10 | Uninstall carries Keep History, Ignore Not Found and Cascade (background default) - the same rows and defaults as K8s Delete where helm has the flag - and reports the shared core only |
| HELM-11 | The six Helm blocks form their own palette category "Helm", placed after Kubernetes and before Data, with its own color (indigo), so the Kubernetes verbs keep their twelve and helm reads as the separate tool it is |
| HELM-12 | Cleanup Timeout, 300 by default, buys helm the room to undo a failed write after Timeout has fired, and the block's whole bound is the two added together. It sits in Failure Handling directly under the flag that earns it and renders only while one is ticked - Atomic on Install, Cleanup on Fail on Rollback, either on Upgrade - so a block with no cleanup to do is bounded by Timeout alone. It is a WAVE execution bound like On error, not a helm flag, so the helm-parity rule is untouched |
:::
