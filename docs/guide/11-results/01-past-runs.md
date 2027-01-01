# Past runs

::: basics
WAVE keeps a record of your runs. Open a run to see what passed, what failed and why.

::: details
The page 'Executions' lists the tracked runs, which are the runs that WAVE keeps. What you see of a run depends on what ran:

- **A Suite or a Regression**: The run has a [page of its own](#read-the-page-of-a-run). It shows the progress while the run goes on, and the results after it. From there, you open one Test.
- **One Test**: While it goes on, the run has [a page](#the-page-of-a-test-that-runs) too. After it, the run has a [read-only canvas](#look-at-one-test), which shows what each Block did.

A run is a record, so you can read it but not change it. To change what runs, edit the Test, the Suite or the Regression and run it again. [Run a Test](../09-run-and-debug/01-run-a-test.md) tells which runs WAVE keeps.

::: design
**Workbench vs Execution Detail**: The Workbench shows the live canvas-centric view of whatever the user is currently running (ephemeral or tracked). The Execution Detail shows the aggregate observational view of a specific tracked execution (Suite, Regression or a running Test) with cross-test context and persistent history. The two views are complementary: the Workbench is the debugger surface; the Execution Detail is the record-and-drill-in surface.

**Entity Detail** (Definition) = What it IS. Static config, shared, editable.
**Execution View** (Runtime) = What happened when RAN. Dynamic, per-user/per-run, immutable.

| Aspect | Definition | Execution |
|--------|------------|-----------|
| URL | `/{entity}/{id}` | `/executions/{id}` |
| Ownership | Shared | Per-user/per-run |
| Mutability | Editable | Immutable |
| Status | None (link to history) | Running/Passed/Failed/Stopped/Skipped |
| Actions | Add, Create, Run, Edit, Remove, Duplicate, Delete | Stop (running), Re-run (done) |
:::

![A past run on its canvas: each Block on the path of the run is green, and the Variable Manager shows the values at the end](https://waveapp.dev/media/shot-history.webp)

## Find a run

::: basics
Open 'Executions' and click the name of a run. A run of a Suite or a Regression opens its page. A run of one Test opens the canvas of that Test, or its page while it goes on. Each row shows when the run started and how it ended. Use the filters to see fewer runs.

::: details
| Column | What it shows |
|---|---|
| Name | The name of the Test, Suite or Regression |
| Type | Test, Suite or Regression |
| Triggered By | `dev` for a run that a person started. For a run that an [AI assistant](../13-ai-assistants/index.md) started, `mcp:` and the short name of the assistant. |
| Started | When the run started |
| Duration | How long the run took |
| Status | Passed, Failed, Running, Stopped or Skipped, each in its color |
| Actions | Icons to view and to export the run. While it goes on, you can also stop it here. After it ends, you can re-run or delete it. |

Click the name of a run to open its page or, for a run of one Test that is over, its canvas.

You also come to a run in these ways:

- You start a Suite or a Regression from its list, and its run opens. A Test opens in the [Workbench](../09-run-and-debug/04-watch-a-run.md) instead.
- While a run of a Suite or a Regression shows in the Workbench, click its name above the canvas.

To export or delete several runs at once, click 'Mass Action' and select the runs. Then pick 'Export' or 'Delete'. When the list is empty, it shows 'No executions yet' and the button 'Go to Tests'.

### Filter the list

| Filter | What you can pick |
|---|---|
| Search | A part of the name of the run, or of its value in 'Triggered By'. Capital letters make no difference. |
| Status | Running, Passed, Failed, Stopped and Skipped |
| Type | Test, Suite and Regression |
| User | The values that 'Triggered By' shows |
| Date | All time (the default), Today, Last 7 days, Last 30 days, Last 90 days, or a range of your own |

In 'Status', 'Type' and 'User', you can pick several values, and a run needs to match only one of them. When you use several filters, a run must match all of them. For example, pick 'Running', the user `dev` and 'Last 7 days'. You then see the runs that people started in the last 7 days and that still go on.

A choice such as 'Today' works as soon as you pick it. For your own dates:

1. Pick 'Custom range', and pick the first and the last day in the calendar.
2. Change the times 'From' and 'To' if you need to. They are 00:00 and 23:59 at first, in the time zone of your computer.
3. Click 'Apply', which works only after you pick both days. 'Cancel' leaves the filter as it was.

::: design
> REQ-5.2.1.40 | LIST-8, EXEC-1 through EXEC-3

**Key differences**: No "New" button. The Mass Action menu holds Export, a divider and Delete, the same shared items as on the other lists (BULK-3).

| Column | Content |
|--------|---------|
| Name | Entity name |
| Type | Test/Suite/Regression |
| Triggered By | User |
| Started | Date/time |
| Duration | Elapsed time |
| Status | Passed/Failed/Running/Stopped/Skipped with color |
| Actions | View (eye), Export, Stop (running only), Re-run and Delete (finished only) |

**Empty**: Play icon, "No executions yet", "Go to Tests" CTA.

Triggered By shows `dev` for every run that a person starts, and `mcp:<client name>` for a run that an AI assistant starts.

**Entry Points**:

| Entry Point | Behavior |
|-------------|----------|
| Executions list row click | Navigate to `/executions/{id}`, or to `/executions/history/{id}` for a finished Test execution |
| RunDialog post-start | After a tracked Suite or Regression execution is created, the user is navigated to `/executions/{id}`; after a tracked Test execution, to the Workbench, which shows the run |
| Workbench breadcrumb tracked-execution prefix | Link target is `/executions/{id}`; see [Watch a run](../09-run-and-debug/04-watch-a-run.md) |
| Re-run action on the detail view | Creates a new tracked execution, then navigates to the new execution's `/executions/{new_id}` |

**Executions List Filtering**: The Executions list provides these filter dimensions:

| Filter | Type | Behavior |
|--------|------|----------|
| Search | Text | Case-insensitive match against execution name and triggered-by user |
| Status | Multi-select | Running, Passed, Failed, Stopped, Skipped (OR within group). No status is picked at first, so every run shows |
| Type | Multi-select | Test, Suite, Regression (OR within group) |
| User | Multi-select, dynamic | Populated from unique triggered-by values across all executions (OR within group) |
| Date range | Preset popover + Custom | A filter pill opens a popover with a single-select list of presets: All time (default), Today, Last 7 days, Last 30 days, Last 90 days, Custom range. Picking a preset applies immediately and closes the popover. Picking Custom range replaces the preset list with a single-month range calendar plus two time inputs (From and To) stacked beneath it, and an Apply / Cancel footer. Apply is disabled until both range ends are selected; Cancel (and click-outside) returns to the preset list without applying. Default times are 00:00 for From and 23:59 for To; users may narrow to a sub-day window. Applied values map to the backend `from_date` / `to_date` query parameters as local-timezone ISO timestamps. Preset values resolve to concrete `from_date` / `to_date` at request time, anchored to the current instant. |

Filters compose with AND between groups: selecting Status=Running + User=dev + Date range=Last 7 days shows only running executions triggered by dev in the last 7 days.
:::

## Read the page of a run

::: basics
For a Suite or a Regression, the left side shows how many Tests passed and failed. The table lists the Tests, and the Console shows the lines of the run.

::: details
The run of a Suite or a Regression has this page:

| Part | What it shows |
|---|---|
| Top bar | An arrow back to the list, the name of the run and the [buttons](#stop-repeat-or-delete-a-run) |
| Information, on the left | The status, the numbers of Tests, the start, the duration, the value of 'Triggered By', the environment, the tags and the description |
| Table, in the middle | The Tests of a Suite, or the Suites of a Regression with their Tests |
| [Console](../09-run-and-debug/07-console.md), at the bottom | The lines of the run. New ones arrive while it goes on, and all of them stay after it. |

A dot beside the status pulses while the run goes on. The numbers of Tests are the total, and how many are passed, failed, pending, skipped and excluded. For a Regression too, they count Tests and not Suites.

Each row of the table shows a name, a status, tags, a duration and its buttons. In the run of a Regression:

- The Suites are closed at first. Open one to see its Tests. WAVE remembers the Suites that you open in a run until the browser session ends.
- The row of a Suite shows how many Tests it has, and how many of them passed, such as `2/3`. A Suite whose Tests were all skipped shows 'Skipped'. A skipped Suite does not change the result of the Regression.
- The duration of a Suite is the time of all its Tests together.
- The two small icons left of 'Name' open or close all Suites of the page at once: 'Expand All' and 'Collapse All'.

While the run goes on, the page gets the new state every 1.5 seconds. When the run ends, the buttons at the top change.

You cannot change anything on this page, and it has no Variable Manager. To see values during a run, use the Workbench. To see them after a run, open [one Test](#look-at-one-test).

### The page of a Test that runs

Click a Test that is running or paused in the list 'Executions', and the same page opens. Its table has one row, for the Test, with its status and its duration. The Console shows the lines as they come. At the top are 'Stop', 'View Running' and 'Export'.

When the run ends while you look, the page stays open. The buttons change to 'Re-run', 'Report', 'Export' and 'Delete', and the eye icon in the row opens the [canvas of the run](#look-at-one-test). When you open or reload the page after the end, that canvas opens by itself.

::: design
The Execution Detail view is the authoritative page for observing a tracked execution. It serves both as the live progress surface while an execution is running and as the historical record after it completes. One shared page component serves Suite and Regression executions and a Test execution that is still running or paused; a finished Test execution opens the Historical Test Canvas ([Look at one Test](#look-at-one-test)) instead. Per-type variation is confined to the Components table contents and, for a Test, the Report button.

**Layout**: The page reuses the visual language of Suite Detail and Regression Detail, with four regions:

| Region | Position | Content |
|--------|----------|---------|
| Top bar | Top | Breadcrumb `Executions / {Name}`, status indicator (pulsing dot while Running, static dot while Terminal), action buttons (see [Stop, repeat or delete a run](#stop-repeat-or-delete-a-run)) |
| EXECUTION INFO | Left | Read-only panel: Status, counts (Total / Passed / Failed / Pending / Skipped / Excluded), Started, Duration, Triggered user, Environment, Tags, Description |
| Components table | Center | Per-type content (see below) |
| Console | Bottom | Live log stream while Running; full historical log when Terminal |

The detail view does not include a Variable Manager. Live variable inspection is a Workbench-only capability (see [Watch a run](../09-run-and-debug/04-watch-a-run.md)); historical variable post-mortem lives in the per-test canvas reached through the per-row View action, not in this detail view.

**Components Table by Entity Type**:

| Entity | Rows |
|--------|------|
| Test execution | One row, the Test, with no pager. After the end, the Historical Test Canvas opens instead |
| Suite execution | A flat list of the suite's tests |
| Regression execution | Suite rows as collapsible parents; when expanded, the suite's tests render as children. Suites are collapsed by default; the Suites a person opens are kept per run for the browser session (REQ-5.2.1.50). |

Shared columns: Name, Status, Duration, Actions. Regression suite parent rows display aggregate Status (for example `2/3 passed`) and aggregate Duration.

**Live Updates**: Until the execution reaches a terminal state, the page polls the execution detail endpoint every 1.5 seconds. Each response updates the toolbar, the EXECUTION INFO counts and the Components table. The Console receives its entries over the execution's live log topic. On the transition to a terminal state, the top bar swaps its action set (Stop / View Running / Report / Export becomes Re-run / Report / Export / Delete).

**REQ-5.2.1.40** The page of a running Test

A Test execution that is running or paused opens its page at `/executions/{id}` from its row in the Executions list, so a person can follow and stop it as any other run (EXEC-27, EXEC-28).

| Part | While it runs | When it ends with the page open |
|------|---------------|---------------------------------|
| Table | One row with the live status and duration, and Export as its only action | The final status and duration; the row gains View, which opens `/executions/history/{run_id}` |
| Console | The run's lines, live | All its lines |
| Top bar | Stop, View Running, Export; no Report button | Re-run, Report, Export, Delete |

The page stays open when the run ends. Whether it leads on to the history view is decided once, when it opens: a page opened or reloaded after the end goes there.
:::

## Find a Test in a run

::: basics
Search for a Test by its name, or show only the failed Tests.

::: details
| Tool | What it does |
|---|---|
| Search | Finds the names of Suites and Tests. When a Test in a closed Suite matches, the Suite opens with its matching Tests. |
| 'Expand All' and 'Collapse All' | For a Regression: open or close every Suite on the page that you see. The icon with nothing to do is off. |
| Status filter | Shows the Tests with the statuses that you pick: Running, Passed, Failed, Pending, Stopped, Skipped or Excluded |
| Columns | Shows or hides columns |
| Pages | A long table has pages, of Tests for a Suite and of Suites for a Regression. An open Suite shows all its Tests at once. |

When you clear the search, each Suite is open or closed as you left it before the search. This also holds for the Suites that you opened or closed with the two icons during the search.

At first, the table shows the Tests with every status but Excluded. A skipped Test was part of the run, but a [Halt](../../blocks/02-controls/10-halt.md) or a stop passed over it. An excluded Test was left out when somebody started the run. To see those too, pick 'Excluded' in the status filter.

::: design
**Table Controls**:

| Control | Behavior |
|---------|----------|
| Search filter | Matches suite AND test names. A match inside a collapsed suite auto-expands that suite in the search result view. Clearing the search brings the Suites back as the person left them (REQ-5.2.1.40). |
| Status filter | Multi-select over Running / Passed / Failed / Pending / Stopped / Skipped / Excluded. Excluded is hidden by default (those rows are noise for subset runs); Skipped is visible by default because mid-run skips describe something that actually happened during the run. Excluded = not selected at dispatch time. Skipped = bypassed mid-run (halt scope fan-out, Stop fan-out, or per-test halt with status=skipped). |
| Column selector | Standard show/hide columns widget, matching the Executions list pattern. |
| Expand All / Collapse All | Regression view only. Two icon buttons in the header, left of Name (REG-EX-26). They act on the suites of the current page as shown, filter and search included. |
| Pagination | DataTable pagination on top-level rows. Suite view paginates tests. Regression view paginates suites; expanded suites reveal all their tests at once with no nested pager. |
| Selection mode | Standard DataTable selection with checkboxes on test rows only. Suite parent rows (Regression view) are not selectable. Enables Mass Action Export Selected. |

**REQ-5.2.1.40** Search in a Regression run

A Regression run lists its Suites closed, so a person who searches for a Test must not have to open Suites one by one to find it. The search matches Suite names and Test names.

| Moment | What the list shows |
|--------|---------------------|
| A Test in a closed Suite matches | The Suite opens in the search result, with its matching Tests |
| The search is cleared | Every Suite is open or closed as the person left it before the search |

A Suite the search opened is not a choice of the person and is not remembered. A Suite the person opens is kept open for that run, for the browser session (REQ-5.2.1.50).

**Expand All and Collapse All** (REG-EX-26): One press opens or closes every Suite of the current page.

| Point | Behavior |
|-------|----------|
| Look | Two muted 16 pixel icons with no border, close together. The middle between them stands over the centers of the Suite rows' chevrons, and Name stands over the Suite names |
| Names | Tooltip and accessible name `Expand All` and `Collapse All` |
| Off | Expand All when every Suite of the page is open, Collapse All when none is, both when no Suite shows. A button that is off keeps its tooltip |
| Kept | As single clicks are: for the run, for the browser session (REQ-5.2.1.50) |
| During a search | They change the search result only, and that change is forgotten with the search |
| During a run | They work the same, and the timed refresh keeps what is open |
| Keyboard | Tab goes from the Name header to Expand All, then Collapse All. Enter and Space press the button and never reach the header |

**Pages hold Suites** (REG-EX-27): A page of a Regression run counts Suites only, 25 at first, and an open Suite shows all its Tests on that page. Opening Suites never moves another Suite to the next page.
:::

## Stop, repeat or delete a run

::: basics
Click 'Stop' on the page of a run to end it. After a run ends, 'Re-run' runs it again and 'Delete' removes it. For a run of one Test that is over, use the icons in its row of the list.

::: details
The buttons at the top of the page of a run depend on its state:

| Button | When it shows | What it does |
|---|---|---|
| Stop | While the run goes on | Asks you to confirm, then stops the run |
| View Running | While the run goes on | Opens the run in the [Workbench](../09-run-and-debug/04-watch-a-run.md) |
| Re-run | After the run ends | Opens the window that starts a run, with the environment and the Tests of this run already picked. See [Run it again](../09-run-and-debug/03-run-suites-and-regressions.md#run-it-again). |
| Report | For a Suite or a Regression, always, but it works only after the run ends. For one Test, after the run ends | Opens the [report](02-reports.md) of the run |
| Export | Always | [Saves the run to a file](#export-the-results) |
| Delete | After the run ends | Asks you to confirm, then deletes the run with its [artifacts](03-artifacts.md) and reports. You cannot get them back. |

For a run of one Test, the icons in its row of the list 'Executions' also stop, re-run, export and delete it. After the run, 'Report' is at the top of its canvas.

You cannot delete a run that goes on. Stop it first.

::: design
**Top Bar Actions**:

| State | Actions |
|-------|---------|
| Running | Stop (confirmation required); Report (disabled while the execution runs; absent for a Test execution); View Running (opens the Workbench on the current tracked session per [Watch a run](../09-run-and-debug/04-watch-a-run.md)); Export (whole execution, as JSON by default or as YAML) |
| Terminal (Passed / Failed / Stopped) | Report (opens the report of the execution); Re-run (opens the prepopulated RunDialog with the entity and environment; the user confirms or cancels; confirming creates a new tracked execution and navigates to its detail); Export (whole execution, as JSON by default or as YAML); Delete (only when not Running / Paused) |

Stop confirmation follows the unified policy in [Watch a run](../09-run-and-debug/04-watch-a-run.md) (tracked executions are confirmation-gated; ephemeral Workbench runs are not).

Delete asks for confirmation, and removes the artifacts and the reports of the execution too.

**Re-run Flow**:

| Step | Actor | Action |
|------|-------|--------|
| 1 | User | Clicks Re-run on a Terminal execution |
| 2 | UI | Opens RunDialog prepopulated with the execution's entity type, entity id, and last used environment. A suite or regression that was deleted shows the warning window instead ([When something that you picked was deleted](../09-run-and-debug/03-run-suites-and-regressions.md#when-something-that-you-picked-was-deleted)) |
| 3 | User | Confirms (Run) or dismisses (Cancel) |
| 4 | UI | On Run: POSTs to `/executions` and navigates to `/executions/{new_id}` |
:::

## Export the results

::: basics
Save a whole run, or only one Test of it, to a file.

::: details
| What you export | How | Format |
|---|---|---|
| The whole run | The download icon in the row of the run in the list 'Executions'. Also 'Export' at the top of the page of the run. | JSON, or YAML if you pick it |
| One Test of a Suite or a Regression | The download icon in its row on the page of the run | JSON |
| One Suite of a Regression | The download icon in its row on the page of the run | JSON, in one file |

You can export a Test with any status. The file holds:

- **About the run**: Its ID, the type and the ID of what ran, the environment, the times, the status and the numbers of Tests.
- **About each Test**: Its status, its duration, its log lines, the state of each Block, and the values of its variables at the end. Secret values are masked. A Test that waits has only its ID, its name and its status.

You cannot import a run again. See [Import and export](../10-organize-tests/05-import-and-export.md).

::: design
**Mass Action**: Selection mode exposes a single operation, Export Selected, which downloads a JSON bundle containing the selected test rows. All rows are selectable regardless of status, matching the per-row Export behavior.

The row of a suite in a regression execution has a download too, which saves the records of its tests in one JSON file.

**Export Format**: JSON; the export of a whole execution can also be YAML. The file contains the execution metadata (id, entity type, entity id, environment, timings, status, counts) and a per-test record array. Each per-test record carries status, duration, and a slice of logs and timeline entries relevant to that test. Pending tests carry only their identifier and status, so downstream consumers can parse every row with the same schema.

The record of a test also holds the values of its variables at the end of the run, with secrets masked.
:::

## Look at one Test

::: basics
On the page of a run, click the eye icon of a Test to see its read-only canvas. Green Blocks passed and red ones failed.

::: details
For a run of one Test that is over, click the name of the run in the list 'Executions'. For a Test in a run of a Suite or a Regression, click the eye icon in its row on the page of the run. The icon shows only for a Test that ended, such as one that passed, failed or was stopped. A Test that waits, still runs or was excluded has none. A click anywhere else in the row does nothing.

The canvas page looks like the Workbench, but it is read-only:

| Part | What you see | What you cannot do |
|---|---|---|
| Canvas | The Test as it was in the run, with the status of each Block: passed, failed, skipped or stopped. A Block with no ring was not reached. | Add, move or connect Blocks. The Tools Palette is turned off. You can open a Block to read its settings, but not change them. |
| [Variable Manager](../06-variables/01-variable-manager.md) | The variables of the Test, with their values at the end of the run. Secret values are masked. You can sort and filter the list. | Add, edit or delete a variable |
| [Console](../09-run-and-debug/07-console.md) | The log lines of this Test | Clear the lines |

In the Console, you can pick a level under 'Show', and copy or download the lines. The 'Display Options', the menu that a right-click opens and 'Jump to bottom' work too. A display option that you change holds until you leave the page.

The eye icon in the row of a variable changes what the row shows. Turned on, it shows the value at the end of the run. Turned off, it shows what the Test defines now: the initial value, or the text of the expression.

The top of the page shows the status of the Test and the environment of the run. You cannot run, debug, stop or reset here, or pick another environment. 'Report' opens the [report](02-reports.md) of the run. To edit the Test, click 'Open in Workbench'. It opens in the same tab. The Workbench can hold unsaved changes, a finished run or a run in progress. WAVE then asks first, as it does in the list of Tests.

When the Test was deleted, the window `No Longer Available` says so. Click 'OK' to stay on the run. When WAVE cannot open the Test for another reason, a notice with the title 'Test Not Opened' says why.

You can open several of these pages in different browser tabs, also while another run goes on. They never change a run or your work in the Workbench.

::: design
**Row Actions**:

| Action | Visibility | Behavior |
|--------|-----------|----------|
| View | Completed test rows only (Passed / Failed / Stopped) | Navigates to `/executions/history/{run_id}`, which renders a historical read-only canvas of that test with full painted per-block state sourced from this execution's stored timeline and variables. |
| Export | All test rows regardless of status | Downloads a JSON file for that single test's slice of the execution. Pending tests export as a minimal record so downstream consumers can parse every row uniformly. |

Clicking anywhere else on a row has no effect; only the checkbox, View, and Export controls are interactive.

The Historical Test Canvas is the per-test drill-in page reached from the Execution Detail Components table's row-level View action on a terminal test row. It is a pure post-mortem surface: read-only, decoupled from any live Workbench or tracked execution, and source-of-truth for what a given test actually did inside a given execution.

**Route**: `/executions/history/{run_id}`. Opening multiple historical canvases in multiple tabs is explicitly supported, including in parallel with a live ephemeral Workbench run or a running tracked execution - the page is independent of the Workbench session registry and cannot collide.

**Entry Points**: The View (eye) icon on a terminal test row in the Execution Detail Components table (Passed / Failed / Stopped). The icon is absent for non-terminal rows. The names of finished Test executions in the Executions list also target this route, and so does the page of a Test execution opened after its end.

**Layout**: The page reuses the Workbench canvas composition (canvas + Variable Manager + Console) in a read-only mode. The palette shows only as a disabled icon strip. No run / debug / stop controls. No environment selector. No reset action. The breadcrumb bar shows the test's status. The action bar shows the run's environment as a read-only label, the Report button and the Open in Workbench button.

| Region | Content | Read-only Mode |
|--------|---------|----------------|
| Canvas | The test's snapshotted workflow painted with per-block status (passed / failed / skipped / stopped / pending) from the execution's stored timeline | Palette only as a disabled icon strip, no drag, no connect, no block-drop, no context menu, block inspection dialogs are view-only |
| Variable Manager | The test's declared variables (type, initial value, `isExpression` / secret flags) overlaid with the execution's end-of-run runtime values (secrets masked). Same flat list, sort, filter, and per-row eye toggle as the live panel. | `+ Add` hidden; edit (pencil) and delete (trash) disabled (read-only mode); eye toggle remains usable - eye-ON renders the snapshot's runtime value (the evaluated outcome for expressions), eye-OFF renders the test's declared definition (the initial value for plain variables, the expression source text for `isExpression`). When the source test was deleted after the run the panel falls back to the runtime snapshot only and the toggle becomes a no-op for that case; the snapshot names the variables the run held secret, so only those carry the `SECRET` flag badge, and a copy the run stored masked reads `********` without it. |
| Console | The slice of log entries belonging to this test within the execution | Clear button visible but disabled, all other controls (Show, Copy logs, Download logs, Display Options, the right-click menu, auto-scroll) remain functional; a changed display option holds until the page is left; the "Jump to bottom" affordance still works |

**Painting Source**: The canvas shape is the workflow snapshot persisted on the execution record at dispatch time (see "Workflow Snapshot" in [When a Test changes or goes away](#when-a-test-changes-or-goes-away)). Per-block status is sourced from the stored timeline. The Variable Manager carries two views: declared definitions resolved from the source test entity (type, initial value, `isExpression` / secret flags) drive the eye-OFF surface, while the execution's end-of-run variable store drives the eye-ON surface. Logs are the subset of the execution's persisted logs whose `test_id` matches this test. Because the snapshot is authoritative and immutable, the historical canvas is stable across any subsequent edits to the source test - no drift, no banner, no reconciliation. If the source test has been deleted, the definitions resolve to empty and the panel renders the runtime snapshot only, marking secret the variables the run held secret, which the snapshot records with its values.

**Multi-Tab Independence**: Opening a historical canvas never interacts with the Workbench session for the current user, and never interacts with any live tracked execution. Multiple tabs can render multiple historical canvases concurrently with no shared state. The Workbench can be idle, mid-ephemeral-run, or mid-tracked-run without affecting what these tabs render.

**REQ-5.2.1.40** Open in Workbench

The Open in Workbench button is always on (EXEC-29). It opens the editable test in the same tab, with the questions the Tests list asks for unsaved work, a finished run and a run in progress. The view itself is a read-only window onto the snapshot and state pair the execution recorded.

| When | What shows |
|------|------------|
| The test was deleted | The window `No Longer Available`, `Test "x" was deleted.`, with the one button `OK`, which stays on the past run. The name is the one stored with the run |
| The test cannot be read for another reason | An error toast, title `Test Not Opened`, with the server's text |
:::

## Find out why a Test failed

::: basics
Open the failed Test from its run, and look for the red Block. Read the error in the Console. Then fix the Test and run it again.

::: details
1. Open the canvas of the failed Test, as [Look at one Test](#look-at-one-test) tells.
2. Find the red Block. Green Blocks passed, and gray Blocks were skipped. The run did not reach the Blocks with no ring.
3. In the Console, read the lines of that Block and the error.
4. In the Variable Manager, look at the values that the Test had at the end.
5. Open the Block to check its settings.

When several Tests failed, the [report](02-reports.md) of the run lists all errors in one place, each with its Test, its Block and its time.

What you do next depends on where the problem is:

| Where the problem is | What to do |
|---|---|
| In the Test | Edit the Test, save it and run it again. |
| In the test data or a connection profile | Update the data or the profile, and run the Test again. |
| In another system | Write down what you found and tell the team of that system. |
| You cannot tell yet | [Debug the Test](../09-run-and-debug/05-debug-a-test.md) in the Workbench, with breakpoints. |

To ask a colleague for help, send the address of the page.

::: design
**Will** (quick fixes), **Ashley** (complex issues)

"Debug why this test failed so I can fix it fast"

> Post-mortem investigation after a regression run surfaces a failure.

| Entry Point | When Used |
|-------------|-----------|
| **Execution view → Failed test → Inspect** | Noticed failure during/after run |
| **Tests list → Status: Failed → Inspect** | Reviewing test health |
| **Notification → Click** | Alert-driven investigation |

```mermaid
flowchart TD
    A[Execution view / Tests list / Notification] --> B[Test Detail: Failure Summary]
    B --> C[See: What failed, Where, When]

    C --> D{Enough info?}
    D -->|Yes, obvious| E[Edit Test directly]
    D -->|Need to dig| F[Inspect Failure]

    E --> G[Fix and Save]

    F --> H[Canvas: Frozen Execution State]
    H --> I[Failed node highlighted red]
    I --> J[Investigate: blocks, variables, logs, timeline]

    J --> K{Found issue?}
    K -->|Yes| L{Where?}
    K -->|Need interactivity| M[Rerun with Debug Mode]

    L -->|Test logic| E
    L -->|External system| O[Document finding]
    L -->|Test data| P[Update profile/data]

    P --> G

    G --> R[Rerun Test]
    R --> S{Pass?}
    S -->|Yes| T[Success: Issue resolved]
    S -->|No| F

    M --> U[Live Debug flow begins]

    style T fill:#22c55e,color:#fff
    style O fill:#3b82f6,color:#fff
    style U fill:#3b82f6,color:#fff
```

| Feature | Purpose | How It Helps |
|---------|---------|--------------|
| **Failed node highlight** | Instant visual focus | No scrolling through logs to find failure point |
| **Block state colors** | See execution path at a glance | Green (passed), Red (failed), Gray (not reached) |
| **Variable Watcher** | Frozen state at failure moment | "What was the value when it broke?" |
| **Block detail panel** | Click any block to see its I/O and logs | "What did this block receive and return?" |
| **Log panel** | Raw output from plugins | Deep dive when abstractions aren't enough |

| Decision | Trigger | Options |
|----------|---------|---------|
| **Quick fix or inspect?** | Viewing failure summary | Edit directly (obvious) / Inspect Failure (need to investigate) |
| **Need interactivity?** | During inspection | Continue inspecting / Rerun with Live Debug |
| **Issue location** | After investigation | Test logic / Block / External system / Test data |

| Outcome | Indicator | Next Action Available |
|---------|-----------|----------------------|
| **Issue found and fixed** | Test passes on rerun | Mark resolved, update regression |
| **External issue identified** | Documented in execution notes | Create ticket, notify team |

| Error | User Sees | Recovery Path |
|-------|-----------|---------------|
| **Execution deleted** | "Execution not found" | Rerun test to capture fresh state |

When Will can't solve it, Ashley gets pulled in:

```mermaid
flowchart LR
    A[Will shares execution link] --> B[Ashley opens Inspect Failure]
    B --> C[Reviews Variable Watcher]
    C --> D{Root cause?}
    D -->|Test design| F[Coaches Will on fix]
    D -->|System issue| G[Escalates to platform team]
    D -->|Need live debug| H[Reruns with breakpoints]
```
:::

## When a Test changes or goes away

::: basics
A past run always shows the canvas of that run, also when somebody changes or deletes the Test later.

::: details
Each run keeps a copy of the Blocks of its Tests and of their connections. The run always shows this copy. A change to the Test after the run does not change it.

When somebody deletes a Test, its runs stay in the list with their name, and you can still open them. This also holds for a deleted Test inside a run of a Suite or a Regression. 'Open in Workbench' then tells you that the Test was deleted. The Variable Manager shows only the values at the end of the run, so the eye icon changes nothing. The badge `SECRET` marks the variables that were secret in the run. A copy of a secret value shows as `********`, without the badge.

A run stays until somebody deletes it. These things can happen while you look at a run:

| What happens | What you see |
|---|---|
| The run does not exist, or somebody deleted it | A text that says that WAVE did not find the run. Run the Test again to get new results. |
| The connection to WAVE breaks during a run | The last known state, with the error above it. The page keeps trying. |
| You load the page again | The same run. A run that still goes on keeps updating. |

::: design
**Workflow Snapshot**: Every tracked execution persists a snapshot of the test's workflow (nodes and edges) at dispatch time on the execution record. The snapshot is immutable and authoritative: subsequent edits to the source test never alter what a past execution shows, and deleting the source test does not remove or invalidate the snapshot - the execution record, including the snapshot, lives on in persistent history. This is deliberate: execution history is an audit surface, so a past run must always be reviewable even after the test has been modified or removed. The historical test canvas ([Look at one Test](#look-at-one-test)) renders from this snapshot; the per-test export slice includes the snapshot so downstream consumers can reconstruct the exact graph.

**Deleted Source Test**: Deleting a test from the Tests list removes the live test entity but preserves every tracked execution that ran against it. The execution records stay in the Executions list with their stored name and tags, and the View action on each terminal test row still opens the Historical Test Canvas successfully: the snapshot on the execution record is sufficient to paint the graph, variables, and log slice without any reference to the live test. The only navigation that ends on deletion is the forward-looking one, Open in Workbench: the button stays on and its click says that the test was deleted. Suite / regression executions that referenced the deleted test as a child behave identically - the child's View still resolves through the parent's per-test snapshot.

**Error and Edge States**:

| Condition | Behavior |
|-----------|----------|
| Execution id not found | Dedicated empty-state page with a link back to the Executions list |
| Network disconnect during Running | The last known execution stays on screen with the failure named beside it, and polling continues |
| Execution deleted mid-view | Redirect to the Executions list with a toast notification |
| Browser refresh mid-execution | Re-hydrate from the detail endpoint, then resume polling |

**Error and Edge States**:

| Condition | Behavior |
|-----------|----------|
| Execution id not found | Popup / empty-state "Execution not found" with link back to the Executions list |
| Source test deleted | No special handling required - the canvas renders normally from the snapshot. No popup. Open in Workbench stays on and answers with the window `No Longer Available`; the historical view itself is fully functional. |
| Browser refresh | Re-hydrate the canvas, Variable Manager, and Console from the same fetch used on initial mount; no subscription lifecycle because nothing streams here |
:::

::: design
## Design decisions

### The run of a Suite

| ID | Decision |
|----|----------|
| EXEC-1 | 100% read-only |
| EXEC-2 | No add/remove/edit actions |
| EXEC-3 | To change: return to Definition, create new execution |
| EXEC-4 | Same panels + Console |
| EXEC-5 | URL: `/executions/{id}` |
| EXEC-6 | Breadcrumb: `Executions / {Name}` |
| EXEC-7 | Running: "Stop ■" (red), View Running, Report (disabled until the run ends) and Export |
| EXEC-8 | Finished: "Re-run ▶" (blue), Report, Export and Delete |
| EXEC-9 | No Save/Undo/Redo |
| EXEC-10 | No Reset link |
| EXEC-11 | "EXECUTION INFO" header |
| EXEC-12 | Shows: Status, Total/Passed/Failed/Pending/Skipped/Excluded, Started, Duration |
| EXEC-13 | Tags: read-only |
| EXEC-14 | Description: read-only |
| EXEC-15 | Details: Triggered, Env |
| EXEC-16 | Actions: View (👁) and Export |
| EXEC-17 | 👁 opens Test Execution |

### The run of one Test

| ID | Decision |
|----|----------|
| EXEC-27 | A Test run that is running or paused opens the Execution page from its row: one row in the table with no pager, the live Console, and Stop, View Running and Export at the top, with no Report button. A finished one opens the history view |
| EXEC-28 | When the run ends while its page is open, the page stays, the buttons become Re-run, Report, Export and Delete, and the row gains the eye, which opens the history view. A page opened or reloaded after the end goes to the history view |
| EXEC-29 | Open in Workbench in a past run is always on. For a deleted Test, its click opens the window `No Longer Available`, `Test "x" was deleted.`, with the one button `OK`, which stays on the past run |

### The run of a Regression

| ID | Decision |
|----|----------|
| REG-EX-1 | 100% read-only |
| REG-EX-2 | Shows suites; each suite opens to show its tests |
| REG-EX-3 | URL: `/executions/{id}` |
| REG-EX-4 | Same panels + Console |
| REG-EX-5 | Breadcrumb: `Executions / {Name}` |
| REG-EX-6 | Status in header: dot + text |
| REG-EX-7 | Running: "Stop ■" |
| REG-EX-8 | Finished: "Re-run ▶" |
| REG-EX-9 | No Save/Undo/Redo |
| REG-EX-10 | Shows: Status, Total tests, Passed/Failed/Pending/Skipped/Excluded, Started, Duration |
| REG-EX-11 | Tags/Description read-only |
| REG-EX-12 | Details: Triggered, Env |
| REG-EX-13 | Columns: Name, Status, Tests (count + ratio), Duration, Actions |
| REG-EX-14 | Status: dot + ratio or "Skipped" |
| REG-EX-15 | Tests: "{N} tests" |
| REG-EX-16 | Actions: View (👁) and Export, on a test row |
| REG-EX-17 | Filter includes Status dropdown |
| REG-EX-18 | Only REGRESSION SCOPE |
| REG-EX-21 | Console: suite-level logs |
| REG-EX-22 | Log: timestamp, icon, name, result |
| REG-EX-23 | Summary: "N/M suites passed, X skipped" |
| REG-EX-25 | Skipped suites don't affect pass/fail |
| REG-EX-26 | `Expand All` and `Collapse All` are two quiet icon buttons with tooltips in the table header, left of Name and close together: the middle between them over the centers of the Suite rows' chevrons, Name over the Suite names. They act on the Suites of the current page as shown, and the one with nothing to do is off |
| REG-EX-27 | Pages count Suites only; an open Suite shows all its Tests on its page |
:::
