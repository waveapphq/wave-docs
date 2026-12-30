# Try / Catch

::: basics
Try / Catch lets a Test go on after an error. Put the Blocks that can fail in the try path. When one of them fails, the catch path runs.

Use it around work that is not reliable, such as a call to an external service.

::: details
Try / Catch is a control that runs up to three paths, one after the other, and then lets the flow go on from one place. Use it for these cases:

- **Work that is not reliable**: An HTTP call to an external service, or an SSH command on a host that does not always answer.
- **An error that you expect**: Check that a Block fails with the right error.
- **Cleanup**: Delete or close what the Test made, whether the work passed or failed.
- **A Test that must go on**: Handle a failure that you know can happen, and continue.

::: design
**REQ-3.2.2.6** Try-catch error handling per block

The try/catch control provides structured error handling within visual workflows, enabling tests to intercept failures from any block in a protected scope, inspect structured error context, and execute recovery or diagnostic logic through a catch path. An optional finally path guarantees cleanup execution regardless of success or failure outcomes.

**Control Purpose and Use Cases**: The try/catch control transforms errors from terminal events into manageable conditions. Primary use cases include wrapping unreliable operations (HTTP calls to external services, SSH commands on flaky hosts), validating error behavior (confirming a plugin produces the expected error type), implementing cleanup patterns (resource teardown that must run regardless of outcome), and building resilient test flows that continue executing after handling anticipated failures. The control integrates with WAVE's existing error infrastructure (ErrorClassifier, ErrorContext) to provide rich error diagnostics without introducing new concepts.

Try-catch error handling provides structured exception management at the block level, enabling test workflows to intercept failures, implement recovery strategies, and control error propagation through explicit handling logic. This transforms errors from terminal events into manageable conditions that tests can inspect, respond to, and recover from, enabling sophisticated error handling patterns while preserving the visual workflow paradigm.

**Error Handling Semantics**: The try-catch construct establishes a protected execution scope around one or more blocks where errors are intercepted before propagating upward. When a block encounters an error - from plugin failure, assertion failure, timeout, or resource unavailability - the engine captures error context and transfers control to the catch handler instead of terminating the test. The handler receives a structured error object containing type, message, origin location, and execution context, then executes within the same workflow with access to the current variable scope for inspection, recovery, logging, or propagation decisions. This mirrors traditional exception handling while adapting to workflow execution where handlers are sequences of blocks.
:::

## Set up the paths

::: basics
The try path is always there. The catch path handles the error, and a new Block has it. In the Block's window, tick 'Finally' to add a path that cleans up.

::: details
Two checkboxes in the Block's window add or remove a path. They take no expression.

| Setting | Default | What it does |
|---|---|---|
| 'Catch' | On | Adds the catch path, which runs when the try path fails. |
| 'Finally' | Off | Adds the finally path, which runs after the other paths. |

When you turn a path off, its lane goes away. 'Save' then removes the connection of that lane.

With 'Catch' off, the Try / Catch still catches the error and records it, and the flow goes on. Turn it off when you need only a protected part, or only a cleanup. On the canvas of a Test, a catch path with no Blocks handles the error in the same way.

