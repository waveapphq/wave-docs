# Run a Test

::: basics
Run a Test to see if it passes. You can run it in the Workbench while you build it, or from the list of Tests when you want to keep the result.

::: details
You can start a run in two places, and WAVE treats the two kinds of runs differently:

| | In the Workbench | From a list |
|---|---|---|
| How you start it | 'Run' in the toolbar of the canvas | 'Run' in a row of the list, or on the page of the Suite or Regression |
| Where you pick the environment | In the toolbar. The choice stays for the next runs. | In the window that opens for the run. |
| On the page 'Executions' | No | Yes |
| Use it for | Trying a Test again and again while you build it | Results to keep, reports and CI/CD |

A run in the Workbench leaves no record, so your many tries never fill the page 'Executions'. For a record, start the run on the Tests, Suites or Regressions page. That makes it a tracked run. See [Run Suites and Regressions](03-run-suites-and-regressions.md).

::: design
WAVE supports two distinct execution contexts with different interaction patterns:

| Context | Entry Point | Environment Selection | Creates Execution Entity |
|---------|-------------|----------------------|--------------------------|
| Workbench | Canvas toolbar Run button | Persistent toolbar selector | No (ephemeral) |
| Entity Lists | Row action or detail page | Modal popup | Yes |

**Workbench runs are ephemeral** - they provide live feedback during test development but do not create Execution entities. This keeps the Executions list clean of development noise, as test engineers may run dozens of iterations while building a workflow.

**Entity List runs are tracked** - they create Execution entities for historical reference, CI/CD integration, and formal test reporting.

**REQ-3.2.1.1** Normal execution (run to completion)

Workbench execution enables users to run workflows directly from the canvas during test development. This is the primary execution mode for test engineers iterating on workflow design, where rapid feedback cycles require minimal friction between editing and running.

To create a tracked Execution for reporting or CI/CD purposes, users run from the Entity Lists (Tests, Suites, Regressions pages).
:::

## The environment of a run

