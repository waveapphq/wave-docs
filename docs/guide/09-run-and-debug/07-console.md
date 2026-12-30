# Console

::: basics
The Console shows what happens in a run, line by line, while the run goes on. These lines are the run log. Open it under the canvas to see what each Block did and why a run failed.

::: details
The Console is the panel under the canvas in the Workbench. It shows the lines of a run as they arrive. All lines of a run together are its run log. The lines have these origins:

| Where a line comes from | Example |
|---|---|
| A [Log](../../blocks/06-system/04-log.md) Block | `Starting data validation phase` |
| A Block that starts or ends | `Executing 'Load seed rows' (plugin/log)` |
| The output of a Block | `HTTP 200 OK (120ms, 512 B, application/json)` |
| An error | `Statement timed out after 30 seconds` |

[Past runs](../11-results/01-past-runs.md) have a Console too, and it works the same way. It never shows a line of the run in your Workbench. For one Test of a past run, you cannot clear the lines. The [Logs section of a report](../11-results/02-reports.md#read-the-logs) has its own controls.

::: design
The Console panel provides real-time visibility into execution logs, enabling test engineers to monitor workflow progress, diagnose issues, and understand execution behavior without leaving the Workbench.

In the Console of one Test of a past run, the trash icon does not work.

**REQ-3.4.2.7** Plugin runtime UI with console for logs

The Console panel displays streaming log output during workflow execution. It occupies the bottom edge of the canvas area, sharing horizontal space with the workflow canvas.

**REQ-3.7.2.5** Custom logging from tests/blocks

Log entries originate from multiple sources during execution:

| Source | Description | Example |
|--------|-------------|---------|
| Log plugin | Explicit user-defined messages | "Starting data validation phase" |
| Block execution | Framework messages about block lifecycle | "Executing block: HTTP Request" |
| Plugin output | Plugin-specific diagnostic output | "Response status: 200 OK" |
| Error capture | Exception and error details | "Connection timeout after 30s" |
:::

![The Console with the six lines of a run that passed](../pictures/console.webp)

## Open the Console

::: basics
Click the arrow in the header of the Console to open or close it. Drag its top edge to make it taller. A red sign in the header counts the errors of the run.

::: details
The arrow on the left of the header opens and closes the Console. In the Workbench, the Console is closed at first. It opens with a height of 200 pixels. Drag its top edge to change that. The smallest height is 100 pixels, and the largest is 60% of the height that the Console shares with the canvas. The browser tab remembers if the Console is open and how high it is, for the Workbench and for past runs together.

The Console on the page of a run remembers its own state and height. It takes 30% of the page until you drag its edge.

When the lines hold an error, the header shows a red warning sign with the number of errors. The number covers every line, also a line that you must scroll far back to see. The sign shows while the Console is open or closed.

Click the sign to set the filter 'Errors only', which shows only the levels ERROR and FATAL. It finds an old error without scrolling to it, and it works at every level of ['Show'](#filter-by-level). The click also opens the Console when it is closed. To see the other lines again, click the cross on 'Errors only' in the header.

You can also use the keyboard. Press `Tab` to reach the Console, then use the arrow keys, `Page Up`, `Page Down`, `Home` and `End` to move through the lines. New lines never take the focus from what you do.

::: design
**REQ-3.4.2.7**

**Panel Dimensions**:

| State | Height | Behavior |
|-------|--------|----------|
| Collapsed | 45px | Header bar only with title and toggle |
| Expanded | 200px (default) | Resizable via resize handle, from 100px to 60% of the height that it shares with the canvas |

The open state and the height are kept for the browser session, one choice for the Workbench and the run history (REQ-5.2.1.50). An opened Console has the height last dragged, or the default before any drag; in a window too small for it, it is cut on screen only. The Console of the Execution page keeps its own open state and height, and takes 30% of the page before any drag.

In the Workbench, the Console is closed at first.

**Panel Structure**:

| Region | Position | Content | Purpose |
|--------|----------|---------|---------|
| Header | Top | Toggle, title, filter controls | Panel control and log filtering |
| Log area | Below header | Scrollable log entries | Display execution output |

**Header Components**:

| Component | Position | Behavior |
|-----------|----------|----------|
| Collapse toggle | Left | Chevron up/down toggles panel state |
| Terminal icon | After toggle | Visual identifier |
| "Console" label | After icon | Panel title |
| Error badge | After label | Red ⚠ + count, shown while the console's lines hold an error |
| Show | Right | `Show:` and a dropdown that filters the lines by minimum level (REQ-3.7.2.8) |
| Copy logs | After Show | Copies the lines the browser holds |
| Download logs | After Copy logs | Downloads the lines as a file |
| Display Options button | After Download logs | Gear icon, opens the Display Options menu |
| Clear button | Far right | Empties the console (available during idle state) |

**Error Badge**: While the console's lines hold an error, the header shows a red triangle with exclamation mark (⚠) and the error count, whether the panel is collapsed or expanded. The count comes from the server and covers every line, also those the browser does not hold.

**Error Badge Click Behavior**: Clicking the error badge expands the panel and activates a temporary "errors only" filter that shows only ERROR and FATAL entries. It covers every line of the console: the server finds the errors, so one far back is found without scrolling to it.

**Temporary Error Filter UI**: A dismissible chip appears in the header:

```
┌─────────────────────────────────────────────────────────────────────┐
│ ▼ Console ⚠ 1 [Errors only ✕]  Show: [INFO ▼] [Copy] [⭳] [⚙️] [🗑]  │
└─────────────────────────────────────────────────────────────────────┘
```

| Element | Behavior |
|---------|----------|
| Chip | Appears in header after console label when error filter is active |
| "✕" button | Dismisses chip, returns to normal view with current level |
| Show | Remains unchanged, filter is additive |

**Filter behavior**: When active, only ERROR and FATAL entries display regardless of what Show is set to. New lines keep arriving; the others are kept but hidden. Dismissing the filter shows every line at the current level again.

**REQ-3.7.2.8** Filter logs by level in report viewer

**Accessibility**:

| Feature | Implementation |
|---------|----------------|
| Screen reader | Log entries announced as they arrive (optional, respects reduced motion) |
| Keyboard navigation | Tab to panel, arrow keys to navigate entries |
| Focus management | New entries don't steal focus from current interaction |

The keys `Page Up`, `Page Down`, `Home` and `End` move through the lines too.

| Element | Component | Customization |
|---------|-----------|---------------|
| Container | `resizable` | 200px default |
| Header | Custom | Toggle, title, filter controls |
| Output | `scroll-area` | Auto-scroll |
| Show | `select` | Minimum level of the lines displayed (CONS-11) |
| Copy logs, Download logs | `button` + `tooltip` + `dropdown-menu` | CONS-4, CONS-5 |
| Display Options | `popover` + `switch` | CONS-8 |
| Rows | `context-menu` | CONS-7 |
:::

## Read a line

::: basics
Each line shows its time, its level, the Block that wrote it and a message. The color shows the level, so an error is red.

::: details
| Part of a line | What it shows |
|---|---|
| Time | Hours, minutes, seconds and milliseconds, then the [time zone](../14-settings/index.md#time-zone) that you chose in Settings. |
| Level | `DEBUG`, `INFO`, `WARN`, `ERROR` or `FATAL`. |
| Source | What wrote the line. |
| Message | The text of the line. |

The source depends on what wrote the line:

| Source | What wrote the line |
|---|---|
| The type of a Block, such as `SQL` | A Block that has the name of its type, or no name. |
| The type and the name, such as `SQL : Run PSQL Proc` | A Block with a name of its own. |
| `SYSTEM` | WAVE itself. |
| `DEBUG` | WAVE, when a [debug run](05-debug-a-test.md) pauses or repeats a Block. |
| `FUNCTION` | A Function that tells about itself. |
| `CONSOLE` | The Console, when it cannot connect. |

WAVE always uses the name of a Block here, never its description. The same holds for the text of a line, such as `Block 'PSQL' failed: ...`.

The color of a line shows its level: gray for DEBUG, cyan for INFO, amber for WARN and red for ERROR and FATAL. A FATAL line also has a red background. The color stays when you hide the level. A few lines of WAVE have a color of their own:

- Green: a Test started or passed.
- Blue: a Suite started or ended.
- Violet: a Regression started or ended.

WAVE cuts a very long message. The message then ends with a line that says how many characters are missing.

Drag the right edge of the source column to make it wider, or select the edge and press the `Left` or `Right` arrow key. The column takes 10 to 50 characters, and 20 by default. WAVE cuts a longer source. Point at it to see it whole.

::: design
**REQ-3.7.2.8**

**Log Entry Rendering**:

Each log entry renders as a single row in the log area:

| Element | Position | Style |
|---------|----------|-------|
| Timestamp | Left | Monospace, muted color, condensed format (HH:MM:SS.mmm) |
| Level badge | After timestamp | Colored badge with level abbreviation |
| Source | After badge | Muted text, truncated with tooltip |
| Message | Right (flex-grow) | Primary text, preserves whitespace |

**REQ-3.7.2.5**

**Log Entry Structure**:

| Field | Type | Description |
|-------|------|-------------|
| timestamp | ISO 8601 | When the log entry was created |
| level | string | DEBUG, INFO, WARN, ERROR, FATAL |
| message | string | Log message content |
| source | string | What wrote the line: `SYSTEM`, `FUNCTION`, or the block's type and Name as the Source column shows them |
| blockId | string (optional) | Associated workflow block ID |

The zone of the time is the one that the person chose under 'Time Zone' in Settings, and it stands after the time.

**REQ-3.4.2.7**

**Message Bound**: The console renders a message exactly as it was recorded and shortens nothing of its own. The engine bounds a message once, where the log entry is created, so a single block can never flood the stream: past that bound the message ends with a line stating how many characters were left out. Every shortening the engine applies - to a message, to a rendered table's rows, columns, cells or column widths - says so in the text it produces, so the console never shows a value cut without notice.

**Source Column**: The Source column names what wrote the line. The engine's own lines carry `SYSTEM`. The lines a Function writes about itself carry `FUNCTION`. The notice the console writes itself when it cannot connect carries `CONSOLE`. A block's lines carry the block type's name as the palette shows it; when the block's Name differs from the type's name, the Name follows after a colon with one space on each side: `SQL` for a block still named SQL, `SQL : Run PSQL Proc` for a block the author named. A block's Description never appears in the column. The text is set once, where the line is recorded, and every console surface, the copied text and the report show it unchanged.

**Source Column Resizing**: A subtle vertical drag handle at the right edge of the source column allows users to resize the column width. Min: 10ch, Max: 50ch, Default: 20ch. With the handle focused, the Left and Right arrow keys change the width by one character, and the handle shows the same highlight as on hover. The column keeps its width at every console width, and the message takes the rest. Long source names are truncated with ellipsis and show full name on hover tooltip.

**REQ-3.7.2.6** Log levels (DEBUG, INFO, WARN, ERROR, FATAL)

**Row Coloring by Level** (entire row, regardless of which columns are visible):

| Level | Text Color | Background | Rationale |
|-------|------------|------------|-----------|
| DEBUG | Muted gray (#71717A) | None | Verbose, fades into background |
| INFO | Cyan (#22D3EE) | None | Standard, readable |
| WARN | Amber (#FBBF24) | None | Noticeable, not alarming |
| ERROR | Red (#F87171) | None | Clearly indicates problem |
| FATAL | Red (#F87171) | Subtle red tint | Maximum attention, rare event |

**Element-Specific Styling Within a Row**:

| Element | Style |
|---------|-------|
| Timestamp | Slightly muted from row color |
| Level badge | Row color with subtle background pill |
| Source | Slightly muted from row color |
| Message | Full row color |

**Color Independence**: Row coloring applies based on the entry's level regardless of column visibility. If the user hides the Level column via settings, the row still displays in the level's color scheme.

The lines of a debug pause and of Repeat Step carry the source `DEBUG`. The lines that tell that a Test started or passed are green. The lines that mark the start and the end of a Suite are blue, and those of a Regression are violet.
:::

## Filter by level

::: basics
Pick a level at 'Show' in the header, and the Console hides the lines that matter less. To make a run write more or fewer lines, set 'Log Level' under 'Runtime Options' in the Workbench.

::: details
The levels are DEBUG, INFO, WARN, ERROR and FATAL, from the least to the most serious. Two things decide which lines you see: what the run writes, and what the Console shows.

| Setting | Where you find it | What it decides |
|---|---|---|
| 'Run Log Level' | [Settings](../14-settings/index.md#log-levels) > General > Logging | What runs write. It is `INFO` at first. |
| 'Log Level' | ['Runtime Options'](05-debug-a-test.md#pause-without-a-breakpoint) in the Workbench | What the open Test or Function writes. It starts at 'Run Log Level'. |
| 'Show' | The header of the Console | Which of the written lines you see. |

**What a run writes.** A run writes the lines at its level and above. A line below the level is not in the Console, in the stored run or in a report. You cannot bring it back later.

You can change 'Log Level' at any time, also during a run or a pause. The change counts from the next line on, and it lasts until you close the Test or Function.

These runs always use 'Run Log Level', and each one keeps the level that it started with:

- A run from a list, or from the page of a Suite or a Regression
- A run that you start with 'Re-run'
- A run that an AI assistant starts

The lines that tell when a Block starts and ends have the level `DEBUG`. To see them, set 'Log Level' to `DEBUG`. Reports show the times and the errors of each Block at every level.

**What the Console shows.** 'Show' lists only the levels that the run writes. It starts at the lowest one, so you see every line. Pick a higher level to see only the lines at that level and above. The change counts at once, also for older lines. It removes no line, so you can go back at any time.

While 'Show' is at its lowest level, it follows 'Log Level'. When you set 'Log Level' to `DEBUG`, the DEBUG lines show at once.

::: design
**REQ-3.7.2.6**

Log entries are categorized by severity level, following the standard hierarchy from least to most severe: DEBUG, INFO, WARN, ERROR, FATAL.

**What is written and what is shown** (CONS-10): Two separate elements decide what a person sees. The level in force decides what a run writes: a line below it is written nowhere, not to the console, the stored run, a report or WAVE's own log. Show, in the console header, only filters what is displayed (REQ-3.7.2.8).

| Element | Place | What it decides |
|---------|-------|-----------------|
| `Run Log Level` | Settings > General > Logging | What Tests, Suites, Regressions and Functions write when they run; INFO at first (REQ-4.7.18) |
| `Log Level` | Runtime Options in the Workbench | What the open Test or Function writes (REQ-3.2.1.2) |
| `Show` | The console header | Which of the written lines are displayed |

**Log Level in the Workbench**: It starts at Run Log Level and may be set higher or lower. A change counts from the next line on, also during a run and while it is paused, and lasts until the Test or Function is closed. Lines that were not written before the change cannot be brought back.

**Runs started outside the Workbench**: A run from a list or detail page, a Re-run and a run an assistant starts write at Run Log Level, and each keeps the level it started with to its end. Their consoles offer Show only.

**Results at every level**: The start, the end and the error text of each Block are kept with the run itself, so a report's times, a failure report and a report's errors are complete at any level.

**REQ-3.7.2.8** Filter logs by level in report viewer

The Console header provides the dropdown `Show` for filtering visible log entries (CONS-11):

**Show**:

::: details design
| Selection | Entries Shown |
|-----------|---------------|
| DEBUG | DEBUG + INFO + WARN + ERROR + FATAL (all) |
| INFO | INFO + WARN + ERROR + FATAL |
| WARN | WARN + ERROR + FATAL |
| ERROR | ERROR + FATAL |
| FATAL | FATAL only |

::: design
**Filter Behavior**:

- Selecting a level shows entries at that level and above (standard log hierarchy)
- The list holds only the levels the console's lines were written at or are being written at now; a level the run does not write is not listed
- Show starts at the lowest of them, so everything written is visible. While it stands there it follows it: after Log Level goes to DEBUG, the DEBUG lines show at once
- A change filters at once, past lines too, and the current level is checked in the list
- A change of the filter hides or shows lines and never drops one

The lines that tell when a Block starts and ends have the level DEBUG, so a run writes them only at that level.

**Server-Side Filtering**:

The backend applies the filter - the level of Show, errors only and hidden system lines - before it sends lines. A page of older lines is filtered first and cut afterwards, so a page is never empty while more matching lines exist, however long the run is.

**Show Change Flow** (e.g., WARN to INFO):

| Step | Actor | Action |
|------|-------|--------|
| 1 | FE | Asks for the new filter |
| 2 | BE | Sends the newest page of lines that pass it, and goes on with the new lines without a gap |
| 3 | FE | Renders the older lines above and the new lines at the bottom |
| 4 | User | Scrolls up to see more |
| 5 | FE | Requests the next older page, over earlier runs of the open Test or Function too |
| 6 | - | Continues to the first line |

**Critical guarantee**: No logs are lost during a change. Backend buffers briefly if needed to ensure continuity between history and the live stream.
:::

## Follow a run

::: basics
The Console moves to each new line by itself. Scroll up to read an older line, and it stops moving. Click 'Jump to bottom' to follow the run again.

::: details
The Console follows the run while you are at its last line. When you scroll up, it stays where you are and shows the button 'Jump to bottom'. Click the button, or scroll down to the last line, to follow the run again.

In the Workbench, the Console holds the lines of every run since you opened the Test or Function. A new run adds its lines below those of the run before. Scroll up to go back, through one run after another, to the first line of the first run.

The browser holds up to 10,000 lines at a time: always the newest 5,000, and the lines around the place where you read. It loads the others again when you scroll to them. So you can read and download every line of a long run.

To empty the Console, click the trash icon in the header. It works only while no run goes on. The lines are then gone for scrolling, for the number of errors, and for copies and downloads. On the page of a run, they come back when you open the page again.

::: design
**REQ-3.7.2.8**

**Auto-scroll Behavior**:

| Condition | Behavior |
|-----------|----------|
| User at bottom | Auto-scroll to new entries as they arrive |
| User scrolls up | Pause auto-scroll, show "Jump to bottom" button |
| Click "Jump to bottom" | Scroll to bottom, resume auto-scroll, hide button |
| Manual scroll to bottom | Resume auto-scroll, hide button |

"At bottom" detection uses a ~20px threshold to account for slight scroll imprecision. The "Jump to bottom" button appears floating at the bottom-center of the log area when auto-scroll is paused.

**Log Buffer Management**:

| Aspect | Specification |
|--------|---------------|
| Maximum entries | 10,000 entries held in the browser: always the newest 5,000, and the lines around the view |
| Overflow behavior | The browser lets go of the lines farthest from the view and loads them again when the person scrolls to them |
| Clear button | Empties the console (available during idle state) |
| Reset | Empties the console while Console Logs is ticked in the Reset window (REQ-5.2.1.23) |
| Closing the Test or Function | Empties the console |

The size is fixed; it is not a user setting. It limits what the browser holds, never what can be read or downloaded.

**Virtualization**: The log area uses virtualized rendering to maintain performance with large log volumes. Only visible rows plus a small buffer are rendered to the DOM. This is essential for 10K entries with variable-height multiline messages. Implementation uses a virtualization library (e.g., `@tanstack/react-virtual`).
:::

## Copy or download lines

::: basics
Click the copy icon in the header to copy the lines. Click the download icon beside it to save them in a file. For only some lines, select them and right-click.

::: details
**Copy.** The copy icon copies the lines that the filters let through, the newest 10,000 at most. A note under the icon tells how many, such as `Copied 240 lines`. When you get only a part, it says `Copied the last <M> of <N> lines` and has the link 'Download All'.

**Download.** The download icon saves the lines in a file, with no limit on their number. When you hide no lines, the download starts at once. When 'Show', 'Errors only' or 'System Logs' hides some, a menu opens. It shows the number of lines for each choice:

| Choice | What the file holds |
|---|---|
| 'Download All' | Every line that the run wrote |
| 'Download Visible' | The lines that the filters let through, also those that you did not scroll to |

The file is plain text and ends in `.log`. Its name has the name of the Test, Function or run, then the date and the time of your click, such as `Collect-orders-2026-12-22-063850.log`. The times have the time zone of the Console.

**Only some lines.** Select text and press `Ctrl+C` to copy exactly that text, also the lines that are not on the screen. Or right-click a line to open a menu:

| What you selected | What the menu has |
|---|---|
| Text in one line | 'Copy Selection', 'Copy Row', 'Download Row' |
| Text over several lines | 'Copy Selection', 'Copy Rows', 'Download Rows' |
| Nothing | 'Copy Row', 'Download Row'. 'Copy Selection' is off. |

A right-click outside the selection ends it, and the menu is then for the line that you clicked. `Shift+F10` opens the menu for the selection.

Whole lines in a copy or a file have the same parts that you see. A part that you [hide](#change-the-display) is not in them.

::: design
**Where it is the same** (CONS-1): The live Workbench, the Workbench history and the Execution page share this console, with its header, Show, Download logs and the right-click menu. The Workbench console and the Execution page's console each hold their own lines, so neither ever shows a line of the other. The Logs section of a report is a panel of its own with its own controls ([Read the logs](../11-results/02-reports.md#read-the-logs)).

**Lines of the open Test or Function** (CONS-2): The live console holds the lines of every run since the Test or Function was opened, or since its console was last emptied. Scrolling up loads older lines, over one run after another, and the view stays on the line it was on, until the first line of the first run. Scrolling down again shows every line, and the newest lines are always ready. Clear console empties the console for good: what stood there is gone for scrolling back, for the error count, for Copy logs and for Download All. In the Workbench this holds until the Test or Function is closed, on the Execution page until the page is left. At a run's end the last lines stand in the order WAVE wrote them.

**When the lines go** (CONS-3): The lines, the run status and results, the run's files, its SSH sessions, the options changed in the Workbench and both "Don't ask again" choices belong to the open Test or Function. All of them go when it is closed or another one takes its place, whichever way that happens, so a Test never opens with the lines, the status or the warnings of what was open before. A visit to another WAVE page and a page load in the same tab do not close it. WAVE also frees them when it shuts down.

**Copy logs** (CONS-4): A click copies the lines the browser holds under the current filter, the newest 10,000 at most. For two seconds the icon is a check and a tooltip under the button says what was copied; there is no toast.

| Result | Tooltip |
|--------|---------|
| Every line was copied | `Copied <N> lines` |
| Only part of the lines was copied | `Copied the last <M> of <N> lines`, with the link `Download All`; it stays open while the pointer is on it |

Tab reaches the link while the tooltip is open, and Escape closes it. Every count has thousands separators, and a single line reads `1 line`.

**Download logs** (CONS-5): With nothing filtered, a click downloads the file at once. With Show above the lowest level written, Errors only on, or System Logs off, a click opens a menu of two items, each with its line count at the right:

| Item | What the file holds |
|------|---------------------|
| `Download All` | Every line that was written |
| `Download Visible` | The lines the filter lets through, those not scrolled to included |

The number of lines in a file has no limit. The tooltip of the button is `Download logs`.

**The file** (CONS-6): Every console download is a plain text file with the extension `.log`, and its lines read as Copy Rows gives them, with the shown columns and the console's time zone. Its name is the name of the Test, Function or execution, with dashes for spaces, then the date and the time of the click, as in `Collect-orders-2026-12-22-063850.log`; when nothing usable is left of the name it starts with `console`.

**Copying part of the console** (CONS-7): Ctrl+C copies exactly the selected text, the rows that are not on screen included. A right-click on a row opens a menu whose items follow the selection, each with an icon at its left:

| Selection | Items |
|-----------|-------|
| Text in one row | `Copy Selection`, `Copy Row`, `Download Row` |
| Text over several rows | `Copy Selection`, `Copy Rows`, `Download Rows` |
| None | `Copy Selection` disabled, `Copy Row`, `Download Row` |

A right-click outside the selection drops the selection and acts on the clicked row. Shift+F10 opens the menu on the selection; with no selection it stays closed. The menu is only about rows; the downloads of the whole log are in the header.

**Display Options** (CONS-8), the menu of the gear button:
:::

## Change the display

::: details
The gear icon in the header opens the display options:

| Option | What it does | Default |
|---|---|---|
| 'Timestamps' | Shows the time of each line. | On |
| 'Level' | Shows the level of each line. | On |
| 'Source' | Shows the source of each line. | On |
| 'System Logs' | Shows the lines with the source `SYSTEM`. | On |
| 'Text Size' | Sets the size of the text, from 10 to 18 pixels. | 12 |

In the Workbench, your choice lasts until you close the Test or Function. On the page of a past run, it lasts until you leave the page.

To choose what every Console starts with, click 'Manage Defaults'. It opens [Settings](../14-settings/index.md#workbench-defaults) > General > Workbench. While an option differs from its default, an arrow button shows beside 'Manage Defaults'. This button, 'Restore Defaults', puts all options back.

Your browser keeps the width of the source column.

::: design
**REQ-3.4.2.7**

| Group | Option | Default | Behavior |
|-------|--------|---------|----------|
| `Columns` | `Timestamps` | On | Shows the time column |
| `Columns` | `Level` | On | Shows the level column |
| `Columns` | `Source` | On | Shows the source column |
| `Lines` | `System Logs` | On | Shows the lines whose source is SYSTEM |
| - | `Text Size` | 12px | 10 to 18px, one joined control with a minus button, the size and a plus button |

The menu has no title. A divider stands above Lines, above Text Size and above the last row. The switches are the small size, 28 by 16px. The last row is `Manage Defaults`, which opens Settings > General > Workbench. At its right end an arrow button, `Restore Defaults`, shows only while an option differs from its default, and puts the menu's options back.

**How long a display choice lasts** (CONS-9): The defaults are settings of this WAVE (REQ-4.7.17). A change in the live Workbench holds for the open Test or Function until it is closed; a change in the Workbench history or on the Execution page holds until the page is left. No change made in a console changes the settings. The width of the source column is the one exception: it stays in the browser.
:::

## How long the lines stay

::: basics
WAVE keeps the lines of a run that you start from a list, so you can read them later. The lines of a run in the Workbench stay until you close the Test or empty the Console.

::: details
A run that you start from a list, or from the page of a Suite or a Regression, is a tracked run. WAVE keeps every line that a tracked run wrote, for as long as it keeps the run. A restart of WAVE loses no line. When you open the run while it still goes on, you also get the lines from before you came.

WAVE does not store the lines of a run in the Workbench. They stay when you visit another page of WAVE, or load the page again in the same browser tab. They go when you do one of these things:

- You close the Test or Function, or open another one. The result of the run, its files, its SSH sessions and the options that you changed go too.
- You click 'Reset' and leave 'Console Logs' ticked in the window.
- You click the trash icon in the header of the Console.

WAVE itself forgets them when it stops. A tab that is open keeps the lines that it has until you load the page again. When a run was going on, the tab gets [one more line about the restart](01-run-a-test.md#when-wave-restarts-during-a-run).

::: design
**REQ-3.7.2.8**

**Log Persistence Architecture**:

Tracked executions persist their logs to storage for the execution's lifetime (subject to the retention policy). Ephemeral Workbench runs do not persist: the server keeps the lines of all their runs in memory for the open Test or Function, and frees them when it is closed or WAVE stops. A tab that is open over a restart keeps the lines it holds until the page is loaded again (RUN-19).

| Layer | Responsibility |
|-------|----------------|
| Backend storage | Persist every line the run wrote for the tracked execution's lifetime. Ephemeral workbench sessions are not persisted. |
| WebSocket | Push new logs at subscribed level (real-time stream), with the error count |
| REST/WS query | Fetch historical logs on-demand, filtered before a page is cut, with the counts of all, visible and error lines |
| Frontend | Hold up to 10K entries, virtual scroll, request more as needed |

**Key principle**: For tracked executions, storage is the source of truth - not in-memory buffers. The 10K limit is what the browser holds at once, not a storage cap.

**Every tracked run reads back the same way**: The merged-console reader serves any tracked execution, whether it dispatched child runs or is a single test run of its own. A suite or regression walks its recorded scope chronology; a single test run has none to walk, so the reader falls back to the run recorded on the execution itself. Both the paged history read and the history a client receives when it subscribes mid-run go through that one reader, so a viewer joining a run already in progress always receives the lines produced before it arrived.

**Restart durability**: A backend restart does not erase the Execution Detail console for tracked runs. Every tracked test execution and every sequential suite/regression parent execution flushes its log entries to the execution's `logs.yaml` file on disk as they are produced, through the same write path that updates the in-memory log stream. When a client subscribes to a tracked execution's log topic after a restart, the WebSocket subscribe handler primes the in-memory stream from the persisted file before sending the initial history page. Sequential children forward their entries to the parent execution's log stream (so the parent's console shows the full run), and those forwarded entries are part of the parent's persisted `logs.yaml` - no child-level log files exist. Ephemeral Workbench sessions explicitly bypass this write path, matching their non-tracked nature.
:::

::: design
## Live updates

**REQ-3.7.2.8**

**WebSocket Integration**:

The Console subscribes to log events via the WebSocket infrastructure:

| Topic Pattern | Content | When Received |
|---------------|---------|---------------|
| `log:{session_id}` | Log entry payload | During active execution |

**Log Event Payload**:

```
{
  "type": "log",
  "payload": {
    "timestamp": "2025-01-22T10:30:45.123Z",
    "level": "INFO",
    "message": "Processing record 42 of 100",
    "source": "Log : Data Processor",
    "blockId": "block-uuid-123"
  }
}
```

**Pagination Strategy**:

| Aspect | Specification |
|--------|---------------|
| Page size | ~100 entries per request |
| Direction | Backwards from current position (older logs), and forwards again through a part the browser let go |
| Trigger | User scrolls near the end of loaded content |
| Limit | The first line written; the browser holds 10K entries at once |
| Deduplication | Use log sequence numbers to prevent duplicates |
:::

::: design
## Design decisions

| ID | Decision |
|----|----------|
| EXEC-25 | The console Source names the block: the block type's palette name alone when the block's Name matches it, else `{type} : {Name}` (`SQL`, `SQL : Run PSQL Proc`). A block's Description never appears in the Source. The engine's own lines keep `SYSTEM`. The lines a Function writes about itself keep `FUNCTION`. A block saved or imported with no Name gets its type's palette name. |
| EXEC-26 | The product names a block by its Name wherever it refers to one: the engine's own console lines (`Block 'PSQL' failed: ...`), block status events, the error a Try / Catch hands to its Catch path, the lists that say which block writes a variable, and the Break / Continue target-loop list. A block's Description is shown on the block and in its config, and never stands in for the Name. |
:::
