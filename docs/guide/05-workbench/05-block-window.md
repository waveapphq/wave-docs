# The Block window

::: basics
Each Block has a window where you set up what it does. You fill in its fields, and you pick the variables that keep its results.

The canvas stays usable while a window is open.

::: details
Every Block with settings has a window: plugins, controls and Functions. The window holds the fields of the Block and the variables that its outputs go to. The fields of a Function are its inputs.

A window floats over the canvas. You can still move the canvas, select Blocks and read the flow while you edit.

::: design
- **REQ-3.1.1.4** Nested block composition (blocks containing blocks)
- **REQ-3.1.1.5** Block parameter configuration forms

Block parameter configuration provides a floating-sheet interface for editing a Block's fields - a plugin's or control's settings, a Function Block's declared inputs - and its output variable assignments. This capability enables users to customize plugin behavior and establish data flow between workflow elements.

**Configuration Sheet Purpose**: The configuration surface is a non-blocking draggable sheet - the shared floating-panel primitive also used by the Functions Library - rather than a screen-blocking modal. There is no backdrop and no focus trap: the canvas behind stays fully interactive while a sheet is open, so users can pan, select, and compare against the workflow mid-edit. The sheet serves as the primary interface for configuring any workflow element (plugins, controls, and Function instances).
:::

![The window of an HTTP Block with URL, method and a header filled in, and its status code stored in a variable](../pictures/block-window.webp)

## Open and arrange windows

::: basics
Double-click a Block, or click its gear icon, to open its window. Drag the header to move the window. You can have several windows open side by side.

::: details
Double-click the Block, or click the gear icon in its row of buttons. If its window is already open, WAVE brings that window to the front.

- **Several windows**: You can have 10 windows of Blocks open. When you try to open one more, WAVE shows `10 config sheets open. Close one to open another.`
- **Position**: The first window opens in the center. Each further window opens a little lower and to the right, so you can reach every header.
- **Front**: Click anywhere on a window to bring it to the front.
- **Move**: Drag the window by its header. The header and the close button always stay on the screen.
- **Resize**: Drag the right edge to change the width. Drag the bottom right corner to change the width and the height together.

Each window has its own place and size. When you open it again, it is where you left it, until your browser session ends.

Some windows open wider than the others, so that each row fits on one line. They are If / Else, Switch, Assert, While Loop, Wait Until, Var Setter and Parallel.

The [Functions Library](../08-functions/05-function-library.md) can be open next to these windows. In the window of a Function, click the 'From library' link. The library opens with a search for that Function, and the window stays open.

::: design
**REQ-3.1.1.4, REQ-3.1.1.5**

**Sheet Activation**: A configuration sheet opens when users click the gear icon (⚙) in the action row of a selected element or double-click the element. If the element's sheet is already open, activation focuses the existing sheet and brings it to front instead of opening a duplicate.

**Multiple Open Sheets**: Every element opens its own sheet, and several sheets can be open simultaneously - editing two elements side by side is a supported workflow. The first sheet opens viewport-centered; each additional sheet cascades 28px right and down from the previous so headers stay reachable. A sheet the person moved or resized opens where it was left, for the browser session (REQ-5.2.1.50). Clicking anywhere on a sheet brings it to front. At most 10 sheets can be open; attempting to open an 11th is refused with an explanatory toast. The Functions Library sheet can be open alongside config sheets - the "From library" link inside a Function instance sheet opens or focuses the library, pre-filtered to the source entry, without closing the config sheet.

**Sheet Positioning and Resize**: The sheet opens viewport-centered (cascading when other sheets are already open) and is draggable by its header anywhere on screen; dragging clamps to the viewport so the header and close button always stay reachable. A thin right-edge resize handle adjusts the sheet width between 520 and 1200 pixels - useful when editing wide parameter tables. The windows whose rows carry a value beside several other boxes - If/Else, Switch, Assert, While, Wait Until, the Variable Setter and Parallel - open 880 pixels wide, so a row's value fits on one line (FIELD-16). Position and width are per-sheet.

A handle in the bottom right corner sets the width and the height together.
:::

### Windows that open from a field

::: details
An editor, the file picker and the 'Profiles' window open from the window of a Block, but each one is a window of its own. You can move it anywhere on the screen, and it stays in place when you move the window of the Block. Some editors, such as the one for a Python script, also have a maximize button, to the left of the close button.

When you click the same button again, WAVE brings the open window to the front. The keys that you press in it never save or close the window of the Block.

::: design
**REQ-3.1.1.4, REQ-3.1.1.5**

