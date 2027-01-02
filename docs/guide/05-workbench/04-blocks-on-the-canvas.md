# Blocks on the canvas

::: basics
Each Block of a Test is a card on the canvas. The card tells you what the Block is, whether it is ready to run and how it ended in the last run.

::: details
Each plugin, control and Function is a card of the same shape. From top to bottom, a card has these parts:

- The input at the top, where connections from earlier Blocks arrive.
- The body, with the icon, the name and the description.
- The status bar, with badges on the left and buttons on the right. The badges tell you when a setting is missing or wrong, and how the Block ended in the last run.
- One or more outputs at the bottom, where connections to the next Blocks start.

The color of the icon shows the type of the Block. The green Start Block marks where the flow begins. It has a play icon, and no badges or buttons. A [Note](../../blocks/02-controls/12-note.md) is the one card that looks different, because it shows your text.

::: design
Every plugin, control, and Function on the canvas renders through a single shared element-node component. There are no per-plugin or per-control body variations beyond the data displayed; the card shape, the persistent status bar, the body layout, and the resize behavior are uniform across the entire palette. Plugins, controls, and Functions differ only in icon, title source, configuration content, and a small set of variant slots in the status bar - never in the visual contract of the card itself. The Note variant is the single explicit exception and is described in [Note](../../blocks/02-controls/12-note.md).

The card is a three-region structure stacked top to bottom: input handle row, body (icon + title + optional description), and a persistent status bar at the bottom. The status bar is always visible; selection does not morph it.
:::

## Name and description

::: basics
The name says what the Block is. Add a short description to say what it does in this Test.

::: details
WAVE names a new Block after its type, such as 'Helm Upgrade'. When the canvas already has that name, WAVE adds a number, such as `Helm Upgrade_1`. A Function shows the name that it got when it was created. You can change the name and the description in the [window of the Block](05-block-window.md).

The description is optional. Use it to say what this Block does in this Test. It can have several lines and up to 64 characters. The card shows it below the name, in gray. When you clear the description, its row goes away.

The card shows at most two lines of the description. A longer text ends with `...`, and an arrow next to it shows or hides the rest. A wider card can show the whole text, and then the arrow goes away.

When you show or hide the rest with the arrow, the Test counts as changed, so you can save it. You can also [undo it](08-undo-and-redo.md). The notice then says `Undone: Expand description` or `Undone: Collapse description`.

::: design
The body holds a title row (icon + title) and, when set, a description row beneath it. The title source depends on the block kind; the description is a single optional field shared by all kinds.

| Field | Plugin / Control | Function | Note |
|-------|------------------|----------|------|
| Title source | Human-readable entity name from the registry (e.g. "HTTP", "If / Else", "Var Setter") - editable per instance | Function entity name (set when the Function is created) - editable per instance | The note text itself (rendered in the body, not in a separate title row) |
| Description | Optional, multiline, 64-character max, 2-line clamp in display | Same as plugin/control | Not applicable - Notes have no separate description field |

Titles are rendered as human-readable display strings supplied by the registry, not as identifiers. Snake_case (`http_client`), camelCase (`httpClient`), or kebab-case (`http-client`) forms are reserved for the entity's internal id; they never appear in the title row on the canvas. The registry is responsible for supplying a display string for every entity kind.

When another Block on the canvas has the name already, WAVE adds the lowest free number, such as `Helm Upgrade_1`.

The description is a per-instance freeform string the test author uses to annotate what THIS instance does in THIS test. It is displayed below the title in muted text and clamps to two lines; long descriptions end with an ellipsis. Whether the description fits is measured against the full width of its row, and room for the expand chevron is set aside only when the text overflows that width. So the whole description shows, with no chevron, as soon as the card is wide enough for it: widening a card past that point shows the whole text at once, the same as after a reload. Clearing the description hides the row and reverts the body to title-only height.

Expanding or collapsing a description with its chevron is an edit like a resize: it marks the test changed, so Save enables, and is one undo step, also inside a drilled Local Function. The undo toast and the screen reader name the step `Undone: Expand description` or `Undone: Collapse description`, and `Redone: Expand description` or `Redone: Collapse description` (REQ-5.2.1.24).

The title is bold, the description is muted; the two never compete visually. The title starts as the registry-supplied display string, and the user can edit it per instance in the configuration modal.
:::

## Badges and buttons

::: basics
The bar at the bottom of a Block is always there. A red triangle on the left means that a setting is missing or wrong. The gear icon on the right opens the window of the Block, and `⋮` opens a menu.

