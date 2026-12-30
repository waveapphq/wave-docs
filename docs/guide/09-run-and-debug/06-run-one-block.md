# Run one Block or part of a Test

::: basics
You can run a single Block, or start a run in the middle of a Test. Use it while you build a Test, to try a change without a run of the whole Test.

::: details
Right-click a Block on the canvas in the Workbench to run only a part of the Test. The `⋮` menu of a Block has the same items. Use them while you build a Test, to try a change without a run of the whole Test.

| Menu item | What it runs | Can it pause? |
|---|---|---|
| Run Current | The Block, with everything inside it | Only at an error, and only when the Block holds other Blocks |
| Run from Here | The Block and all Blocks after it | Only at an error |
| Debug Current | The same as 'Run Current' | Yes |
| Debug from Here | The same as 'Run from Here' | Yes |

The canvas, the [Console](07-console.md) and the [Variable Manager](../06-variables/01-variable-manager.md) follow such a run as they follow a run of the whole Test.

::: design
**REQ-3.2.1.5** Ad-hoc block execution

The right-click context menu on a canvas block exposes a single-element execution affordance under two variants: **Run Current** (pauses only on errors, with Pause on Errors on and only on a Block that holds others) and **Debug Current** (honors breakpoints and both pause options). Both execute the right-clicked element in isolation from the rest of the workflow, sharing the same ephemeral Workbench session machinery as a full debug run, and producing the same `block_status_changed` / `execution_completed` / `variables_updated` / `debug_breakpoint_hit` event surface so the canvas, Console, and Variable Manager update without any new event wiring.
:::

## Run one Block

::: basics
Right-click a Block and pick 'Run Current'. WAVE runs that Block and then stops.

::: details
'Run Current' and 'Debug Current' run the Block with all Blocks inside it. The Blocks that follow it do not run.

| Block | What runs |
|---|---|
| A plugin, a Variable Setter, a Halt or an Assert with one output | Only the Block. |
| A For, a For Each, a While, a Try / Catch or a Parallel | The Block and all that it holds: every pass of the loop, the Try, Catch and Finally paths that apply, or every branch. |
| An If / Else, a Switch or an Assert with a pass lane and a fail lane | The Block and the whole branch that it takes. The run stops at the end of that branch. |

::: design
**REQ-3.2.1.5**

**Sub-tree boundary**: A single-element run executes the chosen block's structurally self-contained sub-tree and stops at that sub-tree's after-egress. Three block shapes determine the boundary:

| Block shape | What runs | Stops at |
|------------|-----------|----------|
| Atomic (plugin, Variable Setter, Halt, single-egress Assert) | The block itself only | The block's terminal egress |
| Composite single-egress (For, While, ForEach, TryCatchFinally, Parallel, single-egress Assert with body) | The block + its full internal sub-tree (every loop iteration, try + optional catch + finally, every parallel branch, etc.) | The control's after-egress (the engine does not enter the downstream sibling on the canvas) |
| Branching (IfElse, SwitchCase, Assert-split) | The block + the chosen branch's full sub-tree | The leaf of each chosen branch (no traversal past the branch into whatever block would come after the control) |

The boundary is enumerated structurally, not by execution outcome - the engine knows the boundary before traversal begins because it is derivable from the workflow's adjacency and block-shape metadata.
:::

## Run from a Block to the end

::: basics
Right-click a Block and pick 'Run from Here'. The run starts at that Block and goes on to the end of the Test.

::: details
'Run from Here' and 'Debug from Here' start at the Block and follow the flow until the Test ends. The Blocks before it never run.

A disabled Block on the way does nothing, and the run goes on after it. The same holds for a Block that you marked with 'Skip' since your last run. To run it, pick 'Unskip' first. Skip marks go away when a run ends, so a mark from an earlier run has no effect.

::: design
The right-click context menu on a canvas block also offers **Run from Here** (pauses on errors with Pause on Errors on) and **Debug from Here** (honors breakpoints and both pause options). These are the partial-graph variants: the engine starts traversal at the chosen block and continues forward through every reachable downstream block until the test would naturally terminate. Blocks upstream of the chosen start block never execute.

**Differences from single-element execution**: Where Run/Debug Current is bounded by the chosen block's own sub-tree and stops at its after-egress, Run/Debug from Here continues PAST the after-egress and follows every outgoing edge to the end of the workflow. Same eligibility rules (Break / Continue / Note disabled), same ephemeral session model, same state carried in from the session (see [The values that the run starts with](#the-values-that-the-run-starts-with)), same WS event surface, same toast-on-terminal pattern.

