# Reports

::: basics
A report shows the result of one run on one page: what passed, what failed, how long it took and what the logs say. Read it in WAVE, or export it for a person who does not use WAVE.

::: details
A report shows one finished run of a Test, a Suite or a Regression. The header has the name of the run, its type and its status. Below it, you scroll through four parts: the summary, the timeline, the errors and the logs.

A report comes in two forms, and both show the same data:

- **In WAVE**: a page that you open from the run or from the list of reports.
- **As an HTML file**: one file that opens in a browser without WAVE.

::: design
The Report Viewer is the in-app presentation of a generated execution report. It natively renders the canonical JSON report model (see [Files and reports API](../../architecture/07-rest-api/04-files-and-reports.md)) as a document-style page: a detail header over stacked Summary, Timeline, Errors, and Logs sections in a single scroll. The viewer and the exportable HTML report are two renderings of the same canonical model; the viewer follows the application design system while the HTML document is self-contained for sharing outside WAVE.

**Route**: `/reports/{execution_id}`. The viewer is keyed by execution; the JSON report of that execution is resolved server-side. The reports list lives at `/reports` and is reached from the sidebar RESULTS section.

**Viewer Layout** (decisions RVIEW-1 through RVIEW-9):

| Section | Content |
|---------|---------|
| Header | Back to the reports list, report icon, execution name, entity-type chip, status dot+label; right-aligned actions: Download JSON, Export HTML |
| Summary | "Report generated" timestamp aside; 3x2 metadata grid (Environment / Triggered By / Started, Duration / Execution ID / Ended); count cards - suite/regression count tests (Tests, Passed, Failed, Skipped, Stopped, Excluded, Pending), test executions count blocks (Total, Passed, Failed, Warning, Skipped, Stopped) |
| Timeline | A table with one row per test run (suite/regression) or per block (test) - order number, name, status, started, duration - and a collapsible Timeline Chart under it: per row, the order number, a time-positioned status-colored bar on a shared axis labeled with the domain start/end timestamps, and a right-aligned duration. Nested block paths render their container prefix muted. Suite/regression row names link to the run's Historical Test Canvas |
| Errors | One bordered card per failure: level badge (ERROR/FATAL), scope path, right-aligned timestamp, message in error color. Executions without failures show a success-tinted "No errors recorded" state |
| Logs | The merged chronological log stream in console visual vocabulary (time, level, source, message; per-level colors; FATAL row tint) with a level-threshold dropdown and a live visible-entry count |

The canonical report model carries execution identity and outcome, a summary, a timeline, error details, and the merged log history. Every output format presents the same model.
:::

