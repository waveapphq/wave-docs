# Change a cluster

::: basics
Four Blocks change a Kubernetes cluster. K8s Apply creates and updates objects, and K8s Delete removes them. The other two work on a workload, such as a Deployment, which runs your pods. K8s Scale sets the number of its replicas, which are copies of the same pod. K8s Rollout restarts the workload or rolls it back.

For example, change a ConfigMap, restart the service that reads it, and check how the service behaves.

::: details
Four Blocks change a Kubernetes cluster:

| Block | What it does |
|---|---|
| K8s Apply | Creates and updates objects, from a manifest or from a short form. |
| K8s Delete | Removes one object by name, or the objects that match a selector, which picks objects by their labels. |
| K8s Scale | Sets the number of replicas of a workload. A workload, such as a Deployment, runs pods, and its replicas are copies of the same pod. |
| K8s Rollout | Restarts a workload, tells the state of its rollout, or rolls it back. A rollout replaces the pods of a workload step by step. |

The Blocks work with kinds of objects, so there is no special Block for a ConfigMap, a Secret or a Deployment. For a ConfigMap, for example, use K8s Apply to create or change it, K8s Get to read it and K8s Delete to remove it.

Each Block needs the session of a [K8s Connect](01-connect-to-a-cluster.md) Block. To see the result of a change, [read from the cluster](02-read-from-a-cluster.md) after it.

