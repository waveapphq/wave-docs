# Variable Manager

::: basics
The Variable Manager is the panel in the Workbench that lists the [variables](index.md) of your Test. Click '+ Add' to make one. You can also change and delete variables, and watch their values.

::: details
The Variable Manager is the panel at the right edge of the canvas. It lists the [variables](index.md) of the Test and shows their values, also while a run goes on.

| Part of the panel | What you find there |
|---|---|
| Header | The title and the '+ Add' button, which opens [the window for a new variable](02-add-and-edit-a-variable.md). |
| Toolbar | The filter and the sort order. |
| List | One row for each variable, with its value, its badges and four buttons. |

The list of a Test is flat, with no groups. Open a Function on the canvas, and the panel shows [the inputs, outputs and variables of that Function](../08-functions/01-inputs-and-outputs.md) in place of those of the Test.

The panel tells you why it is empty:

| Message | When it shows |
|---|---|
| `No variables yet. Click + Add to create one.` | The Test has no variables. |
| `No variables match filter` | No name fits the text in the filter. |
| `No variables in this snapshot.` | The Test in a past run, or in a session that you watch, has no variables. |

::: design
The Variable Manager panel is the single surface for browsing, inspecting, editing and creating workflow variables during development and execution. The panel presents a flat, user-sorted list. Per-row controls let the user toggle between the runtime and definition views of each value, watch the value in the variable's inspect modal, open the variable's window to edit it, or remove the variable.

**REQ-3.1.3.11** Variable Manager UI panel

The Variable Manager panel appears on the right edge of the canvas, sharing the same collapse and resize behavior as the other canvas panels. The type-aware value bodies it uses to view and edit a variable are the single shared editing surface used across every variable and parameter surface in the application ([Variable Type Editors](02-add-and-edit-a-variable.md)) - the Variable Setter, profile parameters, plugin parameters, and the Suite / Regression / System variable tables all open the same bodies.

**Panel Structure**: Top to bottom:

| Region | Content |
|--------|---------|
| Header | Title `VARIABLE MANAGER` (uppercase, left) and `+ Add` button (right) |
| Toolbar | Filter input (left, ~60% width) and sort dropdown (right, ~40% width) |
| List | Flat list of variable rows, no section grouping |

| Element | Component | Customization |
|---------|-----------|---------------|
| Container | `resizable` | 320px default, 64px collapsed |
| Header | Custom | Uppercase title `VARIABLE MANAGER` (left) and `+ Add` button (right). No count badge. |
| Filter | Shared search input | Filters list by variable name; search icon, clear button named `Clear filter` |
| Sort | shadcn `select` | Three options: Name A-Z (default), Name Z-A, Type. Persisted in localStorage under `var-mgr.sort`. |
| Variable list | Custom | Flat list, no section grouping. Virtualized when > 50 rows. |
| Variable rows | Custom | Two-line grid: name (mono) + action cluster (eye, Inspect, edit, delete) on top; value (type-colored) + flag badges + type badge (rightmost) on bottom. `Unused` indicator surfaces when the variable has no references. |
| Row actions | `button` (icons) | eye, Inspect (magnifying glass), edit (pencil), delete (trash); fixed left-to-right order; hover-visible on the row. |
| Create button | `button` | `+ Add` in the header opens the variable window in Add ([Variable Window](02-add-and-edit-a-variable.md)). |

**Empty State**: When the test has zero variables the panel shows centered, muted text `No variables yet. Click + Add to create one.` The filter input and the Add button remain visible.

When the filter matches no name, the panel shows `No variables match filter`. A past run or a watched session with no variables shows `No variables in this snapshot.`

While a Function is open on the canvas, the panel lists the inputs, outputs and variables of that Function in place of the variables of the Test.
:::

![The Variable Manager after a run, with five variables of different types, one of them secret and masked](../pictures/variable-manager.webp)

## Open and resize the panel

::: basics
The panel is open at first. You can close it to a narrow strip, or drag its edge to resize it.

::: details
The panel is open at first. You close and open it in the same way as the [Tools Palette](../05-workbench/02-tools-palette.md) and the [Console](../09-run-and-debug/07-console.md). A closed panel is a narrow strip with an icon and its name.

An open panel is 320 pixels wide at first. Drag the edge that it shares with the canvas to set another width. The smallest is 240 pixels, and the largest is 60% of the area beside the palette.