::: basics
Each run needs an environment. Click 'Select Environment' in the toolbar to [pick one](02-environments.md#pick-an-environment).

::: details
Each run needs an environment. In the Workbench, the button 'Select Environment' in the toolbar picks it, and a new browser tab starts with none. [Environments](02-environments.md) tells how to find, pick and add one.

::: design
**REQ-3.2.1.1**

**Environment Button**: The Workbench toolbar has a button that shows the chosen Environment, or `Select Environment` when none is chosen, and opens the Environment window (RUN-1). The choice holds across run actions. This eliminates the need to select an environment for every execution, supporting rapid iteration during test development.

**Environment Window**: One window with a search box and one list that shows each Environment once (RUN-2, REQ-5.2.1.28 One Environment list in every picker):

| Part of the list | Content | Purpose |
|---------|---------|---------|
| The chosen Environment | The first row, filled, when one is chosen | The current choice is in view at every opening |
| Recent | The last 5 used Environments, the chosen one left out, shared with every Run dialog (REQ-5.2.1.28 Recent Environments shared by every place that starts a run) | Quick access to frequently used contexts |
| Others | Every Environment not shown above, from A to Z | Full selection when recent doesn't suffice |

The search covers all Environments. Below the list, always in view, is Manage Environments (REQ-5.2.1.42 Manage Environments in every picker), which opens Settings, Environments in the same tab with no prompt; an unsaved draft is kept and is back on the canvas on return.

**The Choice Is Kept**: WAVE keeps the Environment chosen in the Workbench for the browser session on its own. It is still chosen after leaving the Workbench and after a page load in the same tab; a new tab starts with none chosen, so no run starts by accident against a choice from an earlier session.
:::

## Start a run

::: basics
Click 'Run' in the toolbar. The run starts at once, or WAVE first asks you for an environment. If you start on an empty Workbench, save the Test once first.

To keep the result, open 'Tests' and click 'Run' in the row of the Test. Pick an environment and click 'Run'. You find the result on the page 'Executions'.

::: details
In the Workbench, 'Run' and 'Debug' start at once when an environment is picked. Without one, a window opens first:

1. The window has the title 'Run Test' or 'Debug Test', and a list of your environments.
2. Pick an environment. This turns on the button 'Run' or 'Debug'.
3. Click the button to start the run, or 'Cancel' to close the window.

The toolbar then shows this environment, and the next runs use it too.

After an earlier run, WAVE can ask one more question before the new run starts:

- **'Reset State on Run' is on**: The [window of 'Reset'](#buttons-during-and-after-a-run) opens, and its button is 'Reset and Run' or 'Reset and Debug'.
- **'Reset State on Run' is off, and the last run left files**: The window `Delete the Last Run's Files?` says how many [files](../11-results/03-artifacts.md#see-the-files-of-a-run-in-the-workbench) go.

In both windows, you can tick `Don't ask again until this Test is closed`.

WAVE runs only a Test that is saved. A Test that you made with 'New Test' in the Tests list is saved from the start. One that you began on an empty Workbench needs a first save. Without it, a notice says `Save the test before running.` or `Save the test before debugging.` After the first save, you can run it with [unsaved changes](#run-with-unsaved-changes).

WAVE checks the Test before it starts. When a Block is not complete, a window lists what to fix, and nothing runs. See [Checks before a run](../05-workbench/10-check-a-test.md).

The environment also decides which values the [connection profiles](../12-connection-profiles.md) give to the run.

To run a Test from the list and keep the result:

1. Open 'Tests' and click 'Run' in the row of the Test.
2. Pick an environment in the window 'Run Test', and click 'Run'. The Workbench opens and shows the run.
3. When the run ends, WAVE opens the page of the run. You find it later on the page ['Executions'](../11-results/01-past-runs.md).

::: design
**REQ-3.2.1.1**

| Environment Button | Run Button Behavior |
|----------------|---------------------|
| Environment selected | Run executes immediately with selected environment |
| No environment selected | Run opens the Environment window with Run as its starting button |

**Run Without Pre-selected Environment**: When the user clicks Run without having selected an environment:

1. The same Environment window opens, titled `Run Test`, with Cancel and Run; Debug opens it titled `Debug Test`, with Cancel and Debug (RUN-4)
2. User picks an Environment from the list, which enables the starting button
3. Clicking Run or Debug in the window initiates execution
4. The picked Environment shows on the toolbar button and serves subsequent runs

This flow ensures first-time users are guided to select an environment while experienced users with a pre-selected environment experience instant execution.

**Execution Request**: When execution triggers, the Workbench submits:

| Parameter | Source | Purpose |
|-----------|--------|---------|
| Entity type | Always "test" | Workbench operates on test workflows |
| Entity ID | Current test ID | Target test to execute |
| Environment ID | Environment chosen in the Workbench | Runtime context for profile resolution |
| Runtime options | Runtime Options menu | What the run writes and where it pauses (REQ-3.2.1.2) |
| Breakpoints | Blocks marked on the canvas, for Debug only | Where a Debug run pauses |

A test that was never saved does not run: Run and Debug show the notice `Save the test before running.` or `Save the test before debugging.`

A run of one test from the Tests list opens the Workbench and shows live there. When it ends, WAVE opens the page of the run.

After an earlier run, a Run or Debug from the toolbar can ask first: with Reset State on Run on through the Reset window (RESET-1, RESET-3), and with it off before it deletes the files of the last run (RESET-5, RESET-6).
:::

## Run with unsaved changes

::: basics
A run uses the Test as it is on the canvas, with your unsaved changes. It never saves them for you.

::: details
'Run' and 'Debug' ask no question about unsaved changes. The run uses what is on the canvas, and it leaves the changes unsaved. This holds for the whole Test, a part of it and a Function, and also for changes inside a Function. The checks before the run are the same as for a saved Test.

To run the last saved version, discard your changes first:

1. Click the cross in the toolbar to close the Test.
2. Pick 'Discard and Stay'. The Test stays open in its saved state, and [your changes are gone](../05-workbench/08-undo-and-redo.md#discard-your-changes).
3. Click 'Run'.

::: design
**REQ-5.2.1.24** Undo/redo support for critical operations

**Running with unsaved changes**: Triggering Run or Debug while the canvas has unsaved changes does not ask about them. The platform executes the exact in-memory working state - the unsaved Test, a drilled-in Function body, or an active edit-mode draft - so unsaved edits are never silently excluded from a run. To run the last-saved version instead, the author first discards the unsaved changes (see [Discard your changes](../05-workbench/08-undo-and-redo.md#discard-your-changes)), which reverts the canvas to the saved state. There is no save-and-run or discard-and-run prompt; saving is an explicit, separate action.

| Aspect | Behavior |
|--------|----------|
| Dirty Run/Debug | Executes the in-memory working state directly, validated by the same run gate a saved run uses |
| Nesting depth | Unsaved edits execute regardless of where they were made: the root workflow, a drilled-in local Function body, a nested Function inside another Function, or an edit-mode draft at any depth - across full runs, ad-hoc runs, scoped Function runs, and standalone library runs |
| Run the saved version | Discard unsaved changes first (Discard and Stay), then Run |
| Persistence | The run is ephemeral; it never saves the working state |
:::

## Run all or only a part

::: basics
'Run' runs what is open on the canvas: the Test, or the Function that you opened inside it. The arrow on the button also offers 'Run All', which runs the whole Test.

::: details
The buttons 'Run' and 'Debug' have two parts. Click the button itself to run what is open, or click its arrow to choose:

| Choice | What runs |
|---|---|
| 'Run Scope' or 'Debug Scope' | What is open on the canvas. This is the Function when you opened one, and the Test in all other cases. |
| 'Run All' or 'Debug All' | The whole Test from its start, whatever you look at. |

A click on the button itself does the same as the first choice. The arrow works only after you picked an environment.

To run one Block, or the Test from one Block on, right-click the Block. See [Run one Block or part of a Test](06-run-one-block.md).

'Debug' runs the Test with breakpoints and lets you go step by step. See [Debug a Test](05-debug-a-test.md).

### Set the runtime options

The icon with two sliders, between 'Debug' and 'Run', opens the menu 'Runtime Options':

| Option | What it does |
|---|---|
| 'Log Level' | Sets the lowest level of the lines that the run writes to the [Console](07-console.md). |
| 'Reset State on Run' | 'Run' and 'Debug' in the toolbar first clear what the last run left. |
| 'Pause on Errors' | The run pauses when a Block fails, after 'Run' and after 'Debug'. |
| 'Pause on First Block' | A debug run pauses before its first Block. It has no effect on 'Run'. |

- **Defaults**: Each Test starts with the defaults from the page 'Workbench' in the [settings](../14-settings/index.md#workbench-defaults). 'Manage Defaults' in the menu opens that page.
- **Your changes**: They hold for the open Test until you close it, and they never change the defaults. The arrow 'Restore Defaults' puts the defaults back. It shows only while an option differs from its default.
- **Color**: The icon is blue while an option is on or you changed 'Log Level'.
- **During a run**: You can change every option while the Test runs or is paused. 'Log Level' and 'Pause on Errors' count at once. The other two count from the next run.

'Pause on Errors' also works when you [run a part of the Test](06-run-one-block.md) with 'Run from Here', 'Debug Current' or 'Debug from Here'. With 'Run Current', it works only on a Block that holds others. It has no effect on 'Run' in the editor of a Block. A run that you start outside the Workbench never pauses.

::: design
**REQ-3.2.1.1**

**Execution Scope**: The Run control uses a split button design supporting scope selection:

| Click Target | Behavior |
|--------------|----------|
| Primary area | Run the currently-opened scope (sub-block when drilled in, the test otherwise) |
| Dropdown arrow | Shows scope options: Run Scope, Run All |

"Run Scope" targets only the currently-opened scope (a sub-block when the user has drilled in, the test otherwise); "Run All" targets the outermost parent test from its Start node regardless of where the user is viewing. Per-element execution (single-element runs and partial-graph "from Here" runs) is offered on the right-click context menu, not on the split button - see [Run one Block or part of a Test](06-run-one-block.md).

**Debug Action**: The Debug control follows the identical split button pattern with corresponding scope options (Debug Scope, Debug All). Debug mode enables breakpoint support and step execution controls.
:::

## Buttons during and after a run

::: basics
While the Test runs, the toolbar shows 'Stop'. After the run, the canvas shows the result of each Block. Click 'Reset' to clear it and to pick what else goes.

::: details
The toolbar changes with the state of the run:

| State | Buttons | What the canvas shows |
|---|---|---|
| No run | The environment, 'Debug', 'Runtime Options' and 'Run' | The Test, ready to edit |
| Running | 'Runtime Options', 'Stop' and 'Focus Current' | The progress of each Block |
| Paused | 'Step Over', 'Step Into', 'Repeat Step', 'Continue', 'Skip Block', 'Runtime Options', 'Stop' and 'Focus Current' | The Block where the run waits |
| Passed, failed or stopped | The environment, 'Debug', 'Runtime Options' and 'Run' | The results |

'Runtime Options' is the icon with two sliders in each of these states.

After a run, click 'Reset' in the breadcrumb bar under the toolbar. The window `Reset Session?` opens. A reset always clears the state of the run, so each Block looks as it did before the run. You pick what else goes:

| Choice | What goes |
|---|---|
| 'Console Logs' | All lines in the [Console](07-console.md). |
| 'Variable Values' | The values that you set in the [Variable Manager](../06-variables/01-variable-manager.md). The variables go back to their Initial values. |
| 'Files' | The [files](../11-results/03-artifacts.md#see-the-files-of-a-run-in-the-workbench) that the run left. This choice shows only when there are some. |

These choices are ticked when the window opens. What you untick stays for the next run. A reset does not change the Test or the environment that you picked.

[Watch a run](04-watch-a-run.md) explains what the Blocks show.

::: design
**REQ-3.2.1.1**

**Canvas State Transitions**: After triggering execution, the canvas transitions through states:

| State | Toolbar Controls | Canvas Behavior |
|-------|------------------|-----------------|
| Idle | Environment, Debug, Runtime Options, Run | Normal editing mode |
| Running | Runtime Options, Stop, Focus Current | Blocks show execution progress |
| Paused | Step Over, Step Into, Repeat Step, Continue, Skip Block, Runtime Options, Stop, Focus Current | The run waits at a Block |
| Passed/Failed/Stopped | Environment, Debug, Runtime Options, Run (Reset is in the breadcrumb bar) | Results visible |

**Reset Action**: The Reset link in the breadcrumb bar opens the Reset window, which clears the run state and lets the person choose what else goes: the console lines, the values set by hand and the files (REQ-5.2.1.23 in [Errors and confirmations](../../ui-design/04-feedback/03-errors-and-confirmations.md)). Workflow structure and the chosen environment stay as they are.

The choices of the Reset window are ticked when it opens, and what the person unticks stays for the next run (RESET-2).
:::

## How long WAVE keeps the result

::: basics
WAVE keeps the result of a run in the Workbench only until you reset it, start another run or close the Test. The list of Tests still shows how the last run ended. To keep a whole result, start the run from a list.

::: details
WAVE holds a run in the Workbench in its memory. It stores only how the run ended, and when:

| What | How long you have it |
|---|---|
| The result | Until you click 'Reset', close the Test, open another one or start another run of the whole Test. A restart of WAVE removes it too. |
| The lines of the run | They stay in the [Console](07-console.md) until you close the Test, and the next run adds its lines below. 'Reset' removes them when 'Console Logs' is ticked. |
| The values of the variables | As long as the result. They show in the [Variable Manager](../06-variables/01-variable-manager.md), and come back when you load the page again. |
| The status and the time of the run in the [list of Tests](../10-organize-tests/01-lists.md#read-the-status-and-the-last-run) | Until the Test runs again. A restart of WAVE does not remove them. |

::: design
**REQ-3.2.1.1**

**Ephemeral Execution**: Workbench runs do not create Execution entities. The execution state is maintained by the backend in-memory for the duration of the session, and only the verdict of a Test's last run is stored with the Test:

| Aspect | Workbench Behavior |
|--------|-------------------|
| Backend State | Maintained in-memory per user (one active session per user) |
| Persistence | Block states, values and lines are lost on backend restart. The status and the times of the last run are kept in the Test's folder ([Files and folders](../../architecture/02-storage/01-files-and-folders.md#last-result-of-a-test)) and show in the Tests list, on the Suite page and in `list_tests` after a restart |
| Recovery | Frontend queries backend on mount to recover state |
| Expiration | Terminal states (passed/failed/stopped/skipped) expire after 1 hour |
| History | Not recorded in Executions list |
| Logs | Kept for the console of the open Test or Function until it is closed (REQ-3.4.2.7), not persisted |
| Variables | Held in the session, shown in the Variable Manager, and back after a page reload while the session is kept; not persisted |

The product sets no time limit: the state ends when the user clicks Reset, closes the test, opens another one or starts another run of the whole test.

This ephemeral model supports the rapid iteration workflow where test engineers may run dozens of times while developing a single test. Creating tracked executions for each would clutter the system with development noise.
:::

## Come back to a run

::: basics
You can close the page or go to another one while a Test runs. When you open the Workbench again, you see the run where it is now. The same holds when your connection breaks and comes back.

::: details
The Workbench finds your run again after you:

- load the page again
- go to another page and come back
- close the browser, or it crashes, and you open it again before the result is gone
- open a new tab while it runs, because all tabs show the same run

What you see depends on the run:

| The run | What the Workbench shows |
|---|---|
| No run | No result. You can start a new run. |
| It runs or is paused | The live run, with the values of the variables and your changes to them. A debug run also has its breakpoints and the Block where it is paused. |
| It has ended, and you come back to its Test | The result, with the values of the variables and your changes to them. You can click 'Reset'. |
| It has ended, and you open another Test or a new tab | The Workbench as if there were no run |
| It came from a list, and its record was deleted | The Test that you chose, ready for a new run. The result is gone with the record. |

When your connection breaks during a run, your tab reads the run again as soon as it is back. When the run ended in the meantime, you see how it ended.

::: design
**REQ-3.2.1.1**

**Session Recovery**: When the frontend mounts the Workbench page (after navigation, refresh, or browser reopen), it queries the backend for the current user's active session:

| Scenario | Frontend Behavior |
|----------|-------------------|
| No active session | Show idle state, ready for new run |
| Session running/paused | Hydrate UI state, restore the Variable Manager's live values and Current edits, follow the live updates from there on, with nothing lost in between; a Debug run also brings back its breakpoints and, while paused, the paused block (REQ-3.2.2.3) |
| Session passed/failed/stopped/skipped, and the Test the tab opens is the one that ran | Show terminal state with results, restore the Variable Manager's live values and Current edits, Reset available |
| Session passed/failed/stopped/skipped, and the tab opens another Test, a new one or none | Open the Workbench as if there were no run, and leave the finished session alone |
| The session's tracked run was deleted | The finished session is gone with its run: the Workbench opens the chosen Test on the canvas, ready for a new run |

This design enables state recovery across:
- Page refresh
- Navigation away and back
- Browser crash and reopen (within session expiration window)
- Opening new tabs during a run (all tabs see the same session state)

The same read runs after every reconnect while the run on screen is not over, so a run that ended during a broken connection shows its real end. A tab in which the read fails changes nothing on screen and tries again every 1.5 seconds. [When a run ends](04-watch-a-run.md#when-a-run-ends) tells which tabs go to the results page.
:::

## When WAVE restarts during a run

::: basics
A restart of WAVE ends a run in the Workbench. The run then shows as 'Stopped', and one line in the Console says why. Click 'Run' to start again.

::: details
WAVE cannot go on with a run after a restart. Nothing in your Test failed, so the run is stopped and not failed. Each tab that showed the run then shows this:

- The status is 'Stopped', and so is the Block that was running or paused. The Blocks that had ended keep their results.
- The Console keeps its lines and gets one more, in red: `WAVE run was interrupted (backend restart). Workflow is stopped`. When WAVE ended before it could write this line, your tab writes it. The line of your tab always shows, whatever you set at 'Show', 'Errors only' and 'System Logs'.
- 'Run' and 'Reset' work. No notice shows, and the page does not change.

When you click 'Stop', 'Continue' or a step button on such a run, you see the same. After you load the page again, the Test is 'Idle'. In the list of Tests, it shows 'Stopped' with the time when WAVE started again.

### When the session is reset during a run

A script or an admin can clear the Workbench session through the API while a run goes on. The run and its Block then show 'Stopped'. The Console says so with two amber lines: `Stopped because the session was reset`, and `Test 'x' stopped because the session was reset`, with the name of your Test. For a Function that you opened on its own, the second line says 'Function'. A run of a part of a Test has only the first line.

::: design
**REQ-3.2.1.1**

**Interrupted by a Restart** (RUN-19): A run in the Workbench does not survive a restart of WAVE. It ends as Stopped, not Failed, because nothing in the Test failed.

| What | After the restart, in every tab that showed the run |
|------|-----------------------------------------------------|
| Status | Stopped, with Run and Reset on |
| Blocks | The running or paused Block reads Stopped; finished Blocks keep their result |
| Console | The lines stay, and exactly one is added, level ERROR, source SYSTEM: `WAVE run was interrupted (backend restart). Workflow is stopped` |
| Toast or window | None, and no tab leaves for the results page |
| After a reload of the page | The Test opens Idle |

The line counts in the Console's error count, and it is there once. Who writes it depends on the shutdown:

- A shutdown that WAVE can still announce writes it on the server for a run of one Test, in place of any other shutdown line, and a tab that has it adds none. It passes the filters as any ERROR line from SYSTEM does.
- For a Test of a Suite or Regression run, such a shutdown writes two lines of its own on the server, and the tab adds the restart line under them once it is connected again.
- When WAVE could not announce its end, the tab writes the line.

A line that the tab wrote itself always shows, whatever Show, Errors only and System Logs are set to, also with Show at FATAL. `Console not connected` never shows for a connection that dropped; it is for a Console that had no connection for this run at all.

**How a tab knows**: After a reconnect, a tab whose run is no longer the session's asks for the end of that session. The server remembers how each session of its current start ended, so a session it does not know is one from before the restart, and only that reads as an interruption. A run that ended, was replaced or was reset while the connection was down shows its own end, with no line about a restart. When no answer comes, nothing changes on screen and the tab asks again. Stop, Continue and the step buttons on a run that is gone take the same path and show no toast.

**Session Reset During a Run** (RUN-20): Clearing the session over the API or by the admin call stops its run. WAVE did not shut down, so the lines name the reset, both at level WARN:

| Line | Source |
|------|--------|
| `Stopped because the session was reset` | The Block that was running or paused |
| `Test 'x' stopped because the session was reset`, for a Function's own run `Function 'x' stopped because the session was reset` | SYSTEM; not written for a run of a part of a Test |

The run and its Block read Stopped in every tab that showed it, and in the Tests list.
:::

## One run at a time

::: basics
WAVE does [one run at a time](04-watch-a-run.md#one-run-at-a-time), for everybody who uses it.

::: details
WAVE does one run at a time, for everybody who uses it. Runs in the Workbench and runs from the lists count together. [Watch a run](04-watch-a-run.md#one-run-at-a-time) tells the full rule and the message that you see.

::: design
**REQ-3.2.1.1**

**Single Session per User**: Only one workbench session can be active per user at a time. Starting a new run while one is active requires stopping the current run first, and no tracked run of the same user starts while a Workbench run is running or paused (REQ-5.2.7.10 One run at a time). This simplifies state management and prevents confusion about which execution is being monitored.
:::

::: design
## Design decisions

| ID | Decision |
|----|----------|
| RUN-1 | A button in the toolbar shows the chosen Environment, or `Select Environment` when none is chosen, and opens the Environment window |
| RUN-2 | One window with a search box and one list: the chosen Environment, Recent (5), Others |
| RUN-4 | With no environment selected, Run and Debug open the same Environment window, titled `Run Test` or `Debug Test`, with Run or Debug as its button; the chosen Environment shows on the toolbar button, and the scope dropdowns stay disabled until one is chosen |
| RUN-5 | Split button: `[Run ▶│▾]` |
| RUN-6 | Debug also split: `[Debug \|▶│▾]` |
| RUN-7 | Primary click = CURRENT SCOPE |
| RUN-8 | Dropdown: `Run Scope`, `Run All` |
| RUN-9 | At test root: the same two options, and both run the test |
| RUN-10 | The Runtime Options button, an icon of two sliders, stands between Debug and Run and opens the menu `Runtime Options`; it is blue while an option is on or Log Level was changed |
| RUN-11 | Options, in this order: `Log Level` (select), ☐ `Reset State on Run`, ☐ `Pause on Errors`; under the heading `Debug`: ☐ `Pause on First Block` |
| RUN-12 | The defaults come from Settings > General > Workbench; a change holds for the open Test or Function until it is closed and never changes the settings |
| RUN-13 | List view Run opens modal |
| RUN-14 | Modal: the Environment list, Cancel, Run. It is the same window as in the Workbench, where a window that starts nothing has no footer |
| RUN-15 | Same Environment window and list |
| RUN-16 | Last row, under a divider: gear icon + `Manage Defaults`, muted text, which opens the Workbench page of Settings. At its right end the arrow button `Restore Defaults`, shown only while an option differs from its default, puts the menu's options back |
| RUN-17 | While a run goes or is paused every option stays usable: Log Level and Pause on Errors count at once for that run, Reset State on Run and Pause on First Block from the next run |
| RUN-18 | Pause on Errors acts on Run and Debug with their Scope and All choices, Debug Current, Debug from Here, Run from Here, and Run Current on a Block that holds others; not on Run Current of a plain Block nor on Run in a Block's editor. Pause on First Block and breakpoints act on Debug only. A run started outside the Workbench never pauses, and the canvas menu cannot pause it |
| RUN-19 | A run in the Workbench that a restart of WAVE cut off reads Stopped, its running or paused Block too, with one ERROR line from SYSTEM, `WAVE run was interrupted (backend restart). Workflow is stopped`, and no toast or window. The Test's row in the Tests list reads Stopped with the time WAVE started again |
| RUN-20 | A run whose session was reset reads Stopped with two WARN lines, `Stopped because the session was reset` on the Block and `Test 'x' stopped because the session was reset` from SYSTEM |
:::
