# Debug a Test

::: basics
A debug run stops at the Blocks that you choose. While it waits, you can look at the variables, run one more Block, or try a Block again. Use it to find out why a Test fails.

::: details
A debug run is a run in the Workbench that pauses at the Blocks that you choose. While it is paused, you can:

- Look at the value of each variable, and [change it](../06-variables/04-change-a-value-in-a-run.md)
- Go on one Block at a time
- Run the paused Block again, or skip it
- Mark other Blocks to pause at or to skip

A run that you start with 'Run' can pause too, at a Block that fails. For this, turn on ['Pause on Errors'](#pause-without-a-breakpoint). You then have the same buttons as in a debug run.

Only a run in the Workbench can pause. A run that you start from a list, or from the page of a Suite or a Regression, goes on until it ends or you stop it. You cannot make it pause from the canvas either. To find out why such a run failed, open [its record](../11-results/01-past-runs.md#find-out-why-a-test-failed) instead.

::: design
Debug Mode is the Workbench-only interactive execution mode that lets a test engineer observe a running test at block granularity: pausing on breakpoints, pausing on errors, pausing at the first block, and continuing or skipping from a paused state. Pausing on errors is also available to a plain Run in the Workbench. Debug Mode is strictly a Workbench capability - it is never offered on tracked executions (Entity List / Entity Detail runs), so the Executions list, Execution Detail view, Historical Test Canvas, and Workbench Tracked Execution Viewer never render Debug affordances.

**Will** (primary), **Ashley** (complex issues)

"Build and iterate on tests efficiently using interactive debugging"

> This is Will's development environment. He spends more time here than anywhere else.

```mermaid
flowchart TD
    A[Test Canvas] --> B[Set breakpoint on target block]
    B --> C[Click Debug ▶]
    C --> D[Test executes...]

    D --> E{Event?}
    E -->|Hits breakpoint| F[Pauses at breakpoint]

    F --> H{What now?}

    H -->|Inspect state| I[View Variable Watcher]
    H -->|Check block| J[View block inputs/outputs]
    H -->|Stop here| K[Stop Execution]
    H -->|Keep going| L[Step / Continue]

    I --> H
    J --> H
    L --> D

    K --> M[State preserved, no finalization]
    M --> N{Issue found?}

    N -->|Yes| O[Edit the block/script]
    N -->|No| P[Continue building test]

    O --> Q[Execute just that block]
    Q --> R{Output correct?}
    R -->|Yes| P
    R -->|No| O

    P --> S[Add more blocks]
    S --> T{How to test new blocks?}
    T -->|From specific block| U[Select block → Run from here]
    T -->|Full test| B

    U --> V[Execution starts from selected block]
    V --> D

    style M fill:#3b82f6,color:#fff
    style P fill:#22c55e,color:#fff
```

| Feature | Purpose | How It Helps |
|---------|---------|--------------|
| **Breakpoints** | Pause execution at specific nodes | "Stop here so I can inspect live state" |
| **Stop Execution** | Halt and preserve state | Variables remain populated, no finalization runs |
| **Execute single block** | Run just one block with current state | Test a fix without re-running the whole test |
| **Run from here** | Start execution from any block | Skip already-validated blocks, use existing state |
| **Step over** | Execute one node, pause again | "Let me see what happens next" |
| **Step into** | Enter Block internals | "I need to see inside this Block" |
| **Continue** | Run until next breakpoint | "Skip ahead to the interesting part" |
| **Modify variables** | Change values during pause | "What if I try a different input?" |

| Outcome | Indicator |
|---------|-----------|
| **Block works as expected** | Output correct, continue building |
| **Test complete** | All blocks added and verified |
:::

![A run that stopped at a breakpoint: the paused Block is amber, the toolbar shows the buttons to go on, and the Variable Manager shows the values so far](https://waveapp.dev/media/readme-debug.webp)

## Start a debug run

::: basics
Set a breakpoint on a Block, then click 'Debug' in the toolbar. The Test runs up to that Block and waits.

::: details
Click 'Debug', next to 'Run' in the toolbar over the canvas. It debugs what is open on the canvas. The arrow on the button offers 'Debug Scope' and 'Debug All'. They match the choices of the 'Run' button, which [Run a Test](01-run-a-test.md#run-all-or-only-a-part) explains.

To debug one Block or a part of the Test, right-click a Block and pick 'Debug Current' or 'Debug from Here'. [Run one Block or part of a Test](06-run-one-block.md) tells what each one runs.

A debug run needs a breakpoint, 'Pause on First Block' or 'Pause on Errors' to pause. Without one of them, it runs to the end and gets the same results as a normal run: passed, failed, stopped or skipped.

::: design
**REQ-3.2.1.2** Debug mode with breakpoint support

**Entry Points**: The Workbench canvas toolbar exposes a Debug split button alongside Run (per RUN-5/6). Primary click launches a debug run on the currently-opened scope; the dropdown chevron shows scope options matching the Run button pattern (Debug Scope, Debug All). The Runtime Options button between Debug and Run opens the options of both (RUN-10). The canvas right-click context menu on a block contributes per-element entries: Debug Current, Run Current, Debug from Here, Run from Here. The canvas right-click context menu (on the empty canvas) contributes Clear Breakpoints plus Pause on Errors and Pause on First Block toggles that mirror Runtime Options.

**Ephemeral-Only**: Debug Mode applies only to ephemeral Workbench execution. The tracked-execution path (RunDialog, POST /executions, Execution Detail) has no Debug affordance and no Runtime Options. A tracked execution cannot be paused by a breakpoint, cannot honor a Pause-on-first-block option, and will not pause on an error, whatever the defaults in Settings say - it either runs to its terminal status or is Stopped by the user. When such a run shows in the Workbench, its canvas menu cannot pause it either: the server refuses the change with `This run was started outside the Workbench, so it cannot be paused`. This separation keeps the execution-history surface deterministic and the ephemeral surface deeply introspectable.

| Entry Point | When Used |
|-------------|-----------|
| **Test canvas → Debug ▶** | Building/iterating on a test |

**Run Request**: A Run and a Debug submit the same request shape, with these additional fields:

| Field | Source | Purpose |
|-------|--------|---------|
| `breakpoints` | Frontend workflow store (set of node ids with breakpoints) | The list of blocks on which the engine pauses BEFORE execution |
| `debug_options` | Runtime Options | `pause_on_first_block`, `pause_on_errors` |
| `debugs_run` | The button or menu entry that started the run | True for Debug only. The session read returns it, so a page that takes the run over knows whether the run takes breakpoints (REQ-3.2.2.3) |
| `log_level` | Runtime Options | The level the run writes at |
| `reset` | The Reset window | What to clear before the run starts |

Run and Debug share the same endpoint. What pauses a run comes from `breakpoints` and `debug_options` alone; `debugs_run` only records that the run was started as Debug. A Run sends no breakpoints or an empty list, and only a Debug run may set `pause_on_first_block`. With no breakpoint and no pause option the engine runs to completion without pausing. The clearing and the start are one request, so a start that is refused clears nothing. None of these fields is persisted on disk; they live only in memory for the open Test or Function.
:::

## Set breakpoints

::: basics
Right-click a Block and pick 'Toggle Breakpoint'. A red dot shows on the Block, and a debug run pauses there before the Block starts. Pick it again to remove the breakpoint.

::: details
Right-click a Block, or click `⋮` on it, and pick 'Toggle Breakpoint'. A red dot shows at the top right of the Block, and it stays there before, during and after a run. The run pauses before the Block starts. Pick 'Toggle Breakpoint' again to remove the breakpoint.

Only a debug run pauses at a breakpoint. A run that you start with 'Run' passes it, also when you set the breakpoint during that run.

You can add and remove breakpoints during a debug run too, while it runs and while it is paused. The run pauses at the next Block that has a breakpoint and has not run yet. A new breakpoint on a Block that already ran does not bring the run back to it.

To remove all breakpoints, right-click the empty canvas and pick 'Clear Breakpoints'. A debug run that is going on then no longer stops at them. The item is gray when the Test has no breakpoint.

WAVE keeps your breakpoints while the Test is open in the Workbench, also when you edit or run it. It never saves them in the Test. They are gone when you:

- close the Test or open another one
- reload the page while no debug run goes on

::: design
**REQ-3.2.2.1** Set breakpoints before/during execution

**Breakpoint Ownership**: Breakpoints are owned by the frontend. They are a per-open-test in-memory set on the Workbench workflow store (the existing `breakpoints: Set<string>` already in the store). Breakpoints act on Debug runs only: one set during a plain Run never pauses it. The set persists for as long as the test is open in the Workbench - across panning, zooming, editing, running, and pausing. It clears when the user closes the test (navigates away to a different test, a different surface, or explicitly discards the draft). Breakpoints are not persisted to the test definition or to localStorage - they are an ephemeral debugging artifact that belongs to the person debugging, not to the test asset. While a Debug run is live, its backend session holds the breakpoint set it runs with, and the session read returns it, so a page reload during a live Debug run brings the red dots back from the session (REQ-3.2.2.3 Reload While Paused). A reload with no live run starts with no breakpoints.

**Setting a Breakpoint (pre-run)**: The user opens the block's context menu or action row (CANVAS-143) and picks "Toggle Breakpoint". A red dot renders at the top-right corner of the block (CANVAS-82). Toggling again removes the breakpoint.

**Setting a Breakpoint (during a Debug run)**: The same toggle affordance is available while a Debug run is live (Running or Paused). When toggled during a live run, the Workbench sends a PATCH to the workbench session's breakpoint endpoint. The backend updates the in-engine breakpoint set and the next not-yet-executed block that hits a breakpoint will pause the engine. Blocks that have already executed earlier in the same run are not re-evaluated.

**Breakpoint Visual**: A small filled red disc at the top-right of the block, overlapping the block border. Visible in all canvas states (idle, running, paused, terminal). Paused blocks that also carry a breakpoint render both the amber paused ring (CANVAS-81) and the red breakpoint dot.
:::

## Pause without a breakpoint

::: basics
Click the icon with two sliders, between 'Debug' and 'Run'. 'Pause on Errors' pauses a run at each Block that fails. 'Pause on First Block' pauses a debug run at its start.

::: details
The icon with two sliders, between 'Debug' and 'Run', opens the menu 'Runtime Options'. It holds the options of both buttons, for a Test and for a Function that you opened on its own:

| Option | Default | What it does |
|---|---|---|
| 'Log Level' | Run Log Level, from the settings | Sets the lowest level of the lines that the open Test or Function writes to the [Console](07-console.md). |
| 'Reset State on Run' | Off | A click on 'Run' or 'Debug' first clears what the last run left, through the [Reset window](04-watch-a-run.md#when-a-run-ends). This holds for their Scope and All choices too. |
| 'Pause on Errors' | Off | The run pauses at a Block when it fails, before a [Try / Catch](../../blocks/02-controls/06-try-catch.md) around it handles the error. |
| 'Pause on First Block' | Off | A debug run pauses before its first Block. This option has no effect on 'Run'. |

The icon is blue while an option is on, or while you have another 'Log Level' than the default.

### Change the options

A change in the menu holds for the open Test or Function until you close it. It stays when you visit another page, or load the page again in the same tab. It never changes the defaults.

- **Set the defaults**: Click 'Manage Defaults' at the end of the menu. It opens Settings > General > Workbench.
- **Go back to the defaults**: Click the arrow 'Restore Defaults' beside it. The arrow shows only while an option is not at its default.
- **During a run**: The icon stays in the toolbar, right before 'Stop'. 'Log Level' and 'Pause on Errors' count at once for that run. The other two options count from the next run.

'Pause on Errors' and 'Pause on First Block' are in the right-click menu of the empty canvas too. A check mark shows that an option is on. If a change there does not reach the run, a notice with the title `Pause on Errors Not Applied` tells you.

### Which runs pause

| How you start the run | With 'Pause on Errors' on | At breakpoints, or with 'Pause on First Block' on |
|---|---|---|
| 'Debug', 'Debug Scope', 'Debug All', 'Debug Current' or 'Debug from Here' | Pauses | Pauses |
| 'Run', 'Run Scope', 'Run All' or 'Run from Here' | Pauses | Does not pause |
| 'Run Current' on a Block that holds others, such as a loop or a Function | Pauses | Does not pause |
| 'Run Current' on any other Block, or 'Run' in the editor of a Block | Does not pause | Does not pause |
| Outside the Workbench, such as from a list | Does not pause | Does not pause |

One failure pauses the run once. This matters for a Block with other Blocks inside it, such as a loop or a Parallel:

| What happens | Where the run pauses |
|---|---|
| The outer Block fails for a reason of its own. Examples are a While at its maximum iterations, a time limit and a Wait Until that timed out. | Once, at the outer Block. |
| A Block inside fails, and the outer Block or the Function fails because of it. | Once, at the Block inside. |
| A Block inside fails, and a Try / Catch inside the same outer Block handles it. Later the outer Block fails for a reason of its own. | Once, at the Block inside. |

::: design
**Runtime Options** (RUN-10 through RUN-12, RUN-16 through RUN-18, DEBUG-4 through DEBUG-8): One menu holds the options of Run and Debug, titled `Runtime Options`:

**REQ-3.2.1.2**

| Group | Option | Default | Effect |
|-------|--------|---------|--------|
| Run and Debug | `Log Level` | Run Log Level | The lowest level the open Test or Function writes (REQ-3.7.2.6) |
| Run and Debug | `Reset State on Run` | Off | A Run or Debug from the toolbar, its Scope and All choices included, first clears what the last run left, through the Reset window (REQ-5.2.1.23) |
| Run and Debug | `Pause on Errors` | Off | Engine pauses at the failing block the moment it fails, a container that fails for its own reason included, BEFORE any try-catch handler in scope runs. One failure causes one pause: a container or Function instance that fails because of it does not pause again. |
| `Debug` | `Pause on First Block` | Off | Engine pauses BEFORE the first executable block is run. Applies only to Debug runs. |

The button stands between Debug and Run and is blue while an option is on or Log Level was changed. The menu's last row, under a divider, is `Manage Defaults`, which opens Settings > General > Workbench; at its right end the arrow button `Restore Defaults` shows only while an option differs from its default, and puts the menu's options back.

**Defaults and changes** (RUN-12): The defaults are settings of this WAVE (REQ-4.7.17). A change made in the menu holds for the open Test or Function, over a visit to another page and a page load in the same tab, until it is closed; it never changes the settings.

**During a run** (RUN-17): The button stays while a run goes and while it is paused, right before Stop, with every option usable. Log Level and Pause on Errors count at once, for that run. Reset State on Run and Pause on First Block count from the next run.

**Which runs pause on errors** (RUN-18):

| Started with | Pause on Errors | Pause on First Block and breakpoints |
|--------------|-----------------|--------------------------------------|
| Run, Run Scope, Run All, Run from Here | Yes | No |
| Run Current on a Block that holds others, a container or a Function | Yes | No |
| Run Current on a plain Block, Run in a Block's editor | No | No |
| Debug, Debug Scope, Debug All, Debug from Here, Debug Current | Yes | Yes |
| Any run started outside the Workbench | No | No |

The options hold for a Test and for a Function opened on its own alike. A Run that pauses on an error shows the same paused toolbar as Debug.

**Pause on errors and containers**: A container counts for Pause on errors like any block, with one failure causing one pause:

| Case | Pause |
|------|-------|
| A container, on the main flow or in any sub-flow, fails for its own reason (a While at its maximum iterations, the time limit of a For, For Each, While or Parallel, a Wait Until that timed out), and no failure inside it paused the run before | Pauses once, at the container; Continue takes the failure on |
| A failure inside a container paused the run and was then caught inside that container; later the container fails for its own reason | No pause at the container |
| A container or Function instance fails because of the failure that paused the run | No second pause |
| A container run by Repeat Step | No pause inside it or at it (REQ-3.2.1.4 One pause) |

Right-clicking on the empty canvas (not on a block) exposes three new debug-related items in addition to whatever items existed before:

| Item | Type | Behavior |
|------|------|----------|
| Clear Breakpoints | Action | Empties the workflow's breakpoint set. Disabled when no breakpoints are set. If a Workbench session is currently active, the change is also pushed to the running engine via the existing PATCH `/workbench/{session_id}/breakpoints` endpoint with an empty list, so already-armed breakpoints stop pausing the engine on subsequent blocks. |
| Pause on Errors | Toggle | Mirrors Pause on Errors of Runtime Options for the open Test or Function, with its check-state in the menu. During a run the change also reaches the running engine and counts for the next failure. When it could not reach the run, a toast titled `Pause on Errors Not Applied` says so. |
| Pause on First Block | Toggle | Mirrors Pause on First Block of Runtime Options, with the same check-state. A change during a run counts from the next Debug run. |

These items remain enabled at all times (even during a running or paused session) because they are pure preference toggles - the Clear Breakpoints item is the only one of the three that is conditionally disabled (when the breakpoint set is empty). They are appended to the bottom of the existing canvas context menu with a separator above so they group cleanly with each other and remain visually distinct from any pre-existing canvas menu items.
:::

## While the run is paused

::: basics
The paused Block has an amber ring, and the toolbar shows the debug buttons. The Variable Manager shows the values so far.

::: details
No Block runs while the run is paused. This is what you see:

| Place | What it shows |
|---|---|
| Breadcrumb bar | The status `● Paused` in amber. |
| Paused Block | An amber ring and the badge `PAUSED`. Its red dot stays when it has a breakpoint. |
| Other Blocks | What the run did with them so far, such as passed or skipped. |
| [Variable Manager](../06-variables/01-variable-manager.md) | The last value that a Block wrote to each variable. |
| [Console](07-console.md) | An amber line that names the paused Block and the reason, such as `⏸ Paused at Load orders (breakpoint)`. After an error, it holds the error message too. |
| Toolbar | 'Step Over', 'Step Into', 'Repeat Step', 'Continue', 'Skip Block', the icon 'Runtime Options', 'Stop' and 'Focus Current'. |

When the buttons do not all fit with their labels, they show icons only. 'Save' and 'Edit' show as icons during each run. Point at an icon to see its label. 'Focus Current' moves the view to the paused Block, as [Place and connect Blocks](../05-workbench/03-place-and-connect-blocks.md#follow-a-run-or-a-build) tells.

The Tools Palette, the Variable Manager and the Console stay open or closed, as you left them. The Console keeps its height too. Until you change it, the palette is closed and the Variable Manager is open.

You can select another Block to look at its settings, set a breakpoint on it or mark it as skipped. The mouse and the menus do not add, move, connect or delete Blocks until the run ends. [Some keys still do](../05-workbench/07-keyboard-and-mouse.md#when-the-keys-work), so do not use them now. No other run can start beside a paused run.

::: design
**REQ-3.2.2.3** Pause/resume execution

Debug Mode introduces three independent triggers that move the engine from Running to Paused:

| Trigger | When |
|---------|------|
| Breakpoint hit | Engine reaches a block whose id is in the live breakpoints set. It pauses BEFORE the block starts executing, before any of the block's plugin code runs and before any output bindings are resolved. |
| Pause on first block | If the `pause_on_first_block` option was set at Debug start, the engine pauses BEFORE the first executable (non-Start) block of the workflow, regardless of whether that block has a breakpoint. |
| Pause on errors | While `pause_on_errors` is on, for a Run or a Debug, the engine pauses at any block that fails, a container that fails for its own reason included. The pause happens AFTER the failure but BEFORE any try-catch handler in the enclosing scope runs. The failed block already has its result, so Continue and Step Over do not run it again: they follow failure routing (REQ-3.2.1.4 Commit semantics) and never pause again on that failure, including at an enclosing container or Function instance that fails because of it. |

**Paused-state Contract**: While paused, the engine holds its asyncio run task in a wait state on a resumption signal. No further blocks execute. Variable values last written by completed blocks remain in the in-memory variable store and are visible in the Variable Manager. Log entries continue to appear on the Console for any events that happened just before the pause. The WebSocket emits a `debug_breakpoint_hit` event carrying `node_id`, pause reason (`breakpoint` / `first_block` / `error`), and (for errors) the exception class and message.

**Paused Canvas Visual** (CANVAS-79 through CANVAS-88):

| Element | State while Paused |
|---------|-------------------|
| Breadcrumb status | `● Paused` in amber |
| Paused block | 3px amber ring outside the block, no selection halo; the text keeps its idle position; breakpoint dot continues to render if present |
| Other blocks | Idle/completed/skipped visuals per their run status |
| Palette | Stays as the person left it: the closed strip until they open it |
| Variable Manager | Stays as the person left it; open by default |
| Console | Emits `⏸ Paused at [Name] (breakpoint)` / `(pause on first)` / `(pause on error: <msg>)` in amber |
| Console height | The Console keeps the open state and the height the person left it in |

**Paused Toolbar** (CANVAS-80): Step Over, Step Into, Repeat Step, Continue, Skip Block, Stop, Focus Current, on one row (CANVAS-250, REQ-3.2.1.3 Paused toolbar on one row). The Stop button carries the tracked-execution stop-confirmation policy only when the Workbench is acting as a tracked-execution viewer; for ephemeral Debug runs Stop is unconfirmed (the rapid-iteration policy from [Watch a run](04-watch-a-run.md#stop-a-run) applies).

**Selection during Pause** (CANVAS-83, 84): Paused and Selected are different states. The user can select a different block while paused; selection gives access to a limited set of actions appropriate to the debugging context (inspect config, toggle breakpoint, toggle skip). Structural edits (drag, connect, add, delete) are not available while an execution is live, matching the existing Workbench contract.

**REQ-3.2.2.5** Real-time progress monitoring

Debug Mode reuses the real-time progress infrastructure described in [Watch a run](04-watch-a-run.md#what-the-blocks-show) (live flow visualization, block highlighting, breadcrumb status). The only Debug-specific addition is the `debug_breakpoint_hit` event, which carries the node id, pause reason, and (on error pauses) the exception class plus message. The event drives the Paused canvas visual transitions enumerated above.
:::

## Step through the Blocks

::: basics
'Step Over' runs the paused Block and pauses before the next one. 'Step Into' goes inside a Block that holds other Blocks. 'Continue' runs on to the next breakpoint, or to the end.

::: details
| Button | What it does |
|---|---|
| Step Over | Runs the paused Block to its end and pauses before the Block after it. A Block with other Blocks inside runs whole: every pass of a loop, every path of a Try / Catch, or the branch that the run takes. |
| Step Into | Goes inside the paused Block and pauses before the first Block there. |
| Continue | Runs on from the paused Block to the next breakpoint, to the next error when 'Pause on Errors' is on, or to the end. |

'Step Into' depends on the kind of the paused Block:

| Paused Block | Where 'Step Into' pauses |
|---|---|
| A loop, a Try / Catch or a Parallel | Before the first Block inside it. |
| An If / Else, a Switch or an Assert with a pass lane and a fail lane | At the first Block of the branch that the run takes. |
| A Function | Inside the Function, which then runs step by step. |
| A loop that has nothing to run, such as a For Each with no items, and any other Block | At the Block after it, as 'Step Over' does. |

### When the paused Block already has a result

A Block that failed and paused the run has a result. So does a Block that you ran with 'Repeat Step'. 'Step Over' and 'Continue' do not run such a Block again:

- **It passed**: The run goes on to the next Block.
- **It failed**: The run goes to the Catch path of a Try / Catch around the Block, and 'Step Over' pauses before the first Block of that path. Without a Try / Catch, the flow ends there, as with any failed Block. The run does not pause for that failure again.

'Step Into' does run a Block again when it holds other Blocks or is a Function. The new result replaces the earlier one.

### What the canvas shows

The canvas keeps your zoom and position while you step. When the run pauses in another Function than the one you look at, the canvas opens that Function.

::: design
**REQ-3.2.1.3** Step-by-step execution

The Paused Toolbar exposes Step Over and Step Into using standard debugger semantics.

**Step Over**: Runs the paused block to completion and pauses before its sibling-after. On a control-flow parent, the entire sub-graph under the parent runs atomically (all loop iterations, every try-catch path, the taken branch of a divergence) before the engine pauses on the first block past the parent's post-control egress. A paused block that already has a result - it failed and caused an error pause, or Repeat Step ran it - is not run again: Step Over proceeds from that result and pauses before the next block the run reaches. A passed result goes on to the sibling-after; a failed result follows failure routing, and the pause lands on the first block that routing runs (the first block of a surrounding catch path).

**Step Into**: On a parent with an inner body (loops, try-catch, parallel), pauses before the first body block. On a parent that only evaluates and routes (If-Else, Assert-Split, Switch), pauses on the first block of the selected egress. On a leaf, collapses to Step Over. On a control-flow parent whose body is empty at runtime (For-count=0, ForEach over empty, while-false-on-first), also collapses to Step Over. On a container or a Function instance, Step Into always enters and runs the body step by step, even when the block already has a result from Repeat Step or an error pause; the outcome of that stepped run replaces the earlier result. On a leaf that already has a result, Step Into behaves as Step Over and does not run the block again.

**REQ-3.2.2.3**

**Continue**: Releases the resumption signal; engine resumes execution from the paused block onward. Execution runs until the next trigger (breakpoint, pause on errors, or terminal status). A Debug run with no remaining triggers runs to the same terminal outcomes as a regular run: `passed`, `failed`, `stopped`, `skipped`.

**REQ-3.2.1.3**

**Paused toolbar on one row** (CANVAS-250): The canvas toolbar stays one row, 48 pixels high, at a 1280-pixel window and wider, in every run state, so the canvas height is the same idle, running and paused. When the seven paused buttons - Step Over, Step Into, Repeat Step, Continue, Skip Block, Stop and Focus Current - fit with their labels, as they do at a 1440-pixel window, each shows its icon and label. When the labels do not fit, all seven show icon-only, never some labeled and some not; each icon-only button keeps its label as its tooltip, shown below the button, and as its accessible name. The Runtime Options button stands right before Stop as an icon in every state. While a run goes or is paused, Save and Edit show as icons only, each with its name as its tooltip and accessible name. Stop keeps its options caret, and the existing shortcuts, focus order and enabled states do not change.

**View kept while stepping**: A pause, Step Over and Continue keep the zoom and pan the person set, also inside a Function body. The canvas moves to another level only when the run pauses in a different Function than the one in view, and then shows that Function's remembered view (REQ-3.1.1.1 When the View Changes by Itself).
:::

## Repeat the paused Block

::: basics
'Repeat Step' runs the paused Block again and stays there. Change a value first, and see if the Block passes now.

::: details
'Repeat Step' runs the paused Block with the values that the variables have now, and the run stays paused at the same Block. It works for each kind of pause, and in every place: branches, loops, Functions and [Remote Execution](../../blocks/04-remote/04-remote-execution.md) too. It also works in a run that you started with 'Debug Current' or 'Debug from Here'. You can repeat a Block as often as you like.

- **Result**: The Console adds a line that says if the Block passed or failed, such as `⟳ Repeated 'Load orders' - passed`. The Block keeps its amber ring.
- **No new pause**: A repeat does not pause at a breakpoint or an error inside the Block. When the repeat fails, the run stays paused as before.
- **Last result counts**: When you go on, the run uses the result of the last repeat. After a repeat that passed, no Catch path runs. After one that failed, the Catch path runs, or the flow ends when there is none.
- **Changes stay**: WAVE takes back nothing that a repeat did. A variable that it wrote, a request that it sent or a file that it changed stays that way.

While the run is paused at a Python Block, 'Run' in its editor repeats the Block with the script as it is there. [Python](../../blocks/06-system/02-python.md#run-the-script-from-the-editor) tells more.

::: design
**REQ-3.2.1.4** Block re-execution during pause

The Paused Toolbar's Repeat Step control re-runs the currently paused block in place: the engine executes the block's plugin code against the session's live variable state, commits output bindings, and re-pauses on the same block. The block's canvas badge updates to the re-run's terminal status (passed or failed) while the amber paused ring (CANVAS-81) remains, so both the outcome and the paused state are visible. The user may repeat any number of times, or advance via Continue / Step Over / Step Into / Skip Block. A repeat may substitute one parameter value of the paused block for that single execution, which is how the Python editor's Run tries an unsaved script while a debug run is paused at that block (PYRUN-21); the stored test is untouched. The editor's Run is busy while the repeat runs and is enabled again as soon as the repeat ends, passed or failed, so the next try needs no waiting and no reload. With no debug run paused at the block, the editor's Run is a Run Current of that block alone, and it runs exactly what the block's Save would save: the configuration sheet's whole unsaved draft, every editor open from it, and this editor's script, for that one run only and never saved. While something other than this script would block that sheet's Save, Run is disabled and says so with the same note.

**One pause**: A repeat runs the block through without pausing inside it: breakpoints and pause on errors within a repeated container do not fire. This holds for every container - loops, Try/Catch, If/Else, Switch, Parallel, Wait Until, Function and Remote Execution - wherever the container sits. A repeat that fails, during any kind of pause, stays in the same single pause: the block shows failed and the user may repeat again or advance.

**Status after a repeat**: The run's status stays Paused after every repeat, also when the repeat failed. The Paused toolbar stays active, a page reload shows the same paused run, and no second run can start beside it.

**Commit semantics**: Each repeat replaces the block's result. On advance, Continue and Step Over do not run the block again: the engine uses the latest result and its signals to drive successor routing (try-catch selection, diverging-branch selection). Intermediate attempts are not aggregated. A latest result that passed goes on down the normal path; a latest result that failed follows failure routing - a surrounding try-catch runs its catch path, otherwise the flow ends as with any failed block - and does not pause again on that failure. A try block whose repeat passes does not trigger its catch on Continue; a try block whose repeat fails again does. A block paused on an error has a result from the start, so Continue and Step Over take the failure path unless a repeat during the pause passed. Step Into on a container or a Function instance is the one advance that runs the block again, step by step (REQ-3.2.1.3). Skip Block marks the block skipped whatever its result (REQ-3.2.2.2).

**Every sub-flow**: These rules hold wherever the paused block sits - the main flow, try-catch paths, parallel branches, loop bodies, Wait Until bodies, Switch cases, Function bodies and Remote Execution bodies - and in Debug Current and Debug from Here runs.

**Writes stick**: Variable writes, external HTTP calls, file I/O, and other plugin side effects produced by Repeat Step are permanent. The UI does not sandbox or roll back. Blocks that mutate external state should be re-run deliberately.

**Availability**: Repeat Step is active on the Paused Toolbar while the session is paused, regardless of the pause reason (breakpoint-before, first-block, step, or error). It is hidden on the Running-state toolbar. The button has no effect when there is no block on which to re-run (paused_node_id is null).

**Events and Console**: On click, the Console emits `⟳ Repeated '[Name]' - [status]` at INFO (passed), WARN (skipped), or ERROR (failed) level depending on the re-run's outcome. The WebSocket `debug_breakpoint_hit` event after the re-run carries the updated `reason`.
:::

## Skip a Block

::: basics
'Skip Block' leaves out the paused Block and pauses before the next one. You can also [mark a Block as skipped](../05-workbench/04-blocks-on-the-canvas.md#disable-or-skip-a-block) before the run reaches it.

::: details
Click 'Skip Block' to go past the paused Block. It shows as skipped at once, and the run pauses before the next Block. WAVE takes back nothing that the earlier Blocks did.

- **A Block with other Blocks inside, such as a loop or a Switch**: All Blocks inside are skipped too. The run pauses at the first Block after the outer one.
- **An If / Else, or an Assert with a pass lane and a fail lane**: 'Skip Block' is gray, because no single Block comes after it. Click 'Step Into' and skip a Block in the branch.
- **A Block that already has a result**: The run goes on along its normal path, also when the Block failed before. No Catch path runs. What the Block already changed stays.

To skip a Block that the run has not reached, right-click it and pick 'Skip'. You can do this before the run, while it runs and while it is paused. The Block shows as skipped at once, and the run passes it.

::: design
**REQ-3.2.2.2** Skip blocks during runtime

Runtime block skipping is an existing, pre-run capability: a user marks blocks as skipped from the canvas action row or context menu, and the engine treats them as bypassed when it encounters them. Debug Mode extends this with an in-pause Skip action:

**Skip-at-Pause**: While the engine is paused at a block X (breakpoint, pause-on-first-block, or pause-on-errors), the Paused toolbar exposes a Skip Block control. Clicking it marks X with runtime status `skipped` (the gray ring, CANVAS-72), advances the engine past the block, and pauses BEFORE the next block. Skip does NOT unwind any variable or side effect produced by prior blocks. X paints Skipped on the live canvas the moment Skip Block is clicked, together with the blocks the skip cascades to, not only when the engine moves on, and a reload shows the same.

**Skip toggle while paused**: While a debug run is paused, toggling Skip on any later block is accepted by the run, exactly as while it is running: the block paints Skipped at once, the engine passes it by when it gets there, and no error toast appears. A reload shows the same canvas.

**Skipping a block that has a result**: Skip applies the same way to a paused block that already has a result from an error pause or from Repeat Step. The block is marked skipped and the flow continues on its normal path: no catch path runs for the earlier failure. Whatever the block or its repeats already changed (variable writes, requests sent, files changed) stays.

**Control-flow parents**: For a parent with a single post-control egress (the 'then' handle), Skip marks the parent skipped, cascades the skipped visual to every block on its inner body or branch paths, and pauses on the first block of the 'then' egress. For a parent whose egresses are mutually exclusive with no unambiguous sibling-after (If-Else, Assert-Split), Skip is rejected: the Paused Toolbar disables the control and the engineer must step into a branch and skip a leaf there instead.

**REQ-3.2.2.3**

**Skip Toggled While Paused**: A skip mark toggled on a block while the run is paused is accepted by the session, exactly as while it runs, and takes effect when the run continues: the engine bypasses that block when it reaches it. No error toast shows for it.
:::

## Stop the run or reload the page

::: basics
Click 'Stop' and confirm to end the run. When you reload the page instead, the run stays paused where it was.

::: details
'Stop' asks you to [confirm](04-watch-a-run.md#stop-a-run), then ends the debug run. The run ends at once, also while a Block works on a [slow regular expression](../../blocks/02-controls/04-assert.md#match-text-with-a-pattern). The variables keep their values, so you can correct a Block and then [run only that Block](06-run-one-block.md).

A reload of the page does not end a debug run. The canvas shows the same state as before: the breakpoints, the paused Block, the skipped Blocks, the skip marks and the debug buttons. Click 'Continue' to go on to the next breakpoint.

::: design
**REQ-3.2.2.4** Cancel execution with cleanup

The Paused-state toolbar exposes the same Stop control as the Running-state toolbar, with identical confirmation policy (unconfirmed for ephemeral Workbench runs).

**Stop during a slow pattern**: Stop ends the run at once also while a Block matches a slow regular expression; the run does not wait for the match to finish. While the match runs, its Block shows as running, and every other page and run answers at normal speed (REQ-3.3.1.2).

**REQ-3.2.2.3**

**Reload While Paused**: A page reload during a live Debug run restores the run from its backend session, which carries the breakpoint set and the paused block. The canvas shows the same state as before the reload: the red breakpoint dots, the paused block with its 3px amber ring and PAUSED run-state badge, `● Paused` in the breadcrumb status and the Paused toolbar, with no error toast. The skip marks are back too: they stay over a reload while a run is running or paused, and are gone once there is no run. Continue then runs on and stops at the next breakpoint, and a skip mark toggled while paused applies as above.
:::

::: design
## Design decisions

### Kinds of debugging

| ID | Decision |
|----|----------|
| GEN-3 | Live Debug vs Inspect Failure are distinct modes |

### Paused state

| ID | Decision |
|----|----------|
| CANVAS-79 | Status: `● Paused` in amber |
| CANVAS-80 | Header: [Step Over] [Step Into] [Repeat Step] [Continue] [Skip Block] [Runtime Options] [Stop] [Focus Current], on one row (CANVAS-250). Runtime Options is an icon, in the run state too |
| CANVAS-81 | Paused element: 3px amber ring outside the element, NO selection halo; the element's text keeps its idle position |
| CANVAS-82 | Breakpoint: red dot on element's top-right |
| CANVAS-83 | Paused ≠ Selected (different states) |
| CANVAS-84 | Selection during pause allowed with limited actions |
| CANVAS-85 | Palette stays as the person left it: the closed strip until they open it |
| CANVAS-86 | Variable Manager expanded by default |
| CANVAS-87 | Console: `⏸ Paused at [Name] (breakpoint)` in amber |
| CANVAS-88 | Console keeps the open state and the height the person left it in |
| CANVAS-250 | The canvas toolbar is one 48px row at a 1280px window and wider, so the canvas height never changes with the run state. When the seven paused buttons do not fit with their labels, all seven show icon-only, never a mix; each keeps its label as tooltip, shown below it, and as accessible name. When they fit, as at a 1440px window, the labels stay. The Runtime Options button stays in every run state as an icon, right before Stop, and Save and Edit are icons only while a run goes or is paused, with their names as tooltips |

### Debug options

| ID | Decision |
|----|----------|
| DEBUG-1 | Dropdown mirrors Run: `Debug Scope`, `Debug All` |
| DEBUG-2 | Debug Scope: `--color-primary` |
| DEBUG-3 | "Debug from Here" via context menu |
| DEBUG-4 | The debug options live in the Runtime Options menu (RUN-10, RUN-11); there is no menu for Debug alone |
| DEBUG-5 | The heading `Debug` holds one checkbox, `Pause on First Block`, for Debug only; `Pause on Errors` stands above it, for Run and Debug |
| DEBUG-6 | ☐ unchecked unless the defaults in Settings say otherwise |
| DEBUG-7 | The menu opens below its button, inside the window's right edge |
| DEBUG-8 | The canvas menu mirrors both, as `Pause on Errors` and `Pause on First Block`, for the open Test or Function; a change that did not reach a run shows the toast `Pause on Errors Not Applied` |
:::