::: details
The bar at the bottom of a Block is always there, and it looks the same when you select the Block. The badges are on the left:

| Badge | What it means |
|---|---|
| [Red triangle](10-check-a-test.md#the-red-triangle-on-a-block) | A required setting is missing, or a value is not valid. Point at the triangle to see which settings are wrong. |
| Amber triangle | The Block is set to [show its secrets](../07-secrets/01-masking-and-reveal.md#show-the-secrets-of-one-block) in the Console. The red triangle hides this one. |
| `L` or `S` on a Function | A Local or a Shared [Function](../08-functions/02-use-a-function.md). |
| `R` or `L` in a [Remote Execution](../../blocks/04-remote/04-remote-execution.md) | The Block runs on the remote host (`R`) or on the WAVE host (`L`). |
| A word, such as `PASS` | The state of the Block, as [Run states](#run-states) tells. |

The buttons are on the right:

| Button | What it does | Another way |
|---|---|---|
| Gear icon, 'Configure' | Opens the window of the Block. | `Enter`, or double-click the Block |
| `⋮`, 'More options' | Opens the [menu of the Block](#right-click-menus). | Right-click the Block |
| Arrow right, 'Open' | Opens the canvas inside a Function. Only a Function has this button. | `Ctrl+Enter` |

Point at a button to see its name and its key or mouse action.

The canvas does not show the version of a Block. An arrow up beside the gear icon means that a newer version is published. Pick the version in the window of the Block.

A red dot in the top right corner of the body marks a breakpoint. The dot is only a sign. To set or clear the breakpoint, pick 'Toggle Breakpoint' in the menu of the Block. [Debug a Test](../09-run-and-debug/05-debug-a-test.md) tells how breakpoints work.

::: design
**Persistent status bar (not a selection affordance)**: Every block (plugin, control, Function, Note) carries a persistent status bar at the bottom of the card. The bar is always visible and never appears or disappears on selection. The bar's badge cluster (left) and action cluster (right) - including the cog (Configure), kebab (context menu), version-update arrow, and Function dig-in - are described in [Badges and buttons](#badges-and-buttons). Selection does not change the bar's contents or its visibility.

The status bar sits at the bottom edge of the card and is always visible. Selection adds a dashed halo around the card but does not change the bar's contents or visibility. The bar has two clusters: badges on the left, action cluster on the right. The right edge of the action cluster is anchored to the card's right edge regardless of how many badges sit on the left.

**Left cluster (badges).** Render order, left to right:

1. **Validation alert** - shown when the block has live validation issues (required parameter missing, invalid output-binding type, etc.). Tooltip lists the offending parameter names. Color: destructive (red).
2. **Local / Shared (Function only)** - single-letter `L` (Local, slate) or `S` (Shared, indigo) indicating the Function's lifecycle state. Hover tooltip names the state. Hidden for plugins, controls, and Notes.
3. **Run state** - mutually exclusive: PASS (green), FAIL (red), SKIP (amber), WARN (amber, the block hit a failure it was configured to record and continue past, so the run went on), RUNNING (cyan), PAUSED (amber, debug breakpoint hit), STOPPED (orange, the run ended before this block finished - stopped by the user, by a restart of WAVE or by a reset of the session, or cut off when the section around it ended), DISABLED (neutral). Only one run-state badge is visible at a time. While RUNNING is active, the run-state ring outside the card pulses slowly; while DISABLED is active, the entire card renders in grayscale at opacity 0.55. Idle state shows no run-state badge.

An amber triangle shows on a Block that is set to show its secrets in the Console, unless the red one shows.

In the body of a Remote Execution, a badge tells where the Block runs: R for the remote host, L for the WAVE host.

**Right cluster (action cluster).** Render order, left to right:

1. **Version-update arrow** - shown only when a newer version of this entity is published. Click target opens the version upgrade flow (out of scope for the visual structure itself).
2. **Cog** - opens the element configuration modal.
3. **Kebab** - opens the per-block context menu (Run, Debug, Edit/Duplicate/Copy/Cut/Unlink, Disable/Skip, Toggle Breakpoint, Delete). The same menu is also surfaced via right-click on the card body.
4. **Dig-in (Function only)** - opens the Function's inner canvas in the same Workbench page. Hidden for plugins, controls, and Notes.

Slots present in the layout but not applicable to the current block kind (`L`/`S` and dig-in for non-Function kinds, version-update arrow when no newer version exists) collapse to zero width so the visible clusters compact tightly without leaving holes.

The breakpoint marker is a 12-pixel filled-red circle positioned at the top-right corner of the body, intentionally outside the status bar. It is a status indicator, not an interactive control - setting and clearing the breakpoint happens through the kebab menu's "Toggle Breakpoint" entry. The marker's position never overlaps the input handle row above the body because the body's TR corner sits below the handle layer.

The version string does not appear on the canvas. The configuration modal header is the single surface that names the version; the ver-update arrow in the action cluster is the only canvas hint that a newer version is available. Hovering individual badges or action-cluster buttons summons each control's own tooltip (`"Configuration incomplete: ..."`, `"Local Function"`, etc.).

Each action-cluster button's tooltip names the action and, beside it, the input that reaches it - so the canvas teaches its own shortcuts instead of hiding them in the hint popover. The input is rendered as a key badge, or as a pointer badge where the affordance is a mouse gesture rather than a key.

| Button | Tooltip | Input badge |
|--------|---------|-------------|
| Cog | Configure | `Enter` |
| Kebab | More options | pointer badge - right-click |
| Dig-in | Open | `Ctrl+Enter` |

The kebab carries no key of its own because it opens the same menu right-clicking the card body opens; naming the gesture is truthful where inventing a shortcut would not be. Action-cluster tooltips are anchored below their button so they never cover the block's own title, which sits directly above the status bar.

Every interactive element in the status bar exposes an `aria-label` describing its action (`"Configure"`, `"More options"`, `"Toggle breakpoint"`, etc.). The badges expose `aria-label` describing their state (`"Configuration incomplete"`, `"Local Function"`, `"Running"`, `"Failed"`, ...). Keyboard focus traverses the card body, then each badge that carries a tooltip, then each button in the action cluster. The breakpoint marker is decorative and `aria-hidden`; the breakpoint state is announced through the kebab menu entry that toggles it.
:::

## Run states

::: basics
In a run, each Block shows its state, such as `RUNNING`, `PASS` or `FAIL`. The states stay after the run, so you can see where it went wrong. 'Reset' clears them.

::: details
A Block shows one state at a time:

| Badge | Color | What it means |
|---|---|---|
| `RUNNING` | Cyan | The Block runs now. The ring around the card pulses slowly. |
| `PASS` | Green | The Block passed. |
| `FAIL` | Red | The Block failed. |
| `WARN` | Amber | The Block met a failure that you set it to record. The run went on. |
| `SKIP` | Amber | You marked the Block to be skipped, or the Block itself ended as skipped, such as a [Halt](../../blocks/02-controls/10-halt.md) with the status `skipped`. |
| `PAUSED` | Amber | The run waits at this Block. |
| `STOPPED` | Orange | The run ended before this Block finished. You stopped the run, [WAVE restarted or the session was reset](../09-run-and-debug/01-run-a-test.md#when-wave-restarts-during-a-run), or the part around the Block ended first. |
| `DISABLED` | Gray | You disabled the Block. |

A ring around the card shows the state of a run too, as [Watch a run](../09-run-and-debug/04-watch-a-run.md) tells. A Block that the run passed by has only a gray ring and no badge. A Block that is idle, such as before the first run, has no ring and no state badge. When a run stops, each Block that was already done keeps its result.

### During a run

You can select a Block to see its state, but you cannot move it or change its settings. In its menu, the items that change the Test are gray. Some keys still change the canvas, as [When the keys work](07-keyboard-and-mouse.md#when-the-keys-work) tells. A drop from the [palette](02-tools-palette.md) adds no Block. The icon ['Runtime Options'](index.md#start-a-run) and the buttons 'Stop' and 'Focus Current' show above the canvas.

### After a run

The states and the lines in the [Console](../09-run-and-debug/07-console.md) stay on the Test that you ran last, for as long as it is open. When you open another Test, its canvas is clean and its Console is empty.

'Reset' clears the states. It is above the canvas, beside the state of the whole Test, and in the right-click menu of the canvas. Both open the window 'Reset Session?', where you pick what else to clear. Both are off while a run goes on, and when nothing of a run is left. [Status and Reset](index.md#status-and-reset) tells more.

::: design
**Test-Level**: Idle=`--color-text-muted`, Running=`--color-primary`, Passed=`--color-success-text`, Failed=`--color-error-text`, Stopped=`--color-text-muted`, Paused=`--color-warning-text`

A Test that a Halt ended as skipped shows the state Skipped.

`SKIP` shows on a Block that is marked to be skipped, and on a Block that itself ended as skipped, such as a Halt with the status `skipped`. A Block that the run passed by has a gray ring and no badge.

**Selection During Execution**: During workflow execution (running or paused states), selection remains functional but with restricted capabilities. Users can select elements to view their state but cannot modify them. The action row adapts to show only applicable actions for the current execution state.

During a run, a drop from the palette adds no Block.

**Canvas Context Menu Reset**: The canvas right-click context menu includes a Reset option that clears execution state, returning the workflow to idle status without modifying workflow structure. Reset follows the same availability rules as the breadcrumb bar Reset button:

| Execution Status | Reset Availability |
|-----------------|-------------------|
| Idle | Enabled only while the canvas or the Console still holds run state |
| Running | Disabled |
| Paused | Disabled |
| Passed | Enabled |
| Failed | Enabled |
| Stopped | Enabled |
| Skipped | Enabled |

In a tab that only watches, Reset clears that tab alone (RESET-8).

Activating Reset from the context menu opens the same Reset window as the breadcrumb bar Reset (REQ-5.2.1.23 in [Errors and confirmations](../../ui-design/04-feedback/03-errors-and-confirmations.md)). After confirmation, all element execution states clear, what is ticked in the window clears with them, and the workflow returns to idle status.
:::

## Select Blocks

::: basics
Click a Block to select it, or go to it with `Tab` and press `Enter`. A selected Block has a dashed outline.

::: details
A selected Block has a dashed outline. Nothing else on the card changes. A Block where the run is paused shows no outline.

Click a Block to select it. To select with the keyboard, press `Tab` while no Block is selected to go to a Block, then press `Enter`. [Keyboard and mouse](07-keyboard-and-mouse.md#select-and-move-with-the-mouse) tells how to select several Blocks and how to clear the selection. It also lists the [keys](07-keyboard-and-mouse.md#edit-with-the-keyboard) that change the selected Blocks.

The selection goes away when you reload the page.

`Tab` also goes to the badges and buttons of a Block, after its body. A screen reader reads the name of each one.

::: design
Element selection provides visual feedback to identify which workflow element is currently active for editing operations. The selection model supports single-element selection with clear visual distinction from other elements.

**Selection Activation**: Clicking on any workflow element (a plugin, control or Function block) selects it, making it the active element for editing operations. Clicking the canvas background deselects all elements. The selection state is mutually exclusive - selecting one element deselects any previously selected element.

**Multi-Selection**: Ctrl-click (Cmd-click on macOS) adds elements to the current selection without deselecting others. Multi-selection enables bulk operations like delete or move on groups of elements.

**Selection Visual Treatment**: Selected elements display a distinctive halo effect to differentiate them from unselected elements:

| Visual Property | Value | Purpose |
|-----------------|-------|---------|
| Outline style | Dashed | Distinguishes from the run-state ring |
| Outline width | 2px | Visible without overwhelming |
| Outline offset | 4px | Creates halo effect around element |
| Outline color | White (dark theme), border-strong (light) | Maintains visibility on both themes |

Selecting a block adds a dashed halo around the card (2 pixels, white in dark theme, border-strong in light, 4-pixel offset), which sits outside the run-state ring. A paused block shows no halo (CANVAS-81). The halo is the only chrome change; the status bar, badges, action cluster, breakpoint marker, and description visibility are unaffected by selection. Multi-select uses the same halo on each selected card. Click-drag of the canvas background clears the selection.

**Keyboard Selection**: Keyboard users navigate between elements using Tab key. Enter key selects the focused element. Escape key deselects all elements.

**Selection State Persistence**: Selection state is ephemeral - it does not persist across page navigation or browser refresh. Selection is purely for in-session editing operations.

**Edge Keyboard Interaction**: Canvas-level keyboard shortcuts enable efficient edge and element management. Keyboard events fire in the whole Workbench (not during modal, input, or search interactions):

| Key | Selection State | Behavior |
|-----|----------------|----------|
| Delete | Edge(s) selected | Remove selected edges |
| Delete | Block(s) selected | Remove selected blocks and their connected edges |
| Delete | Mixed selection | Remove all selected edges and blocks |
| Backspace | Edge(s) selected | Remove selected edges (same as Delete for edges) |
| Backspace | Block(s) selected | Disconnect: remove all edges connected to selected blocks without deleting the blocks |
:::

## Right-click menus

::: basics
Right-click a Block, a connection or the empty canvas to see what you can do there.

::: details
The menu of a Block opens with a right-click or with the `⋮` button. An item that you cannot use at the moment is gray.

| Item | What it does | Key |
|---|---|---|
| Run Current | Runs only this Block. | |
| Run from Here | Runs the Test from this Block on. | |
| Debug Current | Debugs only this Block. | |
| Debug from Here | Debugs the Test from this Block on. | |
| Toggle Breakpoint | Sets or clears a breakpoint. | |
| Duplicate | Adds a second Block like this one. | `Ctrl+D` |
| Copy | Keeps a copy of the Block to paste. | `Ctrl+C` |
| Cut | Removes the Block and keeps a copy to paste. | `Ctrl+X` |
| Unlink | Removes all connections of the Block. | `Backspace` |
| Disable, Skip | Leaves the Block out of a run, as [Disable or skip a Block](#disable-or-skip-a-block) tells. | |
| Delete | Removes the Block. | `Delete` |

On macOS, use `Cmd` in place of `Ctrl`. [Run one Block or part of a Test](../09-run-and-debug/06-run-one-block.md) tells more about the first four items.

The menu of a Function has more items, above the others:

- 'Open' shows the Blocks inside, as the arrow on its bar does.
- A Local Function has 'Publish to Library'.
- A Shared Function has 'Edit' and 'Make Local…'. While you edit it, 'Publish' and 'Drop changes' take their place. [Publish a Function](../08-functions/04-publish-and-versions.md) tells about them.

The menu of the empty canvas has these items:

| Item | What it does | Key |
|---|---|---|
| Paste | Pastes what you copied or cut, at the place that you clicked. | `Ctrl+V` |
| Select All | Selects everything on the canvas. | `Ctrl+A` |
| Fit View | Fits the whole canvas into the view. | |
| Unskip All | Takes the skip mark off all Blocks. | |
| Enable All | Enables all disabled Blocks. | |
| Reset | Opens the window that clears the [run states](#run-states). | |

Below them are 'Clear Breakpoints', 'Pause on Errors' and 'Pause on First Block', which [Debug a Test](../09-run-and-debug/05-debug-a-test.md) describes. For the menu of a connection, see [Connections between Blocks](#connections-between-blocks).

::: design
**Context Menus**: Right-click context menus are available on three canvas targets:

| Target | Menu Content | Trigger |
|--------|-------------|---------|
| Element (block) | Same actions as kebab (⋮) menu - Execution, Edit, State, Delete groups | Right-click on block |
| Canvas (empty area) | Paste, Select All, Fit View, Unskip All, Enable All, Reset, Clear Breakpoints, Pause on Errors, Pause on First Block | Right-click on background |
| Edge (connection) | Edge type, Delete | Right-click on edge |

The element context menu mirrors the kebab menu structure. Actions that have corresponding keyboard shortcuts display the shortcut label right-aligned in muted text, adapting to the user's platform (Ctrl on Windows/Linux, ⌘ on macOS):

| Group | Actions | Shortcut Label | Purpose |
|-------|---------|---------------|---------|
| Execution | Run Current, Run from Here, Debug Current, Debug from Here, Toggle Breakpoint | - | Direct execution controls |
| Edit | Duplicate, Copy, Cut, Unlink | ⌘D/Ctrl+D, ⌘C/Ctrl+C, ⌘X/Ctrl+X, Backspace | Clipboard operations |
| State | Disable, Skip | - | Execution modifiers |
| Delete | Delete (destructive) | Del | Element removal |

The menu of a Function starts with Open. After it, a Local Function has Publish to Library. A Shared Function has Edit and Make Local, or Publish and Drop changes while a person edits it.

The canvas context menu also displays shortcut labels:

| Action | Shortcut Label | Purpose |
|--------|---------------|---------|
| Paste | ⌘V / Ctrl+V | Clipboard paste |
| Select All | ⌘A / Ctrl+A | Select all elements |
| Fit View | - | Fit canvas to viewport |
| Unskip All | - | Remove skip from all blocks |
| Enable All | - | Enable all disabled blocks |
| Reset | - | Clear execution state |

Paste in this menu puts the Blocks at the place of the click.
:::

## Connections between Blocks

::: basics
A connection is the line from one Block to the next one. Click a connection to select it. Right-click it to change its shape or to delete it.

::: details
A connection starts at an output at the bottom of one Block and ends at the input at the top of the next one. The settings of a Block decide how many outputs it has. The inputs and outputs are always there, and each one shows a ring when you point at it.

Click a connection to select it. `Ctrl`-click adds more connections to the selection. A click on a connection clears the selection of all Blocks, and a click on a Block clears the selection of all connections. A click on the empty canvas clears both.

| State of the connection | How it looks |
|---|---|
| Normal | A solid line. |
| Selected | A thicker gray line. |
| The run took it | A green line, or a red one from a fail lane. |
| The run did not take it | A dimmed line. |
| Start does not reach it | A dimmed line, also before a run. |

Right-click a connection to pick its shape: 'Bezier', 'Smoothstep', 'Step' or 'Straight'. A check mark shows the shape that it has now. A new connection has the shape 'Bezier'. The same menu has 'Delete', and the `Delete` key does the same for a selected connection.

[Place and connect Blocks](03-place-and-connect-blocks.md#connect-blocks) tells how to make, move and replace a connection.

::: design
**Connection Handle Visibility**: Selection does not affect connection handle display:
- Unselected elements: Input and output handles visible
- Selected elements: The same handles, unchanged
- Hover state: A ring marks a handle on mouse hover for edge creation

Input and output handles attach to the top and bottom edges of the body. Their counts and positions are dictated by the element's parameter declarations and branching mode (where applicable). Handles are independent of the status bar; the status bar sits below the body and never overlaps a handle.

**Edge Selection**: Edges (connections between elements) support selection independently from block selection. Clicking an edge selects it; clicking the canvas background deselects. Ctrl-click adds edges to the selection. Edge selection and block selection are mutually exclusive - selecting an edge deselects all blocks and vice versa. This prevents ambiguous behavior when pressing Delete.

| Edge State | Visual Treatment |
|------------|-----------------|
| Default | Solid stroke, `--color-border-strong`, 2px width |
| Selected | Neutral gray (zinc-400) stroke, 3px width |
| Hover | Slightly lighter stroke, pointer cursor |
| Executing | Taken by the run: green, or red on a fail lane. Not taken: dimmed |

A connection that Start does not reach is dimmed too, also before a run.

The edge context menu provides edge type selection and Delete:

| Action | Indicator | Shortcut Label |
|--------|-----------|---------------|
| Bezier | Check icon if active | - |
| Smoothstep | Check icon if active | - |
| Step | Check icon if active | - |
| Straight | Check icon if active | - |
| *(separator)* | - | - |
| Delete | - | Del |

The default edge type is Bezier (maps to React Flow's `default` type). Edges with no type or `"default"` type show Bezier as active.
:::

## Disable or skip a Block

::: basics
Right-click a Block and pick 'Disable' or 'Skip'. A disabled Block stays out of every run until you enable it again. A skip ends with the run, and WAVE never saves it.

::: details
Right-click the Block and pick 'Disable' or 'Skip'. A run does not execute a disabled or a skipped Block:

| | Disable | Skip |
|---|---|---|
| Use it to | Take a Block out of the Test for a longer time, but keep it on the canvas. | Pass a Block by for the moment. |
| How long it lasts | WAVE saves it with the Test. | It ends when a run ends, or when you open the Test again. WAVE never saves it. |
| How the Block looks | The whole card is gray and faded, with the badge `DISABLED`. | Only the icon and the name are gray. The card is not faded, and it has the badge `SKIP`. |

A page reload while a run goes on or is paused in the Workbench keeps the skip marks. With no run, a reload clears them.

To undo it, open the menu of the Block again and pick 'Enable' or 'Unskip'. To undo many at once, right-click the empty canvas and pick 'Enable All' or 'Unskip All'. A disabled Block cannot be skipped too.

[Debug a Test](../09-run-and-debug/05-debug-a-test.md#skip-a-block) tells how to skip a Block while a run goes on.

::: design
**Element Disable State**: Disabling is a structural, design-time decision. Disabled elements remain on the canvas but are excluded from execution. Disabled state persists with the workflow across saves.

| Visual Property | Value |
|-----------------|-------|
| Opacity | 55%, in grayscale |
| Border | Same as idle |

**Element Skip State**: Skipping is a runtime, transient modifier. Skipped elements are bypassed during execution but remain structurally active. Skip state does not persist - it clears when a run ends or when the test is opened again. A page reload keeps it while a run is running or paused, because the mark is then part of that run, and clears it when there is no run.

| Visual Property | Value |
|-----------------|-------|
| Opacity | 100% |
| Border | Same as idle |

Both states show a badge in the status bar but differ in permanence and opacity. Disable signals structural exclusion; Skip signals temporary bypass.

A skipped Block has a gray icon and a gray name.

On a disabled Block, the menu shows Enable in place of Disable, and Skip is gray. On a skipped Block, it shows Unskip in place of Skip.
:::

## Width of a Block

::: basics
Select a Block and drag its left or right edge to make it wider. Its height follows its text.

::: details
Select a Block, then drag its left or right edge to set a width from 160 to 360 pixels. A Function is at least 192 pixels wide.

- **A Block that you place by hand** starts at 240 pixels, or wider when its lanes need more room.
- **A Block that an AI assistant makes from a [recipe](../13-ai-assistants/02-recipes.md)** starts wide enough for its name and its lanes, within the limits.

You cannot set the height of a Block. It follows the name and the lines of the description. A Note is different: you can change its width and its height, in every direction.

When you change a size, the Test counts as changed, so you can save it. Each drag is one step to undo or redo. The notice then says `Undone: Resize block` or `Undone: Resize note`.

WAVE saves the width, the description and whether the whole description shows, so the Test looks the same when you open it again. None of this changes how the Test runs.

When an AI assistant changes the Test with a recipe, a Block that WAVE recognizes keeps its place and its width. While the type of the Block stays the same, it also keeps two more things: whether the whole description shows, and which secrets you chose to reveal. A Note keeps the height that you gave it.

::: design
Element blocks have a width on creation that depends on how they were created, a width the user can resize within a range, and a height that follows their content: the body grows vertically only when the description is set or expanded. The status bar height is fixed.

| Aspect | Value |
|--------|-------|
| Width on creation, block placed by hand | 240 pixels, the canvas default, stored with the block; Function blocks too |
| Width on creation, block created from a recipe | Sized to fit its name, within the resize bounds |
| Width of a block with no stored width | Its minimum width |
| Minimum width | 160 pixels (192 pixels for a Function block) |
| Maximum width | 360 pixels |
| Body height, title only | 44 pixels |
| Body height, with description | 62.5 pixels with one description line, 79 pixels with two: the title row, a 4-pixel gap and 16.5 pixels per line; the description wraps to the card's width and shows at most two lines until it is expanded |
| Status bar height | 29 pixels: a 28-pixel bar and its 1-pixel bottom border |
| Card height, title only | 73 pixels, body and status bar |
| Card height, with description | 91.5 pixels with one line, 108 pixels with two; an expanded description adds 16.5 pixels for each further line |

A block placed by hand (a palette drop, Quick Insert, a new Local Function or a Function Library drop) starts at the canvas default width, which fits its auto-generated name in full, such as "Helm Upgrade" or "Helm Uninstall". That width is stored with the block like a hand resize, so it stays the same after a save and reload. When the block's handle row needs more than 240 pixels, it starts at the width its handles need, stored the same way. A block with no stored width draws at its minimum width, 160 pixels (192 pixels for a Function block), until the user widens it. A block created from a recipe carries the author's descriptive name from the start, so it is sized on creation to fit that name within the resize bounds. A control whose handle row needs more room than its name is stored at the width its handles draw, which is the width the canvas shows for it either way. The fitted width is stored with the block like a manual resize, and the auto-layout spaces columns by the stored widths so wide blocks never overlap side by side.

A selected card is resizable in width only, from its left and right edges, within the width bounds above; there is no corner, top or bottom grab area, and the grab areas carry no visible chrome, so the card's outline stays clean. A card's height is never set by hand: it follows the title and the description, which shows at most two lines until the user expands it. The canvas never stores a block height: a resize stores none, and a block height found in a saved test is dropped when the test opens, without marking the test changed, so the card follows its text at once, Save stays disabled and the next save writes no height.

A resize the user makes marks the test changed, so Save enables, and is one undo step per drag, from pointer down to release, like a move: a block's width, and a Note's width and height in every direction. Undo restores the old size in one step and Redo reapplies it; the undo toast and the screen reader name the step `Undone: Resize block` and `Redone: Resize block` for a block, `Undone: Resize note` and `Redone: Resize note` for a Note. A release that leaves the size unchanged adds no step, and the canvas measuring a card's size never marks the test changed.

A user-applied width and the description's expanded state persist across reloads as part of the block's storage payload and survive a recipe amend that recognizes the block, the same way a dragged position does, as do the block's secret reveal choices, inside a local Function body too. The expanded state and the reveal choices survive only while the block stays the same kind, and a Note keeps its hand-set height through an amend the same way (REQ-5.2.7.4).

The user's resized width and the description text are part of the block's persisted shape, so reopening a test reproduces the visual layout exactly. Run state, breakpoint state, selection, and ver-update arrow visibility are derived from the workflow store and never persisted on the block itself. The runtime engine ignores all of these visual fields - they are authoring-time only.
:::

::: design
## Design decisions

### Look of a Block

| ID | Decision |
|----|----------|
| CANVAS-45 | All element backgrounds: neutral dark (`--color-bg-card`) |
| CANVAS-46 | All element borders: subtle (`--color-border-strong`) in Idle |
| CANVAS-47 | Start node: a green rounded rectangle with a play icon, not the card of the other elements |
| CANVAS-48 | Start text: green (`--color-success-text`) with ▶ icon |
| CANVAS-248 | The Start node is 100 pixels wide, its label centered, and its center is x 0, the line the flow descends on. |
| CANVAS-49 | Type indicated by icon color: Setup=gray, HTTP=blue, Assert=green |
| CANVAS-50 | Connectors: subtle (`--color-border-strong`) |
| CANVAS-51 | Connection handles: subtle (`--color-border-strong`) |

### States of a Test and of a Block

| ID | Decision |
|----|----------|
| CANVAS-52-58 | Test states: Idle, Running, Passed, Failed, Stopped, Paused with the colors in [Run states](#run-states) |
| CANVAS-59 | Element states indicated by a ring outside the card and a badge in the status bar |
| CANVAS-60-66 | Element ring: Idle=none, Pending=`--color-border-strong`, Running=`--color-primary`+glow, Passed=`--color-success-text`, Failed=`--color-error-text`, Skipped=`--color-text-muted`, Disabled=no ring, 55% opacity in grayscale |
| CANVAS-67 | Element states persist after execution, on one Test only: the Test that was last run in the Workbench and is still open keeps its painted run states and its Console lines. Opening another Test shows a clean canvas and an empty Console. In every tab, a watching one included, a run's states and lines show only on the Test that ran, and never on another one. A mirrored run follows the same rule (RUNM-10). No agent or MCP call leaves the UI in a state a person cannot reach by hand |
| CANVAS-68 | "Reset" link clears all states to Idle |
| CANVAS-69 | Reset positioned left of status |
| CANVAS-70 | Stopped: elements that already finished keep their own result, and any element still in flight when the run ends reads Stopped rather than reverting to Idle. This covers a run the user stopped, a section whose sibling branch failed, a race join's losing branch and an expired section time limit; in every case the element was cut off rather than skipped, and Stopped says so |
| CANVAS-71 | Disabled = structural (no connections) |
| CANVAS-72 | Skipped = runtime (bypassed) |
| CANVAS-73 | Both show a badge in the status bar, Disabled also 55% opacity in grayscale |

### Workbench during a run

| ID | Decision |
|----|----------|
| CANVAS-74 | Palette auto-collapses, icons grayed (`--color-text-disabled`) |
| CANVAS-75 | No action link during Running (just status) |
| CANVAS-76 | Header: Runtime Options, Stop, Focus Current buttons (8px gap) |
| CANVAS-77 | Console output: `--color-bg-subtle` |
| CANVAS-78 | Variable Manager full height, expand button (◀) at bottom |

### Selected Block

| ID | Decision |
|----|----------|
| CANVAS-35 | Selection doesn't change surrounding UI |
| CANVAS-36 | Selected: white dotted halo (`outline: 2px dashed white; outline-offset: 4px`) |
| CANVAS-37 | Status bar, always visible: badges (left), ⚙ gear, ⋮ kebab (right) |
| CANVAS-38 | Gear opens floating Properties modal |
| CANVAS-39 | Kebab mirrors right-click context menu |
| CANVAS-40 | Kebab groups: Run, Debug, Edit (Duplicate/Copy/Cut), Disable, Delete (red) |
| CANVAS-41 | "Run from Here" and "Run Current" in menu |
| CANVAS-42 | "Debug from Here" and "Debug Current" in menu |
| CANVAS-43 | "Disable" grays out element, skips execution |
| CANVAS-44 | Start node: no status bar, so no ⚙ and no ⋮ menu |
| CANVAS-143 | "Toggle Breakpoint" in Debug actions |
| CANVAS-144 | Action row shows ↑ when newer version available |
| CANVAS-145 | "Skip" separate from "Disable" |
:::