**Sheets Opened from a Sheet**: Every floating sheet is its own window. A sheet opened from inside a configuration sheet - the "Edit value" sheet, the multipart Parts editor, the TLS cipher picker, the file picker, the Profiles binding sheet - opens, drags, resizes, maximizes and clamps against the viewport, never against the sheet it came from. Dragging the configuration sheet leaves those sheets where they are, and each one can be dragged anywhere on screen, including clear of the sheet that opened it. They join the same front-most ordering as every other sheet: clicking one brings it to the front, and Escape closes the front-most sheet only. Pressing the control that opened one while it is still open - a field's edit control, Browse, Profiles - brings that sheet back to the front and pulses it once, as reopening a block's configuration sheet does; it never opens a second copy. Such a sheet takes keyboard focus when it opens and hands it back to the control that opened it when it closes; when that control is gone, as for a sheet opened through Delete & Edit on a protected value, closing the sheet hands keyboard focus to the field's value box. The control that gets focus back shows no hint, whether Escape or the mouse closed the sheet (SHELL-7b), so after Escape closes "Edit value" the next Escape closes the configuration sheet. Keys and clicks inside such a sheet act on that sheet alone; they never save, close or drag the configuration sheet behind it. A sheet belongs to the page it was opened on, so when that page is blocked by a failed load the sheet is blocked with it; a sheet opened from inside a modal dialog stays within that dialog.
:::

## Parts of the window

::: basics
The name, the version and the description of the Block are at the top. Its fields come next, then its outputs. 'Cancel' and 'Save' are at the bottom.

::: details
From top to bottom, the window of a plugin or a control has these parts:

