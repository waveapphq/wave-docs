# Checks and dependencies

::: basics
WAVE checks a Function before it saves it, and again when a run uses it. So you can fix a mistake while you build the Function. WAVE also makes sure that everything the Function needs is there.

::: details
A check answers two questions: is the Function complete, and can other Tests use it? WAVE checks a Function at two moments:

- **When you save or change it**: You see the mistakes early and fix them in the editor.
- **When a run uses it**: Something can change after the save. For example, a plugin or another Function that it needs is gone.

::: design
Function validation enforces that a saved Function is internally consistent and externally usable. Validation runs at composition time (when the Function is saved or modified) and again at runtime (when the Function is invoked). The two phases share their underlying rules; the composition-time pass catches errors early so authors fix them in the editor, while the runtime pass guards against any drift that might have been introduced after the composition-time check (a referenced Function or plugin removed from the library, for instance).
:::

## What WAVE checks

::: basics
WAVE looks at the inputs and outputs of the Function, at the settings of each Block in it, and at the flow between the Blocks. A Function can use only its own inputs, outputs and local variables.

::: details
| What | The rule |
|---|---|
| Name | The Function has a name. |
| Inputs and outputs | Each one has a name and a type, and each input says if it is optional. No two have the same name. |
| Plugins and Functions inside | Each plugin exists in WAVE. Each Shared Function is in the library, and each Local Function is in the Test. |
| Settings of a Block | The rules are the same as for a Block in a Test. Each required setting has a value, and each value is well formed. A setting that the Block does not have is an error. |
| Values | A value fits the type of its setting, the allowed values, and the minimum and maximum. |
| Outputs of a Block | The variable that takes an output [fits the type](../06-variables/10-block-outputs.md#store-an-output-in-a-variable) of that output. |
| Variables | A Block reads only the inputs, the outputs and the local variables of its own Function. It never writes to an input. |
| Flow | The flow reaches each Block from the start. Each connection joins lanes that fit together. A Try / Catch with 'Catch' on has a Block in its catch path. |

These rules need more words:

- **Missing plugin or Function**: The error names what is missing and the Block that uses it.
- **Required input**: The settings of a Function Block are the inputs of the Function that it runs. You must set each Required input. Its default does not count as a value.
- **Optional setting**: An empty one is not an error. It takes its default when the Block runs, or null when it has no default.
- **Disabled Block**: WAVE does not check its settings.
- **Type**: An array, a map or a table must also match in its structure.
- **Expression**: WAVE checks its result when it can tell the type. In other cases, it checks the value when the Block runs.
- **Shared Function inside**: WAVE takes the inputs and outputs of the version that the Block uses. A variable that you create from an output gets the type of that output.
- **Variable from outside**: The variables of the system, the Regression, the Suite and the Test do not exist inside a Function. The error says that you must declare the name as an input, an output or a local variable.
- **Note**: A [Note](../../blocks/02-controls/12-note.md) with no connection is no error. With a connection, the flow must reach it like any other Block.
- **Wait Until in Watch mode**: A save removes the retry connection of a [Wait Until](../../blocks/02-controls/08-wait-until.md) in this mode. If that was the only way into a Block, the error of that Block names the connection.

::: design
**REQ-3.1.2.4** Function validation before save

**Required-field validation.** The Function must have a name conforming to the project's naming convention, a non-empty internal subgraph (at least an entry point and one Block, depending on the chosen composition rules), and a fully described input and output contract. Each input and output entry must carry a name, a type from the supported type set, and the optionality flag (for inputs). Missing or malformed metadata produces structural errors.

**Reference existence checks.** Every plugin used by an internal Block must resolve against the plugin registry. Every Published Function used by an internal Function Block must resolve against the Functions library by identifier. Unresolved references produce errors identifying the missing entity and the internal Block whose reference is broken. References to Local Functions are validated against the owning Test's embedded definitions.

**Field completeness.** Every Block inside the Function - plugin, control or Function Block - is checked by the same per-Block field check as at the Test root. A Function Block's fields are the declared inputs of the Function it runs, so a Required input left not set is an error exactly like a required plugin setting; a Required input's default never counts as set. A value or expression present must be well-formed, and a stored field the Block does not declare is an error. An optional field left not set takes its default when the Block runs, or null when there is none, and is not an error (see REQ-3.1.3.21).

**Type compatibility of fields.** Each field's value must be compatible with the type declared on the field, checked by the same check every Block gets: type fit, allowed values, and minimum and maximum, with one set of messages. Compatibility is exact match for primitive types and structural conformance for collection and tabular types. A literal that does not fit is a composition-time error; an expression is reported when its result type can be inferred, and is otherwise checked once it is evaluated when the Block runs. Each output binding's destination is checked against the declared output type, for Function Blocks as for plugin Blocks.

The settings of a disabled Block are not checked.

**Shared-instance contract resolution.** A reference to a Published Function resolves its input and output contract from the specific pinned version in the library, and that resolved contract is the Function Block's field list, checked by the same field checks applied to Local Functions and to every Block. A variable produced from a Shared Function Block's output binding takes the declared type of that output rather than defaulting to an untyped value.

**Variable scope discipline.** Internal Blocks that reference variables must reference only names declared in the Function's scope: its declared inputs (read), its declared outputs (read or write), and its own local variables. References to external scopes (system, regression, suite, the Test around the Function) are errors. Writes to a declared input are errors. This enforces the isolation contract at validation time so violations are caught before they reach runtime.

**Function-scope references.** Inside a Function body the only names in scope are the Function's declared inputs, its declared outputs, and its own local variables; external scopes (system, suite, regression, and the Test around the Function) are invisible. A reference that does not resolve within that scope is an error whose message names the isolation boundary, so a no-code author understands that the missing name must be declared as an input, output, or local rather than inherited from the Test.

**Flow consistency.** The internal subgraph must form a valid workflow: every Block reachable from the Function's entry, except a Note with no connection, which is an annotation beside the flow (a Note that has a connection but that the entry never reaches is unreachable like any other Block), every edge connecting compatible Block ports, every control flow construct properly paired (try with catch, loop with body). When the save removes the retry connection of a Watch-mode Wait Until and that connection was the only one into a Block, the finding for that Block names the removed connection as the reason it is unreachable. When the save succeeds, a library save, a new library version and the publish of a Local Function list each connection they removed in the same repair record a Test save carries, and a batch create lists that record under each Function it created; a connection removed from a body the flow holds also names the Function Blocks that hold it, outermost first. Structural workflow validation reuses the same logic the platform applies to Test workflows; Function authoring inherits the Test workflow rules.
:::

## When a check stops you

::: basics
An error stops the save. A warning stops nothing.

::: details
| Result | What happens |
|---|---|
| Error | WAVE does not save the Function. For a Local Function, it does not save the Test. |
| Warning | WAVE saves the Function. The [warning](#inputs-and-outputs-that-nothing-uses) shows in the Console when the Function runs. |

WAVE uses the same check when you save, open, import or run a Test. So a Test that you can save does not fail only at the run because of a wrong name or expression. [Checks before a run](../05-workbench/10-check-a-test.md) shows the windows that list the errors.

At a run, WAVE checks again what can change after a save:

- The plugins and Functions that the Function needs are still there.
- The values that WAVE could not know at the save fit their types.

If one of these checks fails, WAVE refuses the run, or the Function Block fails with an error that says why. No Block inside that Function runs then.

::: design
**REQ-3.1.2.4**

Save-time validation rejects a Function definition that is structurally incomplete or semantically inconsistent. The validation pass produces a list of findings categorized as errors (blocking) or warnings (advisory but non-blocking). A Function with any errors cannot be saved; a Function with only warnings is saved, and the warnings show in the run log.

**Errors versus warnings.** Errors block save: a definition with errors does not reach storage. Warnings do not block save and show in the run log on every run of a Function Block. The distinction follows the principle that the platform refuses to persist a broken definition but does permit definitions with advisory concerns the author has chosen to accept.

**Canonical validation pipeline.** A single validation pass underlies every surface that checks a Test: explicit Validate, Save, Load, Import, and Run all route through the same Block-walking pipeline, so a definition one surface accepts no other surface silently rejects. The pipeline is the single point at which structural, reference, field, scope, and version checks are applied, and it produces one findings list (errors and warnings) regardless of surface.

**Save and Run consistency.** The reference and expression-resolution checks that determine whether a Test can execute are applied at save time as well, so a Test that saves cleanly cannot fail validation only at Run. The set of checks is identical across the two surfaces; the only difference is the moment of evaluation.

**Runtime revalidation.** When a Function is invoked, the platform revalidates the parts of the contract that could have drifted since save: reference existence, plugin and Function registry membership, and field type compatibility for values that were not statically resolvable at save time. Runtime validation failures abort the invocation with a clear error and do not produce partial execution side effects.
:::

## Find the Block with the problem

::: basics
A Function with a problem inside shows a red triangle on the canvas. Open it, and follow the triangles down to the Block.

::: details
WAVE checks every Function inside your Function too, at any depth. When you open a Test, a [red triangle](../05-workbench/10-check-a-test.md#the-red-triangle-on-a-block) shows on each Block with a problem and on every Function around it. So you see on the main canvas which Functions hold a problem before you open them.

The list of problems gives the place of each one. It names the Functions around the Block, from the outside in, and then the Block. The names of the Regression, the Suite and the Test are not in the list.

A Function gets a row of its own only when it has a problem itself, not when a Block inside it has one.

**While you edit a published Function**: A Block that misses a required setting shows the red triangle too. Point at it to see the list 'Configuration incomplete'. When you edit the Function inside a Test, the Function Block that holds it also shows the triangle.

When you [opened the Function from the library](02-use-a-function.md#open-a-function-from-the-library), 'Run' and 'Debug' do not start while such a Block exists. A window with the title 'Cannot Run Function' or 'Cannot Debug Function' names the Block and the setting.

::: design
**REQ-3.1.2.4**

**Recursive descent and the issue path.** The pipeline descends Function bodies to any nesting depth. A Local Function embedded in a Test is walked into; a Local Function embedded inside that body is walked into in turn, with a defensive depth bound that protects against pathological or self-referential structures. A library Function save and a run of a Function on its own walk the bodies the Function's flow holds by the same descent, so a body is checked the same way whether it sits in a Test or in a library Function, and the Function's own flow counts as a body for the edit-mode draft rule below. Every finding carries the location trail from the root canvas to the element that produced it: an ordered path of the enclosing Functions and the offending leaf, each entry identified by its on-canvas identity and label. The trail excludes the regression, suite, and test ancestors, which are implicit. A Function that merely contains failing descendants is not itself a finding; only true leaves and the Functions that directly fail report a row. A reference to a Published Function inside a path is identified by its library Function name, not the Function Block's label.

**Ancestor alert propagation.** When a Test loads, the alert state of any failing element propagates up its chain of enclosing Functions to the root canvas. An outer Function carries an alert whenever any element within it, at any depth, has an issue, and an element that fails in its own right also carries the alert. The author therefore sees at the top level which Functions contain problems before drilling in.
:::

## Errors when you publish

::: basics
When WAVE refuses to publish, it tells you what is wrong. Fix it and publish again. Nothing is stored until all is right.

::: details
A publish checks the Function itself, and then the Function against the library:

- The inputs and outputs have names and types, no name is there twice, and the flow is well formed.
- No other Function in the library has the same name. Capital letters make no difference.
- The version is well formed.
- The Function does not lead back to itself through other Functions.

One error is enough to stop the publish. The way you see it depends on the error:

| Error | What you see |
|---|---|
| In a Block inside the Function | The window 'Cannot Publish Function', with a row for each error. Each row shows the Block and the message. The publish window stays open behind it. |
| With one message and no Block, such as a name that is taken or a Function that leads back to itself | For a first publish, one line in the publish window. For a new version, one line in the window 'Publish a new version?'. |

The window 'Cannot Publish Function' is the same for the first publish, for a new version and for a publish from the library.

You cannot publish while a Shared Function inside yours still has a [draft](04-publish-and-versions.md#edit-a-published-function). First publish that draft or drop it. A published version never changes, so it must not hold unfinished work. WAVE also refuses to save a Test while a Local Function in it holds such a draft.

See [Publish a Function](04-publish-and-versions.md) for the steps.

::: design
**REQ-3.1.2.4** Function validation before save

The library entry is validated atomically as part of publish. Two validation passes run before the entry is written: a structural pass (inputs and outputs have names and types, names are unique within the Function's parameter namespace, the workflow is well-formed) and a graph pass (the new dependency graph remains acyclic across the entire library). Either pass returning errors aborts the publish. When the errors belong to Blocks inside the Function, the Unified Validation Modal titled "Cannot Publish Function" lists one row per error with its Block and message, over the publish dialog that stays open behind it ([Checks before a run](../05-workbench/10-check-a-test.md)); this holds for the first publish, the edit-mode publish and the publish from the library View. A refusal with one message and no Block, such as a name already taken or a circular use, stays a one-line error in the publish dialog.

The structural validator is the same one used by the Function-canvas save flow (the REQ-3.1.1.5 path) so a Function that passes Test-level validation does not need to re-prove its body shape at publish time - only the library-level invariants (name uniqueness case-insensitive, version well-formed, dependency graph acyclic across the library) need fresh checks.

**Missing settings while a Function is edited**: While a library Function or a Shared Function is edited, a Block in its body that misses a required setting shows the same alert as on a Test and in a Local Function: the badge `Configuration incomplete` with the list of what is missing ([Checks before a run](../05-workbench/10-check-a-test.md#the-red-triangle-on-a-block)). For a Function edited from inside a Test, the Function Block that holds it shows the alert too. Run and Debug of a Function opened on its own are refused while such a Block exists, with the window a Test gets, titled `Cannot Run Function` or `Cannot Debug Function`, naming the Block and the setting.

**Publishing a body that contains an edit-mode draft.** A Function cannot be published while any Function nested in its body is itself an unresolved edit-mode draft. Freezing such a body would capture work-in-progress inside an immutable version, so the recursive validation descent treats a nested edit-mode draft as a publish-blocking error and directs the author to resolve the nested draft - by publishing or dropping it - before the outer publish proceeds.

A save of a Test refuses an edit-mode draft inside a Local Function too.
:::

## Inputs and outputs that nothing uses

::: basics
When no Block uses an input, or no Block writes an output, the Console shows a warning. The Function still runs.

::: details
An output that no Block writes returns its default, or null when it has no default. An input that no Block uses means that the Function is not finished or has a mistake. Both give a warning in the [Console](../09-run-and-debug/07-console.md). They never stop a save, a run or a publish, because you can declare inputs and outputs before you build the Blocks.

The warning names the input or output and the Function, and its source is the Function Block. It shows once in each run of a Function Block, at its start, also when a Block inside the Function fails later. It shows for Local and Shared Functions, with or without a default.

While the Function is open on the canvas, the [Variable Manager](../06-variables/01-variable-manager.md) shows the badge 'Unused' on a name that no Block and no other variable refers to.

An input counts as used when one of these reads it:

- A setting of a Block: an expression, a `{{ }}` piece, an entry of an array or a map, a condition, or a setting that takes the name of a variable.
- A row of a [Variable Setter](../../blocks/02-controls/11-variable-setter.md).
- A setting of a Function Block inside the Function.
- A local variable or an output of the kind Expression or Template.

An output counts as written in these cases:

- A Block puts one of its own outputs into it.
- A row of a Variable Setter writes it.
- It is of the kind Expression or Template.

A name inside a quoted text does not count as a use. A Block that is disabled counts for nothing, because it never runs. A Block that the flow does not reach still counts, because it has an error of its own. An output that returns null on purpose, such as an empty cell from a query, gives no warning.

::: design
**REQ-3.1.2.4**

**Unused parameter warnings.** An output no block in the Function writes returns its default, or null when there is none, so the Function Block's output binding may behave unexpectedly; an input no block uses means the Function is unfinished or wrong. Both are reported as a warning in the run log on every run of a Function Block (REQ-3.1.2.7), in the Function editor nothing but the `Unused` badge of the Variable Manager (VMGR-105) marks them, and neither blocks saving, running or publishing the Function, because a contract may legitimately precede the implementation that fills it.

**REQ-3.1.2.7** Run-log warning for an unused input or an unwritten output

The warning is about the Function's definition, not about one Function Block, so every run of a Function Block writes a warning-level entry to the run console log for each input no block in it uses and for each output no block writes, whatever the Function Block sets and whether or not the parameter has a default. The entry names the parameter and the Function, and its source is the Function Block. It is printed once per run, when the Function Block starts and before its fields are resolved, so a run that is refused or whose body fails still shows it. Local and Published Functions alike carry it, and the Function editor shows nothing for it but the `Unused` badge of the Variable Manager (VMGR-105).

An input counts as used when a block that is not muted reads it: an expression or a `{{ }}` piece in a setting, an entry of a map or list setting, a reference setting, a condition row, a Variable Setter row, or a field of a nested Function Block, and equally when a Function-local Expression or Template variable or an Expression or Template output names it. A name that only appears inside a quoted string does not count. An output counts as written when a block that is not muted assigns it, through an output binding or a Variable Setter row that targets it, and an Expression or Template output counts as written by its own kind (REQ-3.1.2.8). A muted block counts as neither a use nor a write, because it never runs; a block that no path reaches still counts, since an unreachable block is reported as an error of its own (see [Flow consistency](#what-wave-checks)). A null value an output legitimately returns, such as a null cell from a query, is never a reason to warn.
:::

## What a Function needs

::: basics
A Function can use plugins and other published Functions. If one of them is missing, the Function cannot run, and the error names what is missing.

::: details
The things that a Function needs are its dependencies. There are two kinds:

- **Plugins**: each plugin that a Block in the Function uses.
- **Functions**: each published Function that the Function runs.

WAVE finds them in the Blocks of the Function, so you never fill in a list. An import does the same and does not rely on the list in the file. A Local Function inside your Function is a part of it and goes where your Function goes.

A Function can need another one that needs a third one, and so on. If a plugin or a published Function is missing at any level, WAVE refuses the run, or the run fails when it gets there. The error names what is missing.

When you [make a Function Local](04-publish-and-versions.md#make-a-function-local-again), the copy needs the same things as the version that it came from. That changes as you edit the copy. When you publish the copy as a new Function, only what it uses then counts.

::: design
A Function's implementation may invoke plugins, controls, and other Functions. Those invocations form a set of declared dependencies that describe what the Function requires in order to be loaded, validated, and executed. The dependency model is explicit and inspectable: every external reference a Function makes is recorded in the Function's metadata so that consumers and tooling can reason about reachability and integrity without scanning the entire subgraph.

**REQ-3.1.2.3** Function dependency specification

Functions declare their dependencies as part of the Function definition. Two dependency categories exist: plugin dependencies enumerate the plugins the Function's internal Blocks use; Function dependencies enumerate the other Functions its internal Function Blocks run. Both categories are derived from the Function's subgraph at save time and stored alongside the definition for fast reference.

**Plugin dependencies.** Each plugin invoked anywhere in the Function's subgraph contributes a plugin dependency entry. The entry records the plugin's stable identifier as understood by the plugin registry. Plugin dependencies surface when the Function is loaded: the platform verifies that every dependent plugin is present and reports any missing plugins as validation errors before the Function is permitted to execute.

**Function dependencies.** Each Published Function invoked anywhere in the Function's subgraph contributes a Function dependency entry. The entry records the Published Function's library identifier. Local Functions invoked from within a parent Function are not Function dependencies in this sense: they are embedded definitions, not references, and travel with the parent Function's own definition. Only Published Function references produce dependency entries, because only those references rely on the existence of an external library entry.

The Function dependency entries are derived from the subgraph whenever a Function is published or imported; a list of Functions supplied by a client or a file is never taken as given.

**Transitive resolution.** When a workflow executes a Function, the platform resolves the Function's direct dependencies, then the dependencies of those dependencies, and so on. The full transitive closure of Function and plugin dependencies must resolve successfully before execution proceeds. If a transitively required Published Function or plugin is missing, the Function fails to load with an error identifying the missing dependency and the path through which it was reached.

**REQ-3.1.2.3** Function dependency specification

Each Function definition carries a `dependencies` record listing the plugin ids and Function ids referenced inside its workflow. The publish flow does not collect this from the user - it is inferred from the workflow body at publish time. Dependencies are stored on the library entry alongside the workflow so a consumer reading a published Function can determine, without recursive expansion, which plugins and which other published Functions it transitively requires.

**Dependency drift on detach and publish.** When a Local Function is detached from a Published Function, the detached copy inherits the Published version's dependency declaration. As the author edits the detached copy, its dependency set may change (new plugins introduced, new Function references added or removed). When the edited copy is subsequently published as a new library entry, the new entry's dependency declaration reflects the edited subgraph; it does not inherit the original Published version's dependency list.

**Responsibility for the fields of each Block.** Dependency declarations cover what a Function references; the Function is also responsible for setting the required fields of each internal plugin Block and Function Block. Validation of those fields is covered under [composition-time validation](#what-wave-checks), not under the dependency declaration itself. The dependency entry says "this Function runs Function X with library identifier id-of-X"; it does not say how X's inputs are set, which is held in the fields of that Function Block.
:::

## A Function cannot run itself

::: basics
You cannot put a Function inside itself, also not through another Function. WAVE refuses it on the canvas or when you publish.

::: details
WAVE refuses a Function that runs itself, at two moments:

| When | What WAVE does |
|---|---|
| You add a Function inside itself, at any depth | WAVE does not add it and shows a notice. |
| You publish a Function that leads back to itself through other published Functions | WAVE refuses the publish. The error names the Functions of the circle in order. |

The publish check is only for published Functions, because nothing outside its own Test can use a Local Function. WAVE also refuses a circle that comes in with an import or in a file that you edited by hand.

::: design
**REQ-3.1.2.3**

**Circular dependency detection.** A Published Function must not, directly or transitively, invoke itself. The dependency graph among Published Functions is a directed acyclic graph; cycles are detected at save time when a Published Function's definition is added to or updated in the library. Attempting to publish a Function whose subgraph would introduce a cycle is rejected with a validation error that names the cycle's participants in order. Local Functions are exempt from cycle detection on their own because a Local Function cannot be referenced by anything outside its owning Test; the rule binds when the Function becomes Published.

**REQ-3.1.2.4**

**Circular dependency detection.** When a Function is being saved into the Published library, the Function's transitive dependency graph is recomputed and checked for cycles among Published Functions. A cycle produces a save-blocking error that names the participants and the path. Local Functions are exempted from this check because they cannot participate in library-scope cycles by definition.

**Self-reference and circular nesting.** Beyond the library-scope cycle check, the platform refuses to compose a Function into itself - directly or transitively - at the moment the nesting is created on the canvas, not only at publish time. Dropping a Function into a body that is the same Function, or into a body that already contains it anywhere in its subgraph, is rejected with a message naming the offending Function. The same self-referential structure is independently caught by the recursive validation descent, so a cycle introduced by any other path (import, hand-edited file) is reported as an error rather than walked without bound. This complements the library-scope circular-dependency check: that check governs published entries, while this guard governs the composition graph as the author builds it.

**REQ-3.1.2.3**

Dependency resolution at the library level is what enables the circular-dependency detection described in REQ-3.1.2.4: a publish-time scan of the dependency graph rejects a publish that would close a cycle.
:::

## See where a Function is used

::: basics
The page of a Function shows how many Tests and Functions use each version. You can still delete a version that is in use.

::: details
The [page of a Function](05-function-library.md#look-at-one-function) shows, for each version, how many Tests and published Functions use it, and a list of them. Click a name in the list to open it.

The list only informs you. You can always [delete](05-function-library.md#delete-a-function-or-a-version) one version or the whole Function, also when something uses it. A Test that uses it then does not save or run until you [fix the Block](04-publish-and-versions.md#fix-a-missing-version).

A published Function counts only when its latest version uses the version that you look at.

::: design
**REQ-3.1.2.3**

**Usage surfacing in the library.** The Function detail page surfaces, per version, the consumers that reference that specific version: the Tests whose canvas pins it and the Published Functions whose body references it. Usage is presented as a count with a click-through list and is informational rather than a gate. Deletion - of a single version or of the whole Function - is always permitted regardless of usage; removal never cascades into or mutates the consuming Tests. A consumer left pinned to a removed version is not silently broken: the version-availability validation surfaces a missing-version alert on that consumer's load, save, and run, so the author resolves or re-pins it deliberately.

A published Function counts as a consumer only through its latest version.
:::
