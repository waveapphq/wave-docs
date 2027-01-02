# Tools Palette and Quick Insert

::: basics
The Tools Palette is the panel on the left of the canvas. It holds the Blocks for your Test. Drag one onto the canvas.

Quick Insert is a window that adds a Block from the keyboard.

::: details
There are two ways to pick a Block for the canvas:

- **Tools Palette**: The panel on the left edge of the canvas. You drag plugins, controls and new Functions from it.
- **Quick Insert**: A window that you open with `Ctrl+Space`. You type a part of a name and press `Enter`.

Both offer every plugin and every control. A new Block starts with its latest version. You can pick another version in [the window of the Block](05-block-window.md), not in the palette.

For what happens when you drop a Block, see [Place and connect Blocks](03-place-and-connect-blocks.md).

::: design
The block palette serves as the primary source for workflow elements. Positioned on the left edge of the canvas, it provides organized access to plugins and control elements that users drag onto the canvas to construct workflows.

**Plugin Categorization**: Elements in the palette derive from the backend plugin registry. The palette automatically categorizes plugins by their declared type and subcategory.
:::

## Open and close the palette

::: basics
Closed, the palette is a narrow strip of icons, with more room for the canvas. Click 'Controls' or 'Plugins' to see its Blocks. The button at the bottom opens the whole palette.

::: details
The palette is a strip of icons at first, which leaves more room for the canvas. The button at its bottom opens the palette and closes it again. WAVE remembers your choice for the browser session.

The strip has these icons, from top to bottom:

| Icon | What it is for |
|---|---|
| Search | Search for controls and plugins |
| Recent | The Blocks that you used last |
| Most Used | The Blocks that you use most |
| Controls | All controls |
| Plugins | All plugins |
| New Function | A Function of your own: drag this icon onto the canvas |
| Function Lib | The Functions Library, with the published Functions |

Point at one of these icons to see its name, and a screen reader reads the same name. 'New Function' shows a hint in its place.

Click one of the first five icons to open a small window beside the strip. You can drag a Block from that window, so you do not need to open the whole palette.

The open palette has the same parts in the same order, with a title for each section. Click the title of a section to fold it or to open it.

::: design
**Dual-State Design**: The palette operates in two visual modes to balance workspace efficiency with discoverability:

| State | Width | Purpose |
|-------|-------|---------|
| Collapsed | 64px | Maximizes canvas space while maintaining quick access |
| Expanded | 260px | Full navigation and search capabilities |

The palette is a strip of icons at first. WAVE remembers for the browser session whether you opened it.

**Collapsed State Structure**: When collapsed, the palette presents a vertical icon strip providing rapid category access:

| Icon Position | Icon | Category | Color | Function |
|---------------|------|----------|-------|----------|
| 1 (Top) | Magnifying glass | Search | Cyan | Opens search within flyout |
| 2 | Clock | Recent | Cyan | Shows recently used elements |
| 3 | Star | Most Used | Yellow | Shows most frequently used elements |
| 4 | Git-branch | Controls | Orange | Flow control elements |
| 5 | Puzzle piece | Plugins | Violet (#A78BFA) | Execution plugins |
| 6 | Plus | New Function | Cyan | Drag onto the canvas to create a new Function |
| 7 (Bottom) | FunctionSquare | Function Lib | Indigo (#818CF8) | Opens the Functions Library modal |

**Icon Consistency Rule**: The Functions icon and color MUST match their counterpart in the navigation sidebar (LIBRARY section). This ensures users recognize the same concept across different UI contexts. Specifically:
- **Functions**: Uses `FunctionSquare` icon from lucide-react with indigo color (#818CF8 / text-indigo-400)

**Flyout Interaction**: Clicking category icons in collapsed state triggers a popover flyout displaying that category's contents. Users can drag elements directly from the flyout without expanding the full palette.

**Expanded State Sections**: When expanded, the palette organizes content into collapsible sections:

| Section | Icon | Content | Behavior |
|---------|------|---------|----------|
| Search | - | Text input | Placeholder: "Search controls & plugins", filters CONTROLS and PLUGINS only |
| Recently Used | Clock | Last N dragged elements | Collapsible, auto-populated from usage history |
| Most Used | Star | Frequently used elements | Collapsible, ranked by usage count |
| CONTROLS | - | Flow control elements | Collapsible, contains control items |
| PLUGINS | - | Execution plugins | Collapsible, nested subcategories |
| MISC (a group inside CONTROLS) | - | Utility/annotation elements | Collapsible, non-executable canvas tools |

| Element | Component | Customization |
|---------|-----------|---------------|
| Container | `scroll-area` + `resizable` | 260px expanded, 64px collapsed |
| Sections | `collapsible` | CONTROLS, PLUGINS |
| Categories | `accordion` | Network, Database, etc. |
| Collapsed (64px) | Custom icon strip | `popover` flyout on click |

**Icon Colors**: Search=cyan-500, Recent=cyan-500, Most Used=#EAB308, Controls=orange-500, Plugins=#A78BFA
:::

## Search the palette

::: basics
Type a part of a name in the search field. The palette then shows only the controls and plugins with this text in their name.

::: details
While you type, the palette hides the controls and plugins that do not match. Your text can stand anywhere in the name of a Block. For example, `script` finds 'Shell Script', 'SSH Session Script' and 'K8s Script'. Quick Insert follows the same rule.

The search does not look for Functions. To find one, use [Quick Insert](#quick-insert) or the [Functions Library](../08-functions/05-function-library.md).

Once there is text in the field, a button to clear it shows.

::: design
| Element | Component | Customization |
|---------|-----------|---------------|
| Search | Shared search input | Search icon, clear button once there is text (REQ-5.2.1.7 Search Boxes) |
:::

## Blocks that you used before

::: basics
At the top, the palette shows the Blocks that you used last and the ones that you use most.

::: details
- **Recent**: The controls and plugins that you used last.
- **Most Used**: The controls and plugins that you used most often.

A Block counts when you drag it from the palette or add it with Quick Insert. Functions do not count. Your browser keeps both lists, so they are still there in your next session. In another browser, the lists start empty.

::: design
The browser keeps the lists Recent and Most Used, so they start empty in another browser.

**Usage Tracking**: The palette maintains user-specific usage data to populate Recent and Most Used sections. This data persists across sessions to provide personalized quick access to frequently used elements.

**REQ-5.2.1.32** Names of the Closed Palette Strip

The buttons of the closed palette strip are icons, so each has an accessible name that a screen reader reads and that equals its tooltip: `Search`, `Recent`, `Most Used`, `Controls`, `Plugins` and `Function Lib`.
:::

## Controls and plugins

::: basics
A plugin does an action, such as an HTTP request or a database query. A control decides what runs next, such as a condition, a loop or a wait. Each kind has its own section.

::: details
A plugin does an action. A control steers the flow.

Both sections have groups, and all groups are closed at first. Click the name of a group to open it. The number beside the name says how many Blocks the group has. A group with no Blocks does not show. Your browser remembers which groups are open.

- **'Controls'** has five groups. Conditionals holds If / Else, Switch and Assert. Loops holds For Loop, For Each, While Loop, Break and Continue. Flow holds Parallel, Try / Catch, Halt and 'Var Setter', the Variable Setter. Timing holds Delay and Wait Until, and Misc holds Note.
- **'Plugins'** has seven groups: Network, Remote, Database, System, Kubernetes, Helm and Data.

About Blocks tells what each Block does: see its tables of [controls](../../blocks/01-about-blocks.md#controls) and [plugins](../../blocks/01-about-blocks.md#plugins).

::: design
**CONTROLS Section Items**: The CONTROLS section contains Break, Continue and these flow control elements:

| Item | Icon | Purpose |
|------|------|---------|
| If / Else | Branch icon | Conditional branching |
| Switch | Multi-branch icon | Multi-way branching |
| Assert | Check icon | Validation checkpoint |
| For Loop | Loop icon | Count-based iteration |
| For Each | List-loop icon | Collection iteration |
| While Loop | Repeat icon | Condition-based iteration |
| Parallel | Fork icon | Concurrent execution |
| Try / Catch | Shield icon | Error handling |
| Delay | Timer icon | Fixed time pause |
| Wait Until | Hourglass icon | Condition-based pause |
| Halt | Stop icon | Execution termination |
| Var Setter | Variable icon | Set variables in execution context |

The groups of the controls are closed at first, as the groups of the plugins are. The browser remembers which groups are open.

**PLUGINS Section Structure**: The PLUGINS section organizes execution plugins into nested subcategories with item counts:

| Subcategory | Count | Items |
|-------------|-------|-------|
| Network | 3 | HTTP, Ping, Netcat |
| Remote | 8 | SSH Session Open, SSH Session Exec, SSH Session Script, SSH Session Close, SSH Tunnel Open, SSH Tunnel Close, SFTP, Remote Execution |
| Database | 2 | SQL, OpenSearch |
| System | 5 | Shell Script, Shell Exec, Python, File I/O, Log |
| Kubernetes | 12 | K8s Connect, K8s Get, K8s Events, K8s Logs, K8s Top, K8s Apply, K8s Delete, K8s Scale, K8s Rollout, K8s Exec, K8s Script, K8s Copy |
| Helm | 6 | Helm Install, Helm Upgrade, Helm Rollback, Helm Uninstall, Helm Test, Helm Status |
| Data | 4 | CSV, Excel, XML, JSON |

A subcategory with no plugins in it is not rendered - not as a collapsed header, not as an empty state. A group that can only ever say "nothing here" is a promise the palette cannot keep, and a reader who opens one stops trusting the groups that do carry blocks. The rule is general rather than a named exclusion, so a category fills in and appears by itself the moment plugins declare it.

**MISC Section Items**: The MISC group, the last one inside CONTROLS, contains non-executable utility elements:

| Item | Icon | Purpose |
|------|------|---------|
| Note | StickyNote icon | Canvas annotation - sticky note with user text and color presets |

**Icons**: If/Else=git-branch, Switch/Case=list-tree, Assert=circle-check-big, For=repeat, ForEach=repeat-2, While=refresh-cw, Break=log-out, Continue=skip-forward, Parallel=split, Try/Catch=shield, Halt=octagon-x, Delay=timer, Wait Until=hourglass

**Plugins**: Network (globe, radio, cable), Remote (log-in, terminal, file-terminal, log-out, cable, unplug, folder-sync, server-cog), Database (database, search-code), System (file-terminal, terminal, file-code-2, file-input, scroll-text), Kubernetes (cable, package-search, history, logs, gauge, cloud-upload, trash-2, scaling, refresh-cw, terminal, file-terminal, arrow-right-left), Helm (package-plus, circle-arrow-up, undo-2, package-minus, flask-conical, activity), Data (file-spreadsheet, sheet, file-type, file-json)
:::

## Add a Function

::: basics
Two buttons at the bottom are for Functions. Drag 'New Function' onto the canvas to make a Function of your own. Click 'Function Lib' to use one that is already published.

::: details
- **'New Function'**: Drag it onto the canvas to add an empty Local Function to the Test. A click adds nothing. The hint of the button says `Drag onto the canvas to create a new Function`.
- **'Function Lib'**: Click it to open the [Functions Library](../08-functions/05-function-library.md), where you browse and add published Functions. The palette itself does not list them.

Both are in the strip of icons too.

WAVE names a new Function `Function`. When another Block on the same canvas has that name, it adds a number, such as `Function_1`.

[Use a Function in a Test](../08-functions/02-use-a-function.md) tells what you do next.

::: design
**Action Buttons**: The expanded palette includes action triggers at the bottom:

| Button | Style | Action | Purpose |
|--------|-------|--------|---------|
| + New Function | Cyan, drag handle | Dragging it onto the canvas creates an empty local Function block; clicking it shows a hint | Create local Functions |
| Function Lib | Indigo (#818CF8), text button | Opens the Functions Library modal | Browse and add published Functions |

Note: The Function Lib button uses the same indigo color as the Functions nav item and collapsed icon strip, per the [Icon Consistency Rule](#open-and-close-the-palette).
:::

## Quick Insert

::: basics
Press `Ctrl+Space`, type a part of a name and press `Enter`. WAVE adds the Block to the canvas.

::: details
Press `Ctrl+Space` to open Quick Insert at the top of the canvas, in the middle. The key is the same on macOS. The window has one search field and one list with three groups: 'PLUGINS', 'CONTROLS' and 'FUNCTIONS'. The list shows about ten rows at a time, and you scroll to see more. A group with no match does not show.

Each row shows an icon and a name. At its end, a plugin or a control shows its group in the palette, and a published Function shows its version. The row 'New Function' adds an empty Local Function. It is the first row of the group 'FUNCTIONS'.

The first row is marked when the window opens and after each change of the search. WAVE does not sort the results by how well they match. These keys work in the window:

| Key or action | What it does |
|---|---|
| `Up` and `Down`, or `Shift+Tab` and `Tab` | Moves the mark by one row |
| `Page Up` and `Page Down` | Moves the mark by one screen of rows |
| `Enter`, or a click on a row | Adds the Block [where the flow is](#where-quick-insert-puts-a-block) |
| `Ctrl+Enter` | Adds the marked Block in the middle of the view, with no connection |
| Drag of a row onto the canvas | Adds the Block where you drop it, and [connects it](03-place-and-connect-blocks.md#place-a-block) when you drop it near another Block |
| `Esc`, or the close button | Closes the window |

The window closes when you add a Block. Until then, you can use the canvas behind it, and a click on the canvas does not close it. Drag the window by its title to move it, and WAVE remembers the place for the session. Wherever you click inside the window, you can go on typing.

`Ctrl+Space` does nothing in these cases:

- The canvas is read-only.
- A run goes on or is paused.
- You are typing in a text field.

The bottom of the window lists its keys. For all other keys, see [Keyboard and mouse](07-keyboard-and-mouse.md).

::: design
**REQ-4.2.5** Keyboard shortcuts for common operations

**Quick Insert**: Ctrl+Space opens a keyboard-driven insert surface over the canvas area - a movable, non-blocking window with no backdrop, opening top-center so it never covers the viewport center where centered insertion lands. Its header is a drag handle carrying the title and a close control; ESC and the close control dismiss it, and a position the author drags it to is remembered for the session. The window consists of a search input, a grouped result list (PLUGINS / CONTROLS / FUNCTIONS), and a footer of key hints. The catalog has full palette parity: every plugin, every control, every published library Function (rows carry the entry's version badge; inserting materializes a Shared instance pinned to that version), and a "New Function" creator row that inserts an empty Local Function.

`Ctrl+Space` opens Quick Insert on macOS too, because macOS uses `Cmd+Space` itself.

Search matches the typed text as a substring of a block's name, the same rule the Tools Palette search applies, so the two surfaces cannot disagree about what a query means. Ranking beyond that is not applied: results keep catalog order within their group.

The window owns the keyboard for as long as it is open. The text caret stays in the search input no matter where inside the window the author clicks, and returns there when the author clicks away to the canvas and back, so navigation keys and typing are never silently dead. The first result is highlighted on open and after every query change.

| Key | Effect |
|-----|--------|
| ArrowDown / ArrowUp | Move the highlight one row |
| Tab / Shift+Tab | Move the highlight one row - Tab is a synonym for ArrowDown, not a focus change |
| PageDown / PageUp | Move the highlight one visible page |
| Enter | Insert where the flow is (see [Where Quick Insert puts a Block](#where-quick-insert-puts-a-block)) |
| Ctrl+Enter | Insert at the viewport center, unwired |
| ESC | Close |

> CANVAS-231 through CANVAS-237, CANVAS-241 through CANVAS-247, CANVAS-249

Keyboard-first insert surface over the canvas: a non-blocking movable window, not a modal. One search field drives one grouped list (PLUGINS / CONTROLS / FUNCTIONS) whose first row is highlighted on open and after every query change. The built-in rows are held in the browser and filter as the author types; the published-Function rows are server-paginated and appended as the list is scrolled. A permanent status line between the list and the hint strip describes the Functions half at all times.

| Element | Component | Customization |
|---------|-----------|---------------|
| Container | Draggable sheet | Fixed size, non-resizable; header bar is the drag handle and carries the title plus a close control; opens top-center over the canvas, dragged position kept for the session |
| Search | Shared `command` input | Search icon, clear button once there is text. Single field that keeps the caret wherever inside the window the author clicks; substring match on block name via the shared matcher the Tools Palette uses; debounced before it reaches the server, cleared undebounced |
| List | `command` list | Fixed height showing about ten rows; grouped headings; a group with no rows renders nothing; appends the next page when scrolled near the bottom |
| Row | `command` item | Icon + name + trailing meta: category for plugins and controls, version `badge` for published Functions, "empty Local Function" for the creator row; every row is a drag source onto the canvas |
:::

## Where Quick Insert puts a Block

::: basics
`Enter` puts the new Block below the selected Block and connects the two. With no Block selected, it uses the last one that you worked with.

::: details
`Enter` looks for a Block to go on from, in this order:

1. The selected Block, when exactly one is selected.
2. The Block that you selected or added last, on the canvas that you have open: the Test or a Function.
3. The end of the flow. On an empty canvas, or in an empty Function, that is Start.

WAVE connects the new Block to the first [lane](03-place-and-connect-blocks.md#connect-blocks) of that Block that has no connection yet, and centers it below the lane. When every lane already has a connection, the new Block goes below the other Block, with no connection.

The text beside `Enter` at the bottom of the window tells you which case holds: 'add after selection' or 'add after last block'.

The new Block is selected, so the next Block that you add with `Enter` follows it. Press `Ctrl+Space`, type a name and press `Enter` again, and so build a row of Blocks from the keyboard. Names and default settings are the same as after a drag from the palette.

::: design
**REQ-4.2.5**

Enter resolves its anchor from the canvas rather than from a separate key: the single selected block when there is one, otherwise the last block the author interacted with, otherwise the end of the flow - which on a clean root canvas or an empty Function body is the Start block. The new block is linked from the anchor's first free egress; when the anchor has no free egress it is placed without a link. Enter centers the new block under the egress handle it links from, its top 140 pixels below the anchor's top, so the new link is straight whatever the two blocks' widths (CANVAS-249): under Start that is x 0, Start's center; under an If/Else whose first branch is linked it is the first free branch handle. An anchor with no free egress gets the new block centered under the anchor itself. Ctrl+Enter keeps its own placement, at the viewport center with no link. The footer hint names the anchor in force, so the key's promise stays literally true as the selection changes.

"Last interacted" is the most recently selected or inserted block within the active (drilled) scope. The placed element always becomes the selection - replacing any prior selection - and the new "last interacted" block, so repeated Ctrl+Space, Enter sequences chain a workflow downward without touching the mouse. Result rows are also drag sources: dragging a row onto the canvas follows the standard palette drop path, including proximity auto-connect; the footer names that affordance with a pointer badge rather than a key badge.

Quick Insert reuses the drop path's behavior wholesale - identical auto-naming, default configurations, published-Function self-nesting rejection (same toast), and palette usage tracking for plugins and controls. The shortcut is unavailable in read-only canvases, while a workflow is executing, and while focus is inside a text input.

Quick Insert closes after each insert, so press `Ctrl+Space` again for the next Block.

| Element | Component | Customization |
|---------|-----------|---------------|
| Footer | Custom + `kbd` | Key hints wrapping to two rows; the Enter hint names the anchor currently in force |
:::

## Published Functions in Quick Insert

::: basics
Quick Insert finds published Functions too. They can show a moment after the other Blocks. A line below the list says how many match.

::: details
Plugins, controls and 'New Function' show at once. Published Functions load from the WAVE host, 25 at a time and sorted by name. Scroll near the end of the list to load the next ones. The search covers the whole library, not only the Functions that are already loaded.

The line below the list always tells you about the Functions:

| Line | What it means |
|---|---|
| `Loading Functions…` | WAVE loads the first Functions. |
| `Loading more Functions…` | WAVE loads the next ones. |
| `40 Functions` | All 40 Functions that match are in the list. |
| `40 Functions - refine your search to narrow down` | 40 Functions match, and some are not loaded yet. |
| `No Functions match` | No Function has this text in its name. |
| `No Functions published yet` | The library is empty. |
| `Couldn't load Functions` | WAVE could not load them. Click 'Try Again' beside the message. The Functions that were already in the list stay there when only the next ones fail to load. |

The keys never wait for Functions to load. `Enter` adds the row that is marked at that moment. If you look for a Function, wait until its row shows.

A published Function comes in as a Shared Function at the version that its row shows, as it does from the library. You cannot add a Function inside itself: WAVE refuses it and shows a notice.

::: design
Quick Insert offers two halves of one catalog. The built-in half - every plugin, every control and the New Function creator row - is held in the browser. The published-Function half comes from the server, is the only half that can be large, and is the only half that can fail.

| Element | Component | Customization |
|---------|-----------|---------------|
| Functions status | Custom | Permanent single line of fixed height below the list; carries loading, count, refine, empty and failure wording (see [the copy table](#published-functions-in-quick-insert)); failure adds a warning icon and a `Try again` action |

The Functions half requests a fixed page size, sends the active query with every page, sorts by name ascending, and restarts at the first page whenever the query changes, the window is reopened, or the Function library changes. A response for a superseded query is discarded rather than allowed to overwrite newer rows. A failed first page leaves no stale rows behind; a failed append keeps the rows already loaded. Retry re-issues exactly the request that failed. Confirm keys act on the highlighted row at all times and are never blocked or queued while a request is in flight.

Unlike the [Entity Picker Modal](../10-organize-tests/02-suites.md), this surface draws no floating loading pill, no separate refine line and no error block inside the list; all three converge on the single status line, because the list is short and the hint strip sits flush beneath it.

**Status line copy.** ASCII hyphen with a space either side. The count is the server's total for the active query, shown as a refine signal rather than a running "N of M".

| Situation | Line reads |
|----|----------|
| First fetch in flight | `Loading Functions…` |
| Next page in flight | `Loading more Functions…` |
| Loaded fewer than the total | `{total} Functions - refine your search to narrow down` |
| Everything loaded, total above zero | `{total} Functions` |
| Zero matches, a query is present | `No Functions match` |
| Zero matches, no query, empty library | `No Functions published yet` |
| The fetch failed | Warning icon, `Couldn't load Functions`, and a `Try again` action that re-issues exactly the request that failed |
:::

::: design
## Design decisions

### Expanded palette

| ID | Decision |
|----|----------|
| CANVAS-9 | Structure: Search → Recently Used → Most Used → CONTROLS → resize → PLUGINS → + New Function → Function Lib → collapse |
| CANVAS-10 | Plugin categories: Network, Remote, Database, System, Kubernetes, Helm, Data |
| CANVAS-11 | Version selection in Element Config Modal, not palette |

### Collapsed palette

| ID | Decision |
|----|----------|
| CANVAS-13 | Collapsed: 64px width, icons only |
| CANVAS-14 | Icons: 24x24 (vs 16px in sidebar) |
| CANVAS-15 | Collapsed order matches expanded exactly |
| CANVAS-16 | Flyout menus on click |
| CANVAS-17 | Expand button: ▶ (points toward expansion) |
| CANVAS-18 | Palette icons differ from nav icons (different context), except the Functions icon, which matches its nav icon |
| CANVAS-200 | Function discovery in the workbench uses a library modal triggered from the palette bottom; no per-section list of Functions is rendered in the palette scroll area (a flat in-palette list would not scale to hundreds of Functions and would crowd the existing Controls/Plugins sections). |
| CANVAS-201 | The bottom "+ New Function" affordance is a drag handle: dragging it onto the canvas creates an empty local Function block; clicking it without dragging pops a ConditionalTooltip ("Drag onto the canvas to create a new Function"). |
| CANVAS-202 | The bottom "Function Lib" button opens the Functions Library modal. The same affordance is reachable in collapsed mode via the icon at the bottom of the icon strip. |
| CANVAS-203 | Locally-created Function instances are auto-named `Function_1`, `Function_2`, ... scoped to the owning Test's workflow; the counter skips names already taken by sibling instances within the same Test. |

### Icon of the library button

| ID | Decision |
|----|----------|
| VIEW-8 | Palette "Function Lib" button icon = FunctionSquare; its testid is `palette-blocks-library-button` |

### Search, lists and sections

| ID | Decision |
|----|----------|
| CANVAS-89 | Search filters Controls/Plugins only |
| CANVAS-90 | Recently Used: last 5, persisted per user |
| CANVAS-91 | Most Used: top 5 by drag count |
| CANVAS-92 | Section headers collapsible |
| CANVAS-93 | Sections scroll independently |
| CANVAS-94 | Resize handle between CONTROLS and PLUGINS |
| CANVAS-95 | No item counts in section headers, only in the headers of the groups inside them |
| CANVAS-96 | Palette width: 260px expanded, 64px collapsed |

### Controls in the palette

| ID | Decision |
|----|----------|
| CANVAS-97 | Controls: If/Else, Switch/Case, Assert, For, ForEach, While, Break, Continue, Parallel, Try/Catch, Halt, Variable Setter, Delay, Wait Until |
| CANVAS-98 | Collapsible sub-groups: Conditionals, Loops, Flow, Timing, Misc |
| CANVAS-99 | Colors: Conditionals=#38BDF8, Loops=#FB923C, Flow=#A78BFA, Timing=#64748B |
| CANVAS-100 | Order: Conditionals → Loops → Flow → Timing |
| CANVAS-101 | Grab cursor on hover, no grip lines |
| CANVAS-102 | 20px vertical spacing |
| CANVAS-103 | Icon 16x16 left, label right |
| CANVAS-104 | Scroll indicator when overflow |

### Plugins in the palette

| ID | Decision |
|----|----------|
| CANVAS-105 | 7 categories: Network, Remote, Database, System, Kubernetes, Helm, Data |
| CANVAS-106 | Core plugins |
| CANVAS-107 | Categories collapsed by default |
| CANVAS-108 | Colors: Network=blue-500, Remote=cyan-500, Database=purple-500, System=red-500, Kubernetes=sky-500, Helm=indigo-500, Data=emerald-500 |
| CANVAS-110 | Headers: ▾/▸ + CATEGORY NAME uppercase |

| ID | Decision |
|----|----------|
| PLUGIN-11 | A plugin subcategory with no plugins in it is not rendered - not as a collapsed header, not as an empty state. The rule is general rather than an exclusion naming one category, so a group fills in and appears by itself the moment plugins declare it. A group that can only ever say "nothing here" costs a reader's trust in the groups that do carry blocks. |

### Versions

| ID | Decision |
|----|----------|
| CANVAS-112 | Palette/Library use latest version by default |
| CANVAS-113 | Version selection in Element Config Modal |
| CANVAS-115 | No Plugin Library modal needed |

### Quick Insert window and keys

| ID | Decision |
|----|----------|
| CANVAS-223 | Ctrl+Space opens Quick Insert: a keyboard-driven, movable insert window (CANVAS-231) that opens top-center over the canvas area (command-palette position - it never covers the viewport center where `Ctrl+Enter` inserts). Non-blocking, no backdrop. Search input on top with substring matching (CANVAS-237), grouped result list (PLUGINS / CONTROLS / FUNCTIONS), footer with key hints. Available only where palette insertion is allowed: not in read-only canvases, not while executing, and never triggered while focus is in a text input. |
| CANVAS-224 | Quick-add catalog has full palette parity: all plugins, all controls, all library Functions (each row carries the version badge; inserting materializes a Shared instance pinned to the entry's current version, same as a library card drop), plus a "New Function" creator row that inserts an empty Local Function. |
| CANVAS-225 | Quick Insert insert semantics: `Enter`, or a click on a row, places the item centered below the egress it links from (CANVAS-249), under the anchor CANVAS-235 resolves, and links from that anchor's first free egress; when no free egress exists it only places, centered below the anchor. `Ctrl+Enter` places it at the viewport center with NO links. There is no `Alt+Enter` (CANVAS-234). Rows are also drag sources - dragging a row onto the canvas uses the standard palette drop path. The placed element is always selected, replacing any current selection, and becomes the new "last interacted" block so repeated `Enter` chains a sequence. "Last interacted" = the most recently selected or inserted block within the active (drilled) scope. |
| CANVAS-226 | Quick Insert reuses drop-path behavior wholesale: the same block builders, auto-naming, default configs, published-Function self-nesting rejection (same toast), and palette usage tracking (plugins/controls only). ESC and the close control close the window (CANVAS-231). The shortcut, with its two insert keys `Enter` and `Ctrl+Enter`, is registered in the canvas interactions-hint popover. |

| ID | Decision |
|----|----------|
| CANVAS-231 | Quick Insert is a movable window, not a pinned popover: a header bar carrying the title acts as the drag handle and holds a close control, matching the config sheets and the Functions Library. It opens top-center over the canvas so it never covers the viewport center where centered insertion lands, and a position the author drags it to is remembered for the session. ESC and the close control both dismiss it; the canvas behind stays interactive and clicking it does not dismiss. |
| CANVAS-232 | The window owns the keyboard for as long as it is open. The text caret stays in the search input wherever inside the window the author clicks - a group heading, the footer, a result row - and returns there after the author clicks away to the canvas and back. A window that is visibly open but silently deaf to typing is worse than one that closed. |
| CANVAS-233 | `Tab` and `Shift+Tab` move the highlight one row, as synonyms for the arrow keys, rather than moving focus out of the window, and the list scrolls no further than it must to bring that row into view. `PageDown` / `PageUp` move it one visible page and leave the row they land on at the edge they traveled to - `PageDown` at the top of the list, `PageUp` at the bottom - so every press reveals a screenful the author has not seen. The first result is highlighted on open and after every query change, so a confirm key always has a target. |
| CANVAS-234 | Two insert keys. `Enter` inserts where the flow is; `Ctrl+Enter` inserts at the viewport center, unwired. There is no `Alt+Enter`: `Enter` decides from the canvas whether to insert after the selection or after the last block, so that choice needs no modifier. |
| CANVAS-235 | `Enter` resolves its anchor in order: the single selected block; otherwise the last block the author interacted with; otherwise the end of the flow, which on a clean root canvas or an empty Function body is the Start block. Wiring follows the anchor's first free egress, and an anchor with no free egress yields placement without a link. Insertion therefore always has a meaningful anchor - it never silently degrades to an unwired block in the middle of the view. |
| CANVAS-236 | The footer names the anchor currently in force ("add after selection" against a selection, "add after last block" without one), so the key's promise stays literally true as the selection changes. Every footer entry leads with what the author presses or moves: the drag affordance carries a pointer badge rather than sitting alone as prose. |
| CANVAS-237 | Search matches the typed text as a substring of a block's name - the same rule the Tools Palette applies, drawn from one shared matcher so the two surfaces cannot disagree about what a query means. Fuzzy subsequence ranking is rejected: it answered "as" with seven blocks that merely contained an `a` before an `s`, which reads as a broken search rather than a generous one. Results keep catalog order within their group. |
| CANVAS-249 | A block placed by Quick Insert's Enter is centered under the egress handle it links from, or under the anchor when it links none, so the new link is straight. |

### Functions half of Quick Insert

> Extends CANVAS-231 through CANVAS-237.

| ID | Decision |
|----|----------|
| CANVAS-241 | The Functions half is paged and searched on the server, following the shared picker contract (PICKER-1): a fixed page of 25 rows, the next page requested when the list is scrolled near its bottom, the active query sent with every request, and a changed query starting again at the first page. The whole library is therefore reachable from the picker, not just the rows that happened to arrive first. The built-in half stays in the browser and filters as the author types, so the half that cannot fail never waits on the network. The query is held briefly before it is sent, and clearing the field is sent at once. |
| CANVAS-242 | One permanent status line sits between the list and the keyboard hint strip and always describes the Functions half. It is never blank, and its height is identical in every state, so the window keeps one height and the hint strip never moves under the pointer while the author types. Its wording is fixed - see ["Status line copy"](#published-functions-in-quick-insert). |
| CANVAS-243 | On this surface the status line replaces all three of the picker's separate devices: the floating loading pill (PICKER-2), the separate refine line (PICKER-3), and the full error block inside the list (PICKER-4). Nothing is drawn inside the list and nothing floats over it. The list here shows about ten rows at a time with the hint strip flush beneath it, and on an unfiltered open the Functions group sits about forty rows below the fold, so anything drawn inside the list is out of view exactly when it matters. A single line outside the list is in view at every scroll position. |
| CANVAS-244 | The New Function creator row leads the Functions group, above the published rows. The bottom of the list is what asks for the next page, so a creator row left at the end would be pushed further away by every attempt to scroll to it. |
| CANVAS-245 | The Functions group's catalog order (CANVAS-237) is alphabetical by name. Paging needs a total order the author and the server agree on: storage order is not one an author can predict, and it cannot survive being split across requests. Results are never ranked by how well they match. |
| CANVAS-246 | A confirm key is never blocked and never queued, at any moment, including while a page is in flight. Quick Insert is keyboard-first: what is on screen is what a confirm key acts on, and typing never waits on the network. The cost is accepted deliberately - the built-in rows settle instantly while the Functions arrive a beat later, so a fast author can confirm before the Functions half has caught up. |
| CANVAS-247 | A group with no rows is not rendered, so a search that no Function matches drops the FUNCTIONS heading entirely. The status line carries the "nothing matched" message the missing heading cannot, which is how an author tells a library that holds none of these from one that is still being fetched. |
:::
