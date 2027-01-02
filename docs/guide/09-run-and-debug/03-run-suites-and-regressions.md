# Run Suites and Regressions

::: basics
Run a Suite or a Regression to run many Tests, one after another. Do it before a release, for example, to know that the build is stable. WAVE keeps each run, so you can read its results later.

::: details
A run of a Suite runs its Tests one after another. A run of a Regression does the same with its Suites. Use it to check a build before a release.

A run that you start from a list, or from the page of a Suite or a Regression, is a tracked run. WAVE keeps it on the page 'Executions', with its results and its report. WAVE does not keep a run that you start in the [Workbench](01-run-a-test.md).

::: design
Running tests, suites, or regressions creates tracked Execution entities for historical reference, CI/CD integration, and formal test reporting. This flow uses a modal-based approach distinct from the ephemeral Workbench execution.

**Tracked Execution**: Unlike ephemeral Workbench runs, entity list or detail executions create persistent Execution entities that appear in the Executions list, support filtering and history, and provide formal test reporting. The selected subset is persisted on the execution record so re-run can pre-populate the RunDialog with the exact prior selection.

**Will** (execution), **Edward** (monitoring), **Valerie** (analysis)

"Run a regression suite before release so I know the build is stable"
:::

![The window Run Suite with Staging picked and three of four Tests selected](../pictures/run-suite.webp)

## Start a run

::: basics
Click 'Run' in the row of the Suite or the Regression, or on its own page. Pick an [environment](02-environments.md), and click 'Run' in the window that opens. While 'Run' is off, a line at the bottom says why.

::: details
1. Open the list 'Suites' or 'Regressions', and click 'Run' in the row. You can also open the Suite or the Regression and click 'Run' at the top of its page.
2. Pick an [environment](02-environments.md).
3. Pick the Tests to run. At first, all Tests are picked.
4. Click 'Run'. WAVE starts the run and opens its page.

The title of the window is 'Run Suite' or 'Run Regression', with the name of the Suite or the Regression below it. While 'Run' is off, a line at the bottom left of the window says why:

| Line | Color | What to do |
|---|---|---|
| `Another run is in progress.` | Red | Wait until that run ends. The line then goes by itself. |
| `Select an Environment and at least one Test.` | Amber | Pick both. |
| `Select an Environment.` | Amber | Pick one. |
| `Select at least one Test.` | Amber | Pick one or more. |

You see one line at a time, the first one that fits. The window of a single Test and the windows of the Workbench show these lines too, but they ask for no Tests.

The environments are on the left and the Tests on the right. Drag the line between them to give one side more room. You can also select the line and press the arrow keys. WAVE keeps the width for the session of the browser tab. Each list scrolls on its own, also sideways, so you can read a long name whole.