| Part | What it holds |
|---|---|
| Header | The icon and the name of the Block, such as 'Check status - Edit Config', and the close button. |
| 'Name' and 'Version' | The name of the Block, and a list to pick its version. An up arrow beside the version means that a newer one exists. |
| 'Description' | A text of up to 64 characters, which shows [on the Block](04-blocks-on-the-canvas.md#name-and-description). |
| 'Input Parameters' | The fields of the Block. |
| 'Secrets' | Only for a plugin: how the Block [masks its secrets](../07-secrets/01-masking-and-reveal.md#show-the-secrets-of-one-block). |
| 'Output Variables' | The outputs of the Block, and the variable that each one goes to. |
| Bottom row | 'Changelog', 'Details' and 'Profiles' on the left, 'Cancel' and 'Save' on the right. |

A control can have sections of its own too, such as 'Branching Mode'. The window of a Function differs in a few parts, as [Use a Function](../08-functions/02-use-a-function.md#set-up-the-function-block) tells.

The buttons on the left of the bottom row open these windows:

- **'Changelog'**: The history of the versions. It also marks a deprecated version.
- **'Details'**: The documentation of the Block.
- **'Profiles'**: The [connection profiles](../12-connection-profiles.md#use-a-profile-in-a-block) that the Block uses. Break, Continue and a read-only window do not have this button.

::: design
**REQ-3.1.1.4, REQ-3.1.1.5**

**Modal Structure**: The configuration interface organizes information into distinct regions:

| Region | Position | Content | Purpose |
|--------|----------|---------|---------|
| Sheet header | Top | Element icon + "&lt;Element name&gt; - Edit Config" title (left), close button (right) | Drag handle for repositioning; identifies which open sheet belongs to which element; X closes through the unsaved-changes guard |
| Name/version row | Below header | Element name input (left), version dropdown (right) | Identification and version selection |
| Input section | Middle | Parameter table | Configure input values |
| Output section | Below inputs | Variable assignment table | Define output bindings |
| Footer | Bottom | Changelog/Details (left), Cancel/Save (right) | Documentation and confirmation |

**Version Management**: The row below the header displays a version dropdown (format: "2.18 ▼") allowing users to select which version to use. Footer buttons provide access to changelog and detailed documentation.

Below the name and the version is a Description field. It takes up to 64 characters and shows how many you typed.

Under the input fields of a plugin is a Secrets section, closed at first. It sets how the Block masks its secrets.

The footer also has a Profiles button, beside Changelog and Details. It opens the connection profiles of the Block. Break, Continue and a read-only window do not have it.

| Element | Component | Customization |
|---------|-----------|---------------|
| Container | floating sheet | Non-blocking, draggable, resizable from 520 to 1200 px (CANVAS-227, CANVAS-228); the If/Else, Switch, Assert, While, Wait Until, Variable Setter and Parallel windows open 880 px wide; the CSV Parser and Excel windows keep the standard width (FIELD-16) |
| Version | `select` | Dropdown |
| Sections | headed sections | INPUT PARAMETERS, OUTPUT VARIABLES, and a control's own sections (FIELD-14) |
| Parameters | `table` | Info, Parameter (with the required asterisk), Type, Value, then the expand and {x} columns (CANVAS-129, FIELD-1) |
| String/Expression fields | the one value field; CodeMirror editor in {x} | Text on one line; expand opens the shared "Edit value" sheet (Literal / Template); expression syntax highlighting and autocomplete in {x} |
| Integer/Float fields | the one value field | A number box that keeps every digit, supports negatives, no spinners; a field not set shows its default in gray (FIELD-2) |
| Boolean fields | the one value field | A checkbox that always holds true or false (FIELD-8) |
| Enum fields | `select` + `toggle`, or `popover` + `command` | A dropdown that always holds a value (FIELD-8), with {x} where the field is evaluated at run; expression mode uses the expression editor. Two opt-in variants per descriptor: grouped (options partitioned under headed sections) and searchable (a select-styled trigger opens a popover with a search box, filtering on label or short name without reordering; may also be grouped). Both variants mark the chosen option with the same check as the plain dropdown |
| Array / Map fields | the one value field + sheet | Written out on one line; expand opens the shared "Edit value" sheet for structured editing |
| Autocomplete | `popover` + `command` | Variable suggestions via Ctrl+Space |
:::

### Rows and groups

::: details
Each row under 'Input Parameters' shows the name of a field, its type and its value. An asterisk marks a required field. When a field or an output has a description, its row starts with the `(i)` icon. Point at the icon to read the description.

Fields that belong together are in a group that you can open and close, such as timeouts, retries, security or connection options. A group is closed at first, unless it holds the main settings of the Block. Fields with no group are at the top.

Some fields show only when another field needs them. In [File I/O](../../blocks/06-system/03-file-io.md), for example, the destination shows only when you copy or move a file. WAVE saves no value for a field that is hidden. Most fields are back at their default when they show again. Some fields, such as those for the [body of an HTTP request](../../blocks/03-network/01-http.md#request-body), get your value back while the window is still open.

::: design
**REQ-3.1.1.4, REQ-3.1.1.5**

**Parameter Descriptions**: A row whose parameter has a description starts with an info icon, and pointing at the icon shows the description in a tooltip. This allows users to balance information density with the need for documentation.

**Parameter Grouping**: Parameters may declare a `group` field to organize related settings into collapsible sections. Ungrouped parameters render at the top of the table without a section header. Named groups render as collapsible sections with a header row containing the group name and a chevron indicator; a group is collapsed unless the block declares it open, which a block does for the groups holding its primary settings. This keeps the primary configuration surface clean while providing access to advanced settings (timeouts, retries, security, connection options) on demand.

**Conditional Parameter Visibility**: Parameters may declare visibility conditions based on other parameter values. When a parameter specifies a dependency, the parameter table evaluates the condition against the current form state and hides or shows the row accordingly. A hidden field stores nothing at Save, so a stale value never reaches the run; when it shows again it starts not set, unless its block keeps every mode's draft while the window is open, and a hidden choice list starts on its default, written at that moment (SHELL-10, FIELD-8).

This enables context-sensitive configuration forms where parameters appear only when relevant - for example, a request body field that is visible only when the HTTP block's Body Mode is Text, or a destination path field that appears only when the file operation is copy or move.

**Conditional Parameter Visibility**: Parameters may declare visibility conditions based on other parameter values. The parameter table evaluates these conditions against current form state and hides or shows parameter rows accordingly. A hidden field stores nothing at Save (SHELL-10). This enables context-sensitive forms - for example, showing a request body field only when the HTTP block's Body Mode is Text.
:::

## Field types and editors

::: basics
Type a value into a field, or click `{x}` to write an expression, a short piece of Python that gives the value. [Values in a Block](06-values-in-a-block.md) tells how the fields work.

::: details
A field takes a fixed value, a template or an expression. [Values in a Block](06-values-in-a-block.md) tells how to fill in each kind of field, and what defaults, empty text and null mean.

::: design
### The value field

**REQ-3.1.1.4, REQ-3.1.1.5**

**Parameter Configuration**: Input fields display in a structured table. Each row shows the field name (with required indicator), its type, and its value. Every Block keeps, edits, checks and runs its fields one way: a Function Block's declared inputs are its fields exactly as a plugin's settings are. Plugin, control and Function Block rows share one value field, the variable window's value field, followed by two fixed icon columns: expand (two diagonal arrows) and the expression toggle {x} (FIELD-1). Every value box inside a control's own editors - a condition's compare value, a Variable Setter row's value, a Parallel lane's time limit - is the same field with the same two columns (see [About Blocks](../../blocks/01-about-blocks.md), FIELD-14). Expand opens the field's full editor, or the expression editor in {x} mode. Icons that belong to the value sit inside the field: a clock (a time value) or a lock (a secret) at the left, the reset or the null icon at the right. A masked secret shows dots and is replaced rather than shown. What the field holds and what expand opens follow the field's type:

| Field Type | In the Field | Expand Opens |
|------------|--------------|--------------|
| String | The text on one line; a long value, or one with line breaks, is cut with "…" | The shared "Edit value" sheet's string body: a Kind control (Literal / Template), format auto-detection (JSON/YAML/XML/Plain), syntax highlighting, formatting/pretty-print, YAML and XML lint, and cross-format conversion. The Template kind renders `{{expression}}` variable references at runtime, with autocomplete and validation; literal, template, and expression are mutually exclusive per field |
| Integer | Numeric input that keeps every digit; accepts whole numbers (including negatives), no spinner controls | Nothing: no expand |
| Float | Numeric input that keeps every digit; accepts integers and decimals (including negatives), no spinner controls | Nothing: no expand |
| Boolean | Checkbox that always holds true or false | Nothing: no expand |
| Choice list | Static dropdown of the declared allowed values that always holds one of them | Nothing: no expand |
| Array | The list written out as one line of text that can be typed into | The shared "Edit value" sheet with add/remove elements, a Type picker per item, and visual/code mode toggle |
| Map | The map written out as one line of text that can be typed into | The shared "Edit value" sheet with add/remove rows, duplicate key detection, and visual/code mode toggle |
| Table | The table written out as one line | Structured tabular data editor via the shared "Edit value" sheet |

**WAVE Types**: String, Integer, Float, Boolean, Array, Map, Table

Fields with their own editors are the same one-line field, and expand opens their own editor: a time value opens its picker, which ends with Cancel and Save (FIELD-9); Cipher Suites, Multipart Parts, the Shell and Python Arguments, the SQL Out arguments, and OpenSearch Fields and Stats are one-line list fields (FIELD-10).

**Field States**: A field the user has not set is not set. A free-entry field (text, number, list, map, table, code) that is not set shows its default in gray, as real text that can be selected and copied; typing or pasting replaces the whole default, Delete or Backspace shows a tooltip saying the default is used, and select all + Delete takes a field back to not set. Expand opens the editor with the default filled in, and only a change there makes it the user's value. Save stores only what the user set, and the run fills every field that is not set from its default as it stands when the run starts, so a default is never written into a Block. A reset icon inside the field takes a field that has a default and holds the user's value back to not set (FIELD-2, FIELD-3). Empty text shows `<empty string>` and a null shows `null`, both in italic gray; the null icon inside the field sets a whole null only where the field allows one (FIELD-4, FIELD-5). A list or map holding {x} entries draws each entry in its own look, an {x} entry as `{{ expr }}` in the expression color, and is changed only through expand (FIELD-6). Choice lists and true / false are different: they always hold a real value, written when the Block is created, in normal color with no reset; a Settings change reaches only Blocks created after it, and duplicate and paste copy the Block's own value (FIELD-8).

Parameter types align with WAVE's canonical 7-type system (string, integer, float, boolean, array, map, table) used across the variable manager, profile schemas, and backend plugin definitions. Complex types like `map` and `array` reuse the shared "Edit value" sheet (the type-aware value bodies described in [Add and edit a variable](../06-variables/02-add-and-edit-a-variable.md)), which provides both a structured visual mode and a raw code mode with bidirectional synchronization. Map parameters store values as string-keyed dictionaries, matching backend expectations for parameters like HTTP headers and query parameters.

**Map / Array Parameter Input**: Parameters of type `map` or `array` - canonical WAVE types used across the variable manager and profile schemas - render as the one value field, written out on one line, whose expand opens the shared "Edit value" sheet (the same type-aware bodies described in [Add and edit a variable](../06-variables/02-add-and-edit-a-variable.md)) for structured Visual editing plus a raw Code view, synchronized bidirectionally. Map values stay string-keyed string values unless the field takes typed entries, matching backend expectations for parameters like HTTP request headers and query parameters; the resulting value is stored as a dictionary (map) or list (array). The Visual and Code views stay available for every list and map field, per-item {x} included: Code shows an {x} item as `{{ expression }}` and reads it back. A field whose item type is fixed shows that type as a read-only pill.

**List and Map Entries**: List items and map entries are edited in the shared editor, every row at one height; text, List, Map and {x} entries open their own editor, a List or Map entry the same editor one level deeper, up to 10 levels. A change that would drop an entry's value (its type or its {x} mode) asks first, and every {x} button in WAVE is one shared toggle.

### Expression mode

**REQ-3.1.1.4, REQ-3.1.1.5**

**Expression Mode**: Every field WAVE evaluates at run has the expression toggle {x}, which switches between literal input and expression mode. In expression mode, the field value is a pure Python expression evaluated at runtime, and a multi-line expression keeps its line breaks. The expression editor (CodeMirror-based) provides syntax highlighting for the full expression and autocomplete suggestions for available variables and functions. For string composition, users write Python f-strings (e.g., `f"http://{host}:{port}/api"`). Enumeration fields support the same toggle to switch between fixed dropdown selection and expression mode. A field in expression mode that holds nothing is not set: the box shows the default as a gray hint written as a Python literal, and the run uses the default. A Parallel lane's time limit is the exception: left blank in expression mode it shows `Time Limit is required` and holds Save. Switching modes never carries a value across. When the field holds a value, switching asks first, in a dialog that never names the field, with Cancel, Clear & Default and, for text, list, map and table, Clear & Empty, which in expression mode puts in the empty value as an expression (FIELD-7).

**Expression Mode**: Every field WAVE evaluates at run has the {x} toggle (FIELD-1), which switches between literal input and expression mode; a value WAVE only stores, and a choice a Block declares fixed - a control's mode, join or failure scope, a Try/Catch path, Halt's scope and status - has none. In expression mode, the field uses a CodeMirror-based editor with Python expression syntax highlighting and autocomplete for available variables and functions. The entire field content is a pure Python expression - no wrapper syntax needed. A text field's expand opens the shared "Edit value" sheet in literal mode (format-aware highlighting, Literal / Template). Enumeration fields (e.g., log level dropdown) support the same toggle to switch between fixed dropdown selection and expression mode.
:::

## Store an output in a variable

::: basics
Under 'Output Variables', type the name of a variable next to an output. After the Block runs, later Blocks can use the result.

::: details
Each output is a row under 'Output Variables':

| Column | What it holds |
|---|---|
| 'Parameter' | The name of the output. |
| 'Type' | The type of the output. |
| 'Secret' | A box to tick when the value is a [secret](../07-secrets/index.md). |
| 'Assign to' | The name of the variable that the output goes to, not a value. An empty box shows the hint `variable_name`. |

Pick a variable from the list under 'Assign to', or type a name. A problem with the name shows under the row. If the variable does not exist yet, WAVE creates it when you save the window, with the type of the output. It holds null until the Block runs.

When you duplicate a Block, or copy and paste it, 'Assign to' is empty in the new Block. Set the variables yourself, so that two Blocks do not write to the same ones.

[Block outputs](../06-variables/10-block-outputs.md) tells what an output can hold, and what happens when a Block fails.

::: design
**REQ-3.1.1.4, REQ-3.1.1.5**

**Output Variable Binding**: The output section allows users to assign element outputs to workflow variables. Each output can be bound to a variable name, making that value available to downstream elements; a binding that names a variable that does not exist yet creates it with the output's type, holding null until the block runs. Output bindings establish the data flow connections between elements in the workflow. Duplicate and copy/paste operations intentionally clear output bindings on the new element - each block instance must have its bindings explicitly configured to avoid multiple blocks silently writing to the same variables.
:::

## Save and errors

::: basics
Click 'Save' to keep your changes and close the window. The changes are now on the canvas. [Save the Test](09-save-a-test.md) to keep them for good.

If a field has an error, WAVE shows a message under it and saves nothing until you fix it.

::: details
'Save' is off until you change something. While a required field is still empty, it is on from the start, and a click shows what is missing.

'Save' saves the window and every editor that is open from it, all at once, and then closes the window. This is one step that you can [undo](08-undo-and-redo.md).

The change is now on the canvas. To keep it for good, [save the Test](09-save-a-test.md) too.

### Errors

An error shows on the field that causes it, with a red border and a message of one line. When it shows depends on the error:

| Error | When it shows |
|---|---|
| A wrong value that you type or pick | At once, while you are still in the field. |
| An empty required field, or an empty row that you added | When you leave the field, or when you click 'Save'. |
| An empty list, such as an Assert with no conditions | When you click 'Save'. |

An error that does not show yet does not turn 'Save' off. When you click it, WAVE shows all errors at once, scrolls to the first one and saves nothing. The window stays open.

While an error shows, 'Save' is off, and a red note under it says where the error is:

| Note | Where the error is |
|---|---|
| `Save is disabled: the settings have errors` | In a field of the window itself. |
| `Save is disabled: the Input Variables editor has errors` | In an open editor. The note names its row, here 'Input Variables'. |

An error in an editor that you did not change does not turn 'Save' off. An amber message is a warning, and you can save with it.

::: design
**REQ-3.1.1.4, REQ-3.1.1.5**

**Validation Feedback**: Required parameters display validation errors inline when empty or invalid. The save action is disabled while an error shows; while every error is still hidden, pressing Save shows them all and saves nothing. Type mismatches and constraint violations show contextual error messages.

**REQ-5.2.1.24** Undo/redo support for critical operations

**Editing surfaces and the floating editors opened from them**: A surface that opens floating editors and has its own Save - the block configuration sheet, the Function instance sheet, the profile form, and the suite, regression and system variable grids - owns everything open beneath it. Its Save stays disabled while nothing has changed in it or in any editor open from it. Once anything has changed, its Save writes every open editor's unsaved value into its own draft and saves once, as a single undo step, and closing it - by its X, its Cancel button or Escape - asks the same question first: Keep Editing returns, Close discards the surface's draft and every open editor's, and Save is the surface's own Save. The question offers Keep Editing and Close only where the surface cannot save, as on a read-only canvas.

After Save, the window closes. The change is then on the canvas, and saving the Test stores it.

When something cannot be saved - the surface's own fields are invalid, or an open editor that has changes cannot be saved - both Saves are disabled and each carries a red note naming what blocks it, by the row the editor was opened from ("Save is disabled: the Input Variables editor has errors") or by the surface's own fields ("Save is disabled: the settings have errors"). An editor showing errors it has made no change to blocks nothing, and Close still discards everything.
:::

## Close a window

::: basics
Click 'Cancel', click the close button, or press `Esc`. If you have unsaved changes, WAVE asks first.

::: details
A click outside a window does not close it, so you do not lose your changes by accident. An editor that is open from the window closes with it.

When the window or one of its editors has unsaved changes, WAVE asks `You have unsaved changes. What would you like to do?`

| Button | What it does |
|---|---|
| 'Keep Editing' | You go back to the window. |
| 'Close' | WAVE drops the changes in the window and in all its editors. |
| 'Save' | WAVE saves everything, as the 'Save' of the window does. A read-only window does not offer it. |

### When something else closes a window

| What you do | What happens to the window |
|---|---|
| Delete the Block | It closes. With unsaved changes, WAVE asks first: 'Keep Editing' keeps the Block, and 'Close' deletes it. |
| Undo or redo a step that removes the Block | It closes, and WAVE does not ask. |
| Close the Test or go to another one | All windows close. With unsaved changes, WAVE asks once. |
| Open the view of a Function from the library | All windows close. Save them first. |

### When an action removes a row

Some actions take away a row whose editor is open:

- You delete the row, such as an argument or a variable.
- You change a setting that hides the row, such as 'Script Type' from 'Source' to 'File'.
- You switch the field to an expression.

When that editor has unsaved changes, WAVE asks first. 'Keep Editing' cancels the action, and the row stays as it was. 'Close' goes on, and the text in the editor is lost. An editor with no changes closes without a question.

::: design
**REQ-5.2.1.24**

Every other way out follows the same rule and never drops an editor's unsaved text without asking: closing the test, switching to another test, and deleting the element whose configuration is open all count an open editor's changes as unsaved. Where the action removes the surface's subject, as deleting the element does, the question offers Keep Editing (which cancels the action) and Close (which continues it) and never a Save, and only one question is asked for one action.

| Element | Property | Value |
|---------|----------|-------|
| Title | Text | "Unsaved changes" |
| Description | Text | "You have unsaved changes. What would you like to do?" |
| Keep-editing button | Label | "Keep Editing" |
| Close button | Label | "Close" |
| Save button | Label | "Save" |
| Blocked-Save note | Text | "Save is disabled: the &lt;row&gt; editor has errors" / "Save is disabled: the &lt;fields&gt; have errors" |

**A row the surface takes away**: An action that would take away a row whose editor is open asks the same question, with Keep Editing and Close only, when that editor holds unsaved changes. Keep Editing cancels the action and the row stays exactly as it was - a mode switch is not applied, a row is not deleted; Close carries the action out and the row, its editor and its unsaved text all go. This covers a row hidden by a mode switch (a Script Type switched from Source to File), a field switched from a literal value to an expression (which takes away its Edit value sheet and its file picker) and a row the author deletes (an ordered-list row, a parameter row, a variable row). An editor with nothing unsaved in it never stops the action; it simply closes with its row.

**REQ-3.1.1.4, REQ-3.1.1.5**

**Sheet Lifecycle**: Because the canvas stays interactive, sheets follow the visibility of their element. A sheet counts the editors open from it as part of itself: unsaved text in an open value editor makes the sheet unsaved for every prompt below, its Save writes those editors' values into the sheet before saving, and closing the sheet closes them with it (see [Save and errors](#save-and-errors)). Deleting an element whose sheet has unsaved edits asks first, with Keep Editing to cancel the delete and Close to continue it; elements with clean sheets close silently. Element removal caused by undo/redo closes the sheet without confirmation - history operations are never vetoed. Sheets survive drill navigation within the same test (an outer element's configuration can remain open while the user is drilled inside a Function); a sheet whose element is outside the active scope renders read-only - an indigo READ-ONLY pill in the header, frozen fields, and a Close-only footer, with the fields of any sheet opened from it frozen as well - and re-enables when the user returns to its scope. A scope change resets a sheet's in-progress form edits, so any user-initiated drill navigation (dig-in, the kebab Open action, breadcrumb pops) while a sheet holds unsaved edits asks for confirmation first; canceling keeps the current scope with the edits intact. Execution-driven scope changes (such as the debugger stepping into a Function) never prompt. Switching to a different test or opening a library Function view closes all sheets, prompting once when any of them holds unsaved edits.
:::

## Read-only windows

::: basics
While a Test runs, you can look at the window of a Block, but you cannot change it. The header then shows 'READ-ONLY'.

::: details
A read-only window shows 'READ-ONLY' in its header. You cannot change its fields or the editors that are open from it. You can still open an editor to read a long value. The only button on the right is 'Close'.

A window is read-only in these cases:

- **A run goes on or is paused.** One editor stays live: the [script editor](../../blocks/06-system/02-python.md#run-the-script-from-the-editor) that was already open for the Block where the run is paused. You can change the script and run the Block again. WAVE does not save that change until the run ends and you click 'Save'.
- **The Block is on another canvas.** When you go into a Function or back out of it, an open window stays, but its Block is no longer in view. Go back to the Block to edit it again.
- **The whole canvas is read-only.** This is so inside a [Shared Function](../08-functions/02-use-a-function.md#look-inside-a-shared-function), in a past run, and while you watch the session of another person.

With unsaved changes, WAVE asks before you go into a Function or out of it, because the changes are lost. If you cancel, you stay where you are and keep them. WAVE does not ask when the debugger steps into a Function.

::: design
**REQ-5.2.1.24**

While a run holds the canvas, an editing surface and everything open beneath it are read-only: the surface carries its READ-ONLY badge, offers no Save, and every field of it and of every editor open from it is frozen. One editor is exempt. When a debug run is paused at a block, that block's script editor, if it is already open, stays live: the author edits the script and runs it, and the run repeats that block with the edited script. Nothing else thaws - not the row the editor was opened from, not another editor of the same block, not another block's configuration, and not that same editor while the run is merely in flight or paused somewhere else. Because the surface still offers no Save, the edit stays a draft until the run ends.

The canvas is also read-only inside a Shared Function that is not in edit mode, in a past run, and for a session that watches. A window that opens there is read-only too.

In a read-only window, the expand of a field still opens its editor, to read the value.
:::

## Use the keyboard

::: details
- `Enter` opens the window of the Block that you selected on the canvas. [Keyboard and mouse](07-keyboard-and-mouse.md) lists all keys of the canvas.
- `Tab` moves through the fields in order, and leaves the window after the last one. It reaches the close button too.
- `Esc` closes the window at the front, and only that one.

A window that you open from a field takes the keyboard focus. When you close it, the focus goes back to the button that opened it. The next `Esc` then closes the window of the Block.

A screen reader reads out the name of a window when it opens. It reads the name, the type and the value of each field, and it says which field has an error.

::: design
**REQ-3.1.1.4, REQ-3.1.1.5**

**Accessibility**: The sheet is a non-modal panel: there is no focus trap, and clicking outside does not dismiss it (preventing accidental loss of in-progress edits). Escape closes the front-most sheet, routing through the unsaved-changes guard. To assistive technology every floating sheet is a non-modal dialog, named by the visible title in its header, so a screen reader announces that a window opened, what it is called and that the page behind it is still there. A sheet can name the field that takes the cursor when it opens, and it moves focus there itself, so that field is announced as part of the opened window: the variable window names its Name field. Tab moves through form fields in logical order and leaves the sheet after its last control, and screen readers announce parameter names, types, and current values. Every field is announced with its own name, an expression box and a masked secret included, and a field in error is marked invalid and tied to the message under it. Keyboard users reach the close button in the header tab order.

Enter opens the window of the one selected Block.
:::

::: design
## Design decisions

### The window and its fields

| ID | Decision |
|----|----------|
| CANVAS-124 | Single modal for blocks AND plugins |
| CANVAS-125 | Header: Element name + ✕ |
| CANVAS-126 | Version row: dropdown; [Changelog] and [Details] are in the footer, on the left |
| CANVAS-127 | Deprecation warning inline (amber) |
| CANVAS-128 | INPUT PARAMETERS section |
| CANVAS-129 | Input columns: ⓘ, Parameter (* = required), Type, Value |
| CANVAS-130 | OUTPUT VARIABLES section |
| CANVAS-131 | Output columns: ⓘ, Parameter, Type, Secret (SECUI-4), Assign to. The Assign to box holds the name of the variable the output writes, never a value of the output's type, so no value check of that type applies to it; the only line under an output row is its binding error. An empty box shows the hint `variable_name` in Text Muted, the gray of a not-set default (FIELD-2) |
| CANVAS-132 | ⓘ only for params WITH descriptions |
| CANVAS-133 | Hover ⓘ → popup |
| CANVAS-134 | No description text below a row: the ⓘ popup shows it |
| CANVAS-135 | Footer: [Cancel] [Save] |
| CANVAS-136 | Changelog sub-modal: version history |
| CANVAS-137 | Details sub-modal: description, author, dates, deps |
| CANVAS-138 | Every field WAVE evaluates at run has the {x} toggle (FIELD-1) - expression mode accepts pure Python expressions; a value WAVE only stores, and a choice a Block declares fixed - a control's mode, join or failure scope, a Try/Catch path, Halt's scope and status - has none |
| CANVAS-139 | Expression content highlighted `--color-primary` |
| CANVAS-140 | Autocomplete via Ctrl+Space for variables and functions |
| CANVAS-141 | Invalid refs show warning |
| CANVAS-142 | ↑ arrow next to version when not latest |
| CANVAS-146 | Enum fields: a dropdown that always holds a value (FIELD-8), with {x} where the field is evaluated at run; expression mode uses the expression editor |
| CANVAS-147 | Descriptions via [Details], not inline toggle |
| CANVAS-148 | Modal header (`--color-bg-subtle`) is the drag handle, with no grip icon |
| CANVAS-149 | OUTPUT uses "Parameter" column header |
| CANVAS-150 | Active icon highlighted `--color-primary` |
| CANVAS-151 | Config sheet: floats over the canvas and opens centered in the viewport; further sheets cascade from there (CANVAS-229) |
| CANVAS-227 | `DraggableSheet` is the shared non-blocking floating-panel primitive: fixed center positioning plus a drag offset owned by the sheet, header-as-drag-handle with grab cursor, viewport clamping on drag and on resize (top-left corner stays reachable), ESC-to-close handled by the FRONT-MOST sheet only, click outside does NOT dismiss, no focus trap, no overlay. To assistive technology every sheet is a non-modal dialog named by the visible title in its header; a sheet can name the field that takes the cursor when it opens, and moves focus there itself. Every sheet is its own window: a sheet opened from inside another sheet is positioned, dragged, resized, maximized and clamped against the viewport, never against the sheet that opened it, and keys and presses inside it never reach that sheet. A sheet stays within the page it was opened on (it blocks with the page) or within the modal dialog it was opened from. Pointer-down anywhere on a sheet brings it to front. In every sheet's header, close sits in the top right corner and Maximize, where the sheet offers it, sits just left of close. Width resize via the shared right-edge handle (520-1200px, same mechanics as the config dialogs). |
| CANVAS-228 | `ElementConfigModal` and `FunctionConfigModal` are built on `DraggableSheet`, not on the Radix Dialog shell; the Functions Library uses the same primitive, with the width-resize handle. Config sheet header reads "<Block name> - Edit Config" with the element icon and an X close button (X and ESC route through the unsaved-changes guard exactly like Cancel). Config sheets validate on save, keep Save disabled while an error shows (FIELDERR-1), and resize per sheet. Short-lived nested dialogs (Changelog, Details, Unsaved Changes) are Radix Dialogs. FunctionConfigModal has the same dirty-close Unsaved Changes guard ElementConfigModal has. |
| CANVAS-229 | Multiple config sheets can be open at once: every block opens its own sheet; double-clicking a block whose sheet is already open focuses that sheet. The first sheet opens viewport-centered; each additional sheet cascades +28px right/down. The cap is 10 open sheets - opening an 11th is refused with a toast ("10 config sheets open. Close one to open another."). |
| CANVAS-230 | Config sheet lifecycle on an interactive canvas: deleting a block whose sheet has unsaved edits asks for confirmation first (clean sheets close silently); undo/redo-driven block removal closes the sheet without confirmation (history operations cannot be vetoed). Sheets survive drill navigation within the same test: out of the active scope a sheet renders read-only (indigo READ-ONLY pill, frozen fields, Close-only footer) and re-enables on return. A scope change resets in-progress form edits, so user-initiated drill navigation (dig-in, kebab Open, breadcrumb pops) with a dirty sheet asks for confirmation first; canceling keeps the scope and the edits. Execution-driven scope changes (debug Step Into) never prompt. Switching tests or opening a library Function View closes all sheets, prompting once when any sheet is dirty. The "From library" link in a Function config sheet keeps the sheet open and opens (or focuses) the library sheet with the search seeded, side by side. |

### Save and close

| ID | Decision |
|----|----------|
| SAVE-1 | A surface that opens floating editors and has its own Save (the block config sheet, the Function sheet, the profile form, the suite / regression / system variable grids) owns them: Save is disabled while nothing changed in it or in any open editor; Save writes every open editor's unsaved value into its draft and saves once; closing it asks Keep Editing / Close / Save, and Close discards everything. A surface that cannot save (read-only) asks Keep Editing / Close. An invalid form, or an open editor that has changes and cannot be saved, disables both Saves with a red note naming what blocks them - "Save is disabled: the {row} editor has errors" or "Save is disabled: the settings have errors". Deleting the block whose sheet is open, closing the test, switching tests and leaving the page all count an open editor's changes as unsaved; where the action removes the surface's subject, the question is Keep Editing / Close with no Save. An action that takes away a row whose editor holds unsaved changes asks the same two-answer question first: Keep Editing leaves the row exactly as it was, Close carries the action out and the row, its editor and its text go |

### Errors at the field

| ID | Decision |
|----|----------|
| FIELDERR-1 | Every reason that disables Save or Create is shown on the field that causes it: the value control takes the destructive border and a one-line message sits under it, the style an out-of-range value already has. The note under the button stays and stays generic - `Save is disabled: the settings have errors` - because the rows carry the detail. The rule holds on the block configuration sheet, the profile modal and the Function modal, which share the note. Save is enabled while every reason is still hidden (FIELDERR-3): pressing it then shows every hidden error at once, saves nothing and keeps the sheet or modal open, and Save is disabled with the note until the errors are fixed. Save is disabled whenever a shown error exists |
| FIELDERR-2 | A message never moves the field. The label, the type cell, the field and the expression toggle keep exactly the alignment an ordinary row has; the message hangs below the field and the row grows downward |
| FIELDERR-3 | One error rule holds on every block configuration sheet, the Function modal and the profile modal. An empty required field, an empty list and a just-added row stay quiet until the author leaves that field or presses Save; a value typed or picked that is wrong shows its error at once, on the keystroke, while the author is still in the field; once shown, an error follows the value. Leaving means the field lost focus once; a field that never had focus counts as left only on Save. An empty list (an Assert's or Wait Until's conditions, a Switch case with no condition, its card's alert marker included) has no field to leave and shows its error only after Save. After a Save that reveals errors, the first shown error scrolls into view and focus stays where it was. The rule covers every field: Variable Exports names (SHRUN-6), every condition list and row of the shared condition builder (FIELD-15), JSON and XML parser query rows, Variable Setter rows, and every required field of every sheet and modal. A finding that does not block Save, such as an expression naming a variable that is not defined, is amber and is not counted in the note |
:::
