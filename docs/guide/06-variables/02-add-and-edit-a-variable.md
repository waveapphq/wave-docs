# Add and edit a variable

::: basics
A [variable](index.md) has a name, a type and a value. You set them all in one window. The inputs and outputs of a Function use the same window.

::: details
One window adds and edits the [variables](index.md) of a Test, and the inputs, outputs and variables of a Function. The [inspect window](03-inspect-a-variable.md) of a variable is another one, and it only shows values.

::: design
> `src/features/workbench/common/variables/variable-inspect-modal/`

One window adds and edits a variable, a Function local, an input or an output (VMGR-106): `+ Add` opens it empty, titled "New ...", and the row pencil opens it filled, titled "Edit ...", with the value switch (VMGR-108). The inspect modal only shows values. The window supersedes the former Create Variable Dialog, Scalar Variable Edit Dialog, and Variable Rename Dialog (all removed); creating, editing, and renaming share one surface.
:::

## Open the window

::: basics
Click '+ Add' in the Variable Manager to make a new variable. To change one, click the pencil icon on its row. The pencil is off while a run goes on.

::: details
**To add**, click '+ Add' in the [Variable Manager](01-variable-manager.md). An empty window opens, with a title such as 'New variable'. When you are inside a Function on the canvas, '+ Add' opens a menu first: 'Input parameter', 'Output parameter' or 'Variable'.

- Each click opens one more window, with no limit.
- The variable goes into the Function where you opened the window, also when you leave that Function before you save.

**To edit**, click the pencil icon on the row of the variable. The window opens with its fields filled in and a title such as 'Edit variable'.