WAVE remembers for the browser session how wide the panel is and whether it is open. When the palette opens or the browser window gets smaller, the panel can become narrower. Your width comes back when there is room again.

::: design
**REQ-3.1.3.11**

**Panel Dimensions**: The panel follows the standard collapsible pattern with user resizability:

| State | Width | Content |
|-------|-------|---------|
| Collapsed | 64px | Icon with vertical label (matches palette style) |
| Expanded (default) | 320px | Full variable manager surface |
| Expanded (resizable) | 240px to 60% of the area beside the palette | User-adjustable via resize handle |

The open state and the width the person dragged are kept for the browser session (REQ-5.2.1.50). Opening the palette or a smaller browser window narrows the panel on screen only as far as needed; the dragged width stays the person's choice and comes back when there is room again.
:::

## Find a variable

::: basics
Type part of a name in the filter to make the list shorter. Pick a sort order beside it.

::: details
The filter looks at the names of the variables, and the list changes as you type. The button 'Clear filter' empties it. Beside the filter, pick one of three sort orders. Your browser remembers the order, also after you reload the page.

Press the `Up` and `Down` arrow keys to move from row to row. A click on the row itself, or the `Enter` key on it, does nothing: use its buttons.

::: design
**REQ-3.1.3.11**

**Filter Input**: A search input filters the list by variable name. Filtering applies incrementally as the user types. Existing filter persistence semantics are unchanged.

**Sort Dropdown**: A shadcn `Select` exposes three sort options:

::: details design
| Option | Order |
|--------|-------|
| Name A-Z (default) | Alphabetical ascending |
| Name Z-A | Alphabetical descending |
| Type | Grouped by type, alphabetical within group |

::: design
The selected option persists to localStorage under key `var-mgr.sort` so a user's preferred order survives reloads and tab swaps.

**List Performance**: The variable list uses virtual scrolling for performance:

| Threshold | Behavior |
|-----------|----------|
| 50 or fewer variables | Standard DOM rendering |
| more than 50 variables | Virtual scroll (only visible rows in DOM) |

Hovering a row shows a subtle background highlight. Clicking the row body is a no-op. ArrowUp / ArrowDown moves keyboard focus across rows. Both name and value show the full text in a `title` tooltip when truncated.
:::

## Read a row

::: basics
Each row shows the name of a variable, its value and its type. The badge 'Unused' means that nothing in the Test uses the variable.

::: details
The first line of a row has the name and the buttons. The second line has the value and the badges. When a name is cut, hover over it to see it whole. The type sets what the value looks like, and the color of the value and of the type badge:

| Type | What the row shows | Color |
|---|---|---|
| String | The text, cut after 100 characters | Light blue |
| Integer | The full number | Violet |
| Float | The full number | Pink |
| Boolean | `true` or `false` | Orange |
| Array | The number of items, such as `[3 items]` | Amber |
| Map | The number of keys, such as `{3 keys}` | Green |
| Table | The rows and columns, such as `5×3 table` | Blue |

A variable with no value shows `null`. The value of an expression is cyan, whatever its type. To see a long text, an array, a map or a table whole, [inspect the variable](03-inspect-a-variable.md).

The badges stand in this order, and the type is always the last one on the right:

| Badge | What it means |
|---|---|
| 'Unused' | No Block reads or writes the variable, and no other variable uses it in an expression. The badge is amber. |
| 'IN' | The variable is an input of a Function. |
| 'OUT' | An output of a Block goes into the variable, or the variable is an output of a Function. |
| `{x}` | The value is an [expression](07-expressions.md). |
| `{{ }}` | The value is a [template](08-templates.md). |
| 'SECRET' | The value is secret. |

The badge 'Unused' comes and goes as you change the Test. A variable is in use when its name stands in one of these places:

- a setting of a Block, also in an entry of an array or a map
- an output, a condition or a row of a Variable Setter
- a field of a Function Block
- the expression of another variable

In a template, only a name inside `{{ }}` counts. The text around it does not.

::: design
**REQ-3.1.3.11**

**Variable Row**: Each row is a two-line grid:

| Line | Left | Right |
|------|------|-------|
| 1 | Variable name (mono, truncated) | Action cluster: eye, Inspect, edit, delete |
| 2 | Value text (type-colored, truncated; a null value reads `null` in the null look, VMGR-93) | Secondary flag badges in this order (`Unused`, `IN` or `OUT`, `{x}` or `{{ }}`, `SECRET`) followed by the type badge. Type is always rightmost. |

