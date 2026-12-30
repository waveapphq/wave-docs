# How a Function runs

::: basics
A Function holds Blocks of its own, and you use it in a Test as one Block. When the run reaches that Block, the Blocks inside it run. Then the Test goes on with the next Block.

::: details
A Function runs as one unit. The Blocks inside it run, and then the Test goes on with the Block after the Function Block. In the results of the Test, a Function Block looks like any other Block.

To put a Function on the canvas, see [Use a Function in a Test](02-use-a-function.md).

::: design
**REQ-3.2.1.1** Function variant of normal execution

Function instances participate in normal execution (run to completion) via the invocation semantics described on this page. When a workflow author triggers Run on a Test containing one or more Function instances, the workflow engine traverses the Test's graph and, upon reaching each Function instance, performs an invocation following the pipeline in [The steps of a run](#the-steps-of-a-run). The Test's run completes when its terminal state is reached, identical to a Test composed only of plugins and controls; Function instances are not externally distinguishable from any other Block in the run's result.

A Function invocation is a discrete unit of execution with well-defined boundaries. When control flow reaches a Function instance, the platform performs an invocation: it resolves the Function Block's fields, establishes the Function's runtime scope, executes the Function's internal subgraph, collects the declared outputs, and applies the Function Block's output bindings. The invocation completes atomically as seen from the flow the Block sits in: that flow observes that the Function's outputs have been applied to its scope, and execution proceeds to the next Block downstream.
:::

## The steps of a run

::: basics
WAVE first reads the fields of the Function Block. Then it runs the Blocks inside. At the end, it puts the results into the variables that you chose.

::: details
Each time a run reaches a Function Block, WAVE does these steps:

1. It works out the value of each field of the Function Block and gives the values to the inputs.
2. It gives each output its default, or null when it has none.
3. It runs the Blocks inside the Function, from the start of its flow to the end.
4. It writes the outputs to the variables that you chose in the Function Block.
5. It goes on with the next Block after the Function Block.

Blocks work the same way inside a Function as in a Test. Errors, time limits and parallel branches follow the same rules. Three things differ:

- **Variables**: The Blocks see only the [variables of the Function](#variables-inside-a-function).
- **Blocks that the flow does not reach**: In a Test, a run leaves them out. In a Function, each one is an error.
- **Empty catch path**: In a Test, the catch path of a Try / Catch can be empty. In a Function, this is an error when 'Catch' is on.

These errors stop the save. See [What WAVE checks](06-checks-and-dependencies.md#what-wave-checks).

A Local Function and a Shared Function run in the same way.

::: details design
```mermaid
flowchart TD
  accTitle: The steps of a Function run
  A[The run reaches the Function Block] --> B[WAVE works out the fields]
  B --> C[The Blocks inside the Function run]
  C --> D[The outputs go to your variables]
  D --> E[The next Block runs]
  B -->|A field fails| F[The Function Block fails]
  C -->|An error that nothing handles| F
```

::: design
**REQ-3.2.1.1**

**Invocation boundary when the Block runs.** The boundary opens when control flow reaches a Function Block. The platform creates a fresh runtime scope for the invocation; the scope contains the Function's declared inputs (each holding the value of the Block's field, else, for an input that is not Required, its default, else null; a Function Block never fills a Required input from its default), declared outputs (initially set to their defaults, or null when there is none), and a space for the Function's local variables. The runtime scope of the flow the Block sits in is not visible to the new scope; the isolation contract enforces this at both validation and runtime.

**Internal execution.** Once the new scope is established, the Function's internal subgraph begins executing from its entry. Internal Blocks read from the Function's inputs and local variables, produce additional local variables, invoke plugins, controls, and nested Functions, and write to the Function's outputs. The execution semantics inside a Function are identical to the execution semantics at the Test level: same flow rules, same error handling, same retry and timeout semantics on plugin invocations, same parallel and sequential composition. The only behavioral difference is the variable visibility restriction.

The checks of a Function are stricter about the flow than those of a Test: every Block must be reached from the start, and a Try / Catch with 'Catch' on needs a Block in its catch path.

**Embedded local-function wire format.** Local Functions are not stored in the Functions library; their definitions live inside the owning Test's storage as part of the workflow data. A Local Function instance appears in the Test's workflow as a Block whose type identifies it as a Function and whose data carries the full definition inline (input contract, output contract, internal subgraph, declared dependencies). At load time the platform treats the embedded definition the same way it treats a definition fetched from the library, so the execution path is uniform regardless of state. The wire format distinguishes Local from Published purely by the presence of the embedded definition versus a library identifier reference; everything downstream of the resolver is unified.
:::

## Values that go in

::: basics
The fields of the Function Block are the inputs of the Function. The Function gets the values that the fields have when it starts.

::: details
WAVE works out the fields with the variables around the Function Block, as it does for any other Block:

| Field of the Function Block | What the input gets |
|---|---|
| A plain value | That value. |
| A text with `{{ }}` pieces | The text with the pieces filled in. |
| An expression | The result of the expression. |
| An array or a map with expressions in its entries | Each entry, worked out one by one. |
| Not set, or an empty expression | The default of the input, or null when it has none. |

- **Required inputs**: You must set the field of a Required input. A Function Block never uses the default of such an input.
- **Each input on its own**: A field cannot refer to another input of the Function.
- **Copies**: The Function works with the values from the moment when it started. When a variable of the Test changes later, the Function does not see the change.
- **Numbers**: A number keeps its exact value.
- **Secrets**: A secret that you give to an input stays a secret inside the Function. WAVE masks it there by the same rules as in the Test.

The Function Block fails, and no Block inside it runs, in these cases:

- WAVE cannot work out a field.
- The value does not fit the type or the allowed values of the input.
- A field gives null to an input that is Required or that has a default.

The error names the input.

Null inside a value is allowed: an item of an array, a value of a map or a cell of a table can be null. See [Null](../06-variables/09-null.md).

::: design
**REQ-3.2.1.1**

**Field resolution in the flow the Block sits in.** Before the new scope is populated, the platform resolves the Function Block's fields the way it resolves any Block's fields, in the flow the Block sits in. A stored field the Function no longer declares is ignored. A field not set, or holding a blank expression, takes the input's default, never a Required input's. A literal yields the literal; a template fills its `{{ }}` pieces; an expression evaluates over that flow's scope; per-entry expressions in a list or map evaluate entry by entry. Each value is checked against the input's declared type and allowed values once evaluated, then realized by that type, so a Function Block's fields keep exact numbers. Inputs may not refer to each other; each field is resolved independently. A field that fails to evaluate fails the Function Block and names the input, and a whole null given to a required or defaulted input fails it the same way, with the wording every Block uses; in both cases the Function body never starts. A null item, map value or table cell reaches the Function as null (see REQ-3.1.3.21).

**Value copy into the Function's inputs.** After all fields are resolved, the resulting values are copied into the new invocation's input variables. The copy is by value: the Function operates on the values present at the moment the invocation began. Subsequent changes to the variables of the flow the Block sits in during the Function's execution do not propagate into the Function. Attempts by the Function's body to assign to an input are validation errors at composition time; at runtime they cannot occur because inputs are read-only.

**Interaction with secret values.** Secret variables flow through the input mechanism the same way as ordinary values. A Function Block that sets a secret on a Function input passes a secret-typed value into the Function's scope; the Function's internal logic operates on the secret with the same masking and propagation rules that apply at the Test level. The isolation contract does not alter how secrets are masked in logs or treated by downstream plugins.
:::

## Variables inside a Function

::: basics
A Function sees only its own variables: its inputs, outputs and local variables. It cannot see the variables of the Test. So it works the same way in every Test.

::: details
The Blocks inside a Function can use three kinds of variables:

| Kind | What it holds | Can a Block change it? |
|---|---|---|
| Input | A value from a field of the Function Block. | No. A Block that writes to an input is a validation error. |
| Output | A result that the Function gives back. | Yes |
| Local variable | A value that the Function needs only while it runs. It is gone when the Function ends. | Yes |

- **Names**: Use the name of the variable as it is, with no prefix. Two variables of one Function cannot have the same name, also when one is an input and the other an output.
- **Variables from outside**: The variables of the system, the Regression, the Suite and the Test are hidden. A Block that refers to one is a validation error. To use such a value, add an input to the Function and set its field in the Function Block.
- **A Function inside a Function**: The inner Function does not see the variables of the outer one. Set the fields of the inner Function Block to pass values on. This is the same at every depth.
- **The same Function twice**: Each run of a Function has its own variables. Two Function Blocks can run the same Function, also in two branches at the same time, and they do not affect each other.

You see every value that goes into a Function in the fields of its Block, and every value that comes out in its outputs. A new variable in the Test never changes what a Function does.

::: design
Functions enforce a strict variable visibility contract that separates Function-internal state from the scope of the flow a Function Block sits in. The isolation contract eliminates an entire class of composition errors that arise when reusable components share a global variable namespace with the flows that use them.

**Three categories of visible variables inside a Function.** When the body of a Function executes, exactly three categories of variables are visible to its internal Blocks. Declared inputs are read-only and carry the values of the Function Block's fields; an optional input the Block leaves not set takes its default, or null when it has none, and a required input must be set (see REQ-3.1.3.21). Declared outputs are write-targets: the Function's body assigns values to them during execution and the runtime reads each output's final value on return and propagates it to the flow the Function Block sits in through the Block's output bindings. Locals are mutable per-invocation variables the Function uses for intermediate computation; they exist only for the lifetime of one invocation.

**Single per-Function namespace, no prefix on references.** Inputs, outputs, and locals share a single per-Function namespace. Inside the Function, expressions and Block fields reference each variable by its bare name; there is no `input.` or `output.` syntactic prefix to write or maintain. Two variables in the same Function cannot share a name regardless of their direction (a Function cannot declare an input and an output that share a name, and a local variable cannot collide with a parameter name). The runtime resolves each reference against the Function's declared schema to determine direction and enforce it: writing to an input is rejected with a validation error.

**External scopes are hidden.** The system, regression, suite, and enclosing Test variable scopes are not visible from inside a Function. References to those scopes from within a Function's body are validation errors. A Function that needs a value from one of those scopes must declare it as an input and have the Function Block set it explicitly. This rule applies uniformly: there is no escape hatch, no implicit inheritance, and no scope walk.

**Local variables.** A Function's body may produce intermediate variables during execution (results of plugin invocations, control flow accumulators, computed expressions). Those locals exist only within the Function invocation's runtime scope. They are not part of the declared input or output schema, are not visible to the flow the Function Block sits in, and are discarded when the Function returns. Two concurrent invocations of the same Function (for example, two instances on a parent canvas, or one instance reached through different parallel branches) do not share local state.

**Why isolation matters.** The isolation contract makes Functions safely reusable: a Function authored once and dropped anywhere behaves identically regardless of what variables happen to exist in the flow the Function Block sits in. There is no risk that adding a variable to a Test will silently change the behavior of a Function the Test invokes, because the Function never sees that variable. There is no risk that two Function Blocks using the same Function will pollute each other's variables, because each invocation has its own runtime scope.

**Predictable read-write semantics.** The read-only-input rule guarantees that a Function cannot change its Function Block's fields through assignment. The write-only-output rule (seen from outside: only the Function Block's output bindings read from the Function's outputs) guarantees that a Function communicates back to the flow it is used in exclusively through declared outputs, making the data flow at the Function Block fully explicit. Reviewers reading a Function Block see every value flowing in (its fields) and every value flowing out (its output bindings); no hidden side channel exists.

**Interaction with nested Functions.** A Function may use other Functions in its body through Function Blocks. Each nested invocation establishes its own per-Function namespace; the parent Function's variables are not inherited by the child. To pass data from a parent Function's variables into a child Function's inputs, the parent must set the child Function Block's fields explicitly, just as a Test sets the fields of any Function Block in it. The isolation rule is recursive and uniform at every depth.

**REQ-3.2.1.1**

**Concurrent invocations.** Two concurrent invocations of the same Function (for instance, two instances reached through parallel branches) operate on independent runtime scopes. There is no shared state between concurrent invocations of the same Function; their inputs are populated from each Function Block's own fields independently, their local variables are isolated, and their outputs are collected and bound back to the scope of each Function Block without crosstalk.
:::

## Values that come out

::: basics
A Function gives its results back through its outputs. In the Function Block, you choose the variable that gets each output.

::: details
When the last Block inside the Function is done, WAVE writes each output to the variable that you chose for it, as it does for a plugin. An output that no Block wrote has its default, or null when it has none.

The next Block runs after all outputs are written. It cannot read the local variables of the Function.

::: design
**REQ-3.2.1.1**

**Output collection on return.** When the Function's subgraph reaches its terminal state (a successful end of flow, not an uncaught error), the platform reads the current value of each declared output. Declared outputs that the Function's body did not assign during this invocation hold their declared default, or null when there is none. The platform returns a single result document containing the outputs and an execution status.

**Output bindings into the flow the Block sits in.** On successful return, the platform applies the Function Block's output bindings against the result document, the same way it applies a plugin Block's. Each binding names a destination variable in scope where the Block sits and the source output; the platform writes the source value to the destination variable. After all output bindings are applied, the invocation's runtime scope (local variables included) is no longer reachable from the flow the Block sits in, and control flow proceeds to the next downstream Block after the Function Block. In a Workbench session the platform keeps each Function instance's last runtime scope - its inputs, local variables and outputs as that invocation left them - as the state later ad-hoc runs on that instance start from (see the drilled-in scoped invocation in [Run only the Function](#run-only-the-function)); the flow the Block sits in never reads it.
:::

## When a Function fails

::: basics
When a Block inside the Function fails and nothing handles the error, the Function Block fails. A Try / Catch around the Function Block can handle it.

::: details
| What happens inside the Function | What it does to the flow around it |
|---|---|
| A [Try / Catch](../../blocks/02-controls/06-try-catch.md) inside the Function handles the error | The Function goes on. |
| A Block fails, and nothing inside the Function handles the error | The Function Block fails. |
| An [Assert](../../blocks/02-controls/04-assert.md) with a pass lane and a fail lane fails with 'Fail Current Scope' on | The Blocks inside the Function run to the end. Then the Function Block fails. |
| A [Halt](../../blocks/02-controls/10-halt.md) runs | The 'Scope' setting of the Halt decides what stops. |

The Assert has this effect wherever it is inside the Function: in a loop, a branch, a Parallel or a Try / Catch.

A Function Block that fails acts like any other Block that fails. The flow around it stops there. A Try / Catch around the Function Block handles the error. Without one, the Test fails. When the Function Block sits in another Function, that Function fails.

A Function that fails writes no outputs, so your variables keep the values that they had before.

::: design
**REQ-3.2.1.1**

**Error semantics.** A Function whose internal execution raises an uncaught error fails the Function invocation. The failure shows at the Function Block; the surrounding flow (including any try-catch wrapping the Function Block) handles the failure with the same rules that apply to any other Block. Output bindings are not applied on failure because the result document is not produced. Partial output state inside the Function is never observable from the flow the Block sits in; a Workbench session keeps it only as the instance's last runtime scope for later ad-hoc runs.

**Scope-fail propagation.** A Function body is a scope. When a block inside the body marks the scope failed (a split-mode `Assert` with `fail_current_scope` whose assertions evaluated to false), the mark lands on the innermost enclosing Function body wherever inside the body the block sits - a loop body, a branch, a Parallel lane, a Try/Catch path. The mark does not stop the body's flow, which runs to completion; the Function Block then reports failed. That is a block failure in the flow the Block sits in: that flow stops at the Function Block exactly as it stops at any failed block, and the failure travels outward from there - a Try/Catch around the Function Block catches it, otherwise it ends the enclosing Function or Test failed. The mark itself never crosses the Function boundary. A mark is distinct from a block failure: a mark lets the flow continue to the end of its scope, a block failure stops the flow where it happens. Halt is distinct from both: it is an explicit stop signal carried with its own scope parameter.
:::

## Debug a Function

::: basics
When a debug run pauses at a Function Block, 'Step Over' runs the whole Function. 'Step Into' opens the Function and pauses at its first Block.

::: details
While a [debug run](../09-run-and-debug/05-debug-a-test.md) is paused at a Function Block, the buttons do this:

| Button | What it does |
|---|---|
| Step Over | Runs the whole Function and pauses at the Block after it. The outputs are written by then. Breakpoints inside the Function do not pause this step. |
| Step Into | Opens the Function on the canvas and pauses at its first Block. When the Function is empty, the run pauses at the Block after it. |
| Repeat Step | Runs the whole Function, with the variables as they are now, and stays paused at the Function Block. What an earlier run changed stays changed. |
| Skip Block | Goes past the Function and pauses at the Block after it. All Blocks inside the Function show as skipped. |

- **Inside the Function**: The steps go through the Function one Block at a time. At a Function Block in there, 'Step Into' goes one level deeper. After the last Block, the run goes back to the flow around the Function.
- **Breakpoints**: You can set breakpoints on the Blocks inside a Function. They pause the run whichever Function Block runs this Function.
- **Canvas**: The canvas opens the Function when the run pauses inside it, and closes it when the run leaves it. A Shared Function opens read-only.

The Function already has a result when it failed and paused the run, or when you ran it with 'Repeat Step'. 'Step Over' and 'Continue' then [go on from that result](../09-run-and-debug/05-debug-a-test.md#when-the-paused-block-already-has-a-result) and do not run the Function again. 'Step Into' does run it again, and the new result replaces the earlier one.

::: design
**REQ-3.2.1.1**

**Debug step semantics.** Functions integrate with the platform's step debugger as discrete units. Stepping over a Function instance executes the entire Function invocation (input evaluation, internal execution, output collection, output binding) as one step in the flow the Block sits in; the debugger pauses on the next Block after the Function Block, with the Function's outputs applied. When the paused instance already has a result - Repeat Step ran it, or it failed and caused an error pause - stepping over or continuing does not invoke it again and proceeds from that result. Stepping into a Function instance descends into the Function's inner canvas at the entry point; subsequent step actions advance through the Function's internal Blocks one at a time. Stepping out returns control to the flow the Block sits in at the Block immediately after the Function Block, applying any outputs that have been produced. Breakpoints set on internal Blocks of a Function are honored when that Function is being executed, whichever Function Block runs it.

**REQ-3.2.1.3** Step Over and Step Into for Function instances

On the canvas it sits in, a Function Block is a single-egress composite: it has one entry and one sibling-after egress, the same shape the step debugger already handles for loop, parallel, and try/catch parents. The step controls treat a Function instance on those terms.

**Step Over.** Stepping over a Function instance executes the entire invocation - input evaluation, internal execution, output collection, output binding - as one indivisible step in the flow the Block sits in. Breakpoints on the Function's internal Blocks are suppressed for the duration of the step. The debugger re-pauses on the Block immediately after the Function instance (its sibling-after egress), with the Function's outputs already applied to that flow's scope. When the instance already has a result from Repeat Step or an error pause, Step Over does not run the invocation again: it proceeds from that result, down the normal path when it passed and down failure routing when it failed.

**Step Into.** Stepping into a Function instance descends into the Function's inner canvas: the active canvas swaps to the body and the breadcrumb extends, mirroring a manual drill-down, and execution pauses at the first inner Block. Subsequent step actions advance through the body one Block at a time, honoring nested Functions (a step into a nested Function descends another level). When the body reaches its terminal Block, control returns to the flow the Function Block sits in at the sibling-after egress and the canvas pops back out. Step Into descends even when the instance already has a result from Repeat Step or an error pause; the body runs again step by step and that run's outcome replaces the earlier result. Stepping into a Function whose body is empty degrades to a step over - there is no inner Block to pause on, so the debugger pauses at the sibling-after egress.

**Canvas follows execution.** While debugging, the active canvas tracks where execution is paused: when a step or a continue lands the pause inside a Function body, the canvas is that Function's inner canvas with the paused Block highlighted; when execution leaves the body, the canvas pops back to the parent. This descent-and-ascent reuses the same drill machinery as manual navigation and extends to any nesting depth. Descending into a Published Function during debug is read-only, identical to its inspect view; breakpoints toggled there are honored whichever Function Block runs the Function, and the library entry stores none of them.

**Skip-at-pause.** Skip-at-pause on a paused Function instance routes past the whole body to the sibling-after egress, marking the body's Blocks skipped - the same single-post-control-egress routing applied to loop, parallel, and try/catch parents. Because a Function has exactly one egress, skip never raises the diverging-parent conflict that if/else and assert-split parents do.

**REQ-3.2.1.4** Repeat Step on a paused Function

When execution is paused on a Function instance about to be invoked, Repeat Step re-executes that invocation and re-pauses in place, identical to Repeat Step on any other Block. The re-run does not roll back what the prior invocation did - its variable writes and other side effects stay. It runs the invocation again as a unit from the state as it now is and leaves the pause cursor on the Function instance, so the author can re-observe the Function without restarting the whole Test.
:::

## Run only the Function

::: basics
To run a Function without the rest of the Test, open it and pick 'Run Scope'. It starts with the values from your last run, or with the defaults when there was none.

::: details
Use this while you build a Function, to try a change without a run of the whole Test:

| Where you are | What you pick | What runs |
|---|---|---|
| On the canvas that holds the Function Block | 'Run Current' on the Function Block | Only the Function. |
| On the canvas that holds the Function Block | 'Run from Here' on the Function Block | The Function and the rest of the flow after it. |
| Inside the opened Function | 'Run Scope' in the toolbar | Only this Function, from its start. |
| Inside the opened Function | 'Run Current' on a Block | The Block, with the Blocks inside it. |
| Inside the opened Function | 'Run from Here' on a Block | The Block and the rest of the Function. The flow around the Function does not run. |

To run the same Blocks in a debug run, pick 'Debug Current', 'Debug from Here' or 'Debug Scope'.

This works for a Function at any depth: in the Test, inside a control such as a loop, or inside another Function. [Run one Block or part of a Test](../09-run-and-debug/06-run-one-block.md) tells more about these menu items.

### The values that it starts with

'Run Current' on the Function Block works out its fields with the latest values of the variables. The local variables start from their definitions, also when an earlier run changed them.

A run that you start inside the opened Function goes on from what the last runs left:

| What ran before | What the Function starts with |
|---|---|
| This Function ran | The inputs and outputs that its last run left. A local variable that a Block wrote keeps its value. The others start from their definitions, with the edits that you made since. |
| Only the flow around it ran | The fields of the Function Block, worked out with the latest values of that flow. An input whose field is not set has its default. |
| Nothing ran, or you clicked 'Reset' with 'Variable Values' ticked | The default of each input and local variable, or null when there is none. A notice tells you that there are no values from an earlier run. |

A [Current value](../06-variables/04-change-a-value-in-a-run.md) that you set before the run comes first, also right after a Reset. If you untick 'Variable Values' in the [window of 'Reset'](../09-run-and-debug/01-run-a-test.md#buttons-during-and-after-a-run), the local variables keep the values that you set too. When a Required input has no value from any of these places, the run stops and names the input.

### What it changes

A run inside the opened Function resets nothing. The variables of the Test, the states of the Blocks and the open SSH sessions stay as they are. The next such run starts with the values that this one leaves in the Function.

WAVE does not write the outputs of the Function to the variables around it. The run does not show in your [past runs](../11-results/01-past-runs.md).

For a run that starts inside a Remote Execution, the rules of [Remote Execution](../../blocks/04-remote/04-remote-execution.md) hold too.

::: design
**REQ-3.2.1.3**

**Ad-hoc execution on a Function Block.** Run Current and Debug Current on a Function Block invoke only that Function as a discrete unit, resolving the Block's fields against the most recent runtime state; like any Function Block run, the invocation opens a fresh runtime scope, so its local variables start at their defaults even when an earlier run left them changed. Run from Here and Debug from Here start at the Function Block and continue through the rest of the flow it sits in.

**REQ-3.2.1.1**

**Drilled-in scoped invocation.** The platform exposes one additional invocation entry point intended for iterative authoring: when the workflow author is drilled into a Function on the workbench canvas and triggers Run Scope (or Debug Scope), the platform invokes only that Function as a discrete unit rather than running the parent Test from the top. This works wherever the Function's instance sits: on the Test canvas, inside any container, or inside another Function's body at any depth; the run identifies the instance by its path of Function instances from the Test canvas. The invocation runs the same pipeline as a normal Function Block run - isolated execution, output collection - but it is not a run from within the flow the Block sits in, so it starts from what the session holds now instead of resolving the Block's fields when the Block runs. When the instance ran earlier in the session, its inputs and outputs start exactly as its most recent run left them, each local variable a block wrote keeps the value it was given, and each local variable no block wrote follows its definition as it stands when the invocation starts, so a value edited after the last run is used. When the Function Block has not run but the flow it sits in has, each input takes the value of the Block's field resolved over that flow's most recent runtime state (the Test's variables, or the enclosing Function instance's last runtime scope), a field not set taking its default. When no run has happened in the session, or the session was Reset, or that flow has no runtime state either, each input and local variable takes the Current value the author set before the run, else its declared default, else null, and the platform surfaces an advisory note that prior-run state was unavailable; a Required input with neither a Current value nor a default stops the run and names the input (REQ-3.1.2.10). Nothing is reset by starting the invocation: the Test's variables, block states and open SSH sessions, and every Function instance's last runtime scope, carry into it, and what this invocation gives the instance's scope becomes the state the next ad-hoc run starts from. Output bindings are not applied back to the flow the Block sits in (there is no active frame of that flow to bind into); the result document is shown in the workbench's execution panel for inspection. The scoped invocation is an authoring aid; it does not participate in tracked execution history and does not produce a session result equivalent to a Test run.

**REQ-3.2.1.3**

**Ad-hoc execution inside a Function body.** Run Current and Debug Current on a block inside an opened Function body, at any depth, run that block - with the sub-tree the single-element boundary rules give it - inside that Function instance. Run from Here and Debug from Here on a block inside an opened Function body start at that block and run through the rest of that Function body; they do not continue into the flow the Function Block sits in. The run identifies the block by the path of Function instances from the Test canvas plus the block's own id. It starts from the same state as the drilled-in scoped invocation: the instance's inputs and outputs as its most recent run left them, its local variables with the values blocks wrote into them and otherwise with their definitions as they stand, otherwise the Function Block's field values over the last state of the flow it sits in, otherwise declared defaults with the advisory note after a Reset with Variable Values ticked or when no run has happened. Where the run ends, the instance's inputs, local variables and outputs it produced become the state the next ad-hoc run starts from; output bindings are not applied to that flow. Inside a Remote Execution body - a body in the Function, or a body around the Function's instance - the run follows the Remote Execution rules for a run that starts inside a body.
:::

## Run a Function from the library

::: basics
You can open a Function from the library and run it there, without a Test.

::: details
Open the page of a Function in the [Function library](05-function-library.md) and click 'View workflow'. Then click 'Run' or 'Debug'. 'Run' and 'Run Scope' do the same here, because there is only the Function.

- **Inputs**: Each input starts with the Current value that you set before the run. Without one, it has its default, or null when it has none. A Required input with no Current value and no default stops the run, and the run names the input.
- **Reset**: The inputs keep the values that you set. To clear them too, tick 'Input Values' in the window of 'Reset'.
- **Outputs**: They go to no variable, because there is no Test around the Function.
- **Edit mode**: The run uses your draft, so you can try changes before you publish them.
- **Debug**: Breakpoints, the [runtime options](../09-run-and-debug/01-run-a-test.md#set-the-runtime-options) and the step buttons work as in a Test. While the run is paused, the Variable Manager and the Console show the variables and the lines of the Function.

WAVE keeps no record of such a run, and the run changes nothing in the library.

::: design
**REQ-3.2.1.1**

**Standalone library-View invocation.** The platform exposes the same isolated invocation from the standalone library View, where a Published Function is opened directly from the library with no parent Test. Run (which coincides with Run Scope because the Function is the only scope present) invokes the Function as a discrete unit through the same pipeline. Because there is no Test in this context, there is no prior-run state to source inputs from: each input is materialized from its own value as the Variable Manager shows it (the Current value the author set before the run, else its declared default, else null), a Required input with neither a Current value nor a default stops the run and is named (REQ-3.1.2.10), and outputs are collected into a result document shown in the execution panel rather than bound back to any flow. When the author is in edit mode in the View, the invocation runs the edit-mode draft body rather than a published version, so unpublished changes can be exercised before they are committed. The standalone invocation is an authoring aid: it is ephemeral, does not participate in tracked execution history, and does not require the Function to be saved into any Test first - the platform stages the body for execution on the author's behalf and discards the staging when the session ends.

A Reset keeps the values that the author set for the inputs of a Function opened on its own, unless Input Values is ticked in the Reset window (RESET-2).

**REQ-3.2.1.2** Debug mode for the standalone Function View

The standalone library View integrates with the platform's step debugger on the same terms as any other canvas. Debug starts the same isolated invocation that Run does - declared-default inputs, ephemeral staging, no tracked history - but under debugger control: breakpoints set on the Function's internal Blocks are honored, execution pauses at the first breakpoint or first Block per the active debug options, and the step controls (continue, step over, step into, skip-at-pause) advance through the body exactly as they do inside a Test. The Variable Manager and console re-scope to the Function's parameters and local variables while paused, so the author inspects the in-flight state of the isolated invocation. Edit-mode debugging runs the draft body, letting the author step through unpublished changes. Because the invocation is ephemeral, a debug session in the View leaves no execution record and does not alter the library entry.
:::

## Changes that you did not save

::: basics
A run in the Workbench uses what is on your canvas now, also when you did not save it.

::: details
Every run in the Workbench uses the canvas as it is: the Test, the opened Function, or the draft of a Function in edit mode. WAVE [checks](../05-workbench/10-check-a-test.md) unsaved changes by the same rules as saved ones, and the run saves nothing. To run the last saved version, discard your changes first.

When a run enters a Shared Function that is in edit mode, the [Console](../09-run-and-debug/07-console.md) shows a warning. It says that the changes are not published, and that this Function Block is not linked to the library. See [Edit a published Function](04-publish-and-versions.md#edit-a-published-function).

::: design
**REQ-3.2.1.1**

**Run of the in-memory working state.** Every run entry point - a Test run, a drilled-in Function scoped run, and a run while an instance is in edit mode - executes the author's exact in-memory working state, not the last-persisted definition. When the canvas carries unsaved edits, the platform submits the working copy (the unsaved Test graph, the drilled-in Function body, or the active edit-mode draft) for execution and validates that working copy with the same gate a persisted run uses; the run remains ephemeral and persists nothing. Running the last-saved version instead is reached by discarding the unsaved edits first. This keeps the authoring loop tight: a change can be exercised the moment it is made, without a save or a publish.

**Edit-mode run advisory.** Whenever execution enters a Shared Function instance that is in edit mode, the platform emits a warning log line for that instance noting it is running an unpublished draft and is unlinked from the shared library. The advisory makes the divergence from the published version explicit in the run output, so an author exercising a draft is reminded the changes are not yet committed to the library.
:::