- A variable has one Edit window. When it is already open, the pencil brings you back to it.
- An Edit window closes when you open a Function on the canvas or leave one. It does not save your changes then.
- In a Function opened with 'View', or inside a Shared Function, you can change only the Current value. You can still look at the other fields.
- The pencil is off while the run goes on, in a past run, and while you watch the session of another person. [Variable Manager](01-variable-manager.md#inspect-edit-or-delete-a-variable) lists all cases.

Drag the window to move it, or drag its bottom right corner to resize it. It scrolls when its fields do not fit.

::: design
**REQ-3.1.3.11** Variable Manager UI panel

**Variable and Parameter Window**: One window adds and edits a Test variable, a Function local, an input or an output (VMGR-106). The `+ Add` button opens it empty, titled "New ...", with no mode pill; the row pencil opens it filled, titled "Edit ...". Each Add opens a new window, cascaded like watchers and with no cap, and a second Add never replaces a window that is open; a window in Add keeps creating into the Function it was opened from: leaving that Function, drilling into another or returning to the Test while it is open never changes where the new input, output or variable lands (VMGR-101, VMGR-102). An Edit window is one per variable: the pencil on a variable whose window is open focuses it, and an Edit window left open when the canvas drills to another scope closes. While drilled into a Function the `+ Add` control is a menu - Input parameter / Output parameter / Variable - and every choice opens the same window, with the same layout and the same value field.

When an Edit window closes because the canvas shows another scope, it writes nothing.

**Editing in the Window**: The inspect modal only shows values; it carries no Edit and no rename (VMGR-106). The variable's window is the editing surface. The row pencil opens it whenever the run is not actively running - before a run, paused or stopped - and is shown disabled with an explanatory tooltip while a run is in flight (VMGR-107). The window's value switch picks which value the window shows and edits: Initial (an input's Default) is the definition, a design-time edit; Current is the live value (REQ-3.2.1.6). Save writes the definition when it changed and the Current value when it changed, whichever value the switch shows. Compare stays a watcher view.
:::

## Fill in the fields

::: basics
Give the variable a name and pick its type, such as String for a text or Integer for a whole number. Tick 'Mark as secret' for a password, and WAVE hides the value.

::: details
The window shows its fields in this order:

| Field | Shows for | What it does |
|---|---|---|
| [Name](#name) | All | The name of the variable. |
| Description | Inputs and outputs | A text about the input or the output, in a box that you can make larger. |
| [Type](05-value-types.md) | All | 'String', 'Integer', 'Float', 'Boolean', 'Array', 'Map' or 'Table'. |
| [Kind](#type-and-kind) | Variables and outputs | 'Literal' for a fixed value, ['Expression'](07-expressions.md) or ['Template'](08-templates.md). Only a String can be a Template. |
| Required | Inputs | The Function Block must set a value. |
| [Mark as secret](#mark-as-secret) | All | WAVE masks the value. |
| [Set to null](#set-a-value-to-null) | All | The variable holds no value. |
| [Create enum](#allowed-values) | Inputs of type String, Integer or Float | Limits the input to a list of values. |
| Allowed values | Inputs with 'Create enum' on | The list of values, right under 'Create enum'. |
| [Value](#enter-a-value) | All | The value itself. For a new input, the label is 'Default value'. |

::: design
**REQ-3.1.3.11**

The window carries, top to bottom: Name; a resizable Description, on inputs and outputs only; the Type row (Type and Kind; inputs offer no Kind); the checkboxes together (inputs: Required, Mark as secret, Set to null, Create enum; variables, locals and outputs: Mark as secret, Set to null); Allowed values right under Create enum when it is on; and the value last. The window opens tall enough for its fields, up to the screen height, and scrolls. The title is 18px semibold and the field labels 16px medium; checkbox labels and hints keep their size (VMGR-114). The footer is Cancel / Create in Add and Cancel / Save in Edit, and Save shows busy while writing. Kind selects Literal / Expression / Template (Template for strings only) and drives the value field.

| Element | Component | Behavior |
|---------|-----------|----------|
| Container | floating sheet | Floating, draggable, corner-resizable; opens tall enough for its fields, up to the screen height, and scrolls; each Add opens a new window, cascaded like watchers, with no cap; an Edit window is one per variable, and the pencil focuses an open one |
| Title | Custom | 18px semibold: "New ..." in Add, "Edit ..." in Edit; inputs and outputs carry an `IN` / `OUT` header badge (VMGR-114) |
| Name | `NameField` | Python identifier validation, max 64 characters; on its own row; editable in Add and in Edit, in either value, with reference refactoring |
| Description | multiline input | Resizable; inputs and outputs only |
| Type | `select` | string / integer / float / boolean / array / map / table (an enum input: string / integer / float); a change in Edit asks to confirm and starts both values over as a new variable starts (VMGR-108) |
| Kind | `select` | Literal / Expression / Template (Template for strings only); drives which value field is shown; present for variables, locals and outputs, absent for inputs; hidden while Set to null is ticked; a change in Edit asks to confirm and starts both values over as a new variable starts (VMGR-108) |
| Required | `checkbox` | Inputs only: "Required (the Function Block must set a value)"; locked on while Create enum is on |
| Mark as secret | `checkbox` | Declares the variable or parameter secret; editable in Add and in Edit; in Edit, turning it on for a saved plain variable or off for a saved secret asks to confirm first (VMGR-109); on an input, off and locked while Create enum is on, and Create enum is off and locked while it is ticked (VMGR-104) |
| Set to null | `checkbox` | On its own row under Mark as secret, in Add and in Edit, for either value; ticked, one grayed `null` field replaces the Kind select and the value field; hidden while Kind is Expression or Template; off and locked on a Required input ("off while Required is set") and on an enum input ("off while enum is set"); ticked and locked, with a tooltip, on a secret input's default, as a secret input has no default (VMGR-111, VMGR-103) |
| Create enum | `checkbox` | Inputs only, the last checkbox: "Create enum (limit the Function Block to a fixed set of values)"; adds Allowed values right under it (VMGR-112) |
| Allowed values | value field | A list of the input's Type, written out as text with the Open editor button; no per-item type column |
| Value field | type-shaped field | Last; one same-height field per type (VMGR-110): a list, map or table written out as text and typeable, a long value cut with "…", an icon-only Open editor button on text, list, map and table values that opens the shared "Edit value" sheet holding the Visual / Code and format pickers, an expression box for an expression or a template, dots for a secret. Labeled "Value" with the value switch pill in Edit; an input's is "Default value" in Add (VMGR-113) |
| Footer | `button` | Add: Cancel, Create (disabled until valid); Edit: Cancel, Save, busy while writing |
:::

### Name

::: details
A name follows these rules, and the window checks them while you type:

- It holds only letters, numbers and underscores, and starts with a letter or an underscore. The name of an input or an output starts with a letter.
- It has 64 characters or fewer.
- It is not a word that Python keeps for itself, such as `if`, `else` or `for`.
- It is not [a name of another level](index.md#names-that-you-cannot-use), such as `system`.
- No other variable of the Test has it. Inside a Function, no other input, output or variable of that Function has it.

One more rule shows only when you save the Test. A variable of the Test cannot have the same name as [a profile alias](../12-connection-profiles.md) that a Block of the Test uses. The window accepts the name, but WAVE then refuses to save the Test.

To rename a variable, an input or an output, change its name in the Edit window. When you save, WAVE [changes each reference](01-variable-manager.md#rename-a-variable) to the old name too.

::: design
**Name Validation**: must be a valid Python identifier `[a-zA-Z_][a-zA-Z0-9_]*`, not a Python keyword, and not a duplicate test-scoped name; inside a Function, not a name another input, output or local already uses, and an input or output name starts with a letter. The window also runs the design-time expression-cycle check.

**Rename**: Renaming an existing variable, input, output or local happens in the window's Name field, in either value, with reference refactoring (see "Editing in the Window" in [Open the window](#open-the-window)); there is no separate rename dialog.

The names `system`, `suite` and `regression` are refused too, because they stand for the other levels.

A variable of a Test cannot have the name of a profile alias that a Block of the Test uses. The window accepts such a name, and the save of the Test then refuses it.
:::

### Type and kind

::: details
A new variable starts with the default value of its type:

| Type | Default value |
|---|---|
| String | Empty text |
| Integer | `0` |
| Float | `0.0` |
| Boolean | `false` |
| Array, Table | `[]` |
| Map | `{}` |

WAVE never converts a value when you change the type. The value starts again from the default of the new type:

- **In a new variable**, WAVE asks first only when an Array, a Map or a Table holds entries. The message names what you lose, such as `Changing type to string will clear 3 existing array entries. This cannot be undone.`
- **In a saved variable**, WAVE always asks first. If you confirm, the Initial value and the Current value both start again, and 'Set to null' goes off. A Required input starts again with no default. A saved secret loses its stored value.

A change of the kind works in the same way, and asks 'Change variable kind?'. A new Expression or Template starts empty. If you cancel, nothing changes.

When you save the Test, WAVE marks each use of the variable that no longer fits.

::: design
**Default Values by Type**: string `""`, integer `0`, float `0.0`, boolean `false`, array `[]`, map `{}`, table `[]`. The window in Add and the suite / regression / system editors preset these.

**Type-Change Confirmation**: In Add, changing the Type away from a list, map or table that holds entries triggers a confirmation (reusing `ConfirmationDialog`): "Changing type to {newType} will clear N existing {oldType} {entry|entries|value}. This cannot be undone." Canceling leaves both type and value unchanged; confirming resets the value to the type-default for the new type. Any other type change resets the value to the new type's default without asking; nothing is converted. In Edit a type change or a Kind change asks to confirm and starts both values - Initial (an input's Default) and Current - over as a new variable starts: the new type's default, except a Required input's Default, which restarts with no default; an empty source for Expression or Template; Set to null unticked; a saved secret's stored value is cleared with them; the save check flags uses that no longer fit (VMGR-108). The Kind confirm reads "Change variable kind?" with "Changing kind to {newKind} will clear {the existing expression | the existing template | N existing {type} {entry|entries|value}}. This cannot be undone." and buttons Cancel / Change kind.

In Add, a change of the Kind asks too when the variable is an array, a map or a table that holds entries.
:::

### Mark as secret

::: details
You can tick or clear 'Mark as secret' in a new variable and in a saved one. For a saved variable, WAVE asks you to confirm:

- **When you turn it on**, WAVE asks when you click 'Save' in the window. It encrypts the value when you save the Test. An input loses its default. Each Test that uses the Function also encrypts the fixed value in its Function Block, at its next save.
- **When you turn it off**, WAVE asks at once if the secret has a stored value. It then clears the value, so the secret never shows.

A secret value that you typed stays readable until you save the Test, or the Function that you opened from the library. An amber line in the window says so: `Secret value stays visible until you save the test.` After the save, the value shows as dots.

[Secrets](../07-secrets/index.md) tells what WAVE does with a secret.

::: design
The value of a new secret, or of a secret that the person changed, stays readable in the window until the Test or the Function is saved. An amber line in the window says so: `Secret value stays visible until you save the test.`
:::

## Initial and Current value

::: basics
A saved variable has two values. The Initial value is part of the variable. The Current value is the live one. A switch next to 'Value' picks which one you edit.

::: details
The Edit window has a switch right after the label 'Value'. It picks which value you see and change:

- **Initial** is the value that is part of the variable. For an input, the switch says 'Default'.
- **Current** is the live value. You can set it before a run, while the run is paused and after it. See [Change a value during a run](04-change-a-value-in-a-run.md).

Inside a Function, the Current value of an input, an output or a variable belongs to that Function. To compare the two values, use 'Compare' in the [inspect window](03-inspect-a-variable.md).

::: design
**REQ-3.1.3.11**

In Edit, a pill on the Value label line, right after the label, is the value switch: Initial / Current (inputs: Default / Current) picks which value the window edits (VMGR-108). Every other field belongs to the variable and is editable in both: name, type, kind, Mark as secret, Description, Required, Create enum and Allowed values. Save writes the definition when it changed and the Current value when it changed, whichever value the switch shows. Switching the Type or the Kind asks to confirm, then starts both values over as a new variable starts (the new type's default, except a Required input's Default, which restarts with no default; an empty source for Expression or Template; Set to null unticked), and clears a saved secret's stored value with them; the save check flags uses that no longer fit. Mark as secret is editable in Add and in Edit; in Edit, turning it on for a saved plain variable or off for a saved secret asks to confirm first. Turning it on seals the value; turning it off clears the value, so the secret is never shown (VMGR-109). A Current value of a Function's own input, output or local lands in that Function's scope, before a run, paused or after (REQ-3.2.1.6).

Every field of the variable is editable whichever value the switch picks (VMGR-108): its name, type, kind and secrecy and, on inputs and outputs, its declaration fields. Changing the type or the kind asks to confirm and starts both values over as a new variable starts.
:::

## Enter a value

::: basics
Type the value in the field. For a long text or a table, click 'Open editor' to get more room.

::: details
The type and the kind decide the field:

| Value | What you use |
|---|---|
| String | A text field of one line. |
| Integer, Float | A number box. WAVE keeps every digit. An empty box never means 0. |
| Boolean | A switch with true and false. |
| Array, Map, Table | A field of one line that shows the value as text. You can type in it. |
| [Expression](07-expressions.md), [Template](08-templates.md) | A box that suggests variable names. Press `Ctrl+E` in it to open the full editor. |
| Saved secret | Dots and a pencil. Click them to [replace the value](../07-secrets/index.md#change-or-remove-a-secret). |
| Input with [allowed values](#allowed-values) | A list to pick from. |

A long value, or a text with line breaks, is cut with `…`. Strings, arrays, maps and tables have the 'Open editor' button, with two arrows that point outward. Click it to see the whole value or to add line breaks.

::: design
**REQ-3.1.3.11**

**Value Field**: The window shows the value as one same-height field per type (VMGR-110). A list, map or table is written out as text and can be typed into; a long value, or a text with line breaks, shows cut with "…", and line breaks are added in the larger editor. Text, list, map and table values carry an icon-only "Open editor" button - two outward arrows, styled like the expression toggle - that opens the shared "Edit value" window with its Visual / Code views and the JSON / XML / YAML pickers, which live only there; integer, float and boolean values get no button. An expression or a template keeps its expression box. A secret shows dots and is replaced, never shown. The field is preset with the type's default; an emptied number box never means 0.

| Edit affordance | Behavior |
|-----------------|----------|
| Name | An inline mono field; renaming refactors all references and is validated live with the same name rules used across the application. Available whenever the window edits, in either value |
| Scalar value | The value field keeps the type's value color; a boolean is a true / false toggle |
| Text, list, map, table value | One typeable line; the Open editor button opens the shared "Edit value" window, which carries the bodies below |
| Array body | Inline per-element inputs with per-row reorder and delete and an `+ Add item` line |
| Map body | Inline key and value inputs with per-row delete and an `+ Add entry` line |
| Table body | Editable column headers (a name input spanning the cell width plus a full-name type select - string, integer, float, boolean), editable cells tinted by column type (boolean cells use a true/false selector), a per-column menu (move left, move right, delete column - delete disabled at one column), a trailing add-column control, an `+ Add row` line, and per-row delete |
| Code editing | The Code view is a writable JSON editor on the same editor surface as the read-only Code view; a `Format` button pretty-prints the JSON two-space |
| Expression editing | The expression source is edited in the window's expression box, with variable autocomplete and an expand-to-full-editor affordance |
:::

## Use the larger editor

::: basics
The 'Edit value' window shows an array, a map or a table in two ways. 'Visual' has a row for each item. 'Code' shows the same value as JSON.

::: details
'Open editor' opens the 'Edit value' window. For a string, you can pick [a format](../05-workbench/06-values-in-a-block.md#edit-a-long-text) there, such as JSON, XML or YAML. For an array, a map or a table, you pick a view.

**Visual** shows rows with fields:

| Type | What you can do |
|---|---|
| Array | Edit, move and delete items. Click 'Add item' for a new one. |
| Map | Edit and delete keys and values. Click 'Add entry' for a new one. |
| Table | Edit cells, column names and column types. Click 'Add Row' or 'Add Column' for more. The menu of a column moves it left or right, or deletes it. You cannot delete the only column. |

Each array item and map value has [a type of its own](05-value-types.md#types-of-items-in-arrays-and-maps). It changes only when you pick another type, so digits that you type in a String stay text. A map that a Block sends as text, such as HTTP headers, shows the type of each row, but you cannot change it.

**Code** shows the whole value as JSON that you can edit. The 'Format' button indents it with two spaces.

You can always switch from Visual to Code. You cannot switch back while the text is not valid JSON, or while a table is not a list of rows. 'Visual' then shows a warning sign and a tooltip that says why, and 'Save' stays off.

### Rules for a table

- You add, rename, move and delete columns in Visual, and set their types there. Code changes only the cells. A missing or unknown column in the JSON is an error. Only a table with no columns yet takes them from the rows that you type in Code.
- Each column has a name, and no two columns share one. A column is a String, an Integer, a Float or a Boolean.
- Each cell fits the type of its column. Empty text fits only a String column. Null fits every column, and each cell has a button for it.
- A new row or column starts with the default of its type: `0`, `false` or empty text.

A value of the wrong type stays in its cell, marked, and you can still switch to Visual to correct it. The window names the first problem and counts the others. 'Save' stays off in both views until all of them are gone.

### Other places that use this editor

The 'Edit value' window also opens from these places:

- The fields of a Block, and the rows of a [Variable Setter](../../blocks/02-controls/11-variable-setter.md).
- The parameters of a [connection profile](../12-connection-profiles.md).
- The variable tables of [a Suite](../10-organize-tests/02-suites.md#suite-variables), [a Regression](../10-organize-tests/03-regressions.md#regression-variables) and [the system](../14-settings/index.md#system-variables).

In a connection profile and in the variable tables, each row takes a fixed value, never an expression or a template:

- You edit an Integer, a Float or a Boolean in the row.
- For a String, an Array, a Map or a Table, click the button that shows a short form of the value. It opens 'Edit value'.
- For a secret, click the dots to clear it and enter a new one.
- A null value shows as `null`. When you edit it, it starts with the default of its type.
- In the variable tables, an empty number box keeps 'Save' off.

::: design
**REQ-3.1.3.11**

In the "Edit value" window the View dropdown moves between the Visual rows and the Code JSON: switching from Visual to Code is always safe, while switching from Code back to Visual is blocked only when the value cannot become the grid - invalid JSON, or a value that is not a list of rows - in which case the disabled `Visual` option carries an alert icon and explanatory tooltip inside the View menu, where the user sees it on trying to switch, and Save is disabled until it is fixed. A cell-type mismatch does not block the switch: it carries into the Visual view, where it stays flagged and Save stays disabled, and is fixed in the grid rather than silently coerced. For a table the two views divide the work: the Visual view owns the column structure - names, types, and adding, removing, or reordering columns - while the Code view edits the cell data within that structure. The column schema defined in the Visual view travels with the value, so reshaping the JSON to an unknown or missing column is reported as an error that points back to the Visual view rather than silently redefining the table. For an expression, editing operates on the source in the window's expression box; the Last Evaluated, Visual, and Code views are runtime output, shown in the watcher, and are not editable.

A table is validated against its own column schema - the named, typed columns - consistently in both the Visual and the Code view. The schema is authoritative: the Visual view defines the column names and types, and the same schema governs the Code view, whose JSON edits change cell data within it. Validation enforces the contract the engine enforces at runtime: every column name is present and unique, and every cell matches its column's type. A cell holds a typed value, an empty string, or an explicit null, and the three are distinct states. An explicit null is valid for any column type; an empty string is valid only for a string column; a new row or column seeds the column type's default (`0`, `false`, or the empty string) rather than null. The null state is set through a per-cell affordance and rendered distinctly as a muted italic `null`, and invalid text is kept and flagged in place rather than silently coerced to null. Both views gate Save on the same result, so the Code view is never a path to save a table the Visual view would reject. When something is wrong, every offending cell and column header is marked in place and the editor names the first problem - which cell or column, and the type expected - with a count when several remain.

A table that has no columns yet takes them from the rows typed in the Code view.

> REQ-3.1.3.1, REQ-3.1.3.11

Complex variable and parameter values (string, array, map, table) are edited through one shared family of type-aware value bodies, not per-surface dialogs. The same bodies render both read-only and editable, in a Visual view (structured, per-element / per-column typed inputs) and a Code view (raw JSON with syntax highlighting and linting), with bidirectional conversion.

The bodies are hosted by:
- the **Variable inspect modal** (workbench Variable Manager) for viewing a watched variable;
- the **variable window** (Add and Edit), whose one-line value field opens the "Edit value" sheet from its Open editor button;
- the shared **"Edit value" sheet**, opened from a value field's expand - in the variable window, on Block fields of every kind, on a control's value boxes and on Variable Setter rows - or from a row's Edit affordance on profile parameters and the entity-scope variable tables (Suite / Regression / System Variables).

**Common behavior**:
- **Dual view**: Visual / Code toggle with automatic conversion. The Code view never truncates; the Visual view caps very large collections with an overflow line that points to the Code view.
- **Typed elements**: array items and map values carry a per-element type, stored with the value and read back on reopen (REQ-3.1.3.19); table columns carry a per-column type, enforced per cell. An element's type changes only when it is picked: digits typed into a row never make it a number. A parameter map that feeds text-only systems (HTTP headers, query parameters, bind values) shows its fixed type as a read-only pill; a parameter map that feeds typed values (the SQL block's Driver options) shows the type picker beside each row's expression toggle.
- **Shared validation**: one validator family gates Save identically across both views (structure, per-cell type, empty / duplicate column names, expression cycles); invalid JSON or a structural error locks the Visual switch until it is fixed.
- **Exact numbers**: integer and float values are carried as exact text end to end, never an IEEE-754 double.
- **Rename with refactoring**: where the host surface owns the variable name, renaming refactors downstream references.
- **Read-only mode**: editing is disabled while a workflow is executing.

This shared surface replaces the former standalone array, map, and table editor modals.
:::

## Set a value to null

::: basics
Null means that a variable holds no value. Tick 'Set to null' to get it.

::: details
Tick 'Set to null' to replace the Initial value or the Current value with null, in a new variable or in a saved one. Clear the box to get the old value back, unless you saved the null.

[Null](09-null.md#set-a-value-to-null) tells when the box is hidden or locked, and what null does in an input or an output. It also tells how to set an item or a cell to null.

::: design
**REQ-3.1.3.11**

**Set to null**: The window offers `Set to null` in Add and in Edit, for either value (VMGR-111). Ticked, the Kind select and the value field give way to one grayed `null` field, whatever the kind, whose editor button stays, disabled, and the window saves a plain null: for a variable, a null value; for an input, a null default, so a Function Block that sets nothing passes null; for an output, a null fallback, so an output nothing wrote returns null. Unticking brings back the kind and the value from before the tick, unless the null was saved. An emptied number box ticks it when it loses focus, where it is not locked. It is hidden while Kind is Expression or Template, so Kind goes back to Literal first. On a Required input it is off and locked ("off while Required is set"); on an enum input it is off and locked ("off while enum is set"); on a secret input's default it is ticked and locked, because a secret input has no default (VMGR-103, VMGR-104). A value that is wholly null opens with `Set to null` ticked where the window offers it. A whole `null` typed as the text of a list, map or table Code view is refused with that view's existing message (`Must be a JSON array`, `Must be a JSON object`, and for a table `Table must be a list of rows`, or `Must be a JSON array of objects` in the suite, regression and system editors) in every editor, the checkbox being the one way to a null whole value; `null` inside the text is a null item, map value or cell. See [Fill in the fields](#fill-in-the-fields) for the component specification and REQ-3.1.3.24 for the rule.

**Set to null**: Ticked, one grayed `null` field whose editor button stays, disabled, takes the place of the Kind select and the value field, whatever the kind, and the window saves a plain null. Unticking brings back the kind and value from before the tick unless the null was saved. An emptied number box ticks it when it loses focus, where it is not locked. Where the null option is off (a Required or enum input, the suite / regression / system editors), an emptied number box blocks Save with that editor's existing invalid-number message and never means 0, except a Required input's default, where an emptied box means no default. A whole `null` typed as the text of a list, map or table Code view is refused in every editor with that view's existing message (`Must be a JSON array`, `Must be a JSON object`, and for a table `Table must be a list of rows`, or `Must be a JSON array of objects` in the suite, regression and system editors); `null` inside the text is a null item, map value or cell. In the window a wholly null value opens with Set to null ticked where it is offered; the other editors open it on the type's default.

On the default of a Boolean input, 'Set to null' is off and locked, with the note `off for a Boolean input`.
:::

## Inputs and outputs of a Function

::: basics
The value of an input is its default, for a Function Block that sets nothing. Tick 'Required' when the Block must set the value. The value of an output is what the Function returns when nothing wrote it.

::: details
The window shows the badge 'IN' for an input and 'OUT' for an output. [Inputs and outputs](../08-functions/01-inputs-and-outputs.md) tells how a Function uses them.

The value of an input is its default. It is a fixed value, never an expression. The first row that fits the input counts:

| Input | Its default | What a Function Block does |
|---|---|---|
| Secret | None | The Block gives the value. |
| With allowed values | One of the allowed values | A new Block starts with the default as its own value. |
| Boolean, Required or not | True or false, never null. A new input starts on false. | A new Block starts with the default as its own value. |
| Any other, Required | A value, or none | Never shows or uses the default. The Block must set the value. |
| Any other, not Required | Any value, also null | Shows the default in gray, and uses it when you set nothing on the Block. |

When a Function runs on its own, a Required input uses its Current value, or else its default.

The value of an output is its default: the Function returns it when nothing wrote the output. An output can be an Expression too, or a Template when it is a String.

::: design
**REQ-3.1.3.11**

**Inputs and Outputs**: An input's value is its default: the window labels it "Default value" in Add, and the Edit pill reads Default / Current (VMGR-113). A Required input may have a default or none, shown as an empty field; a Function Block never shows or uses it and must set the value, so the default is used only when the Function runs on its own, which uses a Current value first, when there is one. The exception is a choice-list or true / false input: a new Function Block starts on its default, Required included, and holds it as its own value (FIELD-8). A true/false input, Required or not, has no empty value, so, as for an enum input, its default is required: one side is always picked, and Add starts on False. A free-entry input that is not Required may have any default, null included; a Function Block shows it in gray and uses it when the Block sets nothing (FIELD-2). A secret input has no default. Window copy names the Function Block, never "the caller": "Required (the Function Block must set a value)", "Create enum (limit the Function Block to a fixed set of values)". An output's value is the fallback returned when nothing wrote it, and outputs offer the variable Kind choice (an expression output is evaluated at its first read or when the Function returns, once, and counts as written).

**Parameter modes**: While drilled into a Function the `+ Add` menu offers Input parameter / Output parameter / Variable. Parameter modes share the variable window's layout and value field, add an `IN` / `OUT` header badge, and order their fields Name, a resizable Description, the Type row (outputs: Type and Kind), the checkboxes together (inputs: Required, Mark as secret, Set to null, Create enum; outputs: Mark as secret, Set to null), Allowed values right under Create enum when it is on, and the value last. An input's value is its default, literal-only: a Function Block that sets nothing uses it unless the input is Required; a Required input's default, if any, is used only when the Function runs on its own (VMGR-113); an enum input's default is required and is one of its allowed values (VMGR-112). An output's value offers the variable Kind choice and is returned as the fallback when nothing wrote the output, an expression output counting as written. The value is preset with the type's default; Set to null means a null default.
:::

### Allowed values

::: details
You can limit an input to a fixed set of values, which the Function Block then shows as a list.

1. Set 'Type' to 'String', 'Integer' or 'Float'. Every allowed value has this type.
2. Tick 'Create enum'. WAVE turns 'Required' on, turns 'Mark as secret' and 'Set to null' off, and locks all three.
3. Fill in 'Allowed values'. List each value once, and leave none empty.
4. Pick the default from the allowed values.

'Create' and 'Save' stay off until the list and the default are right, and the window says what is wrong. The Current value must be an allowed value too.

While 'Mark as secret' is on, 'Create enum' is off and locked, with the note `off while secret is set`.

[Limit an input to a list of values](../08-functions/01-inputs-and-outputs.md#limit-an-input-to-a-list-of-values) tells the messages, and what the Function Block does with the list.

::: design
**REQ-3.1.3.11**

**Enum Inputs**: An enum input's Type is the value's type - String, Integer or Float - and Create enum, the last checkbox, adds an Allowed values list of that type right under it, with no per-item type column; there is no Array enum and no separate value type (VMGR-112). With Create enum on, Required is locked on, and Mark as secret and Set to null are off and locked; while Mark as secret is on, Create enum is off and locked ("off while secret is set"). The enum's default is required and picked from the allowed values: until it is set the select is empty, outlined in red with "Default value is required" under it, and Save stays disabled. While the allowed values list is empty it says so in red right away ("Enum allowed values cannot be empty"), so every field that blocks Save shows why. Turning an input whose value is null into an enum unticks Set to null and keeps Save disabled until the default and the Current value are set; setting the default also sets the Current value to it when the Current value is null or not an allowed value. The Current value is one allowed value. A Function Block's dropdown for the input starts on the default, and an expression bound to it is checked against the allowed values.
:::

## Save

::: basics
Click 'Create' for a new variable, or 'Save' for one that you changed. The button stays off while a field is not valid. Then save the Test, because the variable is a part of it.

::: details
Click 'Create' for a new variable or 'Save' for a saved one. 'Save' writes all that you changed: the fields, the Initial value and the Current value. The switch can be on either side when you change another field and when you save.

The variable is then in the Test on the canvas. [Save the Test](../05-workbench/09-save-a-test.md) to keep it. A Current value is never a part of the saved Test.

When you close the window with unsaved changes, WAVE asks first. 'Keep Editing' goes back to the window, 'Close' discards the changes, and 'Save' saves them.

The window checks names, values, tables and JSON before you save. It also finds expressions that depend on each other in a circle. Each error shows in the window, and the button stays off until you correct it.

::: design
**REQ-3.1.3.11**

Validation is design-time only and lives in shared validators: name rules, scalar value parsing, table-schema validation, JSON parsing, and the expression-cycle check. The edit bodies are controlled inputs that report their draft and validity upward; the window owns the validation result, renders inline errors, and keeps Save disabled while any field is invalid. There is no runtime undefined-variable flow - a saved value is validated before it is written, and the structured table value enforces its own column types when the engine mutates it. Saving writes the definition when it changed and the Current value when it changed, whichever value the switch shows, through the standard variable save path, plus the reference refactor when the name changed, and Save shows busy while writing.

Create and Save put the definition into the Test or the Function on the canvas, and the next save of the Test or the Function stores it. When the window closes with unsaved changes, it asks first, with the buttons 'Keep Editing', 'Close' and 'Save'.
:::

::: design
## Design decisions

| ID | Decision |
|----|----------|
| VMGR-86 | The entity-scope variable tables (Suite / Regression / System Variables) render their Value column with the shared variable bodies and keep their own authoring chrome - the selection / name input / type select / secret checkbox / delete columns and the `+ Add` row (entity variables are user-authored, unlike profile parameters which come from a fixed schema). The Value column carries the shared per-type affordance, never a one-line JSON text input, which would make complex values fail their own validation. |
| VMGR-87 | The entity-scope Value column mirrors the profile parameter cell exactly: integer / float / boolean edit inline through the shared scalar bodies (exact-text numbers); string and array / map / table show an `Edit` preview button (pencil + value summary, string preview in the string color, complex a muted `N items` / `N keys` / `N rows` summary) that opens the shared `Edit value` sheet; a secret holding a value shows the uniform masked clear-and-edit affordance (pencil + lock + masked dots); a null value shows the null chip instead of the preview button. The sheet is literal-only here (no Kind dropdown, empty autocomplete scope), as with profiles. The sheet floats over the edit dialog as its own window and stays within the dialog, so the dialog's focus containment covers it. |
| VMGR-97 | "Set to null" checkbox in the variable's window (variable, Function local, input, output), in Add and Edit and for either value, on its own row under "Mark as secret" (inputs: order per VMGR-112). Ticked, the Kind select and the value field give way to one grayed `null` field, whatever the kind, whose editor button stays, disabled; the box saves a plain null. Unticking brings back the kind and value from before the tick unless the null was saved. An emptied number box ticks it when it loses focus, where it is not locked. It is hidden while Kind is Expression or Template and locked on a Required, enum or secret input (VMGR-111). |
| VMGR-98 | Input and output windows share the variable window's code, layout and value field (VMGR-110). Order: Name, Description, Type row (outputs: Type + Kind), the checkboxes together (inputs: Required, Mark as secret, Set to null, Create enum - VMGR-112; outputs: Mark as secret, Set to null), Allowed values right under Create enum when it is on, the value last. The footer is Cancel / Save (Add: Cancel / Create). The window opens tall enough for its fields, up to the screen height, and scrolls. Mark as secret on an input or an output follows SECUI-10 / SECUI-11; on an input it and Create enum exclude each other (VMGR-104). |
| VMGR-99 | Function outputs offer the variable Kind choice (Literal, Expression, Template for text); inputs stay literal-only. An expression output acts like a Function-local expression variable: evaluated at its first read or when the Function returns, replaced by any write, evaluated once and kept. It counts as written for the unwritten-output warning in the run log (FNCFG-5). |
| VMGR-100 | An enum input's Allowed values list has no per-item Type column; the input's Type (String, Integer or Float) sets the type of every item, so integer and float lists are accepted (VMGR-112). |
| VMGR-101 | Each Add opens a new window in Add, cascaded like watchers, with no cap; a second Add never replaces an open window. An Edit window is one per variable (VMGR-106). |
| VMGR-102 | A window in Add keeps creating into the Function it was opened from: leaving that Function, drilling into another or returning to the Test while the window is open never changes where the new input, output or variable lands. An Edit window left open when the canvas drills to another scope closes (VMGR-106). |
| VMGR-103 | Input default rule: ticking Mark as secret on an input disables the default field, ticks Set to null and locks it, and shows a tooltip on the field: "A secret input has no default: the Function Block gives the value." A secret input stored with a default loses it the next time the Function is saved. Required does not force null: a Required input may have a default or none, Set to null is off and locked ("off while Required is set"), and a Function Block never uses the default (VMGR-113). |
| VMGR-104 | Mark as secret and Create enum exclude each other on an input: ticking one turns the other off and locks it, with an italic inline hint - "off while enum is set" on Mark as secret, "off while secret is set" on Create enum. With Create enum on, Required is locked on ("locked on while enum is set") and Set to null is off and locked ("off while enum is set"). An enum input's default is required and is one of its Allowed values; the input's Type sets the type of every item (VMGR-112). |
| VMGR-106 | One window for adding and editing a Test variable, Function local, input or output. Add opens it empty with no mode pill; the pencil opens it filled, titled "Edit ...". One Edit window per variable: the pencil focuses an open one; a window left open when the canvas drills to another scope closes. Description appears on inputs and outputs only. The watcher only shows values: no Edit, no rename; its footer keeps the Mode pill and the view controls. |
| VMGR-107 | The pencil and the row delete are enabled whenever the run is not actively running - before a run, paused, after - and visually disabled with a tooltip while it runs. On a read-only definition (a Function opened in View, or a Shared Function drilled into) the row delete is disabled and the pencil opens the window with only the Current value editable; the Initial view stays selectable and read-only, and every other field is locked. History and mirroring keep both disabled. |
| VMGR-108 | In Edit, a pill on the Value label line, right after the label, picks which value the window edits: Initial / Current (inputs: Default / Current). Every other field belongs to the variable and is editable in both: name, type, kind, Mark as secret, Description, Required, Create enum, Allowed values. Save writes the definition when it changed and the Current value when it changed, whichever value the pill shows, and shows busy while writing. A type change or a Kind change asks to confirm and starts both values over as a new variable starts: the new type's default (an empty source for Expression or Template), except a Required input's Default, which restarts with no default; Set to null unticked; a saved secret's stored value is cleared with them, so the masked control gives way to an empty field. A Current value of a Function's own input, output or local lands in that Function's scope, before a run, paused or after. |
| VMGR-109 | Mark as secret is editable in the window, in Add and in Edit; in Edit, turning it on for a saved plain variable or off for a saved secret asks to confirm first. Turning it on seals the value; a Test that uses the Function seals the literal its Function Block passes to a now-secret input on its next save. Turning it off clears the value, so the secret is never shown. |
| VMGR-110 | The window's value field: one same-height field per type; a list, map or table is written out as text and can be typed into; a long value, or a text with line breaks, is cut with "…"; text, list, map and table values carry an icon-only "Open editor" button (two outward arrows, styled like the expression toggle) that opens the "Edit value" Visual / Code window; numbers and true / false get none; the Visual / Code and JSON / XML / YAML pickers live only in that larger editor; the footer is Cancel / Save (Add: Cancel / Create). An expression keeps its expression box; a secret shows dots and is replaced, never shown. The Open editor button stays, disabled, while the value is null. |
| VMGR-111 | Set to null in the window, in Add and Edit, for either value: ticked, the value is one grayed `null` field whose editor button stays, disabled, and Kind is hidden; unticking brings back the earlier value unless the null was saved. It is hidden while Kind is Expression or Template (switch Kind to Literal first). On a Required input it is off and locked ("off while Required is set"); on an enum input it is off and locked ("off while enum is set"); on a secret input's default it is ticked and locked (no default). |
| VMGR-112 | Enum input form: Type is the value's type - String, Integer or Float - and Create enum, the last checkbox (order: Required, Mark as secret, Set to null, Create enum), adds an Allowed values list of that type right under it. There is no Array enum and no Value Type select. Each allowed value is listed once and is never an empty text; the window names the first empty or repeated value and holds Save, and the save check refuses them. With Create enum on, Required is locked on, Mark as secret and Set to null are off and locked; Mark as secret on turns Create enum off ("off while secret is set"). The enum's default is required and picked from the allowed values; while none is picked the select is outlined in red with "Default value is required" under it and Save stays disabled, and an empty allowed values list says so in red right away; turning an input whose value is null into an enum unticks Set to null and keeps Save disabled until the default and the Current value are set; setting the default also sets the Current value to it when the Current value is null or not an allowed value. The Current value is one allowed value. A new Function Block's choice list holds the default from the moment the Block is created, Required included, like any choice list (FIELD-8); an expression set on it is checked against the allowed values. |
| VMGR-113 | An input's value is its default: the window labels it "Default value" in Add and the Edit pill reads Default / Current. A Required input may have a default or none (an empty field); a Function Block never shows or uses it and must set the value; it is used only when the Function runs on its own, which uses a Current value first, when there is one. The exception is a choice-list or true / false input: a new Function Block starts on its default, Required included, and holds it as its own value (FIELD-8). A true/false input, Required or not, has no empty value, so, as for an enum input, its default is required: one side is always picked, and Add starts on False. A free-entry input that is not Required may have any default, null included, and a Function Block shows it in gray (FIELD-2). A secret input has no default. |
| VMGR-114 | Window type scale: the title is 18px semibold; field labels (Name, Description, Type, Kind, Allowed values, Value / Default value) are 16px medium; checkbox labels and hints keep their size. Window copy names the Function Block, never "the caller". |
:::