**REQ-3.2.2.18** Live variable values display

**Variable Display Structure**: Each variable renders as a compact two-row card:

| Row | Left Content | Right Content |
|-----|-------------|---------------|
| Row 1 | Variable name (mono, truncated) | Action cluster: eye, Inspect, edit, delete |
| Row 2 | Value text (type-colored, truncated) | Secondary flag badges in this order (`Unused`, `IN` or `OUT`, `{x}` or `{{ }}`, `SECRET`) followed by the type badge. The type badge is always the rightmost element on the row. |

**Truncation and Overflow**: The panel uses CSS truncation to handle long variable names and values at narrow widths. The ResizablePanel inner wrapper requires `min-width: 0` to allow the flex item to shrink below its content's intrinsic width - without this, `white-space: nowrap` text from the `truncate` utility prevents the panel from narrowing, pushing all content (search bar, action buttons) off-screen. Both variable names and values show the full text in a native browser tooltip (`title` attribute) on hover when truncated.

**Value Formatting**: Values display with type-appropriate formatting in the list view:

| Type | List Display | Truncation |
|------|--------------|------------|
| String | Quoted text | 100 chars, ellipsis |
| Integer | Full value | None (rarely long) |
| Float | Full value | None (rarely long) |
| Boolean | `true` / `false` badge | None |
| Array | `[n items]` summary | Count only |
| Map | `{n keys}` summary | Count only |
| Table | `5×3 table` dimensions | Dims only |
| Secret | `********` with lock icon | Fixed mask |
| Masked copy of a secret | `********`, no `SECRET` badge | Fixed mask |

**Type Colors**: Value text and the type badge use the type's color. Expression-typed value text overrides to cyan; secret value text overrides to slate `********`.

The type badge is one shared pill wherever a variable's type is shown - the Variable Manager rows, the inspect panel, the variable pickers in element configuration, and the condition rows of the assertion builder. A kind that is not one of the variable types (a namespace member, for instance) shows the same pill in a neutral tone rather than borrowing another type's color.

| Type | Color |
|------|--------|
| string | sky `#7dd3fc` |
| integer | violet `#c084fc` |
| float | pink `#f472b6` |
| boolean | orange `#fb923c` |
| array | amber `#fcd34d` |
| map | emerald `#34d399` |
| table | blue `#3b82f6` |

**Flag Colors**: `OUT` indigo `#818cf8`, `SECRET` red `#f87171`, `{x}` (expression marker) cyan `#22d3ee`, `Unused` amber `#fbbf24` (VMGR-105).

**Unused Indicator**: An amber `Unused` badge (VMGR-105) appears on a variable row when no block reads or writes its name - through a setting, an output binding, a condition row, a Variable Setter row, a Function Block field or a map / list entry - and no other variable's expression references it. The indicator reflects the union of workflow references and cross-variable expression references; both must be empty for a variable to read as Unused. The indicator updates whenever the workflow or any variable definition changes.

A variable counts as used when a Block names it in an expression row, or inside a `{{ }}` marker in a template row; the literal text around a marker does not name anything.
:::

## Switch between value and definition

::: basics
After a run starts, the eye on a row chooses what the row shows. With the eye on, you see the value that the variable has now. With the eye off, you see what you wrote when you set up the variable.

::: details
Click the eye icon to switch a row. The eye is on for each row at first:

| Kind of variable | Eye on: value in the run | Eye off: definition |
|---|---|---|
| Literal | The current value, or the last one that WAVE knows | The initial value |
| Expression | The result of the expression | The text of the expression |

With the eye off, the row is in italics and dimmed. With the eye on, it also shows a Current value that [you set](04-change-a-value-in-a-run.md) and that no run has used yet. The next Block that runs uses it.

Before the first run, no row has a value from a run. The eye is then disabled, and the row shows the definition. When you set a plain Current value, not an expression or a template, the eye of that row works before the run too.

In a run, WAVE works out an expression when something uses it for the first time. Until then, the row shows `<not evaluated yet>`. An expression that the run never used keeps this text after the run, and in the past run.

WAVE remembers the eye of each row until a Reset of the run removes the values. Pause and Stop change nothing. The eye is always disabled on a secret, because its value is masked.

