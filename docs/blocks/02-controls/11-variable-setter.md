# Variable Setter

::: basics
A Variable Setter gives values to one or more variables at one point of a Test. You see on the canvas where a variable gets its value.

Use it to give a variable its first value, to keep a result for later, or to set a variable back before you repeat something. In the Tools Palette, its name is 'Var Setter'.

::: details
Variable Setter is a control in the 'Flow' group of the Tools Palette, where its name is 'Var Setter'. It sets [variables](../../guide/06-variables/index.md) when the run reaches it. Use it to:

- Give a variable a value before a Block needs it.
- Keep a value that you work out from an [expression](../../guide/06-variables/07-expressions.md) or from the output of an earlier Block.
- Add up results, or pass data to later Blocks.
- Set a variable back to a known value, so that you can repeat the Test.
- Set the value that a later [condition](01-conditions.md) compares with.

A Block can also write its [outputs](../../guide/06-variables/10-block-outputs.md) to variables. With a Variable Setter, you see the assignment as a Block of its own on the canvas.

::: design
**REQ-3.4.1.14** Variable setter control

The variable setter is a flow control that provides explicit, declarative variable assignment at any point in a workflow. It is registered in the control registry alongside other flow controls (if/else, for, while, etc.) and appears in the Flow category of the block palette.

**Control Purpose and Use Cases**: The setter control allows test designers to explicitly set variable values within a workflow. Primary use cases include initializing configuration variables before executing blocks that require them, storing computed values derived from expressions or previous block outputs, resetting variables to specific states for test repeatability, and establishing baseline values for conditional logic. Unlike implicit variable assignment from block return values, the setter control provides explicit, self-documenting variable assignments visible in the workflow visualization.

The Tools Palette shows this control as 'Var Setter'.

The Variable Setter is a flow control that provides declarative variable assignment within workflows. Its window lists the variables it sets as rows, and each row's value is the one value field every Block field uses (FIELD-1), so a row's value is typed, checked, switched to {x} and expanded exactly as a Block field is.

**REQ-3.4.3.8** Set variables during execution

The setter plugin modifies the variables of the flow it runs in during workflow execution, allowing to update shared state, accumulate results, and pass data between workflow steps.
:::

## Add a variable to set

::: basics
The window has one row for each variable. Fill in the name, the type and the value. Click 'Add' for one more row.

::: details
A new Variable Setter opens with one empty row, and the cursor is in its name. 'Add' puts another empty row at the bottom. Each row has these parts, from left to right:

| Part | What it does |
|---|---|
| Name | The variable to set. |
| Type | The type of the variable. |
| Secret | Makes the variable [secret](#set-a-secret). |
| Value | The value to set. |
| 'Open editor' button, with two diagonal arrows | Opens a larger editor for the value. |
| `{x}` button | Changes the value to an [expression](#use-an-expression-or-a-template). |
| Trash icon | Deletes the row. |

A new row holds null until you give it a value.

::: design
**REQ-3.4.1.14**

**Inline Variable Rows (VARSET-1)**: The window displays variables as editable rows in its INPUT PARAMETERS section, under a Variables label with a "+ Add" button at its right. The columns are Name, Type, Secret and Value, labeled above the first row; after the value come its expand, its {x} and the row's Delete button, each in a column of its own so they line up on every row. The window opens 880 pixels wide so a row's value fits on one line (FIELD-16). All variables are always visible.

**Adding Variables (VARSET-2)**: The "+ Add" button inserts a new empty row inline at the bottom of the list. The user fills in name, picks type, and enters a value directly in the row. No dialog or confirmation step.

**Empty State (VARSET-10)**: When the window opens with no variables configured, it displays one empty row ready for input with the name field auto-focused and no error under it; `Name is required` shows once the author leaves the name empty or presses Save (VARSET-8). This makes the most common action (adding the first variable) immediate.

A new row holds null until the author gives it a value.

**Parameter Schema**: The control accepts a single required parameter - `variables` - which is a map of variable names to values, one entry per row. Each assignment consists of a variable name identifier and a value that can be a literal (string, integer, float, boolean, array, map, table, null), a reference to an existing variable, a computed expression, or a template string whose placeholders are filled from other variables. The map is one Block field: the Block stores each row's value and its expression, template and secret marks, and for a list or map row the entry types in the Block's shared element-type record. The expression, template and element-type records are keyed by the row's name, and an entry inside a row's list or map value is keyed one level deeper; the rows marked secret are kept in one secret record. A row's own type is the declared type of its variable and is never stored on the Block. Multiple variables can be assigned atomically within a single setter instance, with assignments executing in declaration order.
:::

## Pick the variable and its type

::: basics
Type a new name, or pick a variable that you already have. For a new variable, you also pick the type. A variable that you already have keeps its type.

::: details
Click in the name to see the variables that you can set, and type to make the list shorter:

| Where the Block is | Variables that it can set |
|---|---|
| In a Test | The variables of the Test. |
| In a [Function](../../guide/08-functions/index.md) | The Function's own variables and its outputs. It cannot set an input, because inputs are read-only. |

The name can be the same as the name of a Suite or Regression variable. The two do not mix, because you read the others as `suite.x` and `regression.x`. A Variable Setter cannot change those, or a system variable.

**New variable**: The name becomes a variable of that Test or Function when you save the window. The variable holds null until the Block runs. You pick its type, which starts as 'String'. When you change the type, a plain value starts again at the default of the new type. WAVE asks `Change variable type?` first when you would lose a value.

**Variable that exists**: The row shows the type of the variable, and you cannot change it here. When someone changes the type of the variable later, the row follows:

| The value in the row | What happens to it |
|---|---|
| A plain value that fits the new type | It stays. |
| A plain value that does not fit | The row loses it and shows `Value is required`. |
| An expression or a template | It stays as you wrote it. |

This happens at once while the window is open, or else the next time that you open it. Until you correct a value that does not fit, WAVE refuses to save the Test.

::: design
**REQ-3.4.1.14**

**Name Field with Autocomplete (VARSET-3)**: The name field supports both defining new variable names and searching the existing variables of the flow the Block runs in via autocomplete (REQ-3.4.3.8). In a Test only test-scope variables appear in the suggestions; inside a Function, that Function's own variables and its declared outputs appear, never its read-only inputs. Typing filters the suggestion list; selecting an existing variable populates the name and locks the type (per VARSET-5).

**No Shadowing (VARSET-4)**: A name that matches a suite-scoped or regression-scoped variable draws no warning, because a setter's variables never shadow those levels: suite and regression variables are read only through their namespaces (`suite.x`, `regression.x`). A bare namespace keyword (`system`, `suite`, `regression`) is rejected as a name with a validation error.

**REQ-3.4.3.8**

**Scope of the Flow It Runs In**: The setter writes the variables of the flow its block runs in. In a Test it writes test-level variables, visible to every Block in the Test for the whole run. Inside a Function it writes that Function's own variables and its declared outputs; the Function's declared inputs are read-only, and a row naming one is refused. There is no block-local variable scope: blocks are isolated execution units with explicit inputs and outputs, and a variable the setter writes always belongs to the Test or the Function its block runs in.

**Create or Update Semantics**: When the setter targets a variable name that already exists in its flow, it updates the variable's value in place. A setter row naming a variable that does not exist yet declares it as a variable of the flow the block runs in, the Test or the Function, when the block is saved, with the row's type, holding null until the block runs. A row's value is a data field and accepts null (see REQ-3.1.3.21).

**REQ-3.4.1.14**

**Type Behavior (VARSET-5)**: The type selector behaves differently based on whether the variable is new or existing:

| Scenario | Type Selector State | Default |
|----------|-------------------|---------|
| New variable (name not in store) | Active dropdown | "string" |
| Existing variable (from autocomplete) | Disabled, shows the variable's declared type as it is now | N/A |

An existing variable's type is read from the variable whenever the window opens and when the setter runs, never from a copy kept in the Block, so a later change of the variable's type shows on the row and decides how the row's value is read; a change made while the window is open shows on its row at once. A plain value that no longer fits the variable's new type is dropped when the window opens, or as soon as the variable is retyped while the window is open, and the row shows an empty value with `Value is required`, the same rule as a Function Block input whose value no longer fits (FNCFG-9); a plain value that still fits stays, and an expression or template row is kept as written. A Test whose setter still holds such a value is refused at Save with the save check's type message. Changing a new row's Type sets its value to the new type's default; when the row holds a value that would be lost, `Change variable type?` asks first, as in the variable window, and a row that holds nothing changes at once. A row changed to true / false has its Secret box cleared (VARSET-11).

**Type Preservation**: Values assigned through the setter maintain their data types - numbers remain numbers, booleans remain booleans, and complex types (arrays, maps, tables) preserve their structure. The control validates type compatibility with the variable system's type constraints. A row for a variable that exists takes that variable's declared type, in the window and when the setter runs, so a later change of the variable's type never leaves the setter holding the old one; the type picked for a new target declares that variable when the window saves. A plain value that no longer fits the variable's new type is dropped when the window opens, or as soon as the variable is retyped while the window is open, leaving the row empty with `Value is required`, as a Function Block input is (FNCFG-9); an expression row is kept as written and is not type-checked at Save. A Template row on a variable that is not text, and a Template entry whose entry type is not text, are refused at Save and in the window.
:::

## Set the value

::: basics
Type the value in the row. For a long text, an array, a map or a table, click the 'Open editor' button, with the two diagonal arrows. It opens a larger editor.

::: details
When you pick a variable that exists, or type its name, a plain value starts at the default of its type, such as `0` or empty text. It never shows the value that the variable has now. An expression stays as you wrote it.

| Type | How you enter the value | 'Open editor' button |
|---|---|---|
| String | Type it in the row. An empty text shows as `<empty string>`. | Opens the text editor. |
| Integer, Float | Type it in the row. WAVE keeps every digit. | None. |
| Boolean | Tick the box for true, or leave it empty for false. | None. |
| Array, Map, Table | Type it as one line. | Opens an editor with the views 'Visual' and 'Code'. |

To set a variable to [null](../../guide/06-variables/09-null.md), click `∅` at the right end of the value. A number, an array, a map or a table also becomes null when you clear it. An expression, a template and a secret have no `∅`. A Boolean has none either, so click `{x}` and write `None`.

In the editor of an array or a map, each entry can be a plain value, null or an expression. A text entry can also be a template. This works for the entries of the value itself, not for the ones inside a nested array or map. In the row, an entry with an expression shows inside `{{ }}`, and you can then change the value only in the editor.

The fields and the editors are the same as in every Block. [Values in a Block](../../guide/05-workbench/06-values-in-a-block.md) tells how they work.

::: design
**REQ-3.4.1.14**

**Value Starts on the Type Default (VARSET-9)**: When an existing variable is selected from autocomplete, or a typed name matches an existing variable exactly, the value field starts on its type's default (empty text, shown as `<empty string>`, `0`, `false`, an empty list, map or table), never on the variable's current value. The setter's purpose is to SET new values, not display current ones.

**Value Field (VARSET-7)**: A row's value is the one value field (FIELD-1), typed by the row's Type: text typed on the line, a number in a box that keeps every digit, true / false as a checkbox, and a list, map or table written out as one line that can be typed into. Text, lists, maps, tables and {x} have expand, which opens the shared Edit value sheet - the string editor with Literal / Template, or the Visual / Code editor of a list, map or table (VMGR-84, VMGR-85) - or, in {x}, the expression editor; numbers and true / false have none. A row's value is a data field, so the null icon (∅) sits inside it at the right end and writes null, and clearing a value of any type but text gives null (FIELD-5). A template row shows its text in the expression box with only its `{{ }}` parts in the expression color. A template row, an {x} row and a masked secret have no null icon. Inside a list or map value each first-level entry has its own mode - plain, {x}, or for a text entry Template - and a value holding {x} entries draws them as `{{ expr }}` in the line and is changed only through expand (FIELD-6). Each row's field owns its own sheets, so expanding one row never takes away another row's open sheet.

A true / false row has no null icon. To set it to null, switch the row to {x} and write `None`.

**Value Authoring**: Each assignment row's value is the one value field every Block field uses (REQ-3.1.1.5): text and numbers are typed on the row, true / false is a checkbox, a list, map or table is written out as one line, and expand opens the shared value editor the variable window uses - the string editor with Literal / Template, or the structured visual and code editor for complex types - with the same validation and numeric-precision guarantees, so a value authored in the setter is validated and stored identically to one authored anywhere else. A row's value is a data field: it takes null through the null icon, and inside a list or map value each first-level entry has its own mode - plain, expression, or for a text entry template. The value editor is a focused surface scoped to the single value being edited; the assignment's name, type and secret mark are managed on the row.
:::

## Use an expression or a template

::: basics
Click `{x}` to work out the value with an expression, such as `count + 1`. For text, you can use a template, which fills values into your text.

::: details
A value is plain, an expression or a template, never two of them. WAVE works out an expression and fills in a template at the moment that the Block runs. It uses the values that the variables have then, and the variable gets the finished value.

- **Expression**: Click `{x}`. When the row holds a value, WAVE asks first, and the value does not move over to the expression. Click 'Open editor' to write in the expression editor. Click `{x}` again to go back to a plain value.
- **[Template](../../guide/06-variables/08-templates.md)**: Click 'Open editor' on a text and pick 'Template'. Put the names of variables between `{{` and `}}`, and the editor suggests names. A template always gives text, so the variable or the entry must be a String.

::: design
**REQ-3.4.1.14**

**Expression Mode Per Variable (VARSET-6)**: Each row's {x} switches its value between a plain value and an expression. Switching while the value holds something asks first and never carries the value across (FIELD-7). The type selector follows VARSET-5 behavior regardless of expression mode. An {x} row left blank shows `Value is required` under its value and holds Save. Expand on an {x} row opens the expression editor, titled `Edit <name>` with the row's name, or `Edit expression` while the row has no name.

**Expression and Template Resolution**: Resolution operates at the individual variable level rather than the parameter level. The Block's shared marks say which rows - and which entries inside a row's list or map value - are expressions and which are templates, and the shared resolver evaluates only the marked ones, two levels deep - evaluating expressions and rendering templates - so the control receives a fully resolved map. Resolution is eager: a template is rendered at the moment the setter executes, substituting the current values of the variables it references, and the target variable receives the rendered string. This mirrors how the setter evaluates expressions, keeping a single resolution model for both computed kinds. Expression and template marks are mutually exclusive per entry.
:::

## Set a secret

::: basics
Tick 'Secret' to make the variable secret, for example for a password. WAVE then hides the value that you saved.

::: details
A saved secret shows as a lock, a pencil and dots. It has no 'Open editor' button and cannot be a template. When you click `{x}`, WAVE asks to discard the secret first.

A Boolean cannot be secret. You cannot tick 'Secret' for this type, and WAVE clears the box when you change a row to it.

When you tick 'Secret' for a plain variable that exists, WAVE asks before it saves the window. [Secrets](../../guide/07-secrets/index.md) tells how WAVE keeps a secret.

::: design
**REQ-3.4.1.14**

**Secret Rows (VARSET-11)**: The Secret box makes the row's variable secret (SECUI-3). A stored secret value shows the masked face - a lock, a pencil and dots - with no expand and no Template, and is announced with the row's name; its {x} asks to discard the secret first (FIELD-1). The Secret box is unavailable on a true / false row, and when a row's Type changes to true / false its Secret box is cleared. A Save that would make an existing plain variable secret asks first (SECUI-12).
:::

## What happens in a run

::: basics
When the run reaches the Block, WAVE sets the variables in the order of the rows. The Blocks after it use the new values.

::: details
WAVE first works out all the values. Then it sets the variables in the order of the rows. So an expression in one row does not see the new value of another row.

- Each variable gets the value in its own type. A number stays a number, and an array, a map or a table keeps its structure.
- When an expression gives text such as `5` for a number, WAVE turns it into the number.
- When the result of an expression does not fit the type, the Block fails and sets none of its variables.
- When someone changed the type of a variable after you saved the Block, WAVE uses the new type.
- The variables belong to the whole Test or Function that the Block is in, not to the Block alone. The Blocks after it use the new values.
- The log shows each variable that the Block sets, at the level DEBUG.

::: design
**REQ-3.4.1.14**

**Scope and Integration**: The setter writes the variables of the flow it runs in (REQ-3.4.3.8): in a Test, test-level variables; inside a Function, that Function's own variables and its declared outputs, never its read-only inputs. A new name becomes a variable of that flow, declared when the block is saved; there is no block-local scope. The control operates within the normal execution lifecycle, logging all assignments at DEBUG level for audit trails.

The result of an expression must fit the type of its variable. Text that reads as a number, as true or as false is converted. Any other result that does not fit fails the Block before it sets a variable.
:::

## Errors in a row

::: basics
WAVE shows a red border and a message where something is wrong. Correct it, and the message goes away.

::: details
WAVE checks each row on its own. The box with the error gets a red border, and a message shows under it. An empty name or an empty expression shows its error when you leave the box or click 'Save'. A wrong entry shows its error while you type. When you correct it, the message goes away.

| Part | What is wrong |
|---|---|
| Name | It is empty: `Name is required`. |
| Name | It is not a valid Python name, or it is a Python keyword. |
| Name | Another row of this Block has the same name. |
| Name | It is `system`, `suite` or `regression`, or a name in one of them, such as `suite.x`. |
| Name | A profile alias or an input of the Function has the same name. |
| Value | An expression is empty: `Value is required`. |
| Value | A number is not valid. |

WAVE also refuses to save the Test with one of these:

- A plain value that does not fit the type of its variable.
- An expression or a template that reads a variable that does not exist.
- An expression that would change data.
- A template for a variable or an entry that is not a String.

You can still save the window with an expression that has such a problem. An amber message under the expression tells you about it.

A Variable Setter must set at least one variable. When it sets none, WAVE warns you when the Test loads, and refuses to save, import or run the Test.

::: design
**REQ-3.4.1.14**

**Inline Per-Row Validation (VARSET-8)**: Each row validates independently, by the one error rule of every window (FIELDERR-3): an empty name or value stays quiet until the author leaves its box or presses Save, a wrong value typed shows its error at once, and a shown error follows typing. A shown error: the box takes the red border, a one-line message sits under it, and the row grows to make room. The boxes of a row stay on one line whatever shows under one of them: a message, or the name's character counter, sits under its box and the row grows by its line.

| Severity | Border Color | Conditions |
|----------|-------------|------------|
| Error (red) | Red border + message | Name: empty (`Name is required`), invalid Python identifier, duplicate name in this setter, Python keyword, namespace keyword, a name a profile alias uses, a Function input name. Value: an {x} left blank (`Value is required`), a number that breaks the one number rule |

**REQ-3.4.3.8**

**Namespace Targets Rejected**: The setter cannot modify namespace variables. Attempting to set a value on a reserved name (`system`, `suite`, `regression`) or a namespace-prefixed target is rejected with a clear error message. Namespace variables are read-only and resolved at runtime through namespace objects.

**REQ-3.4.1.14**

**Validation**: The `variables` parameter is required and must not be empty. An empty variables map is reported as a required field left empty, and a missing one as a required field missing. On load context, these are reported as warnings; on import and run contexts, they are blocking errors. Each row is checked by the one save check like any Block field: an expression row left blank, a number that breaks the one number rule, a plain value that does not fit its variable's declared type, a name an expression or template reads that is not declared, an expression that would change data, a Template row on a variable that is not text or a Template entry whose entry type is not text, and an element type outside the declared types are refused at Save.

An expression that reads a variable that does not exist, or that would change data, shows an amber message in the window. The window can still save, and the save of the Test refuses the expression.

The save of the Test also refuses a Variable Setter that sets no variable.
:::

::: design
## Design decisions

| ID | Decision |
|----|----------|
| VMGR-83 | A Variable Setter row's value is the one value field (FIELD-1, VARSET-7) in the row layout Name / Type / Secret / Value / expand / {x} / delete. Text is typed on the line, numbers (carried as exact text) and true / false edit inline, and a list, map or table is written out as one line; expand opens the shared value editor for text, lists, maps, tables and {x}. The row's {x} is the shared toggle, so the field shows no extra `{x}` badge. |
| VMGR-84 | The Variable Setter string value editor opens from a text row's expand, and from expand on a text entry inside a row's list or map value. It hosts the shared string body (wrapping, line-numbered, syntax highlighting) in a draggable sheet whose header is a static `Edit value` title + STRING badge, with no variable-name input and no rename - the name and rename belong to the row. The footer carries a Kind dropdown (Literal / Template; text + check; opens upward) beside the Format dropdown (Auto / Plain / JSON / XML / YAML). Literal keeps Format active (transient display state; advisory lint never blocks Save); Template hides Format and switches the body to `{{ }}` highlighting with in-scope variable autocomplete. Close / Save; no Mode pill, since the setter has no Initial / Current runtime modes. |
| VMGR-85 | The Variable Setter complex value editor opens from a list, map or table row's expand. It hosts the shared complex value body (per-element and per-column type pills, Visual and Code views, the exact-number input guard, and every shared validator) in a draggable sheet with the same static `Edit value` header + type badge and no name / rename. The footer carries the View dropdown (Visual / Code), the complex metric, and Close / Save, with the Format pretty-print button shown in Code; no Mode pill. Each first-level entry carries its own mode - plain, {x}, or for a text entry Template - and ∅ (FIELD-6, FIELD-13). |
:::