Each run is for one Suite or one Regression. For a single Test, the same window opens without a list of Tests. Its run opens in the Workbench. When it ends, its [read-only canvas](../11-results/01-past-runs.md#look-at-one-test) opens.

The Test that is open in the Workbench can have [files from its last run](../11-results/03-artifacts.md#see-the-files-of-a-run-in-the-workbench). A new run deletes them, so WAVE first asks `Delete the Last Run's Files?` and shows how many files go. The [data files](../11-results/04-test-data.md) of the Test stay. Click 'Run' to go on. Tick `Don't ask again until this Test is closed` to start the next runs without this question.

WAVE does [one run at a time](04-watch-a-run.md#one-run-at-a-time), for everybody who uses it. When a run cannot start for another reason, that reason shows in red in the same place after you click 'Run'. 'Run' stays on, so you can try again.

::: design
**Run Entry Points**: A Run affordance exists on both the list and detail surfaces for every entity type. On list pages it appears as a row action. On detail pages it appears as a primary-styled Run button in the DetailHeader, rendered before Export and Delete. Both entry points open the same RunDialog component and flow through the same tracked-execution path.

**Run Flow**:

| Step | User Action | System Response |
|------|-------------|-----------------|
| 1 | Click Run on a row or in a detail header | RunDialog opens |
| 2 | Select environment; for suites and regressions, adjust test subset if desired | Selection validated |
| 3 | Click Run in dialog | Tracked Execution created via POST /executions |
| 4 | - | Navigate to Execution detail view (/executions/{id}) for a suite or a regression, or to the Workbench for a test |

**Single Entity Runs**: Row-action runs and detail-page Run buttons execute a single entity (test, suite, or regression). Multi-entity bulk runs from list pages are not part of this design.

**RunDialog Variants**: A shared modal component used by all entity types. It is also the Workbench's Environment window. The dialog always presents environment selection with the one shared list (REQ-5.2.1.28 One Environment list in every picker), with the same Recent list and the same Manage Environments row (REQ-5.2.1.42) for every entity type and for Re-run. A window that starts nothing, opened from the Workbench's toolbar button, has no footer and closes on a click on an Environment. For suites and regressions, the dialog additionally presents a test-subset panel:

| Entity | Subset Panel |
|--------|--------------|
| Test | Not shown - tests are atomic |
| Suite | Flat list of the suite's tests with per-test checkboxes and a Select-All control. Default: all selected |
| Regression | Suites rendered as collapsible groups, each containing its tests. Selection is per-(suite, test) pair so the same test appearing in multiple suites of the regression can be independently included or excluded per context. Default: all selected |

**REQ-5.2.1.28** Why Run is off

**Reason Strip** (LISTRUN-15): While Run cannot start, the dialog says why from the moment it opens, in one strip at the bottom left, and Run is off while a reason holds. One strip shows at a time, the first of this order that holds:

| Order | Holds | Look | Text | Run |
|-------|-------|------|------|-----|
| 1 | Another run is in progress | Red | `Another run is in progress.` | Off |
| 2 | No Environment and no Test picked | Amber | `Select an Environment and at least one Test.` | Off |
| 3 | No Environment picked | Amber | `Select an Environment.` | Off |
| 4 | No Test picked, for a suite or a regression | Amber | `Select at least one Test.` | Off |
| 5 | A pressed Run was refused for another reason | Red | The server's text | On |

The first reason comes and goes by itself while the dialog is open ([One run at a time](04-watch-a-run.md#one-run-at-a-time)). Every dialog that starts a run has the strip, the Workbench's Run and Debug window, the script editors and Re-run included. Text is `text-sm` on a 10 percent tint of its own color, `--color-warning` for amber and `--color-destructive` for red, with 16 pixels to Cancel. A text too long for the row ends in an ellipsis and shows whole on hover; below 640 pixels of browser width the strip stands under the buttons. Amber is announced politely as a status, red as an alert; the strip takes no focus.

> LISTRUN-1 through LISTRUN-17, ENV-1 through ENV-18, RUN-4

This dialog is also the Workbench's Environment window.

| Entity | Dialog Size | Test Selection |
|--------|-------------|----------------|
| Test | 400px wide, 360 to 624px high after its list | None (single test) |
| Workbench toolbar button | 400px wide, 360 to 566px high after its list | None (starts nothing) |
| Suite | 960x680 | Flat checkbox list |
| Regression | 960x680 | Grouped by suite (collapsible) |

| Element | Component | Customization |
|---------|-----------|---------------|
| Container | `dialog` | The shared blocking window, max 90% viewport, not resizable |
| Columns | `resizable` | Suite and Regression: Environment 280px at first, at least 200px; Tests at least 320px |
| Header | dialog built-in | "Run {Entity}", in the Workbench also `Select Environment` and `Debug Test`; entity name subtitle |
| Test selection | Shared search input, `checkbox`, `collapsible`, `scroll-area` | Search box with search icon and clear button, hidden picks line, Select All ("Select all shown" during a search) + counter, suite groups (REQ-5.2.1.37 Run Dialog Test Selection Search in [Choose which Tests run](#choose-which-tests-run)) |
| Environment | Shared search input, `button` rows, `scroll-area` | Search box and one scrolling list: the chosen Environment, Recent (the last 5, shared by every Environment window, REQ-5.2.1.28), Others; `--color-primary` highlight |
| Manage Environments | `button` | Gear icon, at the foot of the environment pane, outside the scrolling list (LISTRUN-13) |
| Footer | dialog built-in | Cancel and Run or Debug, disabled with no Environment or no tests; the reason strip left of Cancel (LISTRUN-15); no footer in the window of the toolbar button |

**Execution Request**: When the user confirms the run, the system submits a tracked execution request:

| Parameter | Source | Purpose |
|-----------|--------|---------|
| Entity type | "test", "suite", or "regression" | Determines execution scope |
| Entity ID | Target row's or detail page's entity ID | Target entity to execute |
| Environment ID | RunDialog selector (required) | Runtime context for profile resolution |
| Selected tests | Subset panel state (suites and regressions only) | Test IDs (suite) or `(suite_id, test_id)` pairs (regression) to run; omitted for tests; absent for a run of the full entity |

| Entry Point | When Used |
|-------------|-----------|
| **Regressions nav → select Regression → Run** | Browsing available regressions |

```mermaid
flowchart TD
    subgraph Entry["Entry Points"]
        B1[Regressions nav] --> B2[Select Regression]
    end

    B2 --> D[Regression Detail]

    D --> F[Review linked Suites]
    F --> I[Click ▶ Run: the Run dialog opens]
    I --> M[Choose environment]
    M --> G{Customize run?}

    G -->|No| H[Click Run in the dialog]
    G -->|Yes| J[Search suites or tests]
    J --> K[Select/deselect Suites or tests]
    K --> H

    H --> O{Pre-flight checks}
    O -->|Pass| P[Execution starts]
    O -->|Fail: blocking| Q[Show blockers]
    Q --> R[Fix issues]
    R --> H

    P --> S[Redirect to Execution view]

    subgraph Monitor["Execution Monitoring"]
        S --> T[Live progress dashboard]
        T --> U[Suite progress bars]
        U --> V[Test status stream]
        V --> W{Test fails?}
        W -->|Yes| X[Failure highlighted]
        X --> Y{User action?}
        Y -->|Investigate| Z[Open failed Test detail]
        Y -->|Continue watching| T
        W -->|No| AA{All complete?}
        AA -->|No| T
        AA -->|Yes| AB[Execution complete]
    end

    AB --> AC{Pass rate?}
    AC -->|100%| AD[Success: All passed]
    AC -->|< 100%| AE[Complete with failures]

    Z --> AF[Inspect Failure flow begins]

    style AD fill:#22c55e,color:#fff
    style AE fill:#f59e0b,color:#fff
    style AF fill:#3b82f6,color:#fff
```

| Decision | Trigger | Options |
|----------|---------|---------|
| **Customize run?** | User wants a subset | Search suites or tests, select Suites or tests |
| **Choose environment** | Every run: Run stays disabled until an environment is chosen, and the reason strip says so | Select from environment list |
| **Pre-flight blockers** | Invalid config | Fix and retry |
| **Investigate failure?** | Test fails during execution | Inspect Failure or continue monitoring |
:::

## When something that you picked was deleted

::: basics
Somebody can delete an environment or a Test while your window is open. When you then click 'Run', WAVE starts nothing and tells you what is gone. Click 'Select New' to pick again.

::: details
The window `No Longer Available` names everything that is gone at once, such as `Environment "QA" and 3 Tests were deleted.` When more than one Test is gone, a list shows their names. For a Regression, they stand under their Suites. The window has two buttons:

| Button | What it does |
|---|---|
| 'Cancel' | Closes this window and the run window. |
| 'Select New' | Takes you back to the run window. The deleted items are gone from it, and your other choices are still there. |

WAVE never runs the Tests that are left without asking you. It also deletes no [files of the last run](../11-results/03-artifacts.md#see-the-files-of-a-run-in-the-workbench) before you have seen this window.

Three cases look a little different:

- **The Suite, the Regression or the Test that you want to run is itself deleted**: The window says only that, and has one button back to the list, such as 'Back to Suites'. With 'Re-run' of a deleted Suite or Regression, the window opens at once.
- **A Test or a Suite still exists, but somebody took it out**: The line says so, such as `Test "Sign in" is no longer in Suite "Smoke".`
- **You start in the Workbench**: Only the environment can be missing here. 'Select New' opens the window with the environments. When the open Test itself was deleted, you see [another window](../05-workbench/01-open-a-test.md#when-the-test-was-deleted).

::: design
**REQ-5.2.1.28**

A picked Environment, Test or Suite can be deleted elsewhere while a Run dialog is open. Pressing Run then starts nothing and opens a warning window that names everything that is gone at once (LISTRUN-18). It holds for every way to start a run: the dialogs of Tests, Suites and Regressions, Re-run, and every start in the Workbench, a Function opened on its own included.

**The Window**: It stands over the Run dialog, with an amber triangle in a tinted circle, the title, one line, the list and the buttons.

| Part | Content |
|------|---------|
| Title | `No Longer Available` |
| Line | `Environment "x" was deleted.`; `Test "x" was deleted.`; `<N> Tests were deleted.`; `Environment "x" and Test "y" were deleted.`; `Environment "x" and <N> Tests were deleted.` |
| List | Only when more than one Test is gone, so nothing is said twice. Suite: plain bullets. Regression: the tests under the icon and name of each suite. At most 256 pixels high, then it scrolls; a long name ends in an ellipsis and shows whole on hover |
| `Cancel` | Closes the window and the Run dialog |
| `Select New` | Back to the Run dialog without the deleted items, every other pick kept; the reason strip says what is still missing |

`<N>` counts different tests: one picked in two suites counts once and is listed under each. No button runs the tests that are left. The window is an alert dialog: Select New, or the one button, has the focus at opening, the list can be reached with Tab and scrolled, and Escape and a click outside do nothing.

**The Started Thing Is Gone** (LISTRUN-19): When the regression, suite or test the run was started from was deleted, the window shows only that, with one button that closes the window and the dialog and opens the list:

| Line | Button |
|------|--------|
| `Regression "x" was deleted.` | `Back to Regressions` |
| `Suite "x" was deleted.` | `Back to Suites` |
| `Test "x" was deleted.` | `Back to Tests` |

Re-run of a deleted suite or regression shows this window alone, at once on the click, with the name stored with the run.

**Taken Out, Not Deleted** (LISTRUN-20): A test or suite that still exists and only left its suite or regression is never called deleted. The window, the list and the buttons are the same, with one sentence for what was deleted, then one for what was taken out:

| Case | Line |
|------|------|
| A picked suite of a regression was deleted | `Suite "x" was deleted.`; `<N> Suites were deleted.`, with the list naming the suites |
| Tests taken out | `Test "x" is no longer in Suite "y".`; `<N> Tests are no longer in their Suites.` |
| Suites taken out | `Suite "x" is no longer in this Regression.`; `<N> Suites are no longer in this Regression.` |
| Mixed | For example `Environment "x" was deleted. 3 Tests are no longer in their Suites.` |

**Before Any File Question**: The warning comes before the Reset and file windows (RESET-1, RESET-5), so a person loses no file to a run that cannot start. From a list, a detail page and Re-run, the server is asked whether the start would be refused when the file window would open, before that window. In the Workbench the Environment list is read before a Reset or file window opens. A start that is refused all the same answers with everything that is gone, and leads to the same window.

**In the Workbench**: Only the Environment can be missing. Cancel closes the window and Select New opens the Environment window; after either, the deleted Environment is no longer chosen. The open test itself deleted has its own window (REQ-5.2.1.22 in [Open a Test](../05-workbench/01-open-a-test.md#when-the-test-was-deleted)).
:::

## Choose which Tests run

::: basics
At first, all Tests are picked. Clear the checkbox of each Test that you want to leave out. In a Regression, you can leave out a whole Suite.

::: details
The window of a Suite shows one list of its Tests. The window of a Regression shows its Suites as groups that you can open and close, with the Tests of each Suite inside. The checkbox of a Suite picks or clears all its Tests.

'Select All' picks or clears every Test. The counter above the list shows how many Tests are picked, such as `5/8 tests in 2 suites` for a Regression.

A Test can be in more than one Suite of a Regression. It then runs once for each Suite where you pick it, and you can pick it in one Suite and leave it out in another. While such a Test is picked in two or more Suites, it has a badge. Point at the badge to see the names of the Suites. The page of the run shows the badge too.

Type in the search box to find a Test in a long list:

- In a Regression, the search looks at the names of Suites and Tests. A Suite whose name matches shows with all its Tests. Any other Suite shows only its Tests that match. A Suite with no match does not show.
- In a Suite, the search looks at the names of Tests.
- The search changes only what you see. A picked Test that the search hides is still picked, and it runs.
- A line under the search box tells how many picked Tests are hidden, such as `2 selected tests are hidden by the search`.
- During a search, 'Select All' becomes 'Select all shown'. It picks or clears only the Tests that you see.
- The counter does not change with a search. It always counts every Test.

::: design
**Regression Duplicate-Test Badge**: Within a regression Run dialog, a test identifier that appears in 2+ suites of the regression is rendered with a duplicate badge. Hovering the badge opens a popover listing the suites of the regression that reference the test, helping the user understand why the same test will run multiple times within a single execution if they leave all instances selected. The same badge appears in the regression Execution Detail tests list for consistency.

**REQ-5.2.1.37** Run Dialog Test Selection Search

The test-subset panel of the suite and regression Run dialogs has a search box above the list: "Search suites or tests…" in the regression dialog, "Search tests…" in the suite dialog. The search narrows what the list shows and never changes what is picked.

| Rule | Behavior |
|------|----------|
| What matches | In the regression dialog, suite names and test names; in the suite dialog, test names |
| A suite whose name matches | Shows with all of its tests |
| Any other suite | Shows only its tests whose names match; a suite with no match is not shown |
| Picks | Stay through a search: a picked test that the search hides is still picked and still runs |
| Hidden picks line | A muted line under the search box counts the picked tests the search hides: "1 selected test is hidden by the search" or "&lt;n&gt; selected tests are hidden by the search"; it shows only while a search hides at least one picked test and is a polite live region |
| Select All row | Reads "Select All" with no search and acts on every test; during a search it reads "Select all shown" and picks or clears only the tests shown |
| Header and counter | Unchanged by a search: the counter ("&lt;picked&gt;/&lt;total&gt; tests in &lt;n&gt; suites" for a regression) always counts every test of the entity |

Focus order in the panel is the search box, the hidden picks line, the Select All row, then the list. A search that matches nothing shows no tests, as every other search does.
:::

## The order of the Tests

::: basics
WAVE runs one Test at a time, in the order of the Suite. A Regression runs its Suites in its own order. No Test gets a value from the Test before it.

::: details
The Tests of a Suite run in the order that the Suite gives them, one at a time. The Suites of a Regression run in the order of the Regression. A Suite with no picked Tests does not run.

Each Test starts fresh. It gets the [variables](../06-variables/index.md) of the system, of the Suite and, in a Regression, of the Regression. A value that one Test makes during the run does not reach the next Test. When one Test needs something from an earlier one, keep it outside the run, such as in an external system.

::: design
**Sequential Execution Semantics**: Running a suite executes every non-excluded test of that suite in the Suite's declared order, one test at a time. Running a regression executes every non-excluded suite of that regression in the Regression's declared order; each suite follows the same test-by-test ordering rule. A suite with zero selected tests in a regression is fully `excluded` and contributes no execution cost.

Each test starts with a fresh variable scope composed of system, suite, and (when applicable) regression variables resolved at runtime. Runtime values produced by an earlier test in the run do NOT propagate to later tests; dependencies between tests must be expressed through persisted state (environment, profile, external systems), not through in-memory variable flow.

Progressive per-test transitions are delivered via the same live-update path that drives the Execution Detail view (see "Live Updates" in [Past runs](../11-results/01-past-runs.md)). The RunDialog and websocket subscription are not modified by the sequential semantics.
:::

## When a Test fails or the run stops

::: basics
When a Test fails, the next Tests still run. At the end, the whole run counts as failed. When you stop the run, the Tests that did not start are skipped.

::: details
| What happens | What WAVE does next | Status |
|---|---|---|
| A Test passes | Runs the next Test. | The Test is passed. |
| A Test fails | Runs the next Test. | The Test is failed. At the end, the whole run is failed too. |
| You stop the run | Stops the Test that runs now and skips the Tests that did not start. | That Test and the whole run are stopped. |
| A [Halt](../../blocks/02-controls/10-halt.md) ends the Test | Runs the next Test. | The Test takes the status of the Halt: passed, failed or skipped. |
| A Halt ends the Suite | Skips the rest of the Suite. In a Regression, the next Suite still runs. | The run of a Suite takes the status of the Halt. |
| A Halt ends the Regression | Skips the rest of the Suite and every Suite after it. | The run of the Regression takes the status of the Halt. |

Two statuses are for Tests that did not run to their end:

- **Skipped**: The Test was part of the run, but a Halt or a stop passed over it.
- **Excluded**: You left the Test out when you started the run. It has no duration, no logs and no variables.

::: design
| Event | Timeline Effect | Parent Rollup |
|-------|-----------------|---------------|
| Test passes | Entry status `passed`, duration recorded | Continues with the next entry |
| Test fails (regular failure) | Entry status `failed`, duration recorded | Continues with the next entry; parent rollup ultimately `failed` if any entry failed |
| User Stop | In-flight entry status `stopped`; remaining not-yet-started entries become `skipped` | Parent rollup `stopped` |
| Halt, scope=test | Entry status mirrors the halt's status (`passed`, `failed`, or `skipped`) | Continues with the next entry |
| Halt, scope=suite | Current entry status mirrors the halt's status; remaining tests in the current suite become `skipped` | Suite rollup equals the halt's status; if inside a regression, the next suite still runs |
| Halt, scope=regression | Current entry status mirrors the halt's status; remaining tests in the current suite AND every remaining suite's tests become `skipped` | Regression rollup equals the halt's status |

**Subset and Excluded Status**: When a subset is supplied, only the listed tests run. Every other test declared by the entity is recorded in the execution timeline with status `excluded` (zero duration, no logs, no variable capture). `excluded` is distinct from `skipped`: `excluded` means the user chose not to include the test at dispatch time; `skipped` means the test was eligible to run but was bypassed mid-run (by a halt with scope=suite or scope=regression fanning out to the remaining entries at that scope, by a user Stop fanning out to remaining not-yet-started entries, or by a halt with scope=test and status=skipped applied to a single test). The execution's shape still reflects the entity's full definition; the runtime cost is confined to the selected tests. The Executions list filters out both `excluded` and `skipped` entries by default, and the Execution Detail tests list only the `excluded` ones; the Status filter offers both values as independent toggles so the user can surface either class on demand.

| Error | User Sees | Recovery Path |
|-------|-----------|---------------|
| **Timeout** (test hung) | Test marked timeout, execution continues | Investigate hung test separately |
:::

## Watch the run and read the result

::: basics
WAVE opens the page of the run when it starts. There you see each Test change its status while the run goes on. When the run is done, open a failed Test to find out why it failed.

::: details
The page of the run shows its progress, its logs and its results. The status of each Test changes as the run reaches it. When a Test fails, the run goes on. Click the eye icon in the row of the failed Test to look at it at once, or keep watching the run.

You cannot change anything in a run. To change what runs, go back to the Suite or the Regression, change it there, and start a new run.

These pages tell more:

- [Past runs](../11-results/01-past-runs.md): what the page of a run shows, its buttons, and how to find out why a Test failed.
- [Watch a run](04-watch-a-run.md): how to follow the run on the canvas.
- [Reports](../11-results/02-reports.md): the results of the run in one document, which you can export and share.
- [Dashboard](../10-organize-tests/04-dashboard.md): the status of the latest runs, for a quick look.

::: design
**Post-Run Navigation**: After starting the execution of a suite or a regression, the user is navigated to the Execution detail view (/executions/{id}), and after starting the execution of a test to the Workbench, where they can observe progress, logs, and results in real-time.

| Outcome | Indicator | Next Action Available |
|---------|-----------|----------------------|
| **All tests passed** | Green checkmark, "26/26 passed" | View report, export results |
| **Partial failure** | Amber warning, "24/26 passed, 2 failed" | Investigate failures, rerun failed only |
| **Execution error** | Red alert, execution halted | View error, fix config, retry |

Edward doesn't need the canvas or debug tools. His flow is simpler:

```mermaid
flowchart LR
    A[Dashboard] --> B[See regression status]
    B --> C{Status?}
    C -->|Running| D[Watch progress bar]
    C -->|Complete| E[View summary]
    E --> F[Export report]
    F --> G[Share with stakeholders]
```
:::

## Run it again

::: basics
Click 'Re-run' on the page of a run that is done. The window opens with the same environment and the same Tests. Change them if you want, and click 'Run'.

::: details
'Re-run' opens the window with the environment and the Tests of that run already picked. When that environment was deleted since, none is picked. You can change both before you click 'Run'. For example, clear all Tests and pick only the ones that failed the last time.

WAVE makes a new run and opens its page. The old run stays as it is. When the Suite or the Regression was deleted, WAVE [says so](#when-something-that-you-picked-was-deleted) and starts nothing.

::: design
**Re-run Pre-population**: The Re-run action on the Execution Detail toolbar opens the same RunDialog pre-populated with the original environment and the original selected subset. An original environment that no longer exists is not picked. The user can customize any field (environment, which tests to include) before confirming. Confirming creates a new tracked execution and navigates to its detail view.
:::

::: design
## Design decisions

| ID | Decision |
|----|----------|
| LISTRUN-1 | Modal with overlay #00000080 |
| LISTRUN-2 | Centered: 400px wide for a Test, 960 by 680px for Suites and Regressions, 90% of a smaller screen; the shared blocking window, with no resizing and no resize corner |
| LISTRUN-3 | Header: "Run Regression" + ×, subtitle = entity name |
| LISTRUN-4 | The shared Environment list, the same in every Environment window |
| LISTRUN-5 | Search box as ENV-4 |
| LISTRUN-6 | Recent as ENV-5 |
| LISTRUN-7 | Selected row as ENV-7 |
| LISTRUN-8 | Others as ENV-10 and ENV-11 |
| LISTRUN-10 | Footer divider |
| LISTRUN-11 | Cancel + Run, right-aligned, with the reason strip at the bottom left while Run cannot start (LISTRUN-15). In the Workbench, Cancel and Run or Debug when the window starts something; opened from the toolbar button, it has no footer |
| LISTRUN-12 | Same pattern for Tests/Suites/Regressions and the Workbench |
| LISTRUN-13 | `Manage Environments` row (ENV-17) at the foot of the environment pane, outside the scrolling list, in every Run dialog and in Re-run |
| LISTRUN-14 | Recent shows in every Run dialog and in Re-run: the same last 5 Environments as in the Workbench (ENV-18) |
| LISTRUN-15 | A run started while another run of the same user is in progress is refused and nothing is created. Every Run dialog says at once why Run cannot start, in one strip on the row of the buttons, left of Cancel, and Run is off while a reason holds: `Another run is in progress.` in red, then, in amber, `Select an Environment and at least one Test.`, `Select an Environment.` or `Select at least one Test.` The first that holds shows, cut with an ellipsis when it does not fit and whole on hover, with no toast, and goes by itself when it no longer holds. A start refused for any other reason shows the server's text in the same strip in red, with Run on; it goes at the next press of Run, at a change of the choices and when the dialog closes. A start in the Workbench with no dialog shows the toast `Run not started` / `Another run is in progress.` |
| LISTRUN-16 | Suites and Regressions: the Environment column is 280px wide at first and at least 200px, the Tests column at least 320px; each list scrolls on its own, up and down and sideways, and a long name is not cut |
| LISTRUN-17 | The line between the two columns is dragged, or moved with the arrow keys, to resize them; its name is `Resize Environment column`. The width is kept for the browser session |
| LISTRUN-18 | Run pressed with a deleted Environment, deleted Tests or both opens the window `No Longer Available` over the Run dialog: an amber triangle, one line that says what was deleted, the Tests by Suite when more than one is gone, `Cancel`, which closes both windows, and `Select New`, which goes back without the deleted items. No button runs the Tests that are left |
| LISTRUN-19 | When the Regression, Suite or Test the run was started from was deleted, the window shows only that, with the one button `Back to Regressions`, `Back to Suites` or `Back to Tests` |
| LISTRUN-20 | A Test or a Suite that was only taken out of its Suite or Regression is said to be `no longer in` it, never deleted |

**Reset and File Windows**

| ID | Decision |
|----|----------|
| RESET-1 | One window, `Reset Session?`, serves the Reset button, Reset in the canvas menu, and a toolbar Run or Debug with Reset State on Run on, their Scope and All choices included; right-click and editor runs never open it |
| RESET-2 | Its choices: Run State ticked and locked; Console Logs, Variable Values and Files ticked at first; Input Values not ticked, and only for a Function opened on its own. Files shows only when there are files. What is not ticked is kept for the next run |
| RESET-3 | Before a run it has the box `Don't ask again until this Test is closed` (`this Function` for a Function) under a divider, and the button `Reset and Run` or `Reset and Debug`; the box keeps the choices made. The Reset button always asks |
| RESET-4 | With nothing to reset, on the first run and on a run after a reset, the run starts at once with no window |
| RESET-5 | `Delete the Last Run's Files?` opens before a run that would delete files with Reset State on Run off, and before a run a person starts outside the Workbench whatever the option says. Two rows: `artifact://` with a trash icon and the count in amber, `testdata://` with a green check and `Remains intact` |
| RESET-6 | It has a `Don't ask again` box of its own, kept apart from the Reset window's, and the red button `Run` or `Debug` |
| RESET-7 | With no files the run starts at once; a run an assistant starts goes on without asking |
| RESET-8 | Reset is on while the canvas or the Console holds run state and no run is going there. In a tab that only watches, the window has the rows Run State, locked on, and Console Logs only, with no `Don't ask again` box, and Reset clears that tab alone: the holder's session, files and values stay |

**Close and Switch Windows**

| ID | Decision |
|----|----------|
| CLOSE-1 | A Test and a Function opened on its own close with the same window and rules; the texts name what is open in quotes and never address the reader |
| CLOSE-2 | Nothing changed and no finished run: closes at once, a Function in edit mode too. Changes in an open settings window count as changes |
| CLOSE-3 | With changes: `Cancel`, `Discard and Stay`, `Discard and Close` (red) and `Save and Close`, for a Function `Publish and Close`, which opens the publish window first; Cancel there returns to the Function. With a finished run only: `Cancel`, `Reset and Close` |
| CLOSE-4 | When files go, the window shows the two file rows of RESET-5 |
| CLOSE-5 | Opening another Test or Function, or New Test, asks with the switch window under the same rules; a Function gets `Publish & Open New` or `Publish & Create Test` where a Test has `Save & Open New` or `Save & Create Test` |
:::