::: design
**REQ-3.2.2.18**

**Eye Toggle**: The eye icon controls which value the row shows. ON (default) shows the runtime value; OFF shows the definition value rendered italic and dimmed. For literals the runtime value is the current/last-known value and the definition is the initial value. For expressions the runtime value is the evaluated result and the definition is the expression text itself. When an expression has no runtime value yet (it has not been referenced during execution), the runtime view shows a muted `<not evaluated yet>` placeholder. The eye is disabled on secret rows; secrets are always rendered as `********` and have no runtime/definition distinction.

**REQ-3.1.3.11**

**Eye Behavior Details**: The signal "row has runtime data" is membership in the runtime values map populated by the WebSocket variable-change events; it is independent of the value itself (a row whose runtime value is `null` still counts as "has runtime data"). When an expression row has no runtime entry yet, the runtime-side display shows a muted `<not evaluated yet>` placeholder; the eye stays enabled so the user can flip to the definition (expression text) and back.

**Eye State Lifecycle**: Per-row eye state is held in memory, default ON. It resets only when the runtime values map is cleared - the same Reset signal that clears the runtime values themselves (workbench session-id transition to null). Pause, Stop, and mid-session events do NOT clear runtime values, so they do NOT clear the user's per-row eye choices.

Before the first run no row has runtime data: the eye is disabled and the row shows the definition, except on a row with a literal Current value that waits for the run.

