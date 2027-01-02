# Workbench

::: basics
The Workbench is the page where you build a Test and run it. You place Blocks on a canvas, connect them and watch what they do.

::: details
The Workbench is a full page for one Test. You build the Test on the canvas in the middle. The palette, the Console and the Variable Manager sit around the canvas, and two bars run across the top.

The Workbench has one session at a time. One browser tab or AI assistant holds it and edits, and the others watch. See [Work in the same Test](../13-ai-assistants/03-work-in-the-same-test.md).

::: design
The canvas page provides a dedicated full-screen workspace for visual workflow editing. Canvas pages employ specialized styling that maximizes workspace area while maintaining full sidebar functionality.

The Workbench has one active session. One tab or assistant holds it and edits, and the others watch.
:::

![The Workbench: the toolbar on top, the Tools Palette on the left, the canvas with a Test in the middle, the Variable Manager on the right and the Console below](https://waveapp.dev/media/workflow-poster.webp)

## Parts of the page

::: basics
The Tools Palette on the left holds the Blocks that you can use. The canvas is in the middle, and the Console is under it. The Variable Manager on the right shows the variables.

::: details
| Part | Where | What you do there |
|---|---|---|
| [Toolbar](#toolbar) | At the top | Close and save the Test, undo a change, pick an environment, and run or debug. |
| [Breadcrumb bar](#see-where-you-are-and-go-back) | Under the toolbar | See where you are, go back, open files, and see the [status of the run](#status-and-reset). |
| [Sidebar](../04-find-your-way-around.md) | Left edge | Go to the other pages of WAVE. |
| [Tools Palette](02-tools-palette.md) | Left of the canvas | Pick the Blocks for the Test. |
| [Canvas](03-place-and-connect-blocks.md) | Center, in the space that the other parts leave | Place Blocks and connect them. |
| [Console](../09-run-and-debug/07-console.md) | Under the canvas | Read the lines of a run. |
| [Variable Manager](../06-variables/01-variable-manager.md) | Right edge | See and change variables. |

At first, the palette and the Console are closed, and the Variable Manager is open.

These pages tell more about the work on the canvas:

- [Blocks on the canvas](04-blocks-on-the-canvas.md): what each part of a Block shows
- [The Block window](05-block-window.md): the settings of a Block
- [Keyboard and mouse](07-keyboard-and-mouse.md): all keys and mouse actions
- [Checks before a run](10-check-a-test.md): what WAVE checks in a Test

::: design
**Panel Structure**: The canvas page organizes into distinct functional panels:

| Panel | Position | Default Width | Behavior |
|-------|----------|---------------|----------|
| Navigation | Left edge | 200px expanded, 56px collapsed | Viewport-responsive (see [Make more room for the canvas](#make-more-room-for-the-canvas)) |
| Block Palette | Left of canvas | 260px expanded, 64px collapsed | User-collapsible; its open state is kept for the browser session (REQ-5.2.1.50) |
| Canvas + Console | Center | Fills remaining | Console expands upward, resizable from 100px to 60% of the height that it shares with the canvas |
| Variable Manager | Right edge | 320px expanded, 64px collapsed | User-collapsible, resizable from 240px to 60% of the area beside the palette |

In a new browser session, the palette and the Console start collapsed, and the Variable Manager starts expanded.

**Layout Behavior**: Canvas routes receive specialized styling:

- Standard breadcrumb bar is replaced with canvas-specific breadcrumb bar
- Page-level padding is removed to maximize canvas space
- Sidebar behavior follows viewport-based responsive rules (not route-based)
:::

## Make more room for the canvas

::: basics
Close the panels that you do not need, or drag the edge of the Console or the Variable Manager.

::: details
Each panel has its own button to open and close it. You can also change the size of two of them:

| Panel | Size |
|---|---|
| Console | Drag its top edge. It takes 100 pixels at least, and 60% of the height that it shares with the canvas at most. |
| Variable Manager | Drag the edge between it and the canvas. It takes 240 pixels at least, and 60% of the area beside the palette at most. |
| Tools Palette | Open or closed only. |

To change a size with the keyboard, press `Tab` to reach the edge of the panel, then use the arrow keys. WAVE [remembers your layout](../04-find-your-way-around.md#what-wave-remembers) for as long as the browser tab is open.

You can also make the sidebar narrow, so that it shows only its icons. In a browser window that is 1200 pixels wide or less, WAVE makes it narrow by itself, and you can make it wide again. See [Use the sidebar](../04-find-your-way-around.md#use-the-sidebar).

::: design
**Panel Resize Mechanism**: The Console and Variable Manager panels use `react-resizable-panels` (shadcn `resizable` primitive) for drag-to-resize behavior. The canvas area is wrapped in a nested `ResizablePanelGroup` structure: an outer horizontal group (Canvas+Console | Variable Manager) containing an inner vertical group (Canvas | Console). The Block Palette sits outside the resize group - it uses its own expand/collapse toggle (64px ↔ 260px) and does not support drag-to-resize. Resize handles provide keyboard accessibility (Tab, Arrow keys). Individual panel collapse/expand remains controlled by each panel's toggle button.

**Sidebar Responsive Behavior**: The navigation sidebar responds to viewport width using a 1200px threshold:

| Viewport Condition | Sidebar Behavior | User Override |
|--------------------|------------------|---------------|
| Viewport > 1200px | Follows user preference (localStorage) | N/A - normal behavior |
| Viewport ≤ 1200px | Auto-collapses | User CAN expand manually |
| User manually toggles, viewport > 1200px | State persisted to localStorage | Remains until browser cache cleared |
| User manually expands, viewport ≤ 1200px | Stays open | Until the user closes it or reloads the page |

**Sidebar State Management**: The layout maintains responsive sidebar behavior with localStorage persistence:

- **Large viewport (>1200px)**: Sidebar follows user preference from localStorage
- **Small viewport (≤1200px)**: Auto-collapses by default on initial load
- **Expanded by hand in a small viewport**: Stays open until the user closes it or reloads the page; a reload starts collapsed
- **Automatic collapse**: Never saved, so a large viewport follows the user's own choice
- **Manual toggle**: User's choice is saved to localStorage and persists across sessions
- **localStorage key**: `wave-sidebar-collapsed` stores the user's preference
- **Persistence scope**: User preference remains until browser localStorage is cleared

**Visual Continuity**: Sidebar changes preserve user orientation:

- The sidebar opens and closes at once, with no animation (SHELL-11)
- Navigation icons remain accessible for quick route changes
- Tooltips on hover provide label context in collapsed state
- User maintains full control over sidebar state at all viewport sizes

**REQ-5.2.1.5** Workbench Address

The Workbench address names what is on the canvas: the open Test, and the Function the user is inside, nested ones included. A reload, a bookmark or a shared link opens the same Test at the same depth.

**What the Address Holds**: `editTest` holds the Test and stays in the address while the Test is open. `function` holds the path of Function Blocks from the Test down to the one on screen, each by its Block ID, since two Blocks can share a name. The library View keeps its own address and adds the same `function` part for a Function nested inside the viewed one.

**Back Goes Out of a Function**: Entering a Function is one step, so the browser's Back returns to where the Function was opened from. Focus Current is one step too, however many levels it crosses.

| Situation | What happens |
|-----------|--------------|
| The menu or Back opens plain `/workbench` with a Test open | The open Test shows and its address is filled in with no step, so Back never loops |
| A new Test is saved for the first time, or a session is recovered | The address is filled in with no step |
| Nothing is open | Plain `/workbench` shows the blank canvas |
| A Function in the address no longer exists | The deepest level that is left opens, with no message |
| The page is reloaded with unsaved edits | The edits come back with no question; the Saved version is newer dialog asks only when the Test was saved again meanwhile (Drafts Across a Refresh) |
| Back or an address would replace the open Test or Function | The question that replacing it by hand asks; Cancel puts the address back |
| The user opens another page | No question; the canvas keeps its work for the return |
| The Workbench follows a Suite or Regression run | The address names the Test on screen and is replaced at each next Test with no step; a reload during the run loads the running Test |
| A link names a Test or a Function while a finished run still holds the session | What the link names opens |
| The tab only watches another holder's session | Its address stays plain; a tab that browses on its own keeps the address of what it opened |
:::

## Start or open a Test

::: basics
You start a new Test [from the list of Tests](../03-create-a-test.md#start-a-new-test), and it opens in the Workbench. The address of the page then names this Test, so you can bookmark it or share it.

::: details
You start a new Test from the list of Tests or from the Dashboard, as [Create a Test](../03-create-a-test.md#start-a-new-test) tells.

[Open a Test](01-open-a-test.md) tells the ways to open a saved Test, and what you see while it loads.

The address of the page names what is on the canvas: the open Test, and the Function that you opened inside it. So you come back to the same place when you load the page again, use a bookmark or open a link that somebody shared.

| Address | What it opens |
|---|---|
| `/workbench?editTest=` with the ID of the Test after it | The Test |
| The address of the Test, then `&function=` and the ID of the Function Block | The Test, inside that Function. For a Function in a Function, the address holds each ID, with `/` between them. |
| `/workbench?viewFunction=` with the ID of the Function, then `&version=` and the version | A Function from the library, to look at |
| `/workbench` | The Test that is open. When nothing is open, you see an empty canvas. |

Some cases to know:

- **A Function that is gone**: WAVE opens the deepest level that is still there.
- **Unsaved changes**: They come back when you load the page again. WAVE asks about them only when the Test was [saved again in the meantime](09-save-a-test.md#when-the-saved-version-is-newer).
- **Another Test is open**: WAVE asks the same question as when you [open another Test](01-open-a-test.md) by hand. When you cancel, the address names the open Test again.
- **The run of a Suite or a Regression**: The address names the Test that you see. When you load the page again, the Test that runs now opens.
- **A tab that only watches**: The address stays `/workbench`, until you open something there yourself.

::: design
**New Test Workflow**: The "New Test" action does not have its own route. Instead, clicking "New Test" on the Tests list opens the New Test dialog there, and Create Test then opens the new test on `/workbench`. This ensures test metadata (name, description, tags) is captured before any workflow editing begins. The workflow is:

1. User clicks "New Test" button (from Tests list)
2. New Test dialog opens on the Tests list
3. User enters test metadata and clicks Create Test
4. Test is created, and the application navigates to `/workbench` with the new test context
5. If user clicks Cancel, they remain on the Tests list and no test is created

**Canvas Routes**: The application recognizes specific routes as canvas contexts requiring specialized layout styling:

| Route Pattern | Context | Purpose |
|---------------|---------|---------|
| `/workbench?editTest={testId}` | Test editing | Edit existing test workflow; the address stays while the test is open |
| `/workbench?editTest={testId}&function={blockId}/{blockId}` | Inside a Function of a test | The same test, at the Function the user is inside |
| `/workbench?viewFunction={functionId}&version={version}` | Library Function view | Read-only view of a library Function, with the same `function` part for a Function nested inside it |
| `/workbench` | Workflow creation | Create new test from scratch; with a test open, that test shows and its address is filled in |
:::

## The empty canvas

::: basics
A new canvas shows Start and a dashed box under it. Drag your first Block to the top of the box, close to Start, and WAVE connects the two.

::: details
| What you see | What it is |
|---|---|
| Start | The point where the flow of the Test begins. It is always there, and you cannot move or delete it. On an empty canvas it pulses. |
| Dashed line | Shows where the first connection goes. |
| Dashed box | A place to drop your first Block. It shows the hint `Drag a Block from the palette or press Ctrl+Space.` |

Drag a Block to the top of the box, close to Start, and release it while the dashed line goes to the Block. The line becomes a real connection from Start to that Block. When you drop the Block lower or in another place, [connect it yourself](03-place-and-connect-blocks.md#connect-blocks). `Ctrl+Space` opens [Quick Insert](02-tools-palette.md#quick-insert), which adds a Block with the keyboard.

An empty Function shows the same hint.

The dashed line and the box go when the canvas has its first Block. They come back when you delete all Blocks.

::: design
When a canvas contains no user-added elements, it displays an onboarding experience that guides new users while remaining unobtrusive for experienced users.

**Empty State Components**: The empty canvas presents a structured introduction:

| Component | Position | Purpose |
|-----------|----------|---------|
| Start node | Upper-center | Entry point for execution flow |
| Ghost connector | Below start | Suggests where first element connects |
| Placeholder block | Below ghost | Drop target and hint container |
| Onboarding hint | Inside placeholder | Instructional text |

**Start Node Behavior**: The start node is an intrinsic element that cannot be removed:

- Always visible, positioned at a fixed location
- Displays "Start" label with play icon
- Has output handle for connecting to first element
- Pulses subtly when no outgoing connection exists (prompting user action)
- Not draggable - remains anchored at designated position

**Ghost Connector**: A visual guide connecting start to placeholder:

- Rendered as dotted/dashed line
- Indicates the expected connection path
- Disappears when user adds first real element
- Uses muted visual treatment to avoid distraction

**Placeholder Block**: A drop target that transforms on first element addition:

- Dashed border indicating it's not a real element
- Contains onboarding content when empty
- Accepts drops from palette
- Disappears once the first element is placed
- Centered under Start on x 0 (CANVAS-248)

**State Transitions**: The empty state evolves as users interact:

| Action | Result |
|--------|--------|
| Drag element to placeholder | Placeholder replaced by real element, ghost connector becomes real edge |
| Drag element elsewhere | Element placed, ghost connector and placeholder hidden |
| Complete first connection | Ghost connector and placeholder stay hidden |
| Delete all elements | Empty state reappears |

**Visual Treatment**: Empty state elements use subtle styling to distinguish from real workflow:

| Element | Visual Property | Value |
|---------|-----------------|-------|
| Ghost connector | Stroke style | Dashed |
| Ghost connector | Opacity | 50% |
| Placeholder | Border style | Dashed |
| Placeholder | Background | Subtle muted tint |
| Hint text | Color | Muted foreground |

**REQ-5.2.1.21** Empty Canvas Hint

An empty Test and an empty Function show the same hint in the dashed placeholder (CANVAS-32): `Drag a Block from the palette or press Ctrl+Space.` It names both ways to add a Block, the palette and Quick Insert, and is the only text in the placeholder.
:::

## Toolbar

::: basics
The buttons at the top save your work, undo a change, and start or stop a run. They change with the state of the run.

::: details
These buttons are on the left, and none of them works during a run:

| Button | What it does | When it works |
|---|---|---|
| Close, the cross | Closes the Test or the Function. It clears the canvas, the Console, the status and the files of the run. With unsaved changes or the results of a run, WAVE [asks first](09-save-a-test.md#close-a-test). | When a Test or a Function is open, or a draft with changes |
| 'Save' | [Saves your changes](09-save-a-test.md). | With unsaved changes |
| 'Edit' | Changes the name, the description and the tags of the Test. | After the first save |
| Undo, Redo | [Takes a change back, or makes it again](08-undo-and-redo.md). | With a change to undo or redo |

During a run, 'Save' and 'Edit' show only their icons. Hold the pointer over an icon to see its name.

The environment button, 'Debug', the icon with two sliders and 'Run' are on the right. The icon opens the [Runtime Options](#start-a-run). While a Test runs, the icon stays, and 'Stop' and 'Focus Current' take the place of the other three. When a run pauses, you also get the buttons to go on Block by Block. [Debug a Test](../09-run-and-debug/05-debug-a-test.md) explains them.

::: design
The canvas toolbar provides primary actions for workflow editing and execution. It spans the full width of the canvas area, positioned as the TOP bar (above the breadcrumb bar).

**Toolbar Structure**: The toolbar organizes actions into logical groups separated by visual dividers:

| Group | Position | Contents | Purpose |
|-------|----------|----------|---------|
| Close | Left | Close | Dismiss workflow |
| Edit | Left (after Close) | Save | Persist changes |
| History | Left (after Edit) | Undo, Redo | Undo/redo history |
| Environment | Right | Environment selector | Runtime context selection |
| Execution | Right (after Environment) | Debug, Runtime Options, Run | Test execution controls |

**Left Side Layout**: Close | Save | Undo Redo (with separators between Close/Save and Save/History groups)

**Close Action**: The close button (×) dismisses the active workflow and leaves an empty canvas:

- Always visible on all canvas pages (including drafts)
- Asks first when there are unsaved or unpublished changes or a finished run (REQ-5.2.1.23 in the feedback-patterns design); a Function opened on its own closes the same way as a Test
- Clears the console, the run status and the files of what was open
- Clears the canvas and stays in the Workbench, ready for new work
- Disabled during execution (running/paused states)

An Edit button beside Save opens the name, the description and the tags of a saved test. It is disabled for a test that was never saved, and during a run.

**Toolbar Dimensions**: The toolbar maintains consistent sizing for visual stability:

| Property | Value | Rationale |
|----------|-------|-----------|
| Height | 48px, one row in every run state at a 1280px window and wider (CANVAS-250) | The canvas below keeps the same height idle, running and paused |
| Horizontal padding | 12px | Provides breathing room from panel edges |
| Button gap | 8px | Standard spacing between action buttons |
| Group gap | 16px | Visual separation between action groups |

**Action Button States**: Toolbar buttons reflect workflow and execution state:

| Button | Idle State | Running State | Paused State |
|--------|------------|---------------|--------------|
| Close | Enabled | Disabled | Disabled |
| Save | Enabled when dirty | Disabled | Disabled |
| Undo | Enabled when history available | Disabled | Disabled |
| Redo | Enabled when future available | Disabled | Disabled |
| Run | Enabled | Hidden | Hidden |
| Debug | Enabled | Hidden | Hidden |
| Stop | Hidden | Visible, enabled | Visible, enabled |
| Continue | Hidden | Hidden | Visible, enabled |
| Step Over | Hidden | Hidden | Visible, enabled |
| Step Into | Hidden | Hidden | Visible, enabled |
| Repeat Step | Hidden | Hidden | Visible, enabled |
| Skip Block | Hidden | Hidden | Visible; disabled on a branching block |
| Runtime Options | Enabled, between Debug and Run | Visible, enabled, right before Stop | Visible, enabled, right before Stop |
| Focus Current | Hidden | Visible, enabled | Visible, enabled |

While a run goes or is paused, Save and Edit show as icons only, with their names as tooltips.

Close is also disabled on an unsaved draft with no changes.

| Element | Component | Customization |
|---------|-----------|---------------|
| Save/Undo/Redo | `button` | Primary/icon, disabled states |
| Environment | `button` | Shows the chosen Environment and opens the shared Run dialog (ENV-1 through ENV-18) |
| Run/Debug | `button` + `dropdown-menu` | Split button pattern |
| Runtime Options | `button` + `popover` | Between Debug and Run, right before Stop during a run (RUN-10 through RUN-12, RUN-16, RUN-17) |
| Stop | `button` | Destructive variant |
| Status | `badge` | Idle/Running/Paused/Passed/Failed |
| Debug controls | `button` + `tooltip` | Step Over, Step Into, Repeat Step, Continue, Skip Block, Stop, Focus Current; all icon-only with tooltips when their labels do not fit one row (CANVAS-250) |
:::

## Start a run

::: basics
Pick an environment in the toolbar, then click 'Run'. Click 'Debug' instead to go through the Test Block by Block.

::: details
1. Click the environment button. It shows the name of the chosen [environment](../09-run-and-debug/02-environments.md), or 'Select Environment'.
2. Click an environment in the window that opens. WAVE keeps your choice for as long as the browser tab is open.
3. Click 'Run' or 'Debug'. Without an environment, WAVE asks you for one first. A new Test must be saved once before it can run.

Both buttons run what you have open: the Test, or the Function that you opened inside it. The arrow on each button also lets you run or debug the whole Test. [Run a Test](../09-run-and-debug/01-run-a-test.md) explains these choices.

The icon with two sliders, between 'Debug' and 'Run', opens the 'Runtime Options':

- **For 'Run' and 'Debug'**: 'Log Level', 'Reset State on Run' and 'Pause on Errors'.
- **For 'Debug' only**: 'Pause on First Block'.

The icon is blue while an option is on, or after you changed the log level. A change holds until you close the Test or the Function.

'Manage Defaults' opens the page 'Workbench' under 'General' in [Settings](../14-settings/index.md#workbench-defaults), with the values that each Test starts with. While an option differs from its default, you can click the arrow 'Restore Defaults' to go back. [Debug a Test](../09-run-and-debug/05-debug-a-test.md#pause-without-a-breakpoint) tells what the options do.

To run one Block, or the Test from one Block on, right-click the Block. See [Run one Block or part of a Test](../09-run-and-debug/06-run-one-block.md).

::: design
**Environment Button**: A button in the toolbar, with no chevron, opens the Environment window (REQ-5.2.1.28 One Environment list in every picker):

- Shows the name of the chosen Environment, or `Select Environment` when none is chosen
- Opens the window on click; a click on an Environment picks it and closes the window
- With no Environment chosen, Run and Debug open the same window with Run or Debug as its button, and the chosen Environment shows on the toolbar button; the scope dropdowns stay disabled until one is chosen
- The choice is kept for the browser session

**Split Button Pattern**: Run and Debug actions use split button design for scope selection:

- Primary click executes the currently-opened scope (sub-block when the user has drilled in, the test otherwise)
- Dropdown arrow reveals scope options (Run Scope, Run All)
- Visual indicator distinguishes primary action from dropdown trigger

"Run Scope" targets only the currently-opened scope; "Run All" always targets the outermost parent test from its Start node, regardless of where the user is viewing. Per-element execution (single-element runs and partial-graph "from Here" runs) lives on the right-click context menu, not on this split button - see [Run one Block or part of a Test](../09-run-and-debug/06-run-one-block.md) for the menu inventory.

**Runtime Options**: One button between Debug and Run opens the options of both (REQ-3.2.1.2 in Execution Monitoring):

- `Log Level`, `Reset State on Run` and `Pause on Errors`, for Run and Debug
- `Pause on First Block`, under the heading `Debug`, for Debug only
- `Manage Defaults`, which opens the Workbench page of Settings > General, and `Restore Defaults`, shown while an option differs from its default
- The button is blue while an option is on or Log Level was changed
- A change holds until the Test or Function is closed

Run and Debug start only a test that was saved at least once. For an unsaved draft, a notice asks to save the test first.
:::

## See where you are and go back

::: basics
The bar under the toolbar shows the name of the Test, and of the Suite that you came from. Click the arrow to go back.

::: details
The path in the breadcrumb bar shows how you came to the Test. Each part has the same icon as in the sidebar. The last part is the Test itself, and every part before it is a link.

| How you came | Path | Where the back arrow goes |
|---|---|---|
| An unsaved draft | `Draft Workflow` | There is no back arrow. |
| From the list of Tests, or from another page | Test | The list of Tests |
| From a Suite | Suite / Test | The Suite |
| From a Regression, through a Suite | Regression / Suite / Test | The Suite. Its own back arrow goes to the Regression. |
| A run of one Test | Executions / Test | The page 'Executions' |
| A Test in the run of a Suite | Executions / run of the Suite / Test | The run of the Suite |
| A Test in the run of a Regression | Executions / run of the Regression / run of the Suite / Test | The run of the Suite |

The last three rows are for a tracked run that goes on when you open the Workbench. When your tab [keeps the result](../09-run-and-debug/04-watch-a-run.md#when-a-run-ends) after the end, the path stays too. A tracked run is a run that you started from a list, or from the page of a Suite or a Regression, or that an AI assistant started. See [Watch a run](../09-run-and-debug/04-watch-a-run.md#open-a-run-in-the-workbench).

The back arrow does not ask about unsaved changes. WAVE keeps them as a [draft](09-save-a-test.md#get-unsaved-work-back), and the Test stays open in the Workbench.

When you open a Function inside the Test, the path gets one more part. The back arrow then leads out of the Function, one level at a time. The back button of your browser returns to the place where you opened the Function. One click is enough, also after 'Focus Current' opened several Functions at once. See [Use a Function in a Test](../08-functions/02-use-a-function.md#open-a-function).

When the path is too long for the bar, WAVE replaces every part before the Test with one button, `...`. Click it to see these parts in a list, each one a link. When the name of the Test is still too long, WAVE cuts it. Hold the pointer over the name, or move the focus to it, to read it whole.

::: design
The breadcrumb bar provides navigation context and workflow status. It appears BELOW the toolbar (second bar from top), spanning the full canvas width.

**Breadcrumb Structure**: The bar organizes into distinct functional regions:

| Region | Position | Contents | Purpose |
|--------|----------|----------|---------|
| Navigation | Left | Back arrow, entity path | Context and navigation |
| Status | Center-right | Test Data chip, Artifacts chip (count badge), Reset action, status indicator | Workflow/execution state and the session's file surfaces |

**Breadcrumb Dimensions**: The bar maintains compact vertical presence:

| Property | Value | Rationale |
|----------|-------|-----------|
| Height | 36px | Minimal but readable |
| Horizontal padding | 12px | Aligns with toolbar |
| Icon size | 16px | Matches text scale |

**REQ-5.2.1.25** Entity Path Display

The breadcrumb is contextual - it reflects how the user reached the workbench, not a derived canonical path. Two top-level mode families share the same visual structure: navigation-origin (when editing a test) and execution-context (when viewing a tracked execution).

Each entity segment carries a leading entity-type icon that matches the application sidebar so users build one mental model for "what kind of thing this is":

| Entity | Icon | Color token |
|--------|------|-------------|
| Executions (list page) | `Play` | #60A5FA |
| Regression | `GitBranch` | #A78BFA |
| Suite | `FolderKanban` | #F59E0B |
| Test | `TestTubeDiagonal` (alias `TestTube2`) | #4ADE80 |

The last segment is non-interactive (it represents the current page). All preceding segments are clickable links to their entity detail page; hover affordance is the same ghost-button treatment as the canvas toolbar's Save / Edit buttons (transparent at rest, `var(--color-bg-subtle)` rounded pill on hover, 150ms transition, no underline). Separators are `/` in muted text color between segments.

Navigation-origin path formats (no tracked execution is loaded):

| Origin | Path Format | Notes |
|--------|-------------|-------|
| Draft (unsaved) | "Draft Workflow" | No back arrow - nothing to return to. |
| Tests-origin (any list page) | "{Test Name}" | Single non-link segment. |
| Suite-origin (opened from a suite detail page) | "{Suite Name} / {Test Name}" | Suite name is a link to `/suites/{id}`. |
| Regression-origin (opened from regression -> suite -> test) | "{Regression Name} / {Suite Name} / {Test Name}" | Both Regression and Suite are links. |

Execution-context path formats (the loaded workbench session is a tracked execution - the breadcrumb root becomes "Executions", which is the list page, not a specific entity):

| Execution shape | Path Format | Notes |
|-----------------|-------------|-------|
| Standalone Test execution | "Executions / {Test Name}" | "Executions" links to `/executions`. Test name is non-interactive (current page). |
| Suite child execution (a Test running as part of a Suite execution) | "Executions / {Suite Execution Name} / {Test Name}" | Middle segment links to `/executions/{parentExecutionId}`. |
| Regression child execution (Test running inside a Suite-of-a-Regression execution) | "Executions / {Regression Execution Name} / {Suite Execution Name} / {Test Name}" | Both intermediate segments are links to their respective execution detail pages. |

Origin context is propagated by the source page when navigating to the workbench. The Suite detail page appends `?suiteId=<id>` and forwards `regressionId` if present; the Regression detail page appends `?regressionId=<id>` when navigating to a suite. The workbench reconstructs the path from these query parameters plus the loaded session's execution context.

**REQ-5.2.1.25** Back Arrow Behavior

The back arrow navigates exactly one step up the breadcrumb hierarchy as the user reads it left to right. The back-arrow target is the parent closest to the last segment:

| Mode | Back target |
|------|-------------|
| Draft | (hidden) |
| Tests-origin | `/tests` |
| Suite-origin | `/suites/{suiteId}` |
| Regression-origin | `/suites/{suiteId}?regressionId={regressionId}` (suite detail preserves regression context; the suite's own back arrow then returns to the regression) |
| Standalone Test execution | `/executions` |
| Suite child execution | `/executions/{parent_execution_id}` |
| Regression child execution | `/executions/{suite_exec_id}` (one step up from the test exec) |

The back arrow is a link when it opens a page (REQ-5.2.1.5 View State in the Page Address). It asks nothing about unsaved edits, because leaving the Workbench for another page keeps the canvas; inside a Function it goes up one level (FN-BC-4).

**REQ-5.2.1.25** Overflow Handling (workbench-specific)

The bar must keep the right-side Reset + Status indicator visible at all viewport widths. When segment content exceeds the available left-half width, the breadcrumb cascades through three states:

1. **Full**: all segments render with their icons + labels. Activated when the total content width plus a comfortable buffer fits the left-half allocation.
2. **Collapsed**: ALL parent segments (regardless of count) collapse into a single actionable ellipsis button (`...`). The leaf segment renders in full. Clicking the ellipsis opens a popover listing each parent with its icon + name; each row is a clickable link to its detail page. The popover uses the same shared component as the Suite Detail collision-resolution modal's entity list.
3. **Truncated leaf**: after collapse, if the leaf still overflows, it truncates with `text-overflow: ellipsis`. On hover or keyboard focus, the full leaf name surfaces in a multiline tooltip - same shared component and visual contract as truncated name cells in list pages. The tooltip is observer-gated and appears only when the leaf actually clips.

The collapse-then-truncate cascade is preferred over per-segment shrinking because it preserves the user's most relevant context (the current entity name) and never displays a row of nested ellipses.
:::

## Status and Reset

::: basics
The right end of the bar shows the status of the run, such as 'Running' or 'Failed'. After a run, click 'Reset' and pick what to clear.

::: details
The status is 'Idle' when nothing has run. During a run it is 'Running' or 'Paused', and after a run it is 'Passed', 'Failed', 'Stopped' or 'Skipped'. Each one has a color. [Watch a run](../09-run-and-debug/04-watch-a-run.md#status-of-the-whole-run) lists them.

'Reset' works while the canvas or the Console holds something of a run, and no run goes on there. It always opens the window 'Reset Session?' first. A reset clears the states of all Blocks and sets the status back to 'Idle'. In the window, you choose whether these go too: the lines in the Console, the values that you set by hand, and the [files](../11-results/03-artifacts.md) of the run. A reset does not change the Test, its Blocks or their connections. In a tab that only watches, it clears [that tab alone](../09-run-and-debug/04-watch-a-run.md#when-a-run-ends).

Two more buttons are beside 'Reset', and each one opens the files of your work:

- **'Test Data'** opens the [data files](../11-results/04-test-data.md) of the Test.
- **'Artifacts'** opens the [files that your runs made](../11-results/03-artifacts.md#see-the-files-of-a-run-in-the-workbench) in this Workbench session. A number on it shows how many there are.

These two and 'Reset' are not there when you look at a past run. A Function that you opened on its own has no 'Test Data', because such a Function has no test data. A Function that you opened inside a Test has it.

::: design
**REQ-5.2.1.25**

**Status Indicator**: The status region displays current workflow state:

| State | Display | Color | Additional Elements |
|-------|---------|-------|---------------------|
| Idle | "Idle" | Muted gray | "Reset" action link, on only while the canvas or the Console still holds run state |
| Running | "● Running" | Blue | Pulsing dot animation |
| Paused | "● Paused" | Amber | Static dot |
| Passed | "● Passed" | Green | "Reset" action link |
| Failed | "● Failed" | Red | "Reset" action link |
| Stopped | "Stopped" | Muted gray | "Reset" action link |
| Skipped | "Skipped" | Amber | "Reset" action link |

**Reset Action**: The Reset button is always visible on the right side of the breadcrumb bar:

- Opens the Reset window, which always asks (REQ-5.2.1.23 in the feedback-patterns design)
- Clears all element execution states and returns the workflow to Idle status
- Clears the console lines, the values set by hand and the files as chosen in the window
- Does not affect workflow structure or connections
- Positioned left of status indicator
- **Always visible** but **disabled** while a run is running or paused there, and when neither the canvas nor the Console holds run state
- **Enabled** otherwise: after execution completes (passed, failed, stopped, skipped), and while anything a run left is still there
- In a tab that only watches, clears that tab alone and never the holder's session (RESET-8)

**Right Cluster**: The right side of the bar reads, left to right, Test Data chip, Artifacts chip (with a count badge whenever the session holds artifacts), Reset, then the status indicator. Both chips share Reset's gating - present on the live Workbench canvas, absent on historical and read-only canvases (TDATA-3, ARTIF-14). A Function opened on its own has no Test Data chip, to read or to edit, because such a Function has no test data; a Function opened from inside a Test keeps it. The chips and the sheets they open are described in [Artifacts](../11-results/03-artifacts.md) and [Test Data and file paths](../11-results/04-test-data.md).
:::

::: design
## Design decisions

### Empty state

| ID | Decision |
|----|----------|
| CANVAS-29 | Start node visible, static |
| CANVAS-30 | Onboarding hint below Start node |
| CANVAS-31 | Dotted ghost connector from Start to placeholder |
| CANVAS-32 | Placeholder: hint text `Drag a Block from the palette or press Ctrl+Space.`, the same for an empty Test and an empty Function |
| CANVAS-33 | "Idle" status (`--color-text-muted`) for unexecuted tests |
| CANVAS-34 | URL: `/workbench` for a new test canvas; with a Test open it holds the Test and the Function the user is inside (REQ-5.2.1.5 Workbench Address) |

### Workbench page

| ID | Decision |
|----|----------|
| WORKBENCH-1 | Same as Test Canvas with different context |
| WORKBENCH-3 | Breadcrumb: "{Test Name}", or "Draft Workflow" for an unsaved draft |
| WORKBENCH-4 | URL: `/workbench` |
:::
