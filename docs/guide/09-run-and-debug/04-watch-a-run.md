# Watch a run

::: basics
While a Test runs, the canvas shows its progress live. You see which Block runs now, which Blocks passed and where the run failed.

::: details
During a run, the canvas in the Workbench changes as the run moves from Block to Block. Three places show a run, and each one has its own use:

| Where | What it shows |
|---|---|
| The canvas in the Workbench | The live view of one Test in a run: the state of each Block and the path that the flow takes. |
| [The page of a run](../11-results/01-past-runs.md#read-the-page-of-a-run) | The full record of a run: its progress, logs and results. The timeline is in its [report](../11-results/02-reports.md). |
| [The Dashboard](../10-organize-tests/04-dashboard.md) | A summary of the latest runs, which updates itself. |

::: design
The canvas provides live visual feedback during workflow execution, enabling test engineers to observe progress, identify failures, and understand execution flow without switching contexts.

**Detail View vs Viewer**: The execution detail view provides the record of a tracked run: its progress and logs while it runs, and its results after it ends. The Workbench viewer provides the live, canvas-centric perspective during a running execution. The two are complementary; the Workbench is not a replacement for the detail view.
:::

## What the Blocks show

::: basics
A colored ring around a Block shows its state. Blue means that the Block runs now, green that it passed and red that it failed. WAVE also highlights the connections that the flow takes from Block to Block.

::: details
Each Block shows its state with a ring around its card:

| State | Ring | What it means |
|---|---|---|
| Running | Blue, with a pulse | The Block runs now. |
| Passed | Green | The Block ended with success. |
| Warning | Amber | An assertion failed, and it counts as information only. |
| Failed | Red | An error happened in the Block. |
| Skipped | Gray or amber | Gray: the run passed the Block by. Amber: the Block started and then ended as skipped. |
| Stopped | Amber | The run ended before the Block finished, such as after a 'Stop' or a restart of WAVE. |
| Paused | Amber, thicker than the others | The run waits at the Block. |

A Block with no ring is idle, or the run has not reached it yet. A [badge on the Block](../05-workbench/04-blocks-on-the-canvas.md#run-states) names the state too, such as `PASS`, `WARN` or `FAIL`. A Block that the run passed by has only the gray ring, with no badge. The ring never moves the text on the Block or changes its size. The pulse follows the reduced-motion setting.

WAVE also highlights the connection of each lane that the flow entered. When a Block runs again, you see the lanes of its current pass.

A Block shows as skipped at the moment that the run passes it by. These Blocks are skipped:

- The rest of a flow that a failure, a Break or a Continue cut off.
- The exit of a control that failed, or that a Break or a Continue of an outer loop left.
- The catch and finally paths that a [Try / Catch](../../blocks/02-controls/06-try-catch.md) did not run.
- The cases and the default that a [Switch](../../blocks/02-controls/03-switch.md) did not run.
- The Blocks that a [Halt](../../blocks/02-controls/10-halt.md) left behind.
- The Blocks inside a control that is disabled or skipped.
- The Blocks that you skip while the run is paused, with 'Skip Block' or by marking a later Block to be skipped.

A Block that looks muted because it is disabled, marked to be skipped or impossible to reach shows no state of the run.

::: design
**REQ-3.2.2.15** Live flow visualization during execution

The canvas updates in real-time as execution progresses through workflow blocks. This visualization leverages the WebSocket infrastructure to push execution state changes to the frontend.

**Execution Event Flow**:

| Event | Source | Canvas Response |
|-------|--------|-----------------|
| Block Started | Backend execution engine | Highlight block as running, update breadcrumb status |
| Block Completed | Backend execution engine | Mark block as passed/failed, advance visual indicator |
| Lane Taken | Backend execution engine | Highlight the wire of each lane the flow entered from that block in its current pass |
| Execution Paused | Breakpoint, pause on first block, or pause on errors | Show paused state, enable debug controls |
| Execution Completed | All blocks finished | Show final status, enable Reset action |

**State Synchronization**: The execution store maintains the current state of each block in the workflow. Components subscribe to this store and re-render when states change. The store reconciles WebSocket events to ensure consistent state even with network latency or message reordering.

**REQ-3.2.2.16** Highlight currently executing blocks

Workflow blocks display visual indicators for their execution state, providing immediate recognition of progress and outcomes.

**Run-State Ring**: A block's run state shows as a ring outside its card that takes no room inside it: 2 pixels in the status color for a run status, 3 pixels amber when the run is paused at the block (CANVAS-81), 1 pixel violet on the block the watched holder is working on, and none when idle. The card keeps its idle layout in every state: its 1-pixel gray border, the 1-pixel gray border of its body and status bar, the text position, the line breaks of the name and description, the card height and the handle positions never change between idle, running, paused and finished, so the text never moves or rewraps when a run starts, pauses or ends. The running pulse animates the ring, not the card, and follows the reduced-motion rule. The ring is decorative and hidden from screen readers; the run-state badge in the status bar names the state. A selected block's halo sits outside the ring; a paused block shows no halo.

**Visual State Mapping**:

| Execution State | Visual Treatment | Purpose |
|-----------------|------------------|---------|
| Pending | Muted gray ring | Block not yet reached |
| Running | Blue ring with pulse animation | Currently executing |
| Passed | Green ring, PASS badge | Completed successfully |
| Warning | Amber ring, WARN badge | Assertion failed (informational) |
| Failed | Red ring, FAIL badge | Execution error occurred |
| Skipped | Gray ring, muted appearance | Conditionally bypassed |
| Stopped | Amber ring | Execution stopped (user Stop, backend restart or session reset) |
| Paused | 3-pixel amber ring | Run paused at this block |

**Skipped Paints Live**: Every block a run marks skipped paints Skipped on the live canvas at the moment the engine marks it: the rest of a sub-flow that a failure, a Break or a Continue cut off; the exit of a container that failed or that a Break or Continue aimed at an outer loop left; the catch and finally paths a Try/Catch did not run; the cases and default a Switch/Case did not run; the blocks a Halt left behind; the blocks inside a disabled or skipped container; and the blocks skipped while a run is paused, by Skip Block at the pause or by a Skip toggle on a later block (REQ-3.2.2.2). A canvas restored from the stored block states after a page reload therefore shows the same result the live canvas showed. Blocks shown muted because they are disabled, marked Skip or unreachable keep their muted look and show no execution status.

**Animation Characteristics**: The running state uses a pulsing ring animation to draw attention to the actively executing block. State transitions employ smooth color fades to avoid jarring visual changes. Animation durations follow the design system specifications for consistent feel.
:::

## Status of the whole run

::: basics
The bar under the toolbar shows the name of your Test and the status of the run, such as 'Running', 'Passed' or 'Failed'.

::: details
The breadcrumb bar, which shows the path of the Test above the canvas, also shows one status for the whole run:

| Status | Color | 'Reset' works |
|---|---|---|
| Idle | Gray | Only when results or lines of a run are left |
| Running | Blue, with a dot that pulses | No |
| Paused | Amber | No |
| Passed | Green | Yes |
| Failed | Red | Yes |
| Stopped | Gray | Yes |
| Skipped | Amber | Yes |

A [debug run](05-debug-a-test.md) pauses at a breakpoint, at the first Block or at an error. A normal run in the Workbench pauses only at an error, when ['Pause on Errors'](01-run-a-test.md#set-the-runtime-options) is on. While a run is paused, you can use the debug buttons.

The final status shows within 1 second of the end of the run, also for a large Test.

::: design
**REQ-3.2.2.16**

**Breadcrumb Status Integration**: The breadcrumb bar displays the overall execution status alongside the workflow path. Status indicators match the canonical definition in [Workbench](../05-workbench/index.md#status-and-reset):

| State | Display | Color | Additional Elements |
|-------|---------|-------|---------------------|
| Idle | "Idle" | Muted gray | "Reset" action link, on only while the canvas or the Console still holds run state |
| Running | "● Running" | Blue | Pulsing dot animation |
| Paused | "● Paused" | Amber | Static dot |
| Passed | "● Passed" | Green | "Reset" action link |
| Failed | "● Failed" | Red | "Reset" action link |
| Stopped | "Stopped" | Muted gray | "Reset" action link |
| Skipped | "Skipped" | Amber | "Reset" action link |

**REQ-3.2.2.15**

**Verdict Without Delay**: The Workbench shows a run's verdict, the final status in the breadcrumb bar, within 1 second of the run's end on the server, whatever the size of the Test. A large Test, such as one of 77 Blocks with loops that Break, ends on screen as quickly as a small one.
:::

## Open a run in the Workbench

::: basics
A Test that you start from the list opens in the Workbench by itself. For a Suite or a Regression, WAVE opens the page of the run, and you can open the Workbench to watch. You can leave the Workbench and come back at any time.

::: details
A run that you start from the Tests, Suites or Regressions page, or with 'Re-run', is a tracked run. It has a record in 'Executions'. A run that you start in the Workbench is not a tracked run.

What opens at the start depends on what you run:

- **One Test, from the list of Tests or with 'Re-run'**: WAVE opens the Workbench, and you see the run at once.
- **A Suite or a Regression**: WAVE opens the page of the run. Click 'View Running' there to watch in the Workbench. The canvas goes on to the next Test each time that a Test ends.

The page of a [Test that runs](../11-results/01-past-runs.md#the-page-of-a-test-that-runs) has 'View Running' too.

You can also open the Workbench yourself while a run goes on, also in a new tab. WAVE loads the run by itself, with each Block, value and line that it already made. When you open the Workbench after a run ended, you see it as if there were no run.

The path in the breadcrumb bar then tells you what you watch. It starts with 'Executions' and ends with the name of the Test, such as `Executions / Smoke Test`. For a Test inside a Suite or a Regression, the names of those runs stand between the two. 'Executions' opens the list of runs, and each name before the Test opens the page of that run.

You cannot edit the canvas while a run goes on. When you reload the page, or leave it and come back, the canvas shows the state that the run has reached. Then it goes on live.

::: design
A tracked execution uses the same workflow engine as Workbench. The execution identifier doubles as the workbench session identifier, so a user may navigate to the Workbench at any time during a tracked run to watch live progress on the canvas without additional setup.

**Entry Points**: A user reaches the viewer by navigating to the Workbench while a tracked execution is running. The Workbench session-recovery flow loads the in-progress session automatically; no explicit "watch this execution" control is required.

A run of one Test from the list of Tests, or with 'Re-run', opens the Workbench by itself. A run of a Suite or a Regression opens its own page when it starts. While a tracked run goes on, its page has the button 'View Running', which opens the Workbench; the row of a running Test in the Executions list opens such a page too. The canvas then goes on to the next Test each time that a Test ends.

**Viewer Mode Presentation**: When the loaded workbench session is tied to a tracked execution, the Workbench breadcrumb bar renders the path of the execution in place of the workflow path. The path starts with `Executions`, a link to the Executions list, then holds the name of each parent execution, a Regression or a Suite, and ends with the name of the Test. Each parent name is rendered as a link that navigates to the execution detail view for that execution. Full breadcrumb of a Test execution: `Executions / Smoke Test` (the trailing token is the current page and no link). This gives the user the context (what kind of run they are observing and which entity) and a path to the full execution record with its progress, logs, and timeline, without a dedicated toolbar row. Canvas behavior remains read-only during any running session, so no additional locking is required on top of this path.

**REQ-3.2.2.15**

**Session Recovery**: When a user returns to an in-progress execution (page refresh, navigation), the canvas queries the backend for current execution state and hydrates the visual representation accordingly. Running executions resume visual updates via WebSocket reconnection. The tab subscribes first and reads then, so it shows every block result, variable and line made before it came, and the same steps run after each reconnect ([Work in the same Test](../13-ai-assistants/03-work-in-the-same-test.md#watch-a-run)).
:::

## Stop a run

::: basics
Click 'Stop' in the Workbench, and confirm when WAVE asks you.

::: details
'Stop' in the Workbench stops the run that the canvas shows. For a tracked run, it does the same as 'Stop' in the Executions list: the record of the run gets the status 'Stopped'.

In the Workbench and on the page of a run, the arrow on 'Stop' offers 'Immediate Stop' and 'Stop with Finalization'. Both stop the run in the same way.

WAVE asks you to confirm before it stops a run. This holds for every run in the Workbench, a [debug run](05-debug-a-test.md) too, and for a tracked run in the Executions list or on its page. Only 'Stop' in the editor of a script or a query ends the run without a question.

::: design
**Control Unification**: The Workbench Stop control acts on the tracked execution when the loaded session represents one. Stopping routes through the execution lifecycle, ensuring the execution record transitions to the `stopped` state via the same pipeline as a Stop initiated from the Executions list. Ephemeral workbench runs continue to route Stop through the workbench session endpoint.

The arrow on 'Stop', in the Workbench and on the page of a run, offers 'Immediate Stop' and 'Stop with Finalization'. Both stop the run in the same way.

**Stop Confirmation Policy**: Stop is confirmation-gated whenever the target is a tracked execution - whether the Stop is invoked from this Workbench tracked viewer, from the Executions list, or from the Execution Detail view. Ephemeral workbench runs do not require confirmation; the rapid-iteration workflow would be degraded by a dialog for every run.
:::

## When a run ends

::: basics
The Blocks keep their colors after a run in the Workbench, until you click 'Reset'. A window then asks what else to clear, such as the lines in the Console. At the end of a run that you started from a list, the Workbench closes the Test and opens the page of the run.

::: details
What you see at the end depends on the kind of run:

- **A run that you started in the Workbench**: The canvas keeps the last state of each Block until you click 'Reset'.
- **A run that you started from a list, or that you follow from there**: When the whole run ends, the tab closes the Test and leaves an empty 'Draft Workflow'. Then it opens the page of the run, which holds the full record. For a run of one Test, this is its read-only canvas. The Executions list shows the final status at the same time.
- **A run that you watched or took over**: Your tab stays on the canvas and keeps the result.

A tab follows a run from a list in these cases:

- You started the run there with 'Run' in the window, or with 'Re-run'.
- You came with 'View Running'.
- You opened or reloaded the Workbench while such a run of a person went on, or while a Suite or a Regression ran.

A tab that you opened during a run of one Test by an assistant is not in this list, so it keeps the result. When you take the session over, your tab keeps the result too, however you opened it.

A result shows again only on its own Test. So a new Test that you open after a stopped debug run is 'Idle'.

'Reset' works when the canvas or the Console still holds something of a run, and no run goes on there. It opens the window 'Reset Session?', where you tick what to clear:

| Choice | What it clears | At first |
|---|---|---|
| 'Run State' | The states and results of all Blocks, and the values that the run gave to variables. | Ticked, and you cannot clear the tick. |
| 'Console Logs' | All lines in the [Console](07-console.md). | Ticked |
| 'Variable Values' | The values that you set in the [Variable Manager](../06-variables/04-change-a-value-in-a-run.md). They go back to their initial values. | Ticked |
| 'Input Values' | The values that you typed for the inputs of a Function. You see this choice only for a Function that you opened on its own. | Not ticked |
| 'Files' | The [files that the run wrote](../11-results/03-artifacts.md#see-the-files-of-a-run-in-the-workbench). You see this choice only when there are files. | Ticked |

In a tab that only watches, the window has only the first two choices. The reset then clears that tab alone. The tab of the holder, the files and the values stay as they were.

What you do not tick stays for the next run. Except in a tab that only watches, each reset also closes the open SSH sessions and clears the last variables of each Function.

[Runs of one Block or of a part of the Test](06-run-one-block.md) start from the values and states that the last run left. 'Reset' does not change the Blocks of the Test or their connections.

::: design
**Terminal State**: When the engine reaches a terminal state (passed, failed, stopped), a Workbench tab that follows a tracked execution clears its canvas to an empty Draft Workflow state and redirects the user to the execution detail view at `/executions/{execution_id}`, which for a Test leads on to the history view. The stale post-run canvas is not preserved there because the detail view provides the authoritative record of progress, logs, timeline, and results. Which tabs go and which stay:

| Tab | At the end of the run |
|-----|-----------------------|
| It started the run in a Run window or by Re-run, or came by View Running | Goes to the results page, also after a reload or a take-over in between, and also when the run ended before the Workbench was up |
| It was opened or reloaded on the Workbench while a run a person started from a list went, or while a Suite or Regression ran | Goes to the results page |
| It took the session over, however it was opened | Stays and keeps the result |
| Every other tab: it watched, it gave way to an assistant, or it was opened or reloaded during an assistant's run of one Test | Stays and keeps the result |
| It was opened after the run ended | Opens the Workbench as if there were no run and leaves the finished session alone |

A finished session shows again only on its own Test: when the Test a tab opens is the one that ran. The Executions list reflects the terminal status simultaneously. This behavior is specific to tracked executions; ephemeral Workbench runs continue to leave the canvas in its terminal state with a Reset control for the user to invoke when ready.

**REQ-3.2.2.16**

**Reset Behavior**: The Reset action clears all execution state visuals, returning all blocks to their pending appearance, and ends the Workbench session with the state ad-hoc runs start from (the values the run gave to variables, block states, open SSH sessions and every Function instance's last runtime scope). This action is available while the canvas or the Console holds run state and no run is going there, and does not affect the workflow structure.

Reset opens the window `Reset Session?`, where the person picks what goes beside the run state (RESET-1, RESET-2). [When WAVE asks first](../../ui-design/04-feedback/03-errors-and-confirmations.md#clear-a-run-and-its-files) lists its choices.

In a tab that only watches, Reset clears that tab alone and never the holder's session (RESET-8): its window has the rows Run State and Console Logs only, and afterwards the tab reads Idle with no badge, and with an empty Console when Console Logs was ticked.
:::

## One run at a time

::: basics
WAVE does one run at a time, for everybody who uses it. It refuses a second one until the first run ends or somebody stops it.

::: details
The limit holds for the whole WAVE, so a run of another person counts too. A run is in progress in these two cases:

- A tracked run goes on. This includes the moment between two Tests of a Suite or a Regression.
- A run in the Workbench goes on, or is paused.

An open Workbench with no run does not count. While a run is in progress, WAVE refuses every other start of a run, whoever makes it:

- 'Run' in the window that opens on the Tests, Suites and Regressions pages, and 'Re-run'. 'Run' is off there while another run goes on.
- Every start in the Workbench: 'Run', 'Debug', 'Run Current', 'Run from Here', the run of a script editor and the run of a Function.
- A start by an AI assistant over MCP.

A refused start creates nothing in the Executions list, and the first run goes on. The next Test of a Suite or a Regression that already runs still starts.

The text is the same everywhere: `Another run is in progress.`

| Where you start | What you see |
|---|---|
| Any window with 'Run' or 'Debug': of a Test, a Suite or a Regression, 'Re-run', or in the Workbench | The text in red at the bottom left, for as long as the other run goes on. 'Run' is off. When the other run ends, the text goes and 'Run' is on again. |
| The Workbench, with no window open | A notice with the title 'Run not started' and the text. A start that fails for another reason has the title 'Run Error'. |
| An AI assistant | The assistant gets an error with the text. |
| The REST API | The answer is HTTP 409 with the text. |

The window checks for another run when it opens, and then every 1.5 seconds. So the text can come and go while the window is open. [Start a run](03-run-suites-and-regressions.md#start-a-run) tells the other texts that show in the same place. Point at a text that is cut to read it whole.

WAVE refuses the start before it [asks about files](03-run-suites-and-regressions.md#start-a-run), so a refused run deletes nothing. When it does ask, 'Cancel' takes you back to the run window with your choices.

::: design
**REQ-5.2.7.10** One run at a time

A person runs one thing at a time. While a run of theirs is in progress, every other start of a run by the same person is refused, so a second run never starts beside the first one.

**What Counts as a Run in Progress**: A tracked execution of the person that is running, or a Workbench run of theirs that is running or paused. A Workbench that merely holds the person's session, with no run going, is not a run in progress.

**Start Paths**: The rule holds for every way to start a run: the Run dialogs of the Tests, Suites and Regressions pages, Re-run on an execution, every start in the Workbench (Run, Debug, Run Current, Run from Here, the Run of a script editor and the run of a Function), and an assistant's `start_execution` over MCP. It also holds in the moment between two Tests of a running Suite or Regression, when no Test is executing; the run's own next Test still starts. A refused start creates nothing: no execution record, no entry in the Executions list, and the first run goes on untouched.

| Where | What the person sees |
|-------|----------------------|
| Any Run dialog: of a Test, Suite or Regression, Re-run, or the Workbench's Run and Debug window | `Another run is in progress.` in the dialog at once, on the row of the buttons, left of Cancel, with Run off; no toast. Both go by themselves when the other run ends, and the choices stay (LISTRUN-15) |
| A start in the Workbench with no dialog open | An error toast, title `Run not started`, description `Another run is in progress.`; nothing starts. A start that fails for any other reason shows the title `Run Error` |
| MCP `start_execution` | A tool error with the same sentence, `Another run is in progress.` |
| The run start endpoint | HTTP 409 with the same sentence |

The sentence reads the same in the UI and over MCP.

**The Line in the Run Dialog**: The message is the shared error line of the dialogs: text in `--color-destructive` on a 10 percent tint of the same color. A text too long for the row is cut with an ellipsis and shows whole on hover; its full text is always what a screen reader announces, as an alert, and it takes no focus. Below 640 pixels of browser width the footer stacks, with the message under the buttons. It is the red form of the reason strip ([Start a run](03-run-suites-and-regressions.md#start-a-run)). Any other reason a start fails, such as an invalid Test or a server that does not answer, shows in the same line with its own text, with Run on; that line goes at the next press of Run, at any change of the choices and when the dialog closes.

**Known Before Run Is Pressed**: The dialog asks the server whether a run is in progress when it opens and then every 1.5 seconds while it is open and its tab is visible. The answer comes from the same check that refuses a start, so the strip and the refusal never differ. A failed read keeps the last answer; before the first answer Run is not held back. For a run that began in the moment between, the refused press shows the same sentence. A window that starts nothing, opened from the toolbar button, does not ask.

**Refused Before Any Question**: When another run is in progress, the refusal shows at once, before any question about files, since a refused run deletes nothing. A question asked after Run is pressed opens over the dialog, and Cancel there returns to the dialog with its choices kept.
:::

## Watch from another tab

::: basics
You can open the same run in several tabs, and each tab shows it live. You can also watch a Test that another person or an AI assistant runs in the Workbench, but you cannot control it.

::: details
Each tab that has a run open shows its live progress. More tabs never start more runs. So you can watch a run in one tab and look at other things in another one.

One session at a time holds the Workbench. When another person or an AI assistant holds it, your tab watches that session. [Work in the same Test](../13-ai-assistants/03-work-in-the-same-test.md) tells who can edit and how you take over. While a run of the other session goes on, you see:

- The states of the Blocks and the values of the variables, as they change
- The lines in the [Console](07-console.md), also those from before you came
- The environment of the run, as `Env: <name>`, in the place where you usually pick one
- A thin violet ring on the Block that the other session works on

You see all this until the run really ends, also when the session changes hands in the middle.

A banner names the session that you watch. Its last words tell what goes on:

| Last words of the banner | What goes on |
|---|---|
| 'read-only, running live' | A run goes on. |
| 'read-only, updates as they edit' | A person holds the session, and no run goes on. |
| 'read-only, changing live' | An assistant changes a Test while you watch. |
| 'read-only, building live' | An assistant holds the session in any other case, for example to build a Test. |

While you watch a run, you have no 'Run', 'Debug', 'Stop' or step buttons. 'Focus Current' works, and moves your view to the current Block. Your tab changes nothing in the run or in its record.

Your Console is cleared when the run starts. Its lines and the states of the Blocks stay after the run ends, until you open another Test or click 'Reset'.

### When an AI assistant runs a Test

An assistant that runs a Test borrows the Workbench session for the run. When your tab starts to show the run, its view fits the whole Test. These rules hold:

- **Your tab holds the session**: With no unsaved changes and no run, your tab hands the session over at once and starts to watch. With unsaved changes, it keeps the session. The run of the assistant still starts, but no tab shows it.
- **You click 'Take Over' during the run**: You get the session at once, and 'Stop' with it. The run goes on, and every tab shows it to its end. You can edit again after it.
- **The assistant runs a Test while it changes one live**: The change goes on in your tab. No tab shows the run.
- **The run ends**: A person who asked to take over gets the session. If nobody asked, it goes back to the tab that gave it up. If that tab is gone, a tab that watches gets the session by itself.
- **The run is of a Suite or a Regression**: No tab shows it live.

After the run, the environment of the run stays picked in your tab, so your next run uses it too. You also find it under 'Recent'. Somebody who takes the session over gets this environment at once, and the toolbar shows it when the run ends. A tab that watches picks it when the run ends.

A tab keeps the environment that it had in two cases: it left the run before the end, or the environment of the run no longer exists.

::: design
**Multi-Tab Observation**: A tracked execution may be viewed by multiple browser tabs concurrently. Each tab subscribes independently to the execution's WebSocket topic and renders live progress; only one execution runs at a time on the server per user, regardless of viewer count (REQ-5.2.7.10 One run at a time). This supports the common workflow of running a test in one tab while continuing exploratory work in another.
:::

::: design
## Design decisions

| ID | Decision |
|----|----------|
| RUNM-1 | The mirror carries the holder's run, not only their draft: while the holder has a run in flight, every watcher sees the same execution picture the holder sees - blocks painting their run states, variable values updating live, and the Console panel streaming the run's output as it is produced. A watcher joining mid-run receives the lines, values and painted states already produced, then the live remainder. A change of holder never changes this: every tab that shows the run, a new or reloaded one included, shows its true state to its real end, whoever started it and whoever holds the session. |
| RUNM-2 | While a run is in flight the mirror banner keeps its exact holder chrome and changes only its trailing phrase to "read-only, running live" - for a person holder and an assistant holder alike. Outside a run the assistant's phrase is "read-only, changing live" during a watched change (WATCH-9) and "read-only, building live" otherwise, a watched build included; a person holder outside a run keeps "read-only, updates as they edit". |
| RUNM-3 | The run's environment is reflected to every watcher read-only, in the slot the environment selector normally occupies, using the "Env: <name>" read-only idiom the Execution History page already draws. It shows the environment the run actually carries - the holder's choice - never the watcher's own last local selection. When an assistant-held run that played in a tab ends, that tab's environment selector keeps the environment the run used, whether it was empty or held another environment before the run, so the screen matches the run just watched and the next Run uses the same environment; if that environment no longer exists, the selector stays as it was. The kept environment is the chosen Environment for the browser session, and it is listed under Recent because a run used it; whether it still exists is checked when the run ends. A tab that browsed away from the run before it ended keeps its own environment, and a tab that takes the session over during a run, a person's or an assistant's, takes the run's environment at that moment. While the run goes, its toolbar has no environment control, as during an own run, so no other can be picked; after the end the control shows that environment. Watching tabs show "Env: <name>" to the real end of the run, whoever holds the session. |
| RUNM-4 | A watcher holds no run control: Run, Debug, Stop, and the step controls are never offered to a mirroring view. Focus Current is the one live control (viewport-only, per FOCUS-2) since the mirror knows the current block; the edit group stays disabled as in every mirror. Stop and, in a debug run, the step controls belong to the holder, one who took the session over during the run included. |
| RUNM-5 | An assistant claim auto-yields a clean idle person holder: when the holder's draft has no unsaved changes and no run is in flight, the slot hands over immediately and the holder's tab flips to watching - no approval prompt. Unsaved changes or a run in flight still refuse the claim, and the refusal says which (SESS-14); person-to-person take-over keeps its approval flow. |
| RUNM-6 | When the assistant releases the session gracefully - a completed build or change, a test created or amended, or a finished run - a take-over request waiting at that moment still goes to its requester; with none waiting, the session goes back to the person tab that gave way to the assistant, when that tab is still connected, and otherwise the slot is free and any tab may claim it. The tab that inherits the slot does so silently, with no "You now hold the session" dialog. The dialog remains for inheritance after an unexpected holder loss. |
| RUNM-7 | An unattended test run the assistant starts borrows the workbench session and mirrors like any holder's run; it releases on the run's terminal state, or when a person takes the session over, and the run is shown to its end either way. Suite and regression runs never borrow the session and never mirror. If the session cannot be borrowed, or the assistant is in the middle of its own watched change, the run still starts - it simply goes unmirrored. |
| RUNM-8 | Take Over during an assistant-held run is granted immediately - a run needs nothing finished before handing off the surface. The run continues and every tab shows it to its end. The taker has Stop, which asks its usual question and then reads Stopped in Executions too, sees no banner, and keeps the result; until the run ends the taker cannot edit, save, run, close or pick an Environment, as during an own run. The same holds for a take-over of a person's run, with the step buttons in a debug run. |
| RUNM-9 | Mirroring is broadcast-only. Watchers are pure subscribers of the same streams the holder consumes and write nothing: a run watched by any number of mirrors produces a persisted record - logs, statuses, report, history - identical to the same run watched by none. |
| RUNM-10 | At the moment a mirrored run starts, the watcher's Console panel resets to that run's stream; entries render in the run's own log order and remain readable after the run ends, until the watcher clicks Reset, which clears that tab only (RESET-8), or opens another Test, which shows a clean canvas and an empty Console (CANVAS-67). A tab with its own saved Test open that gives way to an assistant's run shows the run's Test and stays on it. The console's display options start from the defaults in Settings (CONS-9). |
| RUNM-11 | When an assistant-held run starts playing in a viewer's tab, the viewport first fits the whole test, the same fit as the canvas's own Fit View, so the run never plays on whatever part of the canvas happened to be in view. |
:::