**Eye Toggle**: ON shows the runtime value (default), OFF shows the definition value italic + dim. For literals: runtime = current/last-known, definition = initial. For expressions: runtime = evaluated, definition = expression text. Disabled on secret rows (tooltip: secrets are always masked). For an expression with no runtime value, the runtime view shows muted `<not evaluated yet>`. Per-row state held in memory; resets only when the runtime values map is cleared (Reset signal). See [Switch between value and definition](#switch-between-value-and-definition) for the full behavior spec.

**REQ-3.1.3.13** Computed variables with expressions and runtime evaluation

The Variable Manager surfaces computed (expression) variables with a cyan `{x}` flag badge on the row and in the inspect modal header. The inspect modal gives every expression variable two complementary renderings - the expression source and the evaluated runtime value - switched through the explicit View dropdown (see [Inspect a variable](03-inspect-a-variable.md)). Evaluation follows the lazy model of the variable system design ([Computed variables](07-expressions.md)): an expression evaluates when first referenced, the realized value is pushed like any other variable change, and an unreferenced expression keeps its `Not evaluated yet.` display through run end and into the execution's history view.
:::

## Inspect, edit or delete a variable

::: basics
Click the magnifying glass icon to see the whole value. Click the pencil icon to change the variable, and the trash icon to delete it. You cannot edit or delete a variable while the run goes on. Wait for the end, or use [a debug run](../09-run-and-debug/05-debug-a-test.md), which can pause.

::: details
Each row has four buttons, always in the same order: the eye, Inspect, edit and delete.

- **Inspect**, the magnifying glass icon, opens [a window that shows the value](03-inspect-a-variable.md) and changes nothing. The icon stays indigo while the window is open. A second click brings the open window to the front.
- **Edit**, the pencil icon, opens [the variable's window](02-add-and-edit-a-variable.md), filled in. You change every type of variable there. When the window is already open, the pencil brings it to the front.
- **Delete**, the trash icon, always asks you to confirm. When other parts of the Test use the variable, the question names what will break.

What you can change depends on the run and on what you have open:

| When | Add | Edit | Delete |
|---|---|---|---|
| Before a run, while it is paused, and after it | Yes | Yes | Yes |
| While the run goes on | Yes | No | No |
| In a [past run](../11-results/01-past-runs.md), or while you [watch the session of another person](../13-ai-assistants/03-work-in-the-same-test.md#watch-another-session) | No | No | No |
| In a Function that you opened in View, or a Shared Function that you opened in a Test | No | Only the Current value | No |

In the last case, you can look at the Initial value, but every field except the Current value is locked. Where you cannot add a variable, '+ Add' does not show.

When you edit an expression, the window shows the text of the expression, never its result. WAVE does not save expressions that use each other in [a circle](07-expressions.md#use-other-variables).

::: design
**REQ-3.1.3.11**

**Action Cluster**: Four icons, fixed left-to-right order:

| Icon | Behavior | Disabled |
|------|----------|----------|
| eye | Toggles the row's value display between runtime (default ON) and definition (OFF, italic + dim). For literals: runtime = current/last-known, definition = initial. For expressions: runtime = evaluated value, definition = expression text. | Always disabled on secret rows (tooltip: secrets are always masked). |
| Inspect (magnifying glass) | Opens (or focuses, if already open) the variable's floating inspect modal. The icon renders indigo while the variable's modal is open. | Disabled on a secret row that holds a hidden value (tooltip: secret values cannot be expanded). A secret holding no value opens; the modal only shows values, and the secret's value is set in the variable's window from the pencil (REQ-3.1.2.10). |
| edit (pencil) | Opens the variable's window, filled, in Edit (see [Add and edit a variable](02-add-and-edit-a-variable.md)); the pencil on a variable whose window is open focuses it. Rename is the window's Name field. | While the run is actively running, visually disabled with a tooltip; in the history (read-only) workbench and while mirroring another person's session. Before a run, paused and after a run it is enabled (VMGR-107). On a read-only definition (a Function opened in View, or a Shared Function drilled into) it stays enabled and opens the window with only the Current value editable: the Initial view stays selectable and shows the saved value read-only, and every other field is locked. |
| delete (trash) | Routes to the existing delete flow, which always asks to confirm first; when output bindings or input references exist, the confirm names what will break. | Follows the pencil: while the run is actively running; in the history (read-only) workbench and while mirroring (VMGR-107). Always disabled on a read-only definition. |

**Edit / Delete Locking**: Edit and delete are disabled only while the run is actively running - enabled before a run, paused and after a run (VMGR-107) - and in the history (read-only) workbench and while mirroring. On a read-only definition (a Function opened in View, or a Shared Function drilled into) delete is disabled and Edit opens the window with only the Current value editable; the Initial view stays selectable and read-only. Eye toggle remains usable in both states.

**Editing**: Editing any variable - scalar or complex, literal or computed - happens in its window (see [Add and edit a variable](02-add-and-edit-a-variable.md)), opened from the row pencil; the inspect modal only shows values. There are no separate per-type edit dialogs: the window's value field and the shared "Edit value" window it opens cover every type.

**REQ-3.1.3.13**

Editing a computed variable edits its expression source, never its evaluated result: the variable's window presents the source in its expression box with variable autocomplete, and the expression-cycle check is part of the design-time validation that gates Save (see [Add and edit a variable](02-add-and-edit-a-variable.md)).

'+ Add' stays while a run goes on. It is hidden in a past run, while the person watches the session of someone else, and in a read-only definition.
:::

## Rename a variable

::: basics
Click the pencil icon and change the name. WAVE changes the name in every place that uses the variable.

::: details
Change the field 'Name' in the variable's window, and follow [the rules for a name](02-add-and-edit-a-variable.md#name). This works the same way for a variable, and for an input, an output or a variable of a Function. WAVE puts the new name in all these places:

- Expressions and templates, in the settings of Blocks and in other variables
- Conditions of [Assert](../../blocks/02-controls/04-assert.md), If / Else, Switch, While and [Wait Until](../../blocks/02-controls/08-wait-until.md)
- The variables and the values in a [Variable Setter](../../blocks/02-controls/11-variable-setter.md)
- The outputs of Blocks, and the fields of Function Blocks
- The secret mark of an output of a Function, on each Block of that Function
- Query aliases

When a name in an expression no longer fits a variable, [the check of the Test](../05-workbench/10-check-a-test.md) shows it.

::: design
**REQ-3.1.3.11**

**Variable Rename**: Rename happens in the variable's window, the same for a variable, a Function local, an input and an output: the Name field is editable whenever the window edits, whichever value the switch picks (VMGR-108). The name rules are:

| Aspect | Behavior |
|--------|----------|
| Name validation | Python identifier rules (`[a-zA-Z_][a-zA-Z0-9_]*`), max 64 characters |
| Keyword rejection | Cannot use Python keywords (if, else, for, etc.) |
| Duplicate detection | Cannot rename to a name already used in scope; inside a Function, inputs, outputs and locals share one namespace |
| Reference updates | Every reference is refactored to the new name automatically |

**Rename Implications**: A rename reaches every place that names the variable, the same places the Unused badge counts:

| Location | Update |
|----------|--------|
| Expressions and templates in block settings and in other variables | Automatic |
| Condition rows of Assert, If/Else, Switch, While and Wait Until | Automatic |
| Variable Setter rows (values and targets) | Automatic |
| Output bindings and Function Block input fields | Automatic |
| The Secret mark a renamed secret output carries on each Function Block's outputs table | Automatic |
| Query aliases | Automatic |
| Expression validation | Flags any reference that no longer resolves |
:::

## Follow values during a run

::: basics
The values change in the panel while the run goes on. You do not need to reload the page.

::: details
A row changes by itself each time a Block writes the variable or WAVE works out its expression. When a value changes very fast, the row shows the newest one, at most once every 200 milliseconds. A fast variable does not slow down the others.

- While the run is paused, the rows still show each change of a value.
- When no run goes on, the values stay as they are.
- A changed row has no highlight. Only when you watch the session of someone else does a changed row pulse in violet.
- An open [inspect window](03-inspect-a-variable.md) follows the run too, and always shows the whole value.
- In a past run, the panel shows the values from the end of that run.

When you come back to the Workbench from Settings, WAVE reads the system variables again, so that expressions use their current values. Your unsaved changes stay.

::: design
**REQ-3.2.2.18**

The Variable Manager panel displays runtime variable values during workflow execution. Values update in real-time as blocks execute and modify variables, providing immediate visibility into workflow state without requiring log inspection or manual refresh.

**REQ-3.1.3.12** Auto-refresh variables on change

Variable values update automatically during workflow execution without user intervention. The update mechanism uses WebSocket push from the backend to the frontend.

**Visual Feedback for Updates**: When a variable value changes, the row's value updates in place:

| Feedback | Duration | Purpose |
|----------|----------|---------|
| Value animation | Crossfade transition | Smooth value transition |

Outside watch mode a changed row is not highlighted: a real Test runs fast and changes its variables many times a second, so a per-change highlight would only flash. In watch mode the violet mirror pulse is the one changed-row cue (WATCH-4).

**REQ-3.2.2.18**

**Full-Value Live Inspection**: The per-variable inspect modal (see REQ-3.1.3.11) is the untruncated live surface: its Current mode renders the complete runtime value and re-renders in real time as variable-change events arrive, both during live execution and from the end-of-run snapshot in the history workbench. The WebSocket push carries full values for scalar types, so the modal displays scalar runtime values without any additional fetch.

For complex types (array, map, table) the stream carries only count summaries (a value masked whole carries the bare placeholder instead, see REQ-3.1.3.5), so full values come from a read-only workbench session variables resource that exposes the live session's current variable values, filtered to the requested names and with secret values masked. An open inspect modal fetches the full value when it opens and re-fetches whenever a change summary for its variable arrives - the summary acts as an invalidation signal. This keeps the refresh event-driven with no polling loop; the per-variable stream throttle naturally bounds the fetch rate. Table values are served in the canonical column-schema shape (named, typed columns plus row arrays) so an empty table still carries its column structure; the table body also accepts the row-object list shape used by persisted definitions. The history workbench needs no fetch at all - its end-of-run snapshot already contains full values - and an idle workbench renders the persisted definition, which is also already full.

**REQ-3.1.3.12**

**Full-Value Refresh for Open Inspectors**: A complex-type change summary on the stream doubles as the invalidation signal for that variable's open inspect modal: the modal re-fetches the full value from the workbench session variables resource when a summary for its name arrives (see REQ-3.2.2.18). Rows never fetch full complex values - they render the summary itself.

**Error States**: Variable fetch failures display gracefully:

| Error | Display | Recovery |
|-------|---------|----------|
| Variable not found | Muted "undefined" text | Auto-retry on next event |
| Network error | Error icon with tooltip | Manual refresh available |

**System Variable Refresh**: On workbench mount (including navigation back from Settings), system variables are re-fetched to ensure namespace expressions resolve against current values without disturbing unsaved edits.

### How values reach the panel

**REQ-3.1.3.12**

**WebSocket Push Architecture**: The backend pushes variable changes to all subscribed workbench clients for the active session:

| Component | Responsibility |
|-----------|----------------|
| Execution engine | Emits `variable_changed` event when a block modifies a variable, when an expression is evaluated, or when any other engine path writes a variable |
| WS server | Forwards every emitted change to the workbench session's subscribers |
| Frontend | Records the new value in a runtime values map and re-renders matching rows in real-time |

**Throttle Strategy**: To prevent flooding during rapid updates (e.g., fast counters):

| Rule | Value | Rationale |
|------|-------|-----------|
| Max push rate | 1 per variable per 200ms | Prevents flood, maintains real-time feel |
| Coalescing | Last value wins | Only latest value pushed within window |
| Per-variable | Independent throttle | One fast var doesn't delay others |

**Throttle Implementation Details**: The backend `variable_push` service implements intelligent throttling:

| Aspect | Implementation |
|--------|----------------|
| Time tracking | Uses `time.monotonic()` for accurate elapsed time (immune to clock adjustments) |
| Immediate push | If outside throttle window, push immediately |
| Pending storage | If inside window, store value as pending (overwrites any previous pending) |
| Scheduled flush | After initial push, schedule async task to flush pending after remaining delay |
| Last-value-wins | Multiple rapid updates within window result in single push of final value |
| Per-variable state | Each variable path maintains independent last-push timestamp |

**Throttle Timeline Example**: Variable `counter` updated rapidly:

```
t=0ms    counter=1  → Push immediately (no prior push)
t=50ms   counter=2  → Store pending (within 200ms window)
t=100ms  counter=3  → Overwrite pending (still in window)
t=150ms  counter=4  → Overwrite pending (still in window)
t=200ms  (scheduled) → Push counter=4 (flush pending)
t=250ms  counter=5  → Store pending (within 200ms of the push at t=200ms)
```

**Push Content by Type**: Different data types push different content for efficiency:

| Type | Push Content | Rationale |
|------|--------------|-----------|
| Scalar (string, integer, float, boolean) | Full value | Small payload |
| Array | `{count: n, changed: true}` | Summary only, FE fetches on expand |
| Map | `{count: n, changed: true}` | Summary only, FE fetches on expand |
| Table | `{rows: n, cols: m, changed: true}` | Summary only, FE fetches on expand |
| Array, map or table masked whole | The bare placeholder | No count and no shape, flagged or a copy of a secret (REQ-3.1.3.5) |

**WebSocket Message Format**:

| Message Type | Content | Panel Response |
|--------------|---------|----------------|
| `variable_changed` | Variable path, value (or summary), type | Update matching row(s) |
| `block_completed` | Block ID, output variable summaries | Update affected variables |
| `execution_completed` | Final state flag | Refresh all variables via API |

**No Polling**: WebSocket push eliminates polling overhead:

| Context | Strategy |
|---------|----------|
| Execution running | WS push only (throttled) |
| Execution paused | WS push (no polling needed) |
| Idle/No execution | Static (no updates) |
:::

## Secret variables

::: basics
A secret variable shows `********` in place of its value, and has a red badge. You can replace the value. WAVE does not show the saved one unless [a setting](../07-secrets/01-masking-and-reveal.md) shows it.

::: details
The box ['Mark as secret'](02-add-and-edit-a-variable.md#mark-as-secret) in the variable's window makes a variable secret. On the row of a secret variable:

- The value reads `********`, and it stays masked when it changes in a run. A secret with no value shows `null`.
- The red badge 'SECRET' stands to the left of the type.
- The eye is disabled.
- Inspect is disabled while the secret holds a hidden value. A secret with no value opens, but you set its value with the pencil.
- The pencil opens the window, where a saved value shows as dots. You can [replace it](../07-secrets/index.md#change-or-remove-a-secret).

When another variable holds a copy of a secret, its value reads `********` too, but the row has no 'SECRET' badge. An array, a map or a table that WAVE masks shows no count.

[Secrets](../07-secrets/index.md) tells where else WAVE masks a value. To see the real values, use [the switch 'Reveal test variables'](../07-secrets/01-masking-and-reveal.md#show-secrets-in-all-of-wave).

::: design
**REQ-3.1.3.11**

**Secret Variable Handling**:

| Aspect | Behavior |
|--------|----------|
| Value display | Masked as `********` (slate text) |
| `SECRET` flag badge | Red, sits left of the type badge |
| Eye toggle | Disabled with tooltip explaining secrets are always masked |
| Expand / inspect | Disabled while the secret holds a hidden value; a secret holding no value opens the inspect modal, which only shows values |
| Window | The window's `Mark as secret` checkbox declares a variable or parameter secret, in Add and in Edit; in Edit, turning it on for a saved plain variable or off for a saved secret asks to confirm first (VMGR-109) |
| Editing | The pencil opens the window, where a secret value shows as dots and is replaced, never shown, so secret values stay masked everywhere they appear |

**REQ-3.1.3.12**

**Secret Handling**: A changed secret value updates in place and stays masked.
:::

::: design
## Design decisions

| ID | Decision |
|----|----------|
| VMGR-1 | Header row: uppercase title `VARIABLE MANAGER` (left) and `+ Add` button (right). No count badge. |
| VMGR-2 | Toolbar row below header: filter input (left, ~60% width) and sort dropdown (right, ~40% width). |
| VMGR-3 | Sort dropdown options: `Name A-Z` (default), `Name Z-A`, `Type`. Persisted in localStorage under key `var-mgr.sort`. |
| VMGR-4 | Flat variable list. No Watch List section, no scope groups, no `All Variables` collapsible header. |
| VMGR-5 | Per-row two-line grid: line 1 = variable name (mono, left) + action cluster (right); line 2 = value text (left, type-colored) + badges (right). |
| VMGR-6 | Action cluster left-to-right: eye, Inspect (magnifying glass, FIELD-11), edit, delete. Same order on every row. |
| VMGR-7 | Badge order: secondary flags (`Unused`, `IN` or `OUT`, `{x}` or `{{ }}`, `SECRET`) appear left of the type badge; type badge is always rightmost. |
| VMGR-8 | Eye toggle: ON (default) shows runtime value, OFF shows definition value rendered italic + dim. For literals: runtime = current/last-known, definition = initial. For expressions: runtime = evaluated value, definition = the expression text. A Current-mode edit that no run has used yet shows on the row, since it is what the next block run uses: a literal shows its new value, and an expression or a template is read from its edited source, not from the saved one. |
| VMGR-9 | Eye disabled on secret rows with tooltip explaining secrets are always masked. For expression rows that have no runtime value yet, the value cell shows a muted `<not evaluated yet>` placeholder; eye stays enabled. |
| VMGR-10 | Per-row eye state held in memory. Resets only when runtime values are cleared (the existing Reset signal); pause/stop/mid-session do not reset, and neither does a session that drops its last runtime value. |
| VMGR-11 | The Inspect icon, a magnifying glass (FIELD-11), is rendered on every row; it opens (or focuses) the variable's floating inspect modal (VMGR-15 through VMGR-22), which only shows values. Disabled on a secret row that holds a hidden value; a secret holding no value opens, and its value is set in the variable's window from the pencil (VMGR-106, VMGR-108), masked and write-only. |
| VMGR-12 | Edit (pencil) opens the variable's one window, filled, in Edit (VMGR-106). Delete (trash) routes to the existing delete flow, which always asks to confirm first; when bindings or references exist, the confirm names what will break. Both follow VMGR-107: enabled whenever the run is not actively running, disabled while it runs and in the history (readOnly) workbench. |
| VMGR-13 | Row body click is a no-op; hover shows a subtle bg highlight; ArrowUp/ArrowDown moves keyboard focus across rows; Enter is a no-op. |
| VMGR-14 | Empty state copy (zero variables): centered, muted `No variables yet. Click + Add to create one.` Filter input and Add button remain visible. |

**Type Colors** (value text + type badge): string `#7dd3fc` sky, integer `#c084fc` violet, float `#f472b6` pink, boolean `#fb923c` orange, array `#fcd34d` amber, map `#34d399` emerald, table `#3b82f6` blue.

**Flag Colors**: `OUT` indigo `#818cf8`, `SECRET` red `#f87171`, `{x}` (expression) cyan `#22d3ee`, `Unused` amber `#fbbf24` (VMGR-105).

**Value Text Overrides**: `isExpression` cyan `#22d3ee`; `isSecret` slate `#94a3b8` rendered as `********`.

### The badge 'Unused'

| ID | Decision |
|----|----------|
| VMGR-105 | Every `Unused` badge is amber. A name counts as referenced when a block setting, an output binding, a condition row, a Variable Setter row, a Function Block field, a map or list entry, a reference setting or another variable's expression names it. The tooltip stays "Not referenced by any block or other variable." |
:::
