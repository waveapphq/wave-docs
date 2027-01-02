# Inspect a variable

::: basics
The inspect window shows one variable with its full value. Open it to watch the value change while a Test runs. It only shows values and changes nothing.

::: details
The inspect window shows one variable and its full value, live, while a Test runs. It floats over the Workbench, so you can still use the canvas and the [Variable Manager](01-variable-manager.md) behind it.

Use it for a value that is too long for a row, or for a variable that you want to follow during a run.

The window only shows values. To change one, click the pencil icon on the row, which opens [the variable's own window](02-add-and-edit-a-variable.md).

::: design
**REQ-3.1.3.11** Variable Manager UI panel

**Variable Inspect Modal**: The row Inspect icon, a magnifying glass, opens a floating, non-blocking inspect surface dedicated to that one variable. The modal is draggable by its header bar, resizable on both axes from a bottom-right corner grip (every floating sheet in the application shares this both-axis resize with a per-surface minimum size), and never blocks the canvas or the panel behind it.
:::

## Open an inspect window

::: basics
In the Variable Manager, click the magnifying glass icon on the row of a variable. You can open a window for each variable that you want to watch, also before the run starts.

::: details
Click the magnifying glass icon on the row of the variable in the Variable Manager. While its window is open, the row has an indigo edge, a light indigo background and an indigo icon.

- **Several variables**: Each variable has one window of its own. The newest window opens on top, a little to the side of the last one.
- **Same variable again**: A second click on the icon brings the open window to the front.
- **Before a run**: Open the windows while nothing runs. They show live values as soon as the run gives some.
- **Move and resize**: Drag the header to move the window. Drag its bottom right corner to change its width and height. The type of the variable sets the size at the start and the smallest size.
- **In a Function**: A window that you open inside a Function stays open when you leave the Function, and still shows the variable of that Function.
- **Close**: Click the cross in the header. The window also closes when you delete the variable, close the Test or open another Test.
- **Come back**: When you leave the Workbench, or load the page again, your windows open again with the same Test.

You cannot inspect a [secret](01-variable-manager.md#secret-variables) while its value is hidden.

The header shows the name of the variable and its type. An expression variable also has the badge `{x}`, and a template has `{{ }}`.

A value that you save in another place shows in the window at once.

::: design
**REQ-3.1.3.11**

| Aspect | Behavior |
|--------|----------|
| Instancing | One modal per variable; inspecting an already-inspected variable focuses its existing modal. Modals for different variables stack freely with newest-on-top z-ordering and a cascade offset |
| Lifecycle | The modal is a live view: a value saved from any other surface appears in it immediately; deleting the variable closes its modal; closing the Test or opening another one closes all modals; after leaving the workbench or a page load they open again with the same Test (SHELL-9) |
| Source row indicator | While a variable's modal is open its panel row carries a 2px indigo inset left edge, a faint indigo background tint, and an indigo Inspect icon |
| Header | Drag grip, variable name (mono), flag badge for expression variables (`{x}`), type badge in the panel's badge palette, close button |
| Body | The full, untruncated value rendered by a type-shaped body (scalar text, array rows, map rows, table grid - see [Arrays, maps and tables](#arrays-maps-and-tables)). The list-view truncation rules do not apply inside the modal |
| Footer | Two zones: mode and view selectors (left; a string watcher shows a Format selector in the view slot) and the type-aware metric (center). The watcher only shows values, so it carries no action zone (VMGR-18) |

The header of a template variable has the flag badge `{{ }}`.

A modal opened inside a Function stays open when the canvas leaves that Function, and keeps showing the variable of that Function.

**Default Sizing by Type**: Integer, float, and boolean literal watchers open at the compact width; strings, expressions, arrays, and maps open at the standard width; tables open wider to give the grid room. All watchers share both-axis resizability, each down to the minimum size of its type.
:::

## Pick which value shows

::: basics
The first menu in the footer picks the value. 'Current' shows the value in the run, and 'Initial' shows the value that you saved. 'Compare' shows both.

::: details
The first menu in the footer is the mode. A window opens in 'Current'.

| Mode | What it shows |
|---|---|
| 'Initial' | The saved definition: the value that you wrote, or the source of an expression. It shows dimmed. |
| 'Current' | The value in the run. Before a run, it shows the definition, or a [Current value that you set](04-change-a-value-in-a-run.md#set-a-value-before-a-run). For an expression, it shows `Not evaluated yet.` |
| 'Compare' | Both at once. See [Compare two values](#compare-two-values). |

During a run, 'Current' also covers a variable that the run has not changed:

- It shows the value that the run started with, or `null` when the variable started as null.
- When you edit the definition while the run is paused, 'Initial' shows the edit and 'Current' does not.
- When the run has ended, 'Current' shows the definition of such a variable again. The next run of one Block or part of the Test reads that value.

With its [eye](01-variable-manager.md#switch-between-value-and-definition) on, the row in the Variable Manager shows the same value as 'Current'. Only a variable that has no result yet looks different:

- **An expression**: Before the first run, the row shows the text of the expression, and the window shows `Not evaluated yet.`
- **A template**: The row shows the text that you wrote, and the window shows `Not rendered yet.`

::: design
**REQ-3.1.3.11**

**Inspect Modes**: A footer dropdown switches the modal between three views of the variable. The trigger is a text label with a chevron; the menu lists the mode names with a check on the selected entry and opens upward.

| Mode | Shows | Styling |
|------|-------|---------|
| Initial | The persisted definition value: the literal the author wrote, or the expression source text | Value dimmed + italic (matches the rows' definition view treatment) |
| Current (default) | The runtime value when execution data exists; identical to the definition when none does | Normal value styling |
| Compare | The Initial and Current values side by side in two panes | Initial pane dimmed + italic; Current pane normal |

Because Current degrades to the definition when no runtime data exists, the modal can be staged as a watcher before a run: the user opens inspectors while idle and they go live the moment execution produces values.

While an expression or a template has no result, its row looks different from the mode Current. The row shows the text of an expression before the first run, where the modal shows `Not evaluated yet.` The row always shows the source of the template, where the modal shows `Not rendered yet.`
:::

## Compare two values

::: basics
Pick 'Compare' to see the saved value and the value in the run in one window. For a text, an array, a map or a table, the footer tells how the size changed, such as `3 -> 4 items`.

::: details
'Compare' shows two parts, 'Initial' and 'Current'. For a String, an Array, a Map or a Table, 'Initial' is on the left and 'Current' on the right. Both parts scroll up and down together, and a wide table scrolls sideways inside its own part.

WAVE does not mark the differences. The footer shows how the size changed, with an arrow even when both sizes are equal:

| Variable | Footer in 'Compare' |
|---|---|
| String with a plain value | `42 -> 84 chars` |
| Integer, Float, Boolean | Nothing |
| String with an expression, or a template | Nothing |
| Array | `3 -> 4 items` |
| Map | `2 -> 3 keys` |
| Table | `1 -> 3 rows`. It does not count the columns. |
| One value is null | `null` in place of the count, such as `null -> 3 items` |
| Array, Map or Table with an expression | `expression -> 4 items`, or `expression -> no value yet` before the first result |
| Value of the wrong type | `type mismatch`, in amber and with no arrow |

For an expression, the part 'Initial - source' always shows the source. The type decides the other part:

- **Array, Map or Table**: 'Current - evaluated' shows the result, or `Not evaluated yet.`
- **String, Integer, Float or Boolean**: 'Current - source' shows the source that counts now, not the result. A template has this part too.

The [view menu](#change-the-view) works in 'Compare' too:

- For an array, a map or a table with a plain value, the view applies to both parts.
- For one with an expression, the view applies to the right part, and the menu has no 'Expression'. When you leave 'Compare', a view 'Expression' that you had before returns.
- For any other expression, the menu is locked.

The [format menu](#format-a-text-value) does not show in 'Compare'.

Before a run, both parts show the definition of a variable with a plain value. WAVE does not keep the mode 'Compare': the window opens in 'Current' the next time.

::: design
**REQ-3.1.3.11**

**Compare Mode**: Compare splits the body into two plain side-by-side panes - the persisted definition on the left, the live value on the right. Each pane renders exactly what its mode renders on its own: the Initial pane is the dim + italic definition body, the Current pane is the full runtime body with its fetch pipeline, empty state, and type-mismatch guard unchanged. There is no diff highlighting - a deliberate performance stance for large complex values; the two renderings themselves show the delta. Each pane carries a small uppercase muted label (`Initial` / `Current`); expression watchers annotate them `Initial - source` and `Current - evaluated`. A hairline divider separates the panes, both share one vertical scroll, and table mini-grids render and scroll inside their own pane rather than spanning the sheet. The first-fetch skeleton and the large-value cap apply per pane. While idle, both panes render the definition, consistent with staging a watcher before a run.

The footer metric becomes a delta describing both values, and the arrow always renders while in Compare even when the two sides are equal:

| Watcher | Compare metric |
|---------|----------------|
| string | `42 -> 84 chars` |
| integer / float / boolean | empty |
| array | `3 -> 4 items` |
| map | `2 -> 3 keys` |
| table | `1 -> 3 rows` (rows only; the column delta is visible in the panes) |
| a null side | `null` in place of its count, e.g. `null -> 3 items` |
| expression (evaluated) | `expression -> 84 chars` / `expression -> 4 items` |
| expression (no runtime value) | `expression -> no value yet` |
| type mismatch | `type mismatch` in the warning amber, with no arrow |

In Compare the View dropdown drives the panes the same way it drives a single mode. Literal complex watchers keep `Visual` / `Code` and the choice applies to both panes. Expression watchers always render the Initial pane as the cyan source - the definition IS the source - so the View dropdown describes the Current pane only: the `Expression` option is absent because it would merely duplicate the Initial pane. An expression scalar is therefore left with a single `Last Evaluated` option, so its dropdown renders disabled showing `Last Evaluated`; expression complex watchers keep `Visual` / `Code`. A view selection of `Expression` carried in from another mode coerces to the evaluated view while in Compare and is restored on leaving. Compare is never persisted - a watcher always reopens in Current.

The Format control of a string does not show in Compare.

For a template, and for a string, integer, float or boolean expression, Compare shows two sources, `Initial - source` and `Current - source`, and no metric.
:::

## Change the view

::: basics
Some values can show in more than one way, and a second menu in the footer picks the view. For an expression, you can see its last result or its source. For an array, a map or a table, you can see rows or JSON.

::: details
The view menu is to the right of the mode. The variable decides which views it has:

| Variable | Views |
|---|---|
| Integer, Float or Boolean with a plain value | No menu, because there is one way to show it. |
| String with a plain value | No view menu. A [format menu](#format-a-text-value) takes its place. |
| Array, Map or Table with a plain value | 'Visual', 'Code' |
| String, Integer, Float or Boolean with an expression | 'Last Evaluated', 'Expression' |
| Array, Map or Table with an expression | 'Visual', 'Code', 'Expression' |

A template has [two views of its own](08-templates.md#see-the-text-and-the-result).

| View | What it shows |
|---|---|
| 'Last Evaluated' | The result of the expression, shown like any value of its type. |
| 'Visual' | Rows or a grid, as [Arrays, maps and tables](#arrays-maps-and-tables) describes. |
| 'Code' | The whole value as indented JSON that you can only read, with line numbers and parts that fold. A table shows as a list of rows. |
| 'Expression' | The source of the expression, in cyan. |

The window opens in 'Visual' or 'Last Evaluated' at first. When you pick another view, WAVE remembers it for that variable until your browser session ends.

WAVE works out an [expression](07-expressions.md) when the run first uses it. Until then, the window shows `Not evaluated yet.` in every view but 'Expression'. You see the same line in a past run that never used the variable.

In the mode 'Initial', the menu of an expression is locked on 'Expression', because the saved value is the source. Go back to 'Current', and the view that you had returns.

::: design
**REQ-3.1.3.11**

**Inspect Views**: The footer carries a View dropdown immediately right of Mode - the same text-label + chevron trigger style and an upward-opening text + check menu - whenever the watcher has more than one way to render its value:

| Watcher | View menu |
|---------|-----------|
| Literal scalar | No View dropdown - a literal scalar has exactly one rendering |
| Expression scalar | `Last Evaluated` / `Expression` |
| Literal complex (array / map / table) | `Visual` / `Code` |
| Expression complex | `Visual` / `Code` / `Expression` |

| View | Shows |
|------|-------|
| Last Evaluated | The evaluated runtime value, rendered exactly like a literal of the declared type |
| Visual | The type-shaped body of [Arrays, maps and tables](#arrays-maps-and-tables) |
| Code | The value as pretty-printed two-space JSON in the application's read-only code editor surface, with the same syntax tinting, line numbers, and code folding as the existing JSON editors. Tables serialize as a list of row objects |
| Expression | The expression source, raw, in the expression cyan |

Until the person picks a View, a watcher opens in its evaluated view (Last Evaluated for scalars, Visual for complex types). After that it opens in the View picked last for that variable, for the browser session (REQ-5.2.1.50, VMGR-28, VMGR-39). Menus are plain text with a check on the selected entry; they contain no icons and no permanently disabled entries. A literal string scalar likewise shows no View dropdown, but its footer view slot carries the Format selector described under [Format a text value](#format-a-text-value).

**Expression Variables in the Inspect Modal**: Expression-ness is an explicit view, not an implicit fallback. The evaluated views (Last Evaluated for scalars, Visual and Code for complex types) render the evaluated runtime value exactly like a literal of the declared type; the Expression view renders the cyan source and is reachable in any mode. While the expression has no runtime value - idle, not yet referenced by the run, or a history run that never referenced it - the evaluated views show a single centered muted italic `Not evaluated yet.` line. Evaluation state needs no dedicated signal: the engine realizes an expression on first reference and pushes the realized value like any other variable change, so "evaluated" is exactly "a runtime value exists".

In Initial mode the View dropdown is disabled showing `Expression`: the persisted definition of an expression variable IS its source. Switching back to Current restores the previous view selection. Cyan is reserved for expression source everywhere in the modal - an evaluated value never renders cyan.
:::

## Format a text value

::: basics
A string that holds JSON, XML or YAML shows with colors, so it is easier to read. WAVE finds the format by itself, and you can pick another one in the footer.

::: details
A string with a plain value has a format menu in the footer:

| Format | How the text shows |
|---|---|
| 'Auto' (the default) | With the colors of the format that WAVE finds. The menu names it, such as 'Auto (JSON)'. |
| 'Plain' | As plain text, with no colors. |
| 'JSON', 'XML', 'YAML' | With the colors of that language. WAVE underlines a part that is not correct. |

On 'Auto', the format follows the text: when the value changes, WAVE looks for the format again. A format that you pick stays for that window. It is not saved with the variable, so a new window starts in 'Auto'.

The 'Edit value' window, where you edit a string, has the same menu and a 'Format' button. See [Edit a long text](../05-workbench/06-values-in-a-block.md#edit-a-long-text). A mistake in the format never stops you from saving there, because a string can hold any text.

::: design
**REQ-3.1.3.11**

**String Value Formatting**: A string variable's value is often structured text - JSON, XML, or YAML - or a template with interpolation placeholders. The string body carries a Format control that governs how the value is rendered in the watcher and how it is edited in the shared "Edit value" window. The control is a footer dropdown in the same left-zone slot that complex and expression watchers use for their View dropdown; a literal string has no View dropdown, so the slot is free. It uses the same text-label trigger with a chevron and an upward-opening text + check menu as the other footer selectors.

| Format | Rendering |
|--------|-----------|
| Auto (default) | The format is detected live from the shown value and the matching highlighting applies; the trigger shows the detected format, for example `Auto (JSON)` |
| Plain | No highlighting; the value is flat monospace text |
| JSON / XML / YAML | Syntax highlighting and advisory linting for that language |

While Auto is selected, detection follows the text, also while the user types, and a manual choice holds for that watcher. The format is a display and edit aid, not part of the value, so it is never persisted - a watcher reopens in Auto.

Linting in the data formats is advisory: a malformed region is underlined, but a string value is valid as a string whether or not it parses, so the lint never blocks Save. This is the deliberate contrast with the complex Code view, where invalid JSON does block Save because there the value is the parsed structure. Template is a value kind, not a format (VMGR-75).

While editing in a data format in the "Edit value" window, a Format button sits beside the dropdown and pretty-prints the current text in the active format in place; because a string is freeform text the button reformats the current draft rather than reverting it to a last-valid structure. The button is offered only for the data formats - it is absent for Plain.
:::

## Arrays, maps and tables

::: basics
An array shows one row for each item. A map shows one row for each key with its value. A table shows as a grid.

::: details
This is what the 'Visual' view shows:

| Type | What you see |
|---|---|
| Array | One row for each item, with its position and its value. |
| Map | One row for each entry, with its key and its value. |
| Table | A grid with a header that stays in place. The first column, `#`, is the number of the row. A wide grid scrolls sideways. |

Positions and row numbers start at 0. The color of a value shows its type:

| Type of the value | How it shows |
|---|---|
| String | Light blue, in quotes |
| Integer | Violet |
| Float | Pink |
| Boolean | Orange |
| Map inside another value | Green, as JSON on one line |
| Array inside another value | Amber, as JSON on one line |

The 'Visual' view shows the first 500 rows, items or entries. A line such as `+ 20 more - switch to Code view` tells how many are left. The 'Code' view always shows the whole value.

::: design
**REQ-3.1.3.11**

**Complex Value Bodies**: Array, map, and table variables render type-shaped Visual bodies instead of a flat text value:

| Type | Visual body |
|------|-------------|
| Array | One row per element: a muted, right-aligned, 0-based index column followed by the element value; hairline separators between rows |
| Map | One row per entry: the key in plain mono (wrapping, capped at just under half the width) followed by the value |
| Table | A mini-grid with a sticky uppercase muted header row. The first column is a dedicated muted 0-based row-index `#` column; the data columns follow. The grid scrolls horizontally when columns overflow |

Every cell is tinted by the value's own type using the panel palette (strings sky and quoted, integers violet, floats pink, booleans orange). Values that are themselves complex render as compact one-line JSON tinted by their kind (nested maps emerald, nested arrays amber).
:::

## Size of the value

::: basics
The middle of the footer shows how big the value is, such as `84 chars` for a text or `4 items` for an array.

::: details
The middle of the footer describes what the window shows:

| What shows | Footer |
|---|---|
| String | `84 chars` |
| Integer, Float, Boolean | Nothing |
| Array | `4 items` |
| Map | `3 keys` |
| Table | `3 rows × 2 cols` |
| Null | Nothing |
| Value of the wrong type | `type mismatch`, in amber |

An array, a map or a table shows the same size in 'Visual' and in 'Code'. The mode 'Compare' has [a footer of its own](#compare-two-values).

::: design
**REQ-3.1.3.11**

**Complex Metrics**: The footer metric for complex types is identical in both views: arrays show `N items`, maps `N keys`, tables `N rows x M cols`.

**Inspect Metric**: The footer metric describes the value the body currently displays: string values show `N chars`; integer, float, and boolean values show no metric; an expression source shows `expression`; an expression with no runtime value shows `no value yet`; a mismatched runtime value shows `type mismatch` in the warning amber; a null value shows no metric.
:::

## Empty, null and unexpected values

::: details
| Value | What the window shows |
|---|---|
| Empty array | `no items` |
| Empty map | `no entries` |
| Empty table | `no rows`, under the names of its columns when it has some. |
| Null | `null` in the middle of the window. The 'Code' view shows `null` too. See [Null](09-null.md). |

For an array, a map or a table, a placeholder shows until the whole value arrives for the first time. After that, the old value stays until the new one is there, so the window does not flicker. When WAVE cannot read the new value, an amber line in the window says so and gives the reason.

A value of the wrong type shows under an amber line such as `received map - declared integer`. The 'Code' view still shows the value as it is. You can meet this when [an output of a Block](10-block-outputs.md) is a Float and its variable is an Integer. WAVE stores the output as it is, so `1.25` keeps its decimals.

A copy of a secret array, map, table or number shows only the mask `********` in every view, with no size. This is not a wrong type. The mode 'Initial' still shows the copy's own definition. See [Masking and reveal](../07-secrets/01-masking-and-reveal.md).

::: design
**REQ-3.1.3.11**

**Complex Body States**:

| State | Rendering |
|-------|-----------|
| Empty value | A centered muted italic line: `no items` (array), `no entries` (map), `no rows` (table); a table with columns keeps its column header above that line; the metric shows the zero count |
| Null value | `null` in the null look, centered both ways between header and footer and staying centered as the watcher is resized; the view select stays, Code reads `null`, no count shows (VMGR-93, VMGR-94) |
| Initial mode | The whole body dims and italicizes; the data rendering is otherwise identical to Current |
| First full-value fetch in flight | A skeleton placeholder fills the body |
| Subsequent refreshes | Stale-while-revalidate: the previous value stays rendered until the fresh one lands; no flicker |
| Very large value | The Visual body renders the first 500 rows / items / entries followed by a muted `+ N more - switch to Code view` line; the Code view always renders the complete value |

When a read of the full value fails, an amber line in the modal says `Could not read the value.` or `Could not refresh the value (showing the last one received).`, with the reason.

**Type-Mismatch Safeguard**: Every write path enforces declared types (design-time validation, the engine's expression type gate, and the Variable Setter's runtime check), so a runtime value whose type contradicts the declaration cannot occur in normal operation. If one ever slips through, the watcher refuses to guess: instead of the typed body it renders an italic warning line in the warning amber naming both types (`received map - declared integer`) with the raw value below, tinted by its actual type, and the metric shows `type mismatch`. The Code view of complex watchers is type-agnostic and continues to render the raw payload. The guard is display-only; the write-path gates remain the enforcement points. A value masked whole is no mismatch: an unflagged copy of a secret list, map, table or number reads as the bare placeholder (REQ-3.1.3.5), and its watcher shows that placeholder in every view, with no metric, while Initial still shows the copy's own definition.

An output of a Block goes into its variable with no type check. A Float output in an Integer variable keeps its decimals, and the modal then shows the warning line.
:::

::: design
## Design decisions

### Inspect window

| ID | Decision |
|----|----------|
| VMGR-15 | Per-variable floating inspect modal on the DraggableSheet primitive: non-blocking, draggable by the header bar, both-axis corner-grip resize. The watcher opens at a size set by its type; every watcher resizes down to a floor set by its type, and the floor of true / false, integer and float watchers is the size they open at. One modal per variable; re-expand focuses the existing one; different variables stack with newest-on-top z-order and a 24px cascade offset. The watcher only shows values: no Edit and no rename; editing happens in the variable's window (VMGR-106). |
| VMGR-16 | Modal header: drag grip + variable name (mono) + flag badge for expression variables (`{x}`) + type badge (panel badge palette) + close X. The whole header bar is the drag handle. |
| VMGR-17 | Modal body: the full, untruncated value, mono, in the type's value color. List-view truncation rules do not apply. |
| VMGR-18 | Footer zones: the Mode pill (VMGR-62) and the view controls (left), the type-aware metric (center, mono). There is no action zone: the watcher only shows values (VMGR-106). All dropdown triggers are TEXT labels + chevron - icon-only glyph triggers are rejected. |
| VMGR-19 | Modes: `Initial` = persisted definition value, rendered dim + italic; `Current` (default on open) = runtime value when execution data exists, identical to the definition when none does (the modal can be staged as a watcher before a run). While a run is live, a variable the run has given no value shows the value the run started with, and reads `null` when it started null; once the run has ended it shows its definition again, which is what the next ad-hoc run reads. The variable's row in the panel follows the same rule, so the row, `Current` and a continued run agree: a definition edited while the run is live changes the saved value only and shows in `Initial` and in the row's definition view. Menu items are plain text + check on selected, opening upward; `Compare` is the third entry (VMGR-43). |
| VMGR-20 | Source-row indicator while a variable's modal is open: 2px indigo inset left edge + faint indigo bg tint + indigo Inspect icon. The modal is a live view: external edits appear immediately; deleting the variable closes its modal. |
| VMGR-21 | Metric describes the displayed value: string `N chars`; integer / float / boolean none; expression source `expression`. |
| VMGR-22 | Expression variables: `Initial` shows the source in expression cyan; `Current` shows the evaluated value when present (in the color of its type, normal type metric), else `Not evaluated yet.` |

### Arrays, maps and tables in the inspect window

| ID | Decision |
|----|----------|
| VMGR-23 | Complex rows (array / map / table) open the same inspect modal as scalars. Array and map watchers open at the 400px default; table watchers open at 480px. The minimum is set by the type (VMGR-15). |
| VMGR-24 | Array Visual body: each element renders as a row with a muted, right-aligned, 0-based index column followed by the value; hairline separators between rows; values are full and untruncated, wrapping as needed. |
| VMGR-25 | Map Visual body: each entry renders as a row with the key in plain mono (max 45% width, wrapping) followed by the value; hairline separators between rows. |
| VMGR-26 | Table Visual body: mini-grid with a sticky uppercase muted header row. The FIRST column is a dedicated muted 0-based row-index `#` column; data columns follow. The grid scrolls horizontally when columns overflow. |
| VMGR-27 | Per-cell type tinting by the value's OWN type using the panel palette: strings sky (quoted), integers violet, floats pink, booleans orange. Nested maps render as compact one-line JSON in emerald; nested arrays in amber. |
| VMGR-28 | View dropdown in the footer-left zone, right of Mode: text trigger (`Visual` / `Code`) + chevron; menu opens upward, plain text + check on the selected entry. Present on every complex-type watcher and on expression watchers (VMGR-35). A watcher opens in Visual until a View is picked, then in the View picked last for that variable, for the browser session (REQ-5.2.1.50). |
| VMGR-29 | Code view: read-only CodeMirror JSON surface using the same stack and syntax tinting as the existing JSON editors (line numbers, code folding), pretty-printed 2-space JSON: every nested map and list is indented at its depth, in the watcher and in the edit window's Code view alike. Tables serialize as array-of-row-objects. No validation surface (the view is read-only). |
| VMGR-30 | Complex metrics, identical in Visual and Code views: array `N items`, map `N keys`, table `N rows x M cols`. |
| VMGR-31 | Empty complex values: centered muted italic line `no items` / `no entries` / `no rows`; the metric shows the zero count. A table with columns and no rows keeps its column header above the `no rows` line, so the columns it was set up with show. A null array, map or table shows the null look (VMGR-93), never the empty line. |
| VMGR-32 | Initial mode dims + italicizes the entire complex body; the data rendering is otherwise identical to Current. |
| VMGR-33 | Full-value fetch UX: a skeleton placeholder shows only while the FIRST fetch for a watcher is in flight; afterwards updates are stale-while-revalidate - the previous value stays rendered until the fresh one lands (no flicker). Re-fetches are event-driven off the variable's change summaries. |
| VMGR-34 | Large-value guard: the Visual body renders the first 500 rows / items / entries followed by a muted `+ N more - switch to Code view` line; the Code view always renders the complete value. |

### Expression views

| ID | Decision |
|----|----------|
| VMGR-35 | The View dropdown appears on expression-typed watchers and on literal complex watchers. Scalar expression watchers get `Last Evaluated` / `Expression`; complex expression watchers get `Visual` / `Code` / `Expression`. Literal (non-expression) scalars have NO View dropdown; literal complex watchers keep `Visual` / `Code`. No permanently disabled menu items exist. |
| VMGR-36 | View menus are plain text + check per the project-wide dropdown rule; there is no Last Evaluated (or any) icon in the menu and the trigger is an untinted text label + chevron. |
| VMGR-37 | Evaluated views (Last Evaluated / Visual / Code) render the runtime value exactly like a literal of the declared type - quoted strings, type colors. Cyan is reserved for expression source, which the Expression view renders raw in any mode. |
| VMGR-38 | Expression watcher metrics describe the displayed content: `expression` in Expression view, the plain type metric in evaluated views (no `evaluated` suffix), `no value yet` when the expression has no runtime value. |
| VMGR-39 | Expression watchers open in the evaluated view (Last Evaluated for scalars, Visual for complex) until a View is picked, then in the View picked last for that variable, for the browser session (REQ-5.2.1.50). |
| VMGR-40 | `Not evaluated yet.` empty state: a single centered muted italic line shown by evaluated views whenever the expression has no runtime value - while idle, while a run has not yet referenced the variable, and in history snapshots of runs that never referenced it. The copy is identical everywhere. |
| VMGR-41 | Initial mode of an expression watcher always shows the source (dim + italic): the persisted definition IS the expression. The View dropdown is disabled showing `Expression`; switching back to Current restores the previous view selection. |
| VMGR-42 | Type-mismatch safeguard on every watcher: if a runtime value's actual type does not match the declaration, the body renders an amber italic `received <actual> - declared <declared>` notice with the raw value below, tinted by its ACTUAL type, and the metric shows `type mismatch` in amber. The Code view still renders the raw payload. The guard is display-only; engine and Variable Setter type gates remain the enforcement points. A value masked whole (REQ-3.1.3.5) is no mismatch: the watcher shows the bare placeholder. |

### Compare mode

| ID | Decision |
|----|----------|
| VMGR-43 | Compare is the third Mode entry (Initial / Current / Compare, same text trigger and upward text + check menu). The body splits into plain side-by-side panes: Initial left, rendering exactly the single-mode Initial content (dim + italic definition), Current right, rendering exactly the single-mode Current content (runtime overlay, fetch pipeline, empty state, mismatch guard unchanged). No diff highlighting - deliberate performance stance for large values; the rendering itself shows the delta. |
| VMGR-44 | Pane labels are in-pane small uppercase muted labels (`Initial` / `Current`), not dimmed with the pane content. Expression watchers annotate them: `Initial - source` / `Current - evaluated`. A hairline divider separates the panes; both share one vertical scroll; table mini-grids render per pane (not full-bleed) and scroll horizontally inside their pane. |
| VMGR-45 | Compare delta metric, always-arrow while in Compare (equal counts still show the arrow): string `42 -> 84 chars` (unit once, at the end); array `3 -> 4 items`; map `2 -> 3 keys`; table `1 -> 3 rows` (rows only - the column delta is visible in the panes); integer / float / boolean keep the empty center zone. |
| VMGR-46 | Expression watchers in Compare always render the Initial pane as the cyan source (the definition IS the source). The metric's left descriptor is `expression`: evaluated `expression -> 44 chars` / `expression -> 4 items`, unevaluated `expression -> no value yet` with the `Not evaluated yet.` line in the Current pane. The mismatch guard keeps the plain amber `type mismatch` metric (no arrow). |
| VMGR-47 | View dropdown in Compare: literal complex watchers keep `Visual` / `Code` driving BOTH panes; the `Expression` item disappears (it would duplicate the Initial pane); expression scalars are left with only `Last Evaluated`, so the dropdown renders disabled showing `Last Evaluated`; expression complex watchers keep `Visual` / `Code` driving the Current pane. A stored `Expression` view selection coerces to the evaluated view while in Compare and restores on leaving. |
| VMGR-48 | Compare is never persisted (watchers always reopen in Current), changes no default or minimum sizes, and triggers no auto-resize. Idle Compare renders the definition in both panes (consistent with staging watchers before a run); the first-fetch skeleton and the 500-entry Visual cap apply per pane. |
:::