![The top of a report: the name of the Test, its result, the environment, the times and the count of Blocks by result](https://waveapp.dev/media/report-clip-poster.webp)

## Open a report

::: basics
Open a finished run and click 'Report'. WAVE makes the report the first time, and then keeps it.

::: details
| Where you are | What to click |
|---|---|
| The page of a run of a Suite or a Regression | 'Report', between 'Re-run' and 'Export'. It does not work while the run goes on. The page of a Test that runs has the button only after the end. |
| The canvas of a past run of a Test | 'Report', at the top. |
| 'Reports' in the sidebar | The button at the end of the row. |

WAVE makes the report the first time that you open it. While you wait, a card shows the progress. It counts the runs of Tests that WAVE has read, such as `3 of 8 runs processed`.

After that, WAVE opens the same report each time and never makes it again. To get a new one, delete the report in [Artifacts](03-artifacts.md#delete-artifacts), then open it again.

::: design
**Format Roles**: JSON is the primary format: opening the viewer for an execution without a JSON report generates it on demand, with determinate progress for suite and regression executions. HTML is produced only by the viewer's Export HTML action. Both formats are one-time per execution - when the artifact exists it is returned, never regenerated, and no regenerate affordance exists anywhere in the UI (regeneration is the artifact-deletion flow described in [Files and reports API](../../architecture/07-rest-api/04-files-and-reports.md)).

**Entry Points** (RVIEW-13):

| Surface | Affordance |
|---------|-----------|
| Reports list row | View / Generate action opens `/reports/{execution_id}` |
| Suite / regression Execution Detail header | Report button between Re-run and Export; disabled while the execution is running |
| Execution page of a Test | Report button between Re-run and Export once the run ended; no button while it runs |
| Test execution Historical Canvas action bar | Report button before Open in Workbench |
:::

## Find a report

::: basics
'Reports' in the sidebar lists every finished run and says which ones have a report. Filter the list to follow how a Test or a Regression does over time.

::: details
The list has one row for each run that is over. A run that still goes on is not in it.

| Column | What it shows |
|---|---|
| Name | The name of the run. |
| Type | Test, Suite or Regression. |
| Status | How the run ended. |
| Finished | When the run ended. |
| Duration | How long the run took. |
| Report | When WAVE made the report, and its size. 'Not generated' means that there is no report yet. |
| Actions | An eye opens the report. A file with a plus sign makes the report and opens it. |

You can search the list and filter it by status, type, user and date. The status filter offers 'Passed', 'Failed', 'Stopped' and 'Skipped', because a run that ended as skipped has a report too. You can also choose which columns show. The list comes in pages.

To see how one Test, Suite or Regression does over time, search for its name and filter by date. Then compare the status and the duration of its runs, and open the report of a run that looks different.

::: design
**Reports List** (RVIEW-11, RVIEW-12): execution-centric - one row per execution not currently running or paused, presented with the standard list-page chrome (search, status / type / user / date filters, column visibility, pagination). The Status filter offers Passed, Failed, Stopped and Skipped: a run that ended skipped has a report. Columns: Name, Type, Status, Finished, Duration, Report (generated time and size, or "Not generated"), Actions. The row action opens the viewer: View when the JSON report exists, Generate when it does not; the viewer owns generation in both cases.

**Valerie** (primary), **Edward** (reporting)

"See execution history so I can track patterns and spot anomalies"

```mermaid
flowchart TD
    A[Reports nav] --> B[Reports list]
    B --> C[Filter by date/type]
    C --> D[Select report]

    D --> E[Report Detail]

    subgraph Analysis["Analysis Views"]
        E --> F{View type?}

        F -->|Summary| G[Test counts, duration]
        F -->|Drill-down| J[Timeline: Test row → its canvas]
    end

    G --> K{Action?}
    J --> K

    K -->|Share| M[Export HTML]
    K -->|Investigate failure| N[Inspect Failure]

    style M fill:#22c55e,color:#fff
    style N fill:#3b82f6,color:#fff
```
:::

## Read the summary

::: basics
The summary says when the run started and ended, how long it took, and how many Tests passed or failed. The report of a single Test counts its Blocks instead.

::: details
The summary shows the environment, the value of 'Triggered By', when the run started and ended, how long it took, and the Execution ID. In WAVE, it also shows when the report was made.

To know how the run went, look at the status in the header and at the cards 'Passed' and 'Failed'. The cards count the results:

| Report of | What the cards count | Cards |
|---|---|---|
| A Suite or a Regression | Tests | Tests, Passed, Failed, Skipped, Stopped, Excluded, Pending |
| A Test | Blocks | Total, Passed, Failed, Warning, Skipped, Stopped |

For a Suite or a Regression, the counts match the page of the run. 'Pending' counts the Tests that never got to run.

For a Test, these rules hold:

- Each Block that ran is on exactly one card, and 'Total' is their sum.
- A Block that the run never reached is on no card.
- A Block that still ran when the run was cut off counts as 'Stopped'.

::: design
**REQ-3.7.2.2** Pass/fail summary

The summary section presents the execution's overall status and duration together with per-test outcome counts: total, passed, failed, skipped, stopped, excluded, and pending. Counts aggregate the execution's runs, matching the counts shown by the execution detail surface.

For test executions and workbench session runs the summary counts steps instead of runs: a total followed by the outcomes in severity order - passed, failed, warning, skipped, stopped. Every step that ran falls under exactly one outcome, and the total is their sum, so the total, the outcome counts and the step list are three views of one set of steps and can never disagree. Steps the run never reached are counted nowhere, consistent with their absence from the step list; they survive only in the machine-readable model. A step still marked as in flight when the report is written counts as stopped, matching how the engine settles a step interrupted by a stop or a timeout.

| Question | Where to Find Answer |
|----------|---------------------|
| "What's the overall health?" | Summary card: counts of passed and failed tests |
| "How long did the regression take?" | Duration in the Summary card |
:::

## Read the timeline

::: basics
The timeline shows when each Test or Block ran and for how long. Its chart has a bar for each one, so you see what was slow and what ran at the same time.

::: details
The timeline is a table with a chart under it. Each row of the table has a number, a name, a status, a start time and a duration. The report of a Suite or a Regression has a row for each Test that started, in that order. The report of a Test has a row for each Block.

The 'Timeline Chart' has a bar for each row of the table, with the same number and duration. The color of the bar shows the status. Over the bars, you see the time when the first one started and the time when the last one ended. Point at a bar to see its name. Click the title of the chart to close or open it.

In WAVE, the name of a Test in the table is a link to the canvas of that run. In the HTML file of a Regression, the rows and the chart are grouped by Suite. Each Suite has its own time axis there.

Some Blocks show in their own way:

| Block | How it shows |
|---|---|
| A Block that repeats in a loop | One row. The bar goes from its first start to its last end. The logs show each pass of the loop. |
| Blocks in the branches of a [Parallel](../../blocks/02-controls/07-parallel.md) | Bars that overlap. |
| A Block inside a Function or a control | Its path, such as `Parent / Child`. |
| A Block that was skipped or disabled | A row, because the report also says what was not checked. |
| A Block that ended with a warning | Its status and its bar are amber. |
| A Block that the run never reached | No row. Only the JSON file lists it. |

::: design
**REQ-3.7.2.3** Execution timeline

The timeline presents when each unit of work ran, as an ordered table plus a collapsible full-width chart of time-positioned bars referenced by order number. For suite executions the rows are test runs in dispatch order with status, start, and duration. For regression executions the generated document groups the rows per suite, and its chart carries one sub-section per suite with its own time axis; the in-app viewer shows all rows in one table and one chart with a shared time axis. For test executions and workbench session runs the rows are blocks, with names resolved from the workflow snapshot and nested blocks carrying their container path. Timeline granularity is structural: one row per workflow node regardless of runtime repetition - a looping block's bar spans its first start to its last end across all iterations, and parallel branches appear as overlapping bars. Iteration-level detail belongs to the log content, not the timeline.

A test timeline lists only the blocks the run recorded an outcome for. Deliberately skipped and disabled blocks are recorded outcomes and stay listed, because the report is the record of what was and was not checked. Blocks the run never reached carry no outcome, are not listed, and are counted nowhere in the summary. Row numbering is contiguous over the rows on show, and the chart presents exactly the rows the table presents. The canonical model keeps a row for every block of the workflow whether or not the run reached it, so machine consumers retain the full record - the omission is a presentation rule, applied identically by the generated document and the in-app viewer.
:::

## Find the errors

::: basics
Each failure has its own card. The card says where and when it happened, and what the message was.

::: details
A card shows:

- The level, `ERROR` or `FATAL`.
- The place, such as the Test and the Block. For a Regression, the HTML file names the Suite too.
- The time and the message.

The card holds no other lines of the log. To see what came before a failure, look for its time in the logs on the same page.

A run with no failure shows 'No errors recorded'. The HTML file says 'No errors'.

::: design
**REQ-3.7.2.4** Error details with context

Each failure surfaces as an error entry carrying its context: the failing scope path (suite, test, and block as applicable to the entity type), the error severity, the failure timestamp, and the error message. The full surrounding narrative lives in the merged log section of the same document; error entries do not duplicate log content. Executions without failures present an explicit no-errors state.
:::

## Read the logs

::: basics
The logs hold the lines of the whole run, in the order that they happened. Pick a level to hide the lines that matter less.

::: details
The report joins the lines of the whole run into one list, in time order. You find these lines in it:

- Lines from WAVE itself, with the source `SYSTEM`. In a Suite or a Regression, they say when each part started and finished.
- Lines from the Blocks of each Test.
- Your own lines, from a [Log](../../blocks/06-system/04-log.md) Block.

A run writes only the lines at its log level and above, so the report has no other lines. The level is 'Run Log Level' in [Settings](../14-settings/index.md#log-levels), and `INFO` is the default. The errors and the times in the report are complete at any level.

Each line has a time, a level, a source and a message, in the same colors as in the [Console](../09-run-and-debug/07-console.md).

Pick a level to see the lines at that level and above. The order is DEBUG, INFO, WARN, ERROR, FATAL. The report in WAVE starts at INFO and shows a count, such as `40 of 65 entries`. The level that you pick counts only on this page and does not change the Console.

With 'Columns', you hide or show the time, the level and the source. The message always shows. In WAVE, your browser keeps this choice for all reports.

The HTML file has the same controls, and they work without WAVE. It starts at DEBUG, so you see all lines at first.

A report never cuts a message. When WAVE cut a very long message during the run, the text of the message says so.

::: design
**REQ-3.7.2.5** Custom logging from tests/blocks

Log entries emitted by test authors through the logging plugin and block-level loggers appear in report content with their original timestamp, level, source attribution, and block context, exactly as captured in the execution record.

**REQ-3.7.2.6** Log levels DEBUG/INFO/WARN/ERROR/FATAL

Report log content preserves the five-level severity model. Every rendered log entry carries its level, and level styling follows the same visual vocabulary as the execution console.

**REQ-3.7.2.7** Merge custom and framework logs in reports

Report log content is the merged chronological stream of framework entries (system source) and custom entries (plugin and user sources) across all scopes of the execution - regression and suite scope events interleaved with per-test console output - in the order they occurred. Logs render as a columnar table (time, level, source, message): the source column wraps at a bounded width and the message wraps in the remaining width, and the report renders every message exactly as it was recorded, shortening nothing of its own. A message is bounded once, where the log entry is created, and any bound that fired is stated in the message text itself, so a report shows either the whole message or a message that says what was left out.

**REQ-3.7.2.8** Filter logs by level in report viewer

The viewer's Logs section provides the same level-threshold semantics as the Console (see [Console](../09-run-and-debug/07-console.md)): a level dropdown over the DEBUG < INFO < WARN < ERROR < FATAL hierarchy showing entries at or above the selected severity, defaulting to INFO, with a live "N of M entries" count of visible rows. The filter operates on the report's persisted log stream entirely client-side; filter state is local to the viewer page and does not affect the Console or other surfaces. The exportable HTML report carries its own embedded equivalent controls (see [Save or share a report](#save-or-share-a-report)), so filtering is available both in-app and wherever the document is opened.

The viewer's Logs section has a Columns menu too, for the time, the level and the source. The browser keeps this choice for all reports.

The HTML report embeds its own log controls: a level threshold filter that shows entries at or above the selected severity with a live count of visible entries, and a column selector toggling the time, level, and source columns. Both operate entirely inside the document with no server dependency, so they work wherever the report is opened.

The HTML report starts at the level DEBUG, so it shows every line at first.

The logs of a report hold only the lines that the run wrote, at Run Log Level and above. The level is INFO by default. The errors and the times of the Blocks are complete at any level, because WAVE keeps them with the run itself.
:::

## Save or share a report

::: basics
Click 'Export HTML' to save the report as one file. Anyone can open the file in a browser, also from an email.

::: details
Two buttons at the top right of a report save it as a file:

| Button | What you get | Use it for |
|---|---|---|
| 'Export HTML' | One file with the whole report in it. | To read the report outside WAVE, or to send it. |
| 'Download JSON' | The data of the report, with every Block of a Test. | To work on the data with a program. |

The HTML file loads nothing from the network. It looks the same from WAVE, from a folder or from an email. It starts in the light or dark theme of the reader's system, and a button at the top right changes the theme.

HTML or a script that a run printed shows as text in the file. A script that somebody adds to the saved file does not run.

WAVE makes the HTML file the first time that you export it, and gives you the same file after that. Both files are also in the [artifacts](03-artifacts.md#look-at-the-files-of-a-run) of the run.

::: design
**REQ-3.7.2.1** HTML report generation

The HTML report is a single self-contained document rendered from the canonical model. All styling and interactive behavior are inlined; the document references no external resources and renders identically from the artifact endpoint, a saved file, or an email attachment. The document presents the execution header, pass/fail summary, timeline, error details, and merged logs in one scrollable page styled consistently with the WAVE design language, including an embedded light/dark theme switch that defaults to the reader's system preference.

The document carries its own content security policy, so the protection stays with the file when it is downloaded or sent by email, where no response header exists. The policy lets the document load nothing, allows inline styles, and runs only WAVE's own inline script, recognized by its hash. HTML or a script that a run printed shows as text, and a script added to a saved file does not run. The theme switch and every other control of the report work in WAVE and in a saved file.
:::

## When a report does not open

::: basics
A run has a report only when it is over. When WAVE cannot show a report, the page tells you why.

::: details
| Reason | What you can do |
|---|---|
| The run still goes on. | Click 'View Execution' to see the run, or 'Back to Reports'. The report is there when the run is over. |
| WAVE could not make the report. | Read the reason on the page. Click 'Try Again', or 'View Execution' to see the run. |
| WAVE cannot find the run, because somebody deleted it. | Click the arrow at the top left to go back to the list of reports. |
| The run is so old that WAVE kept no folder for its files. | Click 'Back to Reports'. This run cannot have a report. |

A refresh of the browser opens a finished report again. When WAVE restarts while it makes a report, the page asks for the report again by itself.

::: design
**Generation Interstitials** (RVIEW-10): while the JSON report is being produced the viewer shows a centered progress card ("N of M runs processed"; indeterminate for single-run test executions). A failed generation shows the failure reason with Try Again and View Execution actions. Opening the viewer for an execution that is still running or paused shows the conflict message with View Execution and Back to Reports actions.

**Error and Edge States**:

| Condition | Behavior |
|-----------|----------|
| Execution id not found | Empty-state "Execution not found" with link back to the reports list |
| Execution still running / paused | Conflict interstitial (above); the report becomes available once the execution finishes |
| Execution predates artifact directory allocation | Conflict interstitial carrying the backend message; no report can be produced |
| Generation job lost to a backend restart | The viewer re-requests the report; the persisted artifact is returned when it exists |
| Browser refresh | Re-resolves the report through the same on-demand flow; a completed report loads directly from its artifact |
:::

::: design
## Design decisions

### The HTML file

| ID | Decision |
|----|----------|
| REPORT-1 | A generated report is a single self-contained HTML document: inline CSS/JS, system font stack, zero external references; renders identically from the artifact endpoint, a saved file, or an email attachment |
| REPORT-2 | Header: brand row (WAVE wordmark + "Execution Report" + overall status dot/label + theme switch), then title row with entity icon in sidebar color vocabulary (suite FolderKanban amber, test TestTube2 green, regression GitBranch violet) + execution name + entity-type chip |
| REPORT-3 | Embedded theme switch (moon/sun button, top right) toggles light/dark; initial theme follows prefers-color-scheme |
| REPORT-4 | Meta grid, 3 columns x 2 rows: Environment / Triggered by / Started, then Duration / full untruncated Execution ID / Ended (Started and Ended share the third column). No generated-at timestamp and no report version inside the document body |
| REPORT-5 | Results cards: suite/regression reports count tests (Tests, Passed, Failed, Skipped, Stopped, Excluded, Pending); test reports count blocks in severity order (Total, Passed, Failed, Warning, Skipped, Stopped), where Total is the sum of the outcome cards and equals the number of rows in the step list; the section header already names the entity, so the first card reads Total rather than Blocks. Passed green, failed red, others muted |
| REPORT-6 | Timeline table columns: # (execution order), name, status (dot+label), started, duration. Regression reports group rows by suite: suite name row, then the column header row repeated under each suite. Suite and test reports use a single top header |
| REPORT-7 | Timeline Chart: collapsible (native details) full-width gantt under the table; label column shows the order number under a "Test"/"Block" column title; the start/end time axis spans the track column; bar color by status; hovering a row highlights it and shows an "N - full name" tooltip above the row |
| REPORT-8 | Regression Timeline Chart: one sub-section per suite, each with its own start/end axis |
| REPORT-9 | Per-block timeline granularity is per canvas block, never per iteration: one row per block, bar spans first start to last end across all iterations; Parallel branches appear as overlapping bars; iteration-level detail belongs to the Logs section |
| REPORT-10 | Blocks nested inside Functions or control bodies display their path ("Parent / Child") in both the timeline table and the chart |
| REPORT-11 | Errors: one card per failure - level badge (ERROR; FATAL gets an outlined badge), path (Suite / Test / Block as applicable to the entity type), right-aligned timestamp, message. No embedded log context (full logs are below). Passed executions show a dashed "No errors" empty-state card |
| REPORT-12 | Logs: a table with Time / Level / Source / Message column headers; per-level row colors matching the console vocabulary (DEBUG gray, INFO cyan, WARN amber, ERROR red, FATAL red with row tint; SYSTEM scope banners bold); Source wraps at a 30-character max width; Message wraps in the remaining width; the report shortens nothing of its own - a message arrives as it was recorded, and where the engine bounded it the message says so in its own text |
| REPORT-13 | Logs controls: a level-threshold filter (DEBUG through FATAL) with a live visible-entry count, and a Columns selector toggling Time/Level/Source visibility (Message always shown); both operate entirely inside the document with no server |
| REPORT-14 | Suite and regression log streams interleave SYSTEM scope banners (regression/suite started and finished lines) with per-test entries in chronological order |
| REPORT-15 | A test report's step list carries only blocks with a recorded outcome (passed, failed, skipped, stopped, warning, running). Deliberately skipped and disabled blocks stay listed; blocks the run never reached are omitted from the list and counted nowhere in the cards, surviving only in the JSON model. A block left painted running by an abnormal end counts under Stopped, where the engine's own cleanup puts it. Warning blocks carry the amber warn color in both the status label and the chart bar. Row numbers are contiguous over the listed rows and the chart shows exactly those rows. Suite and regression per-test rows are untouched and still read Pending for a test that never got to run |

### The report in WAVE

| ID | Decision |
|----|----------|
| RVIEW-1 | The in-app Report Viewer natively renders the JSON report (schema v1) as a document-style page: detail-header chrome over stacked Summary, Timeline, Errors, and Logs cards in a single scroll (no resizable panels) |
| RVIEW-2 | Viewer route is keyed by execution id (`/reports/{executionId}`); the JSON report is resolved server-side |
| RVIEW-3 | JSON is the primary report format, generated on demand the first time the viewer opens an execution without one; HTML is generated only by the Export HTML action; both are one-time (exists-first, never regenerated, no regenerate affordance anywhere) |
| RVIEW-4 | Viewer header: back to the reports list, report icon, execution name, entity-type chip, status dot+label; right-aligned actions: Download JSON (instant, the artifact exists once the viewer is ready) and Export HTML (ensures the HTML artifact then downloads it) |
| RVIEW-5 | Summary card: "Report generated <timestamp>" aside in the card header; 3x2 metadata grid (Environment / Triggered By / Started, then Duration / Execution ID / Ended); count cards follow REPORT-5 semantics (suite/regression count tests incl. Excluded and Pending; test counts blocks by outcome) |
| RVIEW-6 | Timeline: a table with a collapsible gantt chart under it - one row per run (suite/regression) or per block (test): order number + name + status + started + duration in the table, order number + horizontal track bar + right-aligned duration in the chart; shared time axis labeled with domain start/end timestamps; bar colors by status; nested block paths render the "Parent /" prefix muted per REPORT-10; the test variant lists only blocks with a recorded outcome per REPORT-15 |
| RVIEW-7 | Suite/regression timeline row names link to the run's historical canvas (`/executions/history/{run_id}`) |
| RVIEW-8 | Errors: one bordered card per error - level badge (ERROR/FATAL), block/test path, right-aligned timestamp, red message; executions without errors show a success-tinted "No errors recorded" empty state |
| RVIEW-9 | Logs: console-vocabulary rows (Time / Level / Source / Message, per-level colors, FATAL row tint) with a level-threshold dropdown (default INFO) and a live "N of M entries" count; filter state is local to the viewer |
| RVIEW-10 | Generation interstitials are centered cards: generating (spinner, progress bar, "N of M runs processed"), failed (backend message + Try Again + View Execution), execution-still-running 409 (backend message + View Execution + Back to Reports) |
| RVIEW-11 | The /reports list is execution-centric: one row per non-running execution, Executions-list chrome (search, status (LIST-32)/type/user/date filters, columns selector, pagination); columns Name, Type, Status, Finished, Duration, Report ("Generated <relative> - <size>" or italic "Not generated"), Actions |
| RVIEW-12 | List row action: eye (View report) when the JSON report exists, file-plus (Generate report) when not; both navigate to the viewer, which owns generation |
| RVIEW-13 | Entry points: the suite/regression execution detail toolbar gets a Report button between Re-run and Export (disabled while the execution runs); the page of a Test execution gets it only once the run ended; the test execution historical canvas action bar gets a Report button before Open in Workbench, which is always on (EXEC-29) |
:::
