# Keyboard and mouse

::: basics
You can build a Test on the canvas with the mouse, the keyboard or both. The keys save time for work that you do often, such as copy, paste and undo.

This page shows what each key and each mouse action does on the canvas. On macOS, use `Cmd` in place of `Ctrl`. Only Quick Insert keeps `Ctrl+Space` on macOS.

::: details
The canvas has keys for all common edits: copy, delete, select, undo and insert. The menus and the toolbar offer the same edits, so you can work with the mouse too.

The tables on this page show the keys for Windows and Linux. On macOS, use `Cmd` in place of `Ctrl`. Only Quick Insert keeps `Ctrl+Space` on macOS.

::: design
**REQ-4.2.5** Keyboard shortcuts for common operations

The canvas provides keyboard shortcuts for all common workflow editing operations, enabling power users to work efficiently without relying on context menus or toolbar buttons. Shortcuts follow platform conventions (Ctrl on Windows/Linux, Cmd on macOS) and are discoverable through an expandable hint bar.

The application provides keyboard shortcuts for common operations across the canvas workflow builder. Shortcuts follow platform conventions - Ctrl on Windows/Linux, Cmd (⌘) on macOS - and are suppressed when focus is inside text input fields or modal dialogs.

Quick Insert opens with `Ctrl+Space` on macOS too.
:::

## Edit with the keyboard

::: basics
Select one or more Blocks, then press a key. `Delete` removes them, `Ctrl+D` makes a second copy of them, and `Ctrl+Z` takes back your last change. `Enter` opens the window of the selected Block. `Ctrl+S` saves the Test.