Inside a Function, a Try / Catch with 'Catch' on must have a Block in its catch path. If not, WAVE [does not save the Function](../../guide/08-functions/06-checks-and-dependencies.md#what-wave-checks). Turn 'Catch' off if you need no catch path.

There is one catch path for all errors. To treat errors in different ways, put an [If / Else](02-if-else.md) in the catch path and check a field of the [error](#read-the-error).

::: design
- **REQ-3.2.2.10** Finally/finalize blocks for guaranteed cleanup
- **REQ-3.2.2.11** Finalize blocks execute on normal termination
- **REQ-3.2.2.12** Finalize blocks execute on abnormal termination

**Config Window Layout**: The configuration is the standard Block window: Name and Version, Description, then INPUT PARAMETERS with two true / false rows, Catch and Finally, each a checkbox with no {x} because each one adds or removes a path handle; then OUTPUT VARIABLES with the Error (map) and Caught (boolean) rows, each with its Secret box and its Assign to picker; and the standard footer with Changelog, Details, Profiles, Cancel and Save. Turning a path off removes its handle, and Save removes the connection that handle carried. The error object's variable binding is configured through the Error row's output binding, like every other control output, not through a separate parameter.

**REQ-3.2.2.6**

**Catch Path Toggle**: The catch path is enabled by default and can be disabled via the `enable_catch` parameter. When catch is disabled, the catch handle is hidden and no catch-path blocks execute on error. The error variable and `caught` output are still populated regardless of whether catch is enabled - the control always catches errors and records them. Disabling catch reduces visual clutter when the user only needs a protected scope (try + then) or a cleanup pattern (try + finally + then) without explicit error handling logic.

A catch path with no Blocks also handles the error, and the flow goes on.

Inside a Function, a Try / Catch with 'Catch' on must have a Block in its catch path, or WAVE does not save the Function.

**Single Catch Path with Composability**: The control provides one catch path rather than multiple typed catch handlers. Users who need to branch on error type, retryability, or category place an if/else control inside the catch path and reference `error.type`, `error.is_retryable`, `error.category`, or any other field from the error variable. This reuses existing controls rather than adding multi-catch complexity to the try/catch control itself.

**REQ-3.2.2.10, REQ-3.2.2.11, REQ-3.2.2.12**

**Parameter Schema**:

| Parameter | Type | Required | Default | Description |
|-----------|------|----------|---------|-------------|
| `enable_catch` | boolean | no | `true` | When enabled, shows the catch output handle for error handling path blocks |
| `enable_finally` | boolean | no | `false` | When enabled, shows the finally output handle for guaranteed cleanup path blocks |
:::

## Connect the paths

::: basics
The Block has a lane for each path. Connect the first Block of a path to its lane, and the rest of the Test to the lane `then`.

::: details
| Lane | Color | When it is there | What to connect |
|---|---|---|---|
| `try` | Blue | Always | The Blocks that can fail |
| `catch` | Red | 'Catch' is on | The Blocks that handle the error |
| `finally` | Amber | 'Finally' is on | The Blocks that clean up |
| `then` | Gray | Always | The next Block of the Test |

A path ends at its last Block, and that Block connects to nothing after it. The only way out of the Try / Catch is `then`.

Each Block belongs to one path or to the main flow. WAVE refuses a connection between them:

- From a Block in one path to a Block in another path
- From a Block in a path to a Block of the main flow
- From a Block of the main flow to a Block in a path

While you drag such a connection, a red round arrow shows at the top of the Block. Inside one path you can connect Blocks as you like. For example, an [If / Else](02-if-else.md) can split the path, and its branches can come together again.

::: design
**REQ-3.2.2.6**

**Canvas Rendering**: The try/catch block renders with a variable number of output handles based on configuration. The `try` handle and `then` egress handle are always present. The `catch` and `finally` handles appear based on their respective toggle parameters.

| Configuration | Handles | Count |
|---------------|---------|-------|
| Default (catch on, finally off) | try (blue) + catch (red) + then (gray) | 3 |
| Catch on, finally on | try (blue) + catch (red) + finally (amber) + then (gray) | 4 |
| Catch off, finally off | try (blue) + then (gray) | 2 |
| Catch off, finally on | try (blue) + finally (amber) + then (gray) | 3 |

Blocks connected downstream of each path handle inherit a colored left border matching the path color (blue for try-path blocks, red for catch-path blocks, amber for finally-path blocks). Edges between the try/catch control and downstream path blocks use the same color coding. The `then` edge uses default styling.

**Path Architecture**: Unlike branching controls (if/else, assert split) where exactly one branch executes and all branches converge at a merge point, try/catch is a scoped sequential control that may execute multiple paths in sequence (try, then catch on error, then finally). This fundamental difference drives a distinct egress model:

- **Path handles** (try, catch, finally): Each leads to a dead-end scoped chain of blocks. Terminal blocks in these paths have no outgoing edges. The engine traces from each handle and executes the chain until it reaches the dead-end. Paths are isolated - cross-path connections (e.g., a finally-path block connecting to a catch-path block) are prevented by edge validation at creation time.
- **Egress handle** (`then`): A dedicated output handle that connects to the next block in the main flow. This is the only exit point from the try/catch construct. After all applicable paths complete, the engine follows the `then` handle's edge to continue execution. The `then` handle renders as a default gray connector (like a normal block's output), visually distinct from the color-coded path handles.

This explicit egress model eliminates the need for convergence detection. The engine does not infer merge points from topology - it knows the exit point structurally via the `then` handle.

**Path Scope Isolation**: Each block within a try/catch construct belongs to exactly one scope: a path scope (try, catch, or finally) or the outer flow. Scope membership is established when a block connects downstream of a path handle and propagates through the chain. Path scopes are strictly isolated - no edges may cross between scopes. This isolation is enforced at edge-creation time with the following rules:

1. **Cross-path rejection**: An edge from a block in one path (e.g., try) to a block in another path (e.g., catch or finally) of the same try/catch is rejected.
2. **Inner-to-outer rejection**: An edge from a scoped path block to an outer-flow block is rejected. Path chains are dead-ends - the `then` handle is the only exit.
3. **Outer-to-inner rejection**: An edge from an outer-flow block to a scoped path block is rejected. Only try/catch handle edges create scope entry points.
4. **Same-scope allowed**: Edges between blocks in the same scope are allowed, including branching and merging within a path (e.g., an if/else inside the try path with branches that reconverge).

Visual feedback for rejected edges: the same red circle arrow indicator used for cycle detection. The user sees immediate feedback that the connection is structurally invalid.

Scope tracking uses the path color tags already maintained for the colored left border rendering. Each block stores its scope identity (null for outer flow, or try-catch ID + path name). Validation at edge-creation time is O(1) - compare source and target scope tags. When edges are created or deleted, scope tags propagate to affected downstream blocks, bounded by the number of blocks in the chain (typically small). For the backwards-check scenario where the target block has multiple incoming edges, all incoming paths must resolve to the same scope - if any incoming path leads to a different scope, the new edge is rejected.
:::

## What runs when

::: basics
The try path runs first. When a Block in it fails, WAVE skips the rest of the try path and runs the catch path. The finally path, if you added it, runs last, with or without an error. A Halt in the try path or the catch path skips it.

::: details design
```mermaid
flowchart TD
  accTitle: Which paths of a Try / Catch run
  A([The try path runs]) --> B{Does a Block fail?}
  B -->|no| D[The finally path runs, if it is on]
  B -->|yes| C[The catch path runs, if it is on]
  C --> D
  D --> E{Did the catch path or the finally path fail?}
  E -->|no| F([The flow goes on at then])
  E -->|yes| G([The Try / Catch fails])
```

::: details
The try path stops at the Block that fails, and the Blocks after it show as skipped. The catch path is skipped when there is no error.

| What happens | Catch path | Finally path, if on | Result |
|---|---|---|---|
| The try path works | Skipped | Runs | Passes |
| The try path fails, and the catch path works | Runs | Runs | Passes |
| The try path fails, and 'Catch' is off | Not there | Runs | Passes |
| The try path fails, and the catch path fails too | Fails | Runs | Fails with the error of the catch path |
| The try path works, and the finally path fails | Skipped | Fails | Fails |

When the Try / Catch fails, the Test fails, unless another Try / Catch around it catches the failure.

You can put a Try / Catch in a path of another one. The inner one handles its own errors. The outer one catches what the inner one does not handle. In a [Parallel](07-parallel.md), each branch can have its own Try / Catch.

::: design
**REQ-3.2.2.10, REQ-3.2.2.11, REQ-3.2.2.12**

**Execution Flow Summary**:

| Scenario | Try | Catch | Finally | Session Outcome |
|----------|-----|-------|---------|-----------------|
| Try succeeds | Executes | Skipped | Executes (if enabled) | Passes |
| Try fails (exception), catch succeeds | Partial, then skipped | Executes | Executes (if enabled) | Passes |
| Try fails (exception), catch disabled | Partial, then skipped | Disabled (error still caught) | Executes (if enabled) | Passes |
| Try fails (exception), catch also fails | Partial, then skipped | Fails | Executes (if enabled) | Fails (catch error propagates) |
| Try body marks the scope failed (split-mode Assert with Fail Current Scope) | Completes normally | Skipped | Executes (if enabled) | Fails (the mark stays on the enclosing Test or Function) |
| Try succeeds, finally fails | Executes | Skipped | Fails | Fails (success converted) |
| Try issues a Break or Continue | Stops at the signal | Skipped | Executes (if enabled), then the target loop acts | Passes |
| Try fails, catch issues a Break or Continue | Partial, then skipped | Stops at the signal | Executes (if enabled), then the target loop acts | Passes |
| Finally issues a Break or Continue | Executes | Skipped, or executes on a try failure | Stops at the signal, then the target loop acts | Passes |
| A Break or Continue leaves try or catch, finally fails | Stops at the signal | Skipped, or stops at the signal | Fails | Fails (the failure wins, no loop acts on the signal) |

**Execution Engine Integration**: The control returns a result that directs the engine to the try path first. The engine identifies path membership by tracing from each handle - each handle leads to an isolated dead-end chain of blocks. The engine wraps try-path block execution in error interception logic. On exception, the engine populates the error variable, marks remaining try-path blocks as skipped, and executes the catch-path chain (if catch is enabled). After catch (or after try if no error), the engine executes the finally-path chain (if finally is enabled). After all applicable paths complete, the engine follows the `then` handle's edge to continue the main flow. This reuses the existing sourceHandle-based edge routing infrastructure.

**REQ-3.2.2.6**

**Execution Flow Control**: Try-catch introduces conditional flow based on error occurrence. Without errors, try blocks execute sequentially, catch is skipped, and execution proceeds after the construct. With errors, try execution halts immediately, control transfers to catch, handler blocks execute sequentially, and outcome determines next steps. Successful handling suppresses propagation and continues execution. A failing handler fails the run and sets its error text, unless an outer try-catch catches that failure. This ensures deterministic, predictable execution state after try-catch completion.

**Handler Execution Model**: Catch handlers execute as conditional workflow branches with access to the same variable scope and execution context as the try block. Handlers perform operations including logging errors, executing recovery blocks, setting outcome variables, invoking cleanup, or suppressing errors by completing normally. The variable bound to the Error output contains the error object and is accessible via standard variable references. Handler execution follows normal state management and scoping rules. Normal handler completion indicates successful error handling and continues execution after the try-catch. A failing handler fails the run and sets its error text, unless an outer try-catch catches that failure.

**Integration with Hierarchy**: Try-catch integrates with other control mechanisms and hierarchical structure. Constructs nest for layered handling. Variable scoping follows hierarchical rules where handlers access parent scopes including try scope. Parallel branches have independent try-catch constructs.
:::

## Errors that it catches

::: basics
It catches the failure of any Block that would stop the flow, such as a failed plugin. It does not catch a Halt.

::: details
Try / Catch catches each failure of a Block that stops the flow. Common reasons are a failed plugin, a failed check, a time limit that ran out, or a resource that is not there.

| In the try path | Does the Try / Catch catch it? |
|---|---|
| A plugin fails | Yes |
| A control fails, such as an inner Try / Catch | Yes |
| An [Assert](04-assert.md) with 'Branching Mode' set to 'Single', or a [Wait Until](08-wait-until.md), fails with 'Fail Current Scope' on | Yes |
| A Function Block reports that it failed | Yes. The Test can go on after it. |
| An Assert with 'Branching Mode' set to 'Split' fails with 'Fail Current Scope' on | No. The flow goes on in the fail lane, and the Test or the Function around it still ends as failed. |
| A [Halt](10-halt.md) runs | No. The Halt still ends the part of the run that its scope names. |
| WAVE itself fails, for example with no memory left | No |

::: design
**REQ-3.2.2.9** Continue execution after caught errors

**What the catch path catches**: The catch path catches block failures - a block that fails and stops the flow, whatever the block is: a plugin error, a failed nested control, a single-mode Assert or a Wait Until failing under Fail Current Scope, or a Function instance that reports failed. A split-mode Assert that marks the current scope failed is not a block failure: its flow continues down its fail branch, so the try path completes normally and the catch path does not run. A Try/Catch path is not a scope, so the mark lands on the enclosing root Test or Function body, and a Try/Catch never clears it: the Test still ends failed, or the Function Block still reports failed. Wrapping a Function instance in a Try/Catch catches that Function's reported failure like any block failure, which is how a test goes on past a Function whose body was marked failed. Halt is NOT absorbed - a Halt control inside the try-body still propagates its halt signal through Try/Catch per its scope parameter.

**REQ-3.2.2.6**

**Scope of Protection**: Try-catch protects against operational errors including plugin failures, assertion failures, timeouts, and resource unavailability. Protection encompasses all nested blocks within the try construct, enabling hierarchical handling where inner constructs address specific errors while outer constructs provide fallback handling. Errors match to the innermost applicable handler based on execution stack. System-level errors like engine failures, memory exhaustion, or context corruption are not catchable.
:::

## Read the error

::: basics
Assign the output 'Error' to a variable. The Blocks of the catch path can then read what failed and why.

::: details
Under 'OUTPUT VARIABLES', use 'Assign to' to put an output in a variable. Each output also has a 'Secret' box, which the page [Secrets](../../guide/07-secrets/index.md) explains.

| Output | Type | What it holds |
|---|---|---|
| 'Error' | Map | The error that was caught, or null when the try path worked. |
| 'Caught' | Boolean | True when the try path failed. |

WAVE fills both outputs with 'Catch' on or off. 'Error' has these fields:

| Field | Type | What it holds |
|---|---|---|
| `type` | String | The name of the Python exception. |
| `message` | String | The text of the error. |
| `node` | String | The name of the Block that failed, never its description. |
| `node_id` | String | The ID of that Block. |
| `element_type` | String | The type of the plugin or the control that failed. |
| `timestamp` | String | When the error happened, in the ISO 8601 format. |
| `is_retryable` | Boolean | True when the error can go away, so that a new try can work. |
| `category` | String | `transient`, `permanent` or `critical`. |
| `stack_trace` | Array | The full Python traceback, one entry for each line. |

For example, assign 'Error' to a variable named `error`. An [If / Else](02-if-else.md) in the catch path can then check `error.type` or `error.is_retryable`. The button 'Details' in the Block's window shows the list of fields too.

::: design
**REQ-3.2.2.10, REQ-3.2.2.11, REQ-3.2.2.12**

**Output Variables**:

| Output | Type | Description |
|--------|------|-------------|
| `error` | map | The caught error object (null if try succeeded). Populated regardless of catch enabled/disabled. Bind to a variable via output bindings to access error fields in catch-path blocks. |
| `caught` | boolean | Whether an error was caught (true if try failed). Populated regardless of catch enabled/disabled. |

**Error Variable Schema**: When a try-path block throws an exception, the engine constructs an error object using the existing ErrorClassifier and ErrorContext infrastructure:

| Field | Type | Source | Description |
|-------|------|--------|-------------|
| `type` | string | `type(exception).__name__` | Python exception class name |
| `message` | string | `str(exception)` | Human-readable error message |
| `node` | string | The failed block's Name | Name of the failed block for user reference; never its Description |
| `node_id` | string | React Flow node ID | Unique identifier of the failed block |
| `element_type` | string | Plugin/control type | Type identifier of the failed element |
| `timestamp` | string | ISO 8601 | When the error occurred |
| `is_retryable` | boolean | ErrorClassifier | Whether the error is transient and retryable |
| `category` | string | ErrorClassifier | Error classification: transient, permanent, or critical |
| `stack_trace` | array | Python traceback | Full Python traceback for debugging, one entry per line |

This schema is documented in the control's Details dialog (accessible via the footer button in the config modal), providing in-UI reference for users composing catch-path logic.

**REQ-3.2.2.6**

**Error Context Capture**: An intercepted error produces a structured error object holding its type, message, originating node, category, timestamp and stack trace. The object is stored in the variable that the Error output is bound to, for inspection, and the run log carries the rest.
:::

## Clean up with finally

::: basics
Use the finally path for work that must happen after success and after failure, such as closing a connection.

::: details
Put work here such as closing a connection, deleting temporary things that the Test made, or logging the last state. The finally path runs once the try path or the catch path is over, in each of these cases:

- The try path worked.
- The try path failed, and the catch path handled the error.
- The catch path failed. WAVE first runs the finally path, and then the Try / Catch fails.
- A [Break or a Continue](#break-and-continue) left one of the two paths.

A Halt in the try path or the catch path skips the finally path. So does a stop of the run.

An error in the finally path is never hidden:

- When the try path worked, or the catch path handled its error, the Try / Catch now fails.
- When the catch path had already failed, the Try / Catch fails with the error of the catch path. The run log shows both errors.

When the catch path fails, the run log also has the error of the try path.

::: design
- **REQ-3.2.2.10** Finally/finalize blocks for guaranteed cleanup
- **REQ-3.2.2.11** Finalize blocks execute on normal termination
- **REQ-3.2.2.12** Finalize blocks execute on abnormal termination

**Finally Path Behavior**: When `enable_finally` is true, the finally path executes unconditionally after either the try path (on success) or the catch path (on failure), including when a Break or Continue leaves either path. This guarantee holds regardless of whether the try path succeeded, the catch path succeeded, or the catch path itself failed. The finally path provides cleanup semantics for operations like closing connections, deleting temporary resources, or logging final state.

A Halt in the try path or the catch path skips the finally path, and so does a stop of the run.

**Finally Failure Consequences**: If the finally path itself throws an error:

- If try/catch had succeeded: the success is converted to failure (REQ-3.2.2.11). The test fails despite the try path succeeding.
- If try/catch had already failed: the finally error is appended to the error context alongside the original error. Both errors are preserved in artifacts for diagnosis.

This follows the principle that finally failures are never silently swallowed - they always surface.

**Catch Failure with Finally**: If the catch path fails, the finally path still executes before the catch error propagates upward. This preserves the guarantee that finally always runs. After finally completes (or fails), the catch path's error propagates, causing the session to fail. Both the original try error and the catch error are preserved.
:::

## Break and Continue

::: basics
A path inside a loop can hold a Break or a Continue. The finally path still runs before the loop ends or starts its next iteration.

::: details
A Break or a Continue is not an error. It can sit in a path directly, or inside another control in that path, such as a Switch. When it acts on a [loop](05-loops.md) around the Try / Catch, this happens:

1. The path stops there. The catch path does not run because of it.
2. The finally path runs once.
3. The Blocks at `then` do not run.
4. The loop acts. Break ends it, and the flow goes on at the `then` lane of the loop. Continue starts the next iteration.

These rules cover the other cases:

- **More than one Try / Catch**: Each finally path on the way out runs, from the inner one to the outer one.
- **More than one loop**: A loop between the Try / Catch and the loop that you picked does not react.
- **In the finally path**: The rest of that path does not run. This Break or Continue takes the place of one that was already on its way.
- **The finally path fails**: The failure wins. The Break or Continue is dropped, the Try / Catch fails, and the loop around it fails too.
- **A Halt runs in the finally path**: The Halt wins. The Break or Continue is dropped here too.
- **You stop the run**: When you stop it during the finally path, no loop reacts, and the run ends as stopped.

::: design
**REQ-3.2.2.10, REQ-3.2.2.11, REQ-3.2.2.12**

**Break and Continue Inside a Path**: A Break or Continue is not a failure. When one is issued anywhere inside a try, catch or finally path - directly, or inside a branch, a Switch/Case case or another container in that path - and targets a loop that encloses the Try/Catch, it leaves the Try/Catch the way `break` and `continue` leave `try ... finally` in a programming language:

- The path it is issued in stops at that point: nothing after it in that path runs.
- The catch path does not run because of it.
- The finally path runs once before the signal continues outward. A Break or Continue issued in the finally path itself stops the rest of that finally path and continues outward in place of any signal the finally path was carrying.
- A signal that crosses several nested Try/Catch constructs runs every finally path it passes, innermost first.
- The `then` successor of every Try/Catch it leaves does not run. The targeted loop then acts as for any Break or Continue: Break ends it and its `then` successor runs, Continue starts its next iteration. A loop between the Try/Catch and the target does not consume the signal.
- If a finally path fails while carrying the signal outward, the failure wins, as for any failed block: the Try/Catch fails and no loop acts on the signal. A Halt in that finally path wins the same way.
- If the user stops the run while a finally path is carrying the signal outward, the signal is dropped: no loop acts on it or logs it, and the run ends stopped.
:::

## After an error

::: basics
When the error is handled, the Test goes on at `then` and can still pass.

::: details
The Test goes on at the first Block after `then`. It never goes back to the Block that failed.

- **Result**: A handled error does not make the Test fail. A later Block still can, and so can a Block of the catch path.
- **Variables**: The paths use the same variables as the rest of the Test. All changes from the try path and the catch path stay. For example, set a variable `recovery_status` in the catch path and check it later.
- **Record**: The run log keeps the handled error, so you can tell this run from a run with no error.
- **Status**: The run shows as running while the catch path and the finally path work. It shows as failed only when it ends that way. A Debug run can also show as paused.

::: design
**REQ-3.2.2.9** Continue execution after caught errors

**Continuation Semantics**: When the try/catch construct completes (all applicable paths finish without propagating an error), the engine follows the `then` handle's edge to continue normal execution. The handled error is recorded in execution history and artifacts but does not affect test success status unless catch-path blocks explicitly set failure state.

**Flow Resumption**: Execution always resumes via the `then` egress handle, never re-entering a completed path. Try-path blocks that were not executed due to an error remain marked as skipped. The resumption point is deterministic and structurally defined by the `then` handle's outgoing edge.

**Variable Scope Continuity**: Variables modified during try-path execution (before the error) and during catch-path execution remain in scope after the try/catch construct completes. Catch-path blocks can set recovery variables, status flags, or alternative values that subsequent blocks reference. This enables patterns like setting a `recovery_status` variable in catch and inspecting it downstream.

Execution continuation after caught errors transforms failures into handled events that enable workflow recovery, allowing tests to implement resilient patterns where anticipated errors are managed gracefully while maintaining complete diagnostic context in execution history.

**Continuation Semantics**: When a catch handler completes successfully, the engine treats the error as fully handled and resumes normal execution immediately following the try-catch construct. The test transitions back to running state, execution proceeds to the next block, and the error is recorded in history but does not affect test success status unless explicitly set by the handler. The handled error is preserved in the run log for analysis but does not propagate to parent levels, allowing tests to handle multiple errors during execution while continuing to completion.

**Flow Resumption Point**: Execution resumes at the first block following the try-catch construct, not at the point of failure within the try block. Blocks within the try scope that were not executed due to the error remain skipped. The resumption point is deterministic and always the next sequential element after the entire construct, preventing inadvertent re-entry or execution loops.

**State Normalization**: Before resuming, the engine normalizes state by clearing the current error object from active context while preserving it in history, marking the try-catch as completed successfully, and ensuring variable scopes reflect handler modifications. Error details remain accessible in execution history and the run log but do not affect subsequent block execution.

**Variable Scope Continuity**: Variables modified during the try block and catch handler remain in scope with their values preserved during continuation. This enables handlers to set recovery variables, status flags, or alternative result values that subsequent blocks can reference. The variable context remains intact, allowing conditional logic after try-catch to inspect handler-set variables and adapt behavior based on whether errors were handled.

**Success Status Management**: Continuation ensures execution proceeds but does not guarantee test success. Final success or failure is determined by all execution outcomes including handler status assignments, subsequent assertion results, and final completion state. Handlers may explicitly set outcome variables to propagate error impact or suppress it by not setting failure status. This separates continuation (control flow) from outcome determination (success evaluation), enabling patterns where some errors are informational, some are warnings, and some are failures despite being handled.

**Execution History and Artifacts**: The run log carries the error handling lifecycle, which enables post-execution analysis to distinguish tests that completed without errors from those that handled errors or failed.

**Integration with Workflow Control**: Continuation respects all workflow semantics including sequential ordering, nested constructs, and state management. Handlers may set variables for subsequent conditional inspection, prepare alternative resources for continued execution, or set breakpoints for interactive analysis.

**Nested Try-Catch Continuation**: Continuation applies independently at each nesting level. Inner try-catch handling allows execution to proceed within outer try blocks. Outer try-catch handling errors from inner constructs continues after the outer construct. This hierarchical model enables layered resilience where inner handlers address specific errors while outer handlers provide fallback strategies, with each level's continuation decision independent and based on handler completion.

**REQ-3.2.2.6** Session status during recovery

A run that recovers from a failure is still running, and its status says so from start to end. While a Try/Catch catches a failure and runs its catch and finally paths, and while a Function recovers inside its own body, for example through a Halt with Function scope or a failure caught by a Try/Catch inside the body, the Workbench session status reads `running`. Anyone who polls it, the Workbench after a reload, a script or an assistant, never sees `failed`, `skipped` or `passed` in the middle of a run that goes on.

**Who Sets the Status**: Only the run itself sets the session status, at its top level and when it ends. A failure inside a container, a Try/Catch path, a branch or a Function body gives its verdict to the block that holds it, which routes it like any block result: a surrounding Try/Catch catches it, or it fails the flow it sits in. The session status changes from `running` only when the run reaches its terminal status (`passed`, `failed`, `stopped`, `skipped`), or to `paused` while a debug run is paused.
:::