**Skipped and disabled blocks encountered during traversal**: Existing canvas-state semantics carry over. A `disabled` block downstream of the chosen start is bypassed (no-op pass-through). A block already marked `skipped` from a prior session has no special meaning at the start of a new ephemeral session.

A skip mark set on the canvas after the last run ended does count: the run bypasses that block and goes on after it. The marks of an earlier run went when that run ended.
:::

## Pause in a partial run

::: details
'Debug Current' and 'Debug from Here' pause as a [debug run](05-debug-a-test.md) of the whole Test does:

- at each breakpoint that the run reaches
- at each Block that fails, when 'Pause on Errors' is on
- at the first Block, when 'Pause on First Block' is on; with 'Debug from Here', that is the Block that you picked

'Run from Here' pauses only at a Block that fails, when 'Pause on Errors' is on. 'Run Current' does so too, but only for a Block that holds others, such as a loop or a Function. Both ignore breakpoints and 'Pause on First Block'.

You turn these options on in the menu ['Runtime Options'](05-debug-a-test.md#pause-without-a-breakpoint).

::: design
**Pause semantics**: In Debug from Here, existing breakpoints on any reachable downstream block trigger pauses normally, and with Pause on First Block on the engine pauses AT the chosen start block (the first block of THIS run, not the workflow's actual Start node). With Pause on Errors on, error pauses fire throughout the run in both variants. Run from Here ignores breakpoints and Pause on First Block.
:::

## When you can use it

::: basics
The menu items work for nearly every Block. They are gray while another run goes on. Save a new Test and pick an environment first.

::: details
Before the first partial run, save the Test once and [pick an environment](02-environments.md#pick-an-environment). Otherwise a notice says `Save the test before running.` or `Select an environment before running.` You do not have to save later changes.

WAVE [checks the whole Test](../05-workbench/10-check-a-test.md) before a partial run too. So a Block that is not complete stops the run, also when the run would not reach it.

The four menu items work for every plugin, every Function and nearly every control. They are gray in these cases:

- The Block is a Break or a Continue. It has a meaning only inside its loop.
- The Block is a Note, which does not run.
- The Block is disabled or skipped.
- Another run goes on in the Workbench or is paused. Stop it, or let it go on to its end.

::: design
**REQ-3.2.1.5**

**Eligibility**: The Run Current / Debug Current items are offered on every plugin block, every saved block, and every control EXCEPT three: Break, Continue, and Note. Note is non-executable; Break and Continue are flow-control signals whose semantics are only defined inside their parent loop, so single-element execution outside that context is rejected. The menu items render disabled (visible, grayed) on those three block types so the affordance is discoverable but not actionable. The same items are also disabled while the Workbench session is `running` or `paused`, while the block is in a `disabled` or `skipped` state, and on stale or transient render states - matching the existing destructive-action gating pattern on the same context menu.

**Concurrency**: Only one Workbench session is active at a time. While a session is running or paused, the Run Current / Debug Current menu items (and the Run from Here / Debug from Here items, see [Run from a Block to the end](#run-from-a-block-to-the-end)) are disabled. The user must Stop or Continue to terminal before another single-element or partial-graph run can be initiated.

A partial run needs a test that was saved at least once and an environment chosen in the toolbar. Without them, a notice says `Save the test before running.` or `Select an environment before running.`

The check before a run covers the whole test, also for a partial run.
:::

## Inside a Function

::: details
Open a [Function](../08-functions/03-how-a-function-runs.md) on the canvas, and its Blocks have the same four menu items. This holds for a Function inside another Function, and for a Shared Function that you can only read.

The run stays inside that Function. 'Run Current' runs the Block that you picked. 'Run from Here' goes on to the end of the Function, and not into the Test around it.

::: design
**REQ-3.2.1.5**

**Inside a Function body**: Run Current and Debug Current are offered on a block inside an opened Function body at any depth, including the read-only inspect view of a Published Function. The run identifies the block by the path of Function instances from the Test canvas plus the block's id, and runs the block's sub-tree inside that Function instance.

**Inside a Function body**: Run/Debug from Here on a block inside an opened Function body, at any depth, starts at that block inside that Function instance and runs through the rest of that Function body; it does not continue into the flow the Function Block sits in.
:::

## The values that the run starts with

::: basics
The run uses the values that your last run left in the variables. To start with the values from the definitions of the variables, click 'Reset' first and keep 'Variable Values' ticked.

::: details
A partial run resets nothing. It starts with what the last run in the Workbench left: the values of the variables, the states of the Blocks and the open SSH sessions. The next partial run starts with what this one leaves.

| Variable | Value at the start |
|---|---|
| A Block wrote it, or you [set its Current value](../06-variables/04-change-a-value-in-a-run.md) | That value. |
| Its value is the result of an expression or a template | The last result, when an earlier run worked it out. A time or a random value stays the same from one partial run to the next. |
| You changed its expression, or a variable that the expression reads, also through another variable | A new result. The Variable Manager drops the old one when you make the change. |
| No run gave it a value | The value of its definition, as it is now. An edit that you made after the last run counts. Without a value, it is null. |
| An earlier run marked it as secret | The value that it has. It stays secret. |

Inside one run, WAVE does not work out a result a second time, also when a Block changes a variable that the expression reads.

Inside a Function, the run starts with the inputs, outputs and local variables that the last run of that Function left. A local variable that no run gave a value follows its definition. All this also holds for 'Run Scope' and 'Debug Scope' while a Function is open.

The Blocks before your Block did not run, so a value can be old or a default. Check the values in the Variable Manager before you start. It shows a live value for each variable that has one, and the definition for the others.

To start clean, click 'Reset' and keep 'Variable Values' ticked in the window that opens. The variables of the Test then start with their definitions, and the inputs and local variables of a Function start with their declared defaults. The same happens before your first run. When you then run something inside a Function, a notice says that there is no earlier run to take values from.

::: design
**REQ-3.2.1.5**

**Variable bootstrap**: Every ad-hoc run - Run Current and Run from Here at any level, Run Scope inside a Function body, and their Debug variants - starts from what the Workbench session holds now: the Test's variable values, the block states and the open SSH sessions as the most recent run left them, and for a Function body the instance's inputs and outputs as its most recent run left them, with the values the session gave its local variables. The session holds a value for a Test variable once something in the session gave it one: a block wrote it, an expression or a template was evaluated, or a current-value edit set it. It holds a value for a Function's input, output or local variable once a block in that Function wrote it or a current-value edit set it in that Function's scope. An evaluated result is held only while what it was computed from stays as it was: when the engineer edits the variable's source, or a variable it reads - in the definition or with a current-value edit, directly or through another computed variable - the next ad-hoc run evaluates it again, and the Variable Manager drops the old result at the edit. A result nothing touched is not evaluated again, so a time or a random value stays the same from one block run to the next. A value a block wrote into the variable itself, and a current-value edit of its value, still win. Nothing is evaluated again inside one run: a result the run already holds stays as it is when a block of that run writes a variable it reads. A Test variable, or a Function's local variable, the session gave no value has none of its own and follows its definition as it stands when the ad-hoc run starts, so a value edited after the last run is used by the next ad-hoc run, and a variable with no value holds null until it is given one. The Variable Manager shows a live value only for a variable the session gave one, so the row of a variable that follows its definition shows that definition. A variable an earlier run of the session marked secret as it ran stays secret, with the value it carries, in the ad-hoc runs that follow. Starting an ad-hoc run resets nothing, and what it produces is where the next ad-hoc run starts. Reset is the way to start clean: after a Reset with Variable Values ticked, or before any run in the session, the Test's variables start from their definitions and a Function body's inputs and local variables start from their declared defaults, with the advisory note that prior-run state is unavailable. Because WAVE's Variable Manager validates every input-parameter and expression-field reference at design time, a runtime "undefined variable" cannot arise from a saved test. Variable values may be defaults or stale relative to what an upstream block would have produced in a real run; that is the user's call to make at the moment of triggering the run.
:::

## See the result

::: basics
The Block on the canvas shows if it passed or failed, and a notice in the corner says so too. The run does not show in your past runs.

::: details
You stay on the canvas, and no window opens:

- The [ring around the Block](04-watch-a-run.md#what-the-blocks-show) is blue while the Block runs. Then it turns green or red, for passed or failed.
- The Console shows the lines that the Block writes.
- The Variable Manager shows the new values of the variables that the Block writes.
- At the end, a notice says that the Block ran successfully, or that it failed and why.

WAVE does not keep such a run, so it is not in [Past runs](../11-results/01-past-runs.md).

::: design
**REQ-3.2.1.5**

**Result surface**: A single-element run does not navigate or open a modal. The canvas pulses on the touched block (running glow, then completed/failed border state) via the same `block_status_changed` events; the Console panel receives any logs the plugin emits; the Variable Manager updates any variables the plugin writes; on terminal status, a toast surfaces "Block <name> ran successfully" or "Block <name> failed: <one-line error>". The session is ephemeral - no Execution record is created and no entry appears in Execution History.
:::