The outputs 'Error' and 'Reason' are there only when 'On error' is 'Record and continue'. See the [settings that all Kubernetes Blocks share](index.md#shared-settings).

::: design
**REQ-3.5.2.1** ConfigMap CRUD operations

ConfigMaps are covered by the kind-agnostic verbs. K8s Get reads them - one by name, a filtered set by label selector, or the whole list - and its structured result feeds assertions and downstream configuration directly. K8s Apply creates and updates them, either from a manifest or from the ConfigMap form, whose key-value editor spares the author from writing YAML for the common case; by default Apply updates an object that already exists, and it can instead be told to treat an existing object as a failure. K8s Delete removes them; a ConfigMap that is already gone is an error unless Ignore not found is ticked, which turns it into a pass with a count of zero.
:::

## Create or update objects

::: basics
In K8s Apply, paste a manifest, which is the YAML or JSON text of the objects, or fill in a short form. The form builds a ConfigMap, a Secret or a Job. When the object already exists, K8s Apply updates it.

::: details
'Define with' sets where the object comes from:

| Define with | What it applies |
|---|---|
| Manifest (the default) | The manifest that you paste, as YAML or JSON. |
| Form | One object, built from the fields that you fill in. |

The form builds one of these kinds:

| Kind | What you fill in |
|---|---|
| ConfigMap | Keys and values. You write no YAML. |
| Secret | The type and the data. See [Secrets](#secrets). |
| Job | 'Job from' is 'Image' or 'CronJob'. Give the image to run, with a command if you want, or the name of a CronJob that you want to run now. |

For any other kind, such as a Deployment, an Ingress or a Namespace, write a manifest. Use a manifest also for a Job that needs environment variables. To test a CronJob, start the existing one with the Job form.

'If exists' sets what happens when the object is already there. With 'Fail', an object that exists is a failure. With 'Update', the default, K8s Apply merges your object into the one that is there, field by field. When another tool wrote a field before, K8s Apply still writes your value and reports no conflict.

These rules hold for a manifest:

- **Several documents**: WAVE applies them in order. When one fails, the ones before it stay applied, and 'Count' says how many.
- **Spelling**: A field that the cluster does not know is an error, so a spelling mistake in a key fails the Block.
- **Dates**: A value that looks like a date stays text.
- **Empty text**: WAVE refuses a manifest with no document before it writes anything.
- **Namespace**: A namespace in the manifest wins over the setting 'Namespace'.

The output 'Summary' has a row for each object, and tells whether it was created or configured. 'Result' holds the objects, in the form that 'Output Format' sets:

| Output Format | What 'Result' holds |
|---|---|
| Map (with the form) | The one object. |
| Array (with a manifest) | An array with one entry for each document. |
| JSON or YAML | Text. |

::: design
| ID | Decision |
|----|----------|
| K8SWRITE-1 | Apply is the family's one create-and-update block, and it writes server-side always. Which mechanism it uses to write is internal and never reaches the sheet: there is no client-side or server-side control, and the one visible consequence, a field-ownership conflict with whatever tool wrote the field before, is resolved silently in the author's favor rather than surfaced as a choice. Client-side apply is also not implementable correctly inside the standard-library-only core the family is built on, so server-side is the honest answer as well as the invisible one. What gets applied is either a pasted manifest, several documents included and applied in order, or a short form that builds exactly one object of one of three kinds: ConfigMap, Secret, or Job either from an image or from an existing CronJob run now. Deployment, CronJob and Ingress forms are not offered - a Deployment generator too minimal to matter, test-created CronJobs an anti-pattern since a test triggers an existing one through the Job option, and Ingress needing a repeating rules editor - and there is no Namespace form because anything useful about a namespace arrives with a quota or a policy object beside it, which is more than one object and therefore a manifest |
| K8SWRITE-2 | Apply's Result takes the type its path yields: a map when a form built the object, an array with one entry per document when a manifest did, and text for JSON or YAML. It is not always an array, though a shape which never changes is easier to index, because a form builds exactly one object and which path the sheet is on is settled while the sheet is being edited, so the type is knowable at design time - the same reason Get varies its own Result type (K8SREAD-6). Output Format is therefore two gated rows sharing one label, the first option reading Map in Form mode and Array in Manifest mode, so the word and the declared type never disagree (K8SREAD-15). Apply offers three formats and not four: Table is absent, because on a write the fact worth reporting is created versus configured, which lives in the cluster's response and not in the object, and Summary already carries it one row per object. The divergence from the read blocks is considered, not drift |
| K8SWRITE-4 | Apply carries no Dry run, and the Job form no Environment. Measured rather than argued: the dry-run flag appears once on the whole kubectl quick reference, and there on run rather than on apply, and not once across 1142 real tests and 154 real CI commands, while kubectl's own job creation has no environment flag at all, so an Environment row would fail the parity rule outright. A manifest carries environment variables for the flows that need them |

'Define with' is 'Manifest' by default, and a namespace in a manifest wins over the setting 'Namespace'. When one document of a manifest fails, the ones before it stay applied, and 'Count' says how many. An unknown field is an error, a value that looks like a date stays text, and a manifest with no document is refused before anything is written.
:::

## Secrets

::: basics
In the Secret form of K8s Apply, type the values as they are, without base64. WAVE hides them in the saved Test and in the run.

::: details
You read, write and delete a Secret with the same Blocks as any other object. WAVE adds each value to the secrets of the run as soon as a Block touches it. When the value reaches an output, it is masked there. This holds for K8s Get, for the form and for a manifest. [Kubernetes](index.md#secrets-in-the-cluster) tells how to use such a value in later Blocks.

The Secret form of K8s Apply does more:

- **Values**: Type each value as it is, not in base64.
- **While you type**: You can read and change the data.
- **After it is stored**: The field shows neither the keys nor how many there are. When you open it again, WAVE asks you to confirm, then clears the stored value, and you type it again.
- **In the saved Test and in a run**: The data is hidden in the saved Test, and masked where a run shows the inputs of the Block.

'Secret Type' offers `Opaque`, `kubernetes.io/tls` and `kubernetes.io/dockerconfigjson`. The default is `Opaque`. For the other two, the form offers the names of the keys that the cluster demands. For another type, such as basic-auth or ssh-auth, write a manifest, with the values in the form that Kubernetes asks for. Kubernetes sets the type when it creates the Secret, and you cannot change it after that.

The text of a manifest stays readable in the saved Test, also when it holds a Secret. Write it as a [template](../../guide/06-variables/08-templates.md), so that each value comes from a secret variable.

The data of a ConfigMap is not a secret and stays readable.

::: design
**REQ-3.5.2.2** Secret CRUD operations

Secrets use the same verbs with the credential treatment described in [Secrets in the cluster](index.md#secrets-in-the-cluster): invisible base64, registration of every value with the run's secret registry the moment a block touches it, and a type row on the Secret form offering Opaque, kubernetes.io/tls and kubernetes.io/dockerconfigjson, defaulting to Opaque. Get reads them, Apply writes them from the form or from a manifest, Delete removes them; the registration is triggered by the kind, so it holds on all three paths. The write path adds the credential treatment the form itself carries: the Secret form's data is a declared credential, so it is readable while the author is typing it, sealed in the saved test and masked on the block's input line, and protected in the sheet once stored, where reopening it clears it for re-entry. The ConfigMap form's data is not a credential and stays readable.

The text of a manifest is not a credential, so it stays readable in the saved Test, with the values of a Secret in it.
:::

## Delete objects

::: basics
K8s Delete removes one object by its name, or all objects that match a selector, which picks objects by their labels. By default, it waits until they are gone. An object that does not exist is an error, but you can allow it.

::: details
| Setting | What it does |
|---|---|
| Delete by | 'Name' removes one object. 'Selector' removes every object of the kind that matches the labels. |
| Ignore not found | Makes a name that is already gone a pass, with 'Count' 0. |
| Cascade | Sets what happens to the [children of the object](#children-of-an-object), such as the pods of a Deployment. |
| Grace Period (s) | How many seconds the object gets to shut down. `0` removes it at once. When it is empty, the default of the kind holds. |
| Wait until gone | Waits until the object is gone, for as long as 'Timeout' allows. It is on by default. |

- **Nothing to delete**: A name that is already gone is an error, as in `kubectl`, unless 'Ignore not found' is on. A selector that matches nothing is always a pass.
- **When the wait takes too long**: The Block fails when 'Timeout' runs out before the object is gone. With 'Record and continue', the Test goes on, and 'Reason' is `Timeout`.
- **Without the wait**: When 'Wait until gone' is off, the Block does not check that the object went away.

### Children of an object

'Cascade' has three choices:

- **'Background'** is the default. The cluster removes the children after the object, so the Block can be done before they are gone.
- **'Foreground'** removes the children first. While 'Wait until gone' is on, the Block waits for them too. Choose it when you want to check that no pods are left.
- **'Orphan'** leaves the children running.

::: design
| ID | Decision |
|----|----------|
| K8SWRITE-5 | Delete keeps Cascade and Wait until gone and drops Field Selector. Cascade is the one delete option whose effect is dramatic - Background, Foreground and Orphan leave the cluster in three different states - and kubectl's own default pair, Background plus wait, returns before the children are gone, so a test asserting that no pods remain needs Foreground and must be able to reach it. Field Selector earns its place on a read block and not on a delete. Deleting a name that is already gone is an error, exactly as it is in kubectl, and Ignore not found is the row that turns it into a pass with a count of zero, while a selector matching nothing is a success without it. No output reports prior existence: it would duplicate Success and, with Wait until gone unticked, would claim something WAVE has not observed |

'Grace Period (s)' sets how long the object gets to shut down, `0` removes it at once, and an empty field keeps the default of the kind. 'Orphan' leaves the children running. 'Foreground' makes the Block wait for the children only while 'Wait until gone' is on. When the wait outlasts 'Timeout', 'On error' decides what happens, and 'Reason' is `Timeout`.
:::

## Scale, restart and roll back

::: basics
K8s Scale sets how many replicas a workload has. K8s Rollout restarts a workload or takes it back to an earlier version. It also tells whether the rollout, which replaces the pods step by step, is done.

::: details
**K8s Scale** sets the count in 'Replicas'. `0` scales the workload down to nothing.

- Under 'Default', 'Kind' lists Deployment, ReplicaSet, ReplicationController and StatefulSet. Use 'Custom' for another kind that can be scaled.
- The Block sets the new count whatever the old one was. The output 'Summary' shows both.
- It does not wait for the pods. To see how many are ready, use K8s Get.

**K8s Rollout** works with a Deployment, a StatefulSet or a DaemonSet. 'Operation' sets what it does:

| Operation | What it does |
|---|---|
| Restart (the default) | Restarts the workload. |
| Status | Tells the state of the rollout in the output 'Status': `complete`, `progressing` or `failed`. 'Summary' holds the message that comes with it. |
| Undo | Rolls back to the revision in 'To revision'. When this is empty, it takes the revision before the current one. |

Only a Deployment can be `failed`. A StatefulSet or a DaemonSet that does not get ready stays `progressing`.

The output 'Status' is there only for the operation 'Status'. After a restart or an undo, use a second K8s Rollout to read the state.

To check a rollout in more detail, read the workload with K8s Get. It gives the replicas that you asked for, the replicas that are ready, the images of the containers and the full status. Repeat the read in a [loop](../02-controls/05-loops.md) and check it with an [Assert](../02-controls/04-assert.md). To see the earlier revisions of a Deployment, read its ReplicaSets with a selector.

::: design
**REQ-3.5.2.3** Deployment management

Deployments are managed by verb rather than by a Deployment-specific block: K8s Apply for manifest-driven create and update, K8s Scale for a replica count, K8s Rollout for a restart, for the rollout's own state (complete, progressing or failed, with the cluster's message), and for rolling the workload back to an earlier revision or to the one before the current, and K8s Get for observation - spec and ready replica counts, container images and the full status object, which combine with loops and assertions into rollout verification. Because the verbs are kind-agnostic, the same blocks scale a StatefulSet or restart a DaemonSet.

For K8s Scale, 'Default' lists Deployment, ReplicaSet, ReplicationController and StatefulSet, and 'Replicas' takes `0`. Its 'Summary' shows the count before and after. For the operation 'Status' of K8s Rollout, only a Deployment can be `failed`. A StatefulSet or a DaemonSet that does not get ready stays `progressing`.
:::

::: design
## Design decisions

| ID | Decision |
|----|----------|
| K8SWRITE-3 | A Secret form's Data is a declared credential on a wire name of its own, while the ConfigMap form's Data is untouched and stays readable. The values are visible and editable while the author is typing them, and protected once stored: the row then carries the shared protected-value affordance instead of the entries, showing neither the keys nor how many there are, and reopening it takes the shared confirmation, which clears the stored value so the author re-enters it. Being a declared credential is what protects it - it is sealed in the saved test and masked on the block's input line and on every other surface where the run is recorded - and every written value also registers with the run's secret registry, so a value that reaches an output is masked there too. Registration alone would not protect them, because it does not cover the block's input line. The Secret's type is chosen from Opaque (the default), kubernetes.io/tls and kubernetes.io/dockerconfigjson, the two typed forms offering the key names the cluster demands for them as quick inserts; basic-auth and ssh-auth are not offered because nothing in core Kubernetes reads them - there they are a labeling convention - so a test that wants one writes a manifest. Kubernetes fixes a Secret's type when the object is created and does not let it change |
| K8SWRITE-6 | Scale carries neither a precondition nor a wait. kubectl's current-replicas precondition is left out, though it is one of only four scale examples in the quick reference: prominence in a reference is not the same as a control WAVE needs, and the tick would cost the sheet a mode and a conditional row to guard against a race a test can check with a read block instead. No wait control appears either, because kubectl's scale waits through a timeout that defaults to zero and carries both the decision and the duration in one value, so surfacing it would put a second duration on a sheet that already has a request timeout. Delete has a wait tick and Scale has nothing because kubectl's delete wait is a plain on-off flag defaulting to on |
| K8SWRITE-7 | Rollout gains Undo and not history. Undo is a real state change with no other route to it, so it earns an operation, and it takes an optional revision, empty meaning the one before the current. Rollout history is already reachable by reading ReplicaSets with a selector, so it does not earn an operation of its own. Rollout's Kind is a fixed list of the three workload kinds that have a rollout - Deployment, StatefulSet and DaemonSet - with no Default / Custom pair, because a kind without a rollout has nothing to restart, report on or roll back |
| K8SWRITE-8 | An output that an input choice invalidates is hidden. An output the chosen mode cannot fill with anything meaningful is absent from the output list in that mode, so nothing can bind it there, while an output carrying a real value in every mode stays unconditional. Two instances exist: Rollout's Status renders only under the Status operation, because after a restart or an undo it would describe the cluster a moment after a write rather than the write itself; and Error and Reason render only under Record and continue, for the binding reason recorded in K8SREAD-14 |
:::