::: details
| Key | What it does |
|---|---|
| `Ctrl+S` | [Saves the Test](09-save-a-test.md), as 'Save' in the toolbar does. It does nothing on a read-only canvas or while you watch another session. |
| `Delete` | Removes the selected Blocks with their connections, and the selected connections. |
| `Backspace` | Removes the connections of the selected Blocks and keeps the Blocks. Also removes the selected connections. |
| `Ctrl+C` | Copies the selected Blocks and the connections between them. |
| `Ctrl+X` | Cuts the selected Blocks. You can paste them once. |
| `Ctrl+V` | Pastes what you copied or cut. |
| `Ctrl+D` | Duplicates the selected Blocks and leaves what you copied as it is. |
| `Ctrl+A` | Selects all Blocks and connections. |
| `Ctrl+Z` | Takes back the last change. |
| `Ctrl+Shift+Z` | Makes the change again. `Ctrl+Y` does the same. |
| `Ctrl+Space` | Opens [Quick Insert](02-tools-palette.md#quick-insert), a window that adds a Block from the keyboard. |
| `Enter` | Opens the window of the selected Block, as a double-click does. |
| `Ctrl+Enter` | Opens the canvas inside the selected Function, Local or Shared. |

`Enter` and `Ctrl+Enter` work only when exactly one Block is selected. They do nothing on the Start Block and on a [Note](../../blocks/02-controls/12-note.md), which have no window. When the window of the Block is already open, `Enter` brings it to the front. The [limit on open windows](05-block-window.md#open-and-arrange-windows) is the same as for a double-click.

[Undo and redo](08-undo-and-redo.md) tells which changes you can take back. `Tab` goes from Block to Block, as [Select Blocks](04-blocks-on-the-canvas.md#select-blocks) tells.

::: design
**REQ-4.2.5**

**Keyboard Shortcut Registry**: The canvas responds to the following keyboard shortcuts in the whole Workbench, but to Enter and Ctrl+Enter only when the canvas area has focus. Shortcuts are suppressed when focus is inside text input fields (INPUT, TEXTAREA, SELECT, contenteditable) or when a modal dialog is open.

| Shortcut | Action | Behavior |
|----------|--------|----------|
| Delete | Delete selected | Remove selected blocks (with connected edges) and selected edges |
| Backspace | Disconnect selected | If blocks selected: remove their edges without deleting blocks. If edges selected: remove edges |
| Ctrl+C | Copy | Copy selected blocks and their internal edges to clipboard |
| Ctrl+X | Cut | Copy selected to clipboard, then remove from canvas (single-use paste) |
| Ctrl+V | Paste | Place clipboard contents on canvas with positional offset |
| Ctrl+D | Duplicate | Duplicate selected blocks in place with offset (does not use clipboard) |
| Ctrl+A | Select all | Select all blocks and edges on canvas |
| Ctrl+Z | Undo | Revert last canvas operation from history |
| Ctrl+Shift+Z | Redo | Re-apply last undone operation |
| Ctrl+Y | Redo | Alternative redo shortcut (Windows convention) |
| Ctrl+Space | Quick add | Open the Quick Insert window (see [Quick Insert](02-tools-palette.md#quick-insert)) |
| Enter | Configure selected | Open the config sheet of the single selected block - the same surface double-click opens |
| Ctrl+Enter | Open selected Function | Drill into the inner canvas of the single selected Function block, Local or Shared alike |

**Selected-Block Keys**: Enter and Ctrl+Enter act on a selection of exactly one block; with no selection or a multi-selection they do nothing, so a key press can never fan out across blocks. Enter reaches the same config surface as double-click, including the open-sheet cap and the raise-and-pulse behavior when that block's sheet is already open. Ctrl+Enter drills into any Function block: a Shared instance already offers Open in its context menu, so the keyboard grants no capability the menu withholds. The Start block and Note blocks have no config surface and ignore both keys.

`Ctrl+S` saves the open Test, as the Save button does, also while the cursor is in a text field. It does nothing on a read-only canvas or while the tab watches another session.

Canvas editing shortcuts cover clipboard operations (copy, cut, paste), element duplication, selection management (select all, box select via Shift+drag), deletion, disconnection, and undo/redo history navigation. All shortcuts map to existing store actions that are also accessible through context menus and toolbar buttons, ensuring feature parity between keyboard and mouse workflows.

Keyboard-driven element insertion is provided by the canvas Quick Insert window (Ctrl+Space): a catalog of every insertable item - plugins, controls, library Functions, and the New Function creator - searched by substring and opening top-center over the canvas. Two insert keys give the keyboard its range: Enter inserts where the flow is, anchored to the single selected block, otherwise the last block the user interacted with, otherwise the end of the flow; Ctrl+Enter inserts at the viewport center, unwired. Result rows are also drag sources, and the placed element always becomes the selection so consecutive insertions chain naturally. The Quick Insert surface and its interaction rules are specified in [Tools Palette and Quick Insert](02-tools-palette.md#quick-insert).
:::

## When the keys work

::: basics
While you type in a text field, the keys act on your text. Only `Ctrl+S` still saves the Test. While a Test runs, you cannot undo or redo. `Delete` still removes the selected Blocks then, so wait with your changes until the run ends.

::: details
| Situation | What happens |
|---|---|
| You type in a text field, a list or an editor. | The keys act on the text, not on the canvas. Only `Ctrl+S` still saves the Test. |
| A run goes on or is paused. | `Ctrl+Z`, `Ctrl+Shift+Z` and `Ctrl+Y` do nothing, and Quick Insert does not open. `Enter` and `Ctrl+Enter` do nothing either. To see the settings of a Block, double-click it. |
| The canvas is read-only. | Quick Insert does not open. |

**Take care during a run**: `Delete`, `Backspace`, `Ctrl+X`, `Ctrl+V` and `Ctrl+D` still change the canvas while a run goes on or is paused. The same items in the [right-click menus](04-blocks-on-the-canvas.md#right-click-menus) are gray then. Wait with these keys until the run ends. If you pressed one by mistake, press `Ctrl+Z` after the run.

`Enter` and `Ctrl+Enter` open a Block only when the canvas has the focus. The other keys work in the whole Workbench.

::: design
**REQ-4.2.5**

**Focus Context Guards**: Keyboard shortcuts activate only when no text input has focus and no overlay is capturing input. The guard logic checks the active element's tag name and contenteditable attribute. During execution (running or paused state), destructive and history shortcuts (Delete, Cut, Undo, Redo) are suppressed to prevent accidental modification of an active workflow; the suppression is enforced at the state layer so shortcuts and toolbar buttons always agree.

Enter and Ctrl+Enter do nothing during a run either. A double-click still opens the window of a Block, to read.
:::

## Copy, cut and paste

::: basics
You can paste copied Blocks as often as you like. You can paste cut Blocks once. A new copy keeps no output variables, so set them again in its window.

::: details
- **Copy**: You can paste the same Blocks many times.
- **Cut**: After one paste, there is nothing left to paste.
- **Place**: A paste or a duplicate lands a little away from the Blocks that you copied, so that they do not lie exactly on top of each other. To choose the place, right-click the empty canvas there and pick 'Paste'.
- **Output variables**: A Block that you paste or duplicate has no output variables set. Set them again in its window. This keeps two Blocks from writing the same variable.

What you copy stays inside the canvas. It does not use the clipboard of your computer.

::: design
**REQ-4.2.5**

**Clipboard Behavior**: Copy creates a reusable clipboard snapshot - paste can be repeated multiple times. Cut creates a single-use clipboard - after one paste, the clipboard clears. Each paste offsets the pasted elements from the previous paste position to avoid exact overlap. The clipboard is internal to the canvas session and does not interact with the system clipboard. Both copy/paste and duplicate operations clear output bindings on the resulting elements - each block instance must have its output bindings explicitly configured to prevent multiple blocks writing to the same variables.

Paste in the menu of the canvas puts the Blocks at the place of the click.
:::

## Select and move with the mouse

::: basics
Click a Block to select it. Hold `Ctrl` and click to select more Blocks, or hold `Shift` and drag to draw a box around them. Drag the empty canvas to move the view.

::: details
| Action | What it does |
|---|---|
| Click a Block | Selects this Block only. |
| `Ctrl`+click a Block | Adds the Block to the selection. |
| `Shift`+drag on the canvas | Draws a box and adds every Block that the box touches to the selection. |
| `Shift`+click a Block | Selects the chain from this Block to the nearest selected Block. |
| Double-click a Block | Opens its [window](05-block-window.md). |
| Right-click | Opens the [menu](04-blocks-on-the-canvas.md#right-click-menus) of a Block, a connection or the canvas. |
| Click the empty canvas | Clears the selection. |
| Drag the empty canvas | [Moves the view](03-place-and-connect-blocks.md#zoom-and-pan). |
| Scroll | Zooms the view. |

`Shift`+drag and `Shift`+click only add to the selection. The Blocks that you selected before stay selected.

`Shift`+click follows the connections and takes the shortest way, so all Blocks between the two are selected too. It does nothing in these cases:

- No Block is selected.
- No connections lead from the Block to a selected Block.
- You click the empty canvas or the Start Block.

::: design
**REQ-4.2.5**

**Rubber-Band Box Selection**: Holding Shift while dragging on the canvas background activates a selection rectangle (rubber-band). All blocks whose bounding boxes intersect the rectangle are added to the current selection when the drag completes. Rubber-band selection is always additive - previously selected blocks remain selected. This leverages the canvas library's native selection behavior with Shift as the activation modifier. Regular drag (without Shift) continues to pan the canvas.

**Shift+Click Chain Selection**: When blocks are already selected, Shift+clicking on a connected block selects the shortest path (by edge hops) between the clicked block and the nearest already-selected block. The algorithm performs BFS on the undirected edge graph starting from the clicked block, finds the closest selected block, and reconstructs the path - all intermediate blocks along that path are added to the selection. Chain selection is additive: previously selected blocks remain selected. Shift+click is a no-op when: (a) no blocks are currently selected, (b) the clicked block has no path to any selected block through the edge graph, or (c) clicking the empty canvas background. The Start node is excluded from chain selection targeting.

| Interaction | Modifier | Behavior |
|-------------|----------|----------|
| Drag on canvas | None | Pan canvas |
| Shift+drag on canvas | Shift | Draw selection rectangle, add intersecting blocks to selection |
| Shift+click block (has selection) | Shift | Select shortest chain from clicked block to nearest selected block |
| Shift+click block (no selection) | Shift | No-op (no selected block to chain from) |
| Shift+click canvas | Shift | No-op |
| Click block | None | Select block (deselect others) |
| Ctrl+click block | Ctrl/Cmd | Toggle block in selection (additive) |
| Click canvas background | None | Deselect all |
:::

## See the shortcuts in the Workbench

::: basics
Click the round `?` button at the bottom right of the canvas to see a list of the common shortcuts and mouse actions.

::: details
The round `?` button at the bottom right of the canvas opens a list of the common shortcuts and mouse actions. The list has six groups: editing, selection, navigation, history, Blocks and insertion. On macOS, it shows `⌘` in place of `Ctrl`.

Click `?` again to close it.

::: design
**REQ-4.2.5**

**Interactions Hint Popover**: A floating popover triggered by a prominent circle button showing all available keyboard shortcuts and mouse interactions. The popover presents shortcuts as a vertical list with section dividers, making it easy to scan without consuming canvas space.

| Property | Value |
|----------|-------|
| Trigger | Circle button with `?` icon, bottom-right of canvas (near React Flow zoom controls) |
| Behavior | Click to open popover, click outside or click `?` again to close |
| Layout | Vertical list - label left-aligned, key badge(s) right-aligned |
| Sections | Divided by horizontal rules with uppercase section headers |
| Platform | macOS shows ⌘ instead of Ctrl |

The popover organizes shortcuts into six sections:

| Section | Shortcut | Keys |
|---------|----------|------|
| **Editing** | Copy | Ctrl+C |
| | Cut | Ctrl+X |
| | Paste | Ctrl+V |
| | Duplicate | Ctrl+D |
| | Delete | Del |
| | Unlink | Backspace |
| **Selection** | Select | Click |
| | Multi-select | Ctrl+Click |
| | Box Select | Shift+Drag |
| | Chain Select | Shift+Click |
| | Select All | Ctrl+A |
| **Navigation** | Zoom | Scroll |
| | Pan | Drag |
| **History** | Undo | Ctrl+Z |
| | Redo | Ctrl+Shift+Z |
| **Blocks** | Configure | Enter |
| | Open Function | Ctrl+Enter |
| **Insertion** | Quick Insert | Ctrl+Space |
| | Add where the flow is | Enter |
| | Add at center | Ctrl+Enter |

Discoverability is supported through the Interactions Hint Popover, opened by a circle button with a `?` icon at the bottom right of the canvas, which lists all available shortcuts and mouse interactions grouped by section. Modifier key labels adapt to the user's platform.
:::

## Keys in a script editor

::: details
Four editors have a 'Run' button: the editors for Python, for SQL, and for DQL and Query DSL in the [OpenSearch](../../blocks/05-databases/02-opensearch.md#the-query-editor) Block. In these editors, `Shift+Enter` starts the run. It adds no line, and the cursor stays where it was.

They always have one cursor. The keys that add a second one are off, such as `Ctrl+D`, `Ctrl+Alt+Up`, `Ctrl+Alt+Down` and `Alt`+drag. `Ctrl+D` does nothing there, and the bookmark window of the browser does not open. The other editors of the 'Edit value' window keep these keys.

::: design
**REQ-4.2.5**

**Script editor keys**: The Python, SQL, DQL and Query DSL editors are the editors with Run, and in each of them Shift+Enter starts the run and never changes the text: no line is added and the cursor stays where it was. These four editors offer no multi-cursor editing. Ctrl+D, Ctrl+Alt+Up, Ctrl+Alt+Down, Alt+drag and every other way to add a second cursor or selection are off, so the editor always holds one cursor; Ctrl+D inside one of them does nothing, and the browser's bookmark dialog does not open (PYRUN-18). The other bodies of the Edit value sheet keep their multi-cursor keys.
:::

::: design
## Design decisions

| ID | Decision |
|----|----------|
| CANVAS-238 | `Enter` on a single selected block opens its config - the same surface double-click opens, including the open-sheet cap and the raise-and-pulse when that block's sheet is already open. `Ctrl+Enter` opens a selected Function's inner canvas. Both act only on a selection of exactly one block; with no selection or a multi-selection they do nothing, so a key press can never fan out across blocks. |
| CANVAS-239 | `Ctrl+Enter` drills into Shared Function instances as well as Local ones. A Shared instance already offers Open in its context menu and its dig-in glyph, so restricting the key granted the keyboard less than the mouse for no stated reason. |
| CANVAS-240 | Each action-cluster button carries a tooltip naming the action and the input that reaches it: Configure / `Enter`, More options / pointer right-click, Open / `Ctrl+Enter`. The kebab gets no invented shortcut - it opens the menu right-click already opens, and the tooltip says so. Action-cluster tooltips anchor below their button so they never cover the block's own title, which sits directly above the status bar. |
:::
