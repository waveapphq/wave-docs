# Inputs and outputs

::: basics
Inputs are the values that a Function needs. Outputs are the values that it gives back. You declare them in the Function, and each Function Block gives the inputs its own values.

For example, a Function that creates a user can take a name as its input, and give back the new user ID.

::: details
You declare the inputs and outputs of a Function inside the Function. Every Function Block of that Function then shows the inputs as fields, in the same window that a plugin has. An output of the Function goes to a variable that you pick in the Function Block.

The Blocks inside the Function use each input by its name, wherever its value comes from. So you can use one Function in many places, with other values each time.

::: design
The schema editor is the workflow author's surface for declaring a Function's typed input parameters and typed output parameters. It is the Function-side counterpart to the Function Block's configuration window (the Block window of a Function Block in a parent canvas). The schema declares the shape of the Function's external interface; each Function Block sets values for that interface through its fields.
:::

## Add an input or an output

::: basics
Open the Function on the canvas. In the Variable Manager, click '+ Add', then pick 'Input parameter' or 'Output parameter'.

::: details
Open the Function on the canvas. The [Variable Manager](../06-variables/01-variable-manager.md) then shows two groups, which you can open and close:

- **'PARAMETERS'** lists the inputs under 'INPUTS' and the outputs under 'OUTPUTS'.
- **'VARIABLES'** lists the variables that belong to the Function itself.

Click '+ Add' and pick what you want to add:

| Choice | What it is | When its default value counts |
|---|---|---|
| Input parameter | A value that the Function Block gives to the Function | The Function Block sets no value, and 'Required' is off. |
| Output parameter | A value that the Function gives back | No Block in the Function wrote the output. |
| Variable | A value that only the Function uses | Each time the Function starts, the variable starts with it. |

All three open the same window, which [Add and edit a variable](../06-variables/02-add-and-edit-a-variable.md) describes. Name, type, value, 'Mark as secret' and 'Set to null' are there for each of them. Four fields depend on what you add:

| Field | Input | Output | Variable |
|---|---|---|---|
| Description | Yes | Yes | No |
| Kind | No, an input is always a Literal | Yes | Yes |
| Required | Yes | No | No |
| Create enum | Yes | No | No |

The description is optional. When you write one, the Function Block shows an info icon beside the input or the output. Point at the icon to read it.

::: design
**REQ-3.1.1.5** Function parameter configuration forms

The schema editor lives inside the drilled-in view of a Function. It is presented as an integral part of the Variable Manager rather than a separate panel: declared input and output parameters surface as rows in the Variable Manager alongside the Function's local variables, grouped under a Parameters parent that visually separates them from the local Variables parent. Parameters are split inside the Parameters group by an Inputs / Outputs sub-separator so direction is unambiguous at a glance.

This grouping is the reason a Function-scoped Variable Manager does not need a second sidebar or modal-only editor: parameter declaration is the same kind of work as variable declaration, with the same shape of data (name, type, initial value, secret flag), so the same affordance hosts both.

Adding a parameter uses the SAME window the workflow author already knows from adding a variable, and editing one opens that window again, filled (VMGR-106). Parameter and variable windows are one design. The Add affordance in the panel header becomes a dropdown when the active scope is inside a Function; the dropdown lists Input parameter, Output parameter, and Variable. What the window adds or edits determines its title, the label of the value field (an input's is "Default value" in Add), the presence of the Kind choice (Variable and Output; an Input is always literal), the presence of Description (Input and Output), the presence of the Required flag and of the Create-enum flag (Input only), and the section the new row lands in. Beyond those, the window's fields - name, type, the value field with its Open editor button, mark-as-secret, set-to-null - are identical, and so is the layout that [Add and edit a variable](../06-variables/02-add-and-edit-a-variable.md) describes (see REQ-3.1.3.11). Mark as secret makes an input or an output a secret parameter (REQ-3.1.2.9); on an input it and Create enum exclude each other (REQ-3.1.2.11).
:::

## Name, type and default value

::: basics
Each input and output has its own name and a type, such as text or a number. The default value counts when no other value is set.

::: details
**Name**: The name of an input or an output starts with a letter and holds only letters, digits and underscores. It has at most 64 characters. Inputs, outputs and variables of one Function share their names, so an input and an output cannot both be `x`. When a name is wrong, the window shows an error and you cannot save.

**Type**: You must pick one: 'String', 'Integer', 'Float', 'Boolean', 'Array', 'Map' or 'Table'. These are the [value types](../06-variables/05-value-types.md) of all variables.

**Default value**: It must fit the type. A new input starts with the default of its type: empty text, zero, false, or an empty array, map or table. Which defaults you can set depends on what you declare:

| What you declare | Default value |
|---|---|
| Input | A value or null. With null, a Function Block that sets nothing passes null. |
| Required input | A value, or no default at all. The field is then empty. |
| Boolean input | Always true or false. |
| Input with a list of allowed values | Always one of the allowed values. |
| Secret input | None, whatever its type. |
| Output, also a secret one | A value or null. Null means no default. |

To set [null](../06-variables/09-null.md), tick 'Set to null'. For a Boolean input that is not required, this checkbox is off and locked, with the hint `off for a Boolean input`.

The window checks only what you declare. For the checks of the Blocks inside the Function, see [Checks and dependencies](06-checks-and-dependencies.md).

::: design
**REQ-3.1.2.4** Function validation before save

The schema editor enforces structural rules at parameter creation and edit time. Names use letters, digits and underscores and start with a letter; their length is bounded. Inputs, outputs, and locals share a single per-Function namespace, so duplicate names are rejected regardless of category: two Inputs named `x`, two Outputs named `x`, an Input and an Output both named `x`, or an Input and a local named `x` all surface as inline errors in the window with Save disabled.

A name has at most 64 characters.

Type-required and value-validity checks happen at window save: the type is required, and the default value (when provided) must satisfy the type. A new input is preset with the type's default (empty string, zero, false, empty collection); Set to null means a null default, and a Function Block that sets nothing passes null. For an enum input, the allowed values list must be non-empty, every item must satisfy the input's Type, and the default must be one of the allowed values.

Deeper semantic validation - reference existence inside the inner workflow, type compatibility across edges, circular dependency detection - belongs to the Function-validation pass described in [Checks and dependencies](06-checks-and-dependencies.md). The schema editor's responsibility ends at the declaration surface: it ensures the declarations themselves are well-formed and self-consistent.

For a true / false input that is not Required, 'Set to null' is off and locked on the default, with the hint `off for a Boolean input`.

**REQ-3.1.2.1** Create custom Functions with input parameters

Both inputs and outputs carry a type and a default, which may be null (no default), except that an enum input's default is required (REQ-3.1.2.11), a true/false input's default is required (VMGR-113), and a secret input has none (REQ-3.1.2.10). The type list mirrors plugin parameter types: string, integer, float, boolean, array, map, table. The default is type-aware (the same value editors the Variable Manager uses for variables of that type).
:::

## Make an input required

::: basics
Tick 'Required' when the Function cannot work without a value. Each Function Block must then set the input, or the Test does not run.

::: details
'Required' decides what happens when a Function Block sets no value:

| 'Required' | In a Function Block | What the default value is for |
|---|---|---|
| Off, as in a new input | You can leave the field empty. | It counts when the field is not set. |
| On | You must set a value. Without one, the Block shows a red triangle, and the Test does not save or run. | It serves only when the Function runs on its own. |

When 'Required' is on, 'Set to null' is off and locked, with the hint `off while Required is set`.

An input with allowed values and a Boolean input start on their default in each new Function Block, also when they are required.

When you [run a Function on its own](03-how-a-function-runs.md#run-only-the-function), no Function Block gives it values. Each input then takes its Current value, which starts from the default. A required input with neither of them stops the run, and the run names the input.

::: design
**REQ-3.1.1.5**

For Inputs, the default value applies when the Function Block does not set a value AND the Required flag is off. When Required is checked, the Function Block must set a value; missing values block Test execution at composition time. A Required input may carry a default, which a Function Block never uses: it serves only when the Function runs on its own; a secret input carries none (REQ-3.1.2.10). For Outputs, the default value is the fallback returned to the Function Block if the Function's inner workflow does not write to the output before returning; null means no default, so an output nothing wrote returns null. An Output whose kind is Expression is evaluated at its first read or when the Function returns, once, and any write replaces it; it counts as written. For Variables, the default value is the variable's starting value at the Function's invocation (the same semantics as variables today).

The Required flag is rendered only in Input mode. Outputs and Variables have no mandatory-binding concept and the flag is not exposed in those modes. A new input is preset with the type's default (empty string, zero, false, empty collection). Set to null means a null default: a Function Block that sets nothing passes null (see REQ-3.1.3.24); it is off and locked on a Required or an enum input.

**REQ-3.1.2.10** Inputs with no default

A secret input has no default, because no one could read it back. A Required input may have a default or none: a Function Block never shows or uses it and must set the value, so the default serves only when the Function runs on its own (VMGR-113). In the input window, ticking Mark as secret disables the default field, ticks Set to null and locks it, and a tooltip on the field says why: "A secret input has no default: the Function Block gives the value." (VMGR-103). Ticking Required turns Set to null off and locks it ("off while Required is set"); a Required input with no default shows an empty field. A true/false input, Required or not, has no empty value, so, as for an enum input, its default is required (VMGR-113). A secret input that still holds a default from earlier loses it the next time the Function is saved. An output, secret or not, may carry a default. Running a Function on its own takes each input's Current value, which starts from the default, as [Use a Function in a Test](02-use-a-function.md) describes; a Required input with neither a default nor a Current value stops that run and is named.
:::

## Limit an input to a list of values

::: basics
Some inputs take only a few values, such as a log level. Tick 'Create enum' and list them. The Function Block then shows a list to pick from.

::: details
Use a list of allowed values for a fixed choice, such as a status code, a log level or a mode. It works for inputs of the type String, Integer or Float.

1. Tick 'Create enum (limit the Function Block to a fixed set of values)', the last checkbox of the window.
2. Fill in the list 'Allowed values', which shows right under it. Each value has the type of the input.
3. Pick the default value from the list.

Such an input is always required, never secret and never null. The window locks the other checkboxes and tells why:

| Checkbox | State | Hint |
|---|---|---|
| Required | On, while 'Create enum' is on | `locked on while enum is set` |
| Mark as secret | Off, while 'Create enum' is on | `off while enum is set` |
| Set to null | Off, while 'Create enum' is on | `off while enum is set` |
| Create enum | Off, while 'Mark as secret' is on | `off while secret is set` |

You cannot save the window while it shows one of these errors:

| Message | Cause |
|---|---|
| `Enum allowed values cannot be empty` | The list has no values. |
| `Allowed value at index 0 is empty` | A value in the list is empty text. Index 0 is the first value. |
| `Allowed value at index 2 (low) is already listed` | The list has the same value twice, read as the type of the input. |
| `Default value is required` | You picked no default yet. |

A value that does not fit the type is an error too. An error about a value in the list names the first wrong one. WAVE refuses an empty or a repeated value also when you save the Function or the Test, and in a [recipe](../13-ai-assistants/02-recipes.md).

The Current value is one of the allowed values too. When you pick a default and the Current value is null or not in the list, the Current value changes to the default. When you turn an input that is null into an enum, 'Set to null' goes off. You cannot save the window until both values are set.

**In the Function Block**, the field is a list to pick from, and it holds the default from the start. With `{x}` beside it, you can use a variable or an expression instead.

- WAVE checks a picked value when you save the Block.
- WAVE checks a variable or an expression when the Function Block runs. A value that is not in the list, or null, fails the Function Block. The error names the input.

::: design
**REQ-3.1.2.11** Enum input parameters

Some inputs are best modeled as a fixed choice from a small set of values (a status code, a log level, a mode flag). The schema editor expresses this as an enum on an Input parameter of a Function - the enum constraint is part of the Function Block's contract (the Function Block sets one of the allowed values). Output parameters and local Variables never carry an enum: an Output is a value the Function produces and is constrained by its declared type alone; a Variable lives entirely inside the Function and has no contract with a Function Block to enumerate against. An enum input's Type is the value's type - String, Integer or Float; other base types do not enum-ify cleanly, and there is no Array enum and no separate value type (VMGR-112). "Create enum (limit the Function Block to a fixed set of values)" is the last checkbox of the input window, after Required, Mark as secret and Set to null, and is never shown in Output or Variable mode. When it is checked, an Allowed values list of the input's Type appears right under it, with no per-item type column; Required is locked on ("locked on while enum is set"), and Mark as secret and Set to null are off and locked ("off while enum is set"). While Mark as secret is ticked, Create enum is off and locked ("off while secret is set") (VMGR-104). An enum input is always Required, never secret and never null. Its default is required and picked from the allowed values: until it is set the select is empty, outlined in red with "Default value is required" under it, and Save stays disabled. While the allowed values list is empty it says so in red right away ("Enum allowed values cannot be empty"); a list that holds an empty text or the same value twice names the first one ("Allowed value at index 0 is empty", "Allowed value at index 2 (low) is already listed"), so every field that blocks Save shows why. The save check refuses an empty allowed value and a repeated one (a value equal to an earlier one once both are read as the input's type), at Function save, at Test save and in recipes. Turning an input whose value is null into an enum unticks Set to null and keeps Save disabled until the default and the Current value are set; setting the default also sets the Current value to it when the Current value is null or not an allowed value; the Current value is one allowed value. Save validates that every allowed value satisfies the Type; mismatches surface inline with Save disabled.

On a Function Block, an enum input is the choice list a block setting with fixed choices uses, listing the allowed values and holding the default from the moment the Block is created, with {x} beside it (FNCFG-6, FIELD-8). A picked value is stored as a value of the input's Type and checked against the allowed values when the block is saved; a variable or expression set instead is checked when the run starts, and a value outside the list, or a null, fails the Function Block and names the input.
:::

## How an output gets its value

::: basics
A Block inside the Function writes the output. If no Block does, the Function gives back the default value.

::: details
Any Block in the Function that produces a value can write an output: a plugin through its own outputs, an expression, or a [Variable Setter](../../blocks/02-controls/11-variable-setter.md). When the Function returns, WAVE passes the value of each output to the variable that you picked in the Function Block. An output that no Block wrote returns its default, or null when it has none.

The kind of the output says what its default is:

| Kind | What the output holds when no Block writes it |
|---|---|
| Literal | A fixed value. |
| [Expression](../06-variables/07-expressions.md) | The result of the expression. |
| [Template](../06-variables/08-templates.md), for text only | The text, with the result of each `{{ }}` piece in it. |

WAVE evaluates an Expression or a Template once: when a Block first reads the output, or when the Function returns, whichever comes first. The output keeps that result. When a Block writes the output, the written value replaces it.

The Function Block fails, and the error names the output, in these two cases:

- An Expression or a Template cannot be evaluated when the Function returns.
- A `{{ }}` piece of a Template gives null.

When you save the Function, WAVE checks each name that an Expression or a Template reads. It refuses a name that the Function does not have, and an output that reads itself.

::: design
**REQ-3.1.2.1**

Declared outputs appear as named variables in the Function's inner scope. The Function's inner workflow assigns values to outputs from any Block that produces a value (a plugin output binding, an expression, a variable-set step) by writing to the output's name. On return, the Function's runtime reads each declared output and propagates its value to the flow the Function Block sits in per the Function Block's output binding configuration.

**REQ-3.1.2.8** Function output kind

An output offers the same kind choice as a variable: Literal, Expression, and Template for text; an input's declared default is always literal. An Expression or Template output acts like a Function-local expression or template variable: it is evaluated at its first read or when the Function returns, whichever comes first, evaluated once and kept, and any write by a block replaces it. It counts as written for the run-log warning (REQ-3.1.2.7). An Expression or Template output whose evaluation fails when the Function returns, or a Template output with a `{{ }}` piece whose result is null, fails the Function Block and names the output. Saving a Function checks every name an Expression or Template output reads against the Function's scope and refuses an output that reads itself.
:::

## Keep a value secret

::: basics
Tick 'Mark as secret' for a password or a token. WAVE then hides its value inside the Function. The variable that takes a secret output is secret too, unless you untick its box.

::: details
'Mark as secret' does different things for an input and for an output.

**A secret input** is masked inside the Function from the moment it arrives, wherever WAVE [masks secrets](../07-secrets/index.md):

- It does not matter whether the Function Block passes a fixed value, a plain variable or a secret variable.
- The variable that you pass does not change. A plain variable stays plain outside the Function.
- The Function Block shows the input as a secret field, with a pencil, dots, a lock and a button for an expression. WAVE seals a fixed value that you type there.
- It has no default, because nobody could read it back. The window disables the default field, and it ticks 'Set to null' and locks it. The tooltip of the default field says `A secret input has no default: the Function Block gives the value.`
- If the input still holds a default from before, WAVE removes it the next time you save the Function.

**A secret output** starts with its 'Secret' box ticked in the outputs of the Function Block. Untick the box to keep the value plain. While it is ticked:

- A new variable that you type in the row is created secret.
- An existing plain variable becomes secret when you save the Block, and it stays secret. WAVE first shows a warning that names the variable.

A secret output can have a default. WAVE seals it, and masks it in the editor, in the run log, in exports and in what an AI assistant reads over MCP.

::: design
**REQ-3.1.2.9** Secret input and output parameters

Mark as secret on an input makes it act exactly as a block's secret field (SECUI-10). Whatever the Function Block passes in - a literal, a plain variable or a secret variable - is masked inside the Function from the moment it arrives, on every channel that masks a secret (REQ-4.5.3), and a literal typed into the Function Block is sealed at rest as a credential field's literal is. The variable the Function Block passes is never changed: a plain variable stays plain in the flow the Block sits in. A secret input has no default (REQ-3.1.2.10).

Mark as secret on an output makes the Function Block's outputs table seed that output's Secret box ticked (SECUI-11); the author may untick it and keep the value plain. While it is ticked, a new variable typed into the row is created secret, and an existing plain variable picked there becomes secret when the block is saved, after a warning that names it (REQ-4.5.20), and stays secret as any output-bound secret does (SECUI-4). A secret output may carry a default: it is sealed at rest and masked in the editor, the run log, MCP reads and exports.
:::

## Use inputs and outputs in the Function

::: basics
Inside the Function, use an input or an output by its name, like a variable. Blocks cannot change an input.

::: details
Write the name alone, with nothing before it: `user_id`, not `input.user_id`. [Variables inside a Function](03-how-a-function-runs.md#variables-inside-a-function) tells which names the Blocks can use, and which ones they can change.

Badges tell the names apart, in the Variable Manager and in the suggestions:

| Badge | On | Meaning |
|---|---|---|
| `IN` | A name under 'INPUTS' | An input of the Function |
| `OUT` | A name under 'OUTPUTS' | An output of the Function |
| `OUT` | A name under 'VARIABLES' | A variable that a Block writes its output to |
| `Unused` | Any name in the Variable Manager | Nothing in the Function refers to it |

When the Function runs, the Console also shows a warning for each input that no Block uses and each output that no Block writes. The warning never stops you from saving, running or publishing. See [Checks and dependencies](06-checks-and-dependencies.md#inputs-and-outputs-that-nothing-uses).

::: design
**REQ-3.1.2.1**

Declared inputs appear as read-only named variables in the Function's inner scope. Inside the Function, expressions and plugin parameters reference inputs by name without any prefix (e.g. `user_id`, not `input.user_id`); the runtime resolves the name against the declared schema and recognizes it as an input. Outside the Function (in the flow the Function Block sits in), the Function Block sets each input as one of its fields, in the same Block window a plugin uses. This separation keeps the Function self-contained: the inner workflow operates on each input by its declared name regardless of how the flow the Block sits in produced the value.

When the active canvas is inside a Function, the Variable Manager re-scopes so that only the Function's own variables are visible: declared inputs (under Parameters > Inputs, with an IN badge), declared outputs (under Parameters > Outputs, with an OUT badge), and Function-local variables (under Variables, with no direction badge). External scopes - system, regression, suite, test - are hidden, both from the panel and from expression autocomplete in any field rendered inside the Function. The autocomplete suggests bare names (no `input.` or `output.` prefix); the IN / OUT badge in the suggestion list identifies each name's role. This enforces the variable-isolation contract described in [How a Function runs](03-how-a-function-runs.md) at the authoring surface, matching what the runtime enforces at execution time.

Outside a Function (at the Test level or in any other workbench context), the Variable Manager renders its standard layout: a flat list of variables with the existing chrome, no Parameters group, and the existing Add affordance.

The Variable Manager's existing OUT badge - which marks variables that are output-bound by a plugin or control in the workflow - is reused for declared output parameters inside the Function. The two uses never overlap visually because declared outputs live under Parameters > Outputs and plugin-output-bound variables live under Variables; the section header disambiguates the OUT badge's meaning in each location.
:::

## Change or delete an input or an output

::: basics
Edit an input or output in the Variable Manager. If a value that you set in a Function Block no longer fits, WAVE empties that field.

::: details
When you edit a row in the Variable Manager, the window from [adding it](#add-an-input-or-an-output) opens again, filled with what you declared. A switch next to the value picks what you edit: the default or the Current value. For an input, the switch says 'Default' or 'Current'. For an output, it says 'Initial' or 'Current'. You can change all other fields with either one, the name too.

When you delete an input or an output, its row goes away. Each Block in the Function that still uses the name then shows an issue.

A change to the inputs of a Local Function reaches every Function Block of it:

| What happens to the input | What the Function Block does |
|---|---|
| Its type or its allowed values change, and a fixed value no longer fits | WAVE removes the value, and the field is empty. A required field then shows an error. |
| Its type or its allowed values change, and a fixed value still fits | The value stays. |
| It changes, and the field holds an expression | The expression stays as you wrote it. WAVE checks it when the Function Block runs. |
| It gets a new name | The value moves to the new name. |
| It is new, with allowed values or of the type Boolean | The field starts on the default. |
| It is new, of any other sort | The field starts not set. |

A Function Block with an empty required field shows a red triangle. You cannot save the Test until you set the field.

A Shared Function changes only through a [new version](04-publish-and-versions.md). When you switch a Function Block to another version, the same rules apply.

::: design
**REQ-3.1.1.5**

Editing an existing parameter is the same window pre-populated with the row's current values, Required, Description and enum included. Its value switch picks the Default or the Current value, and every other field stays editable in both, the name included (VMGR-108). Deleting a parameter removes the row and severs any reference the inner workflow had to its namespace; expressions that reference the deleted name surface as validation issues on the affected Blocks.

For an output, the switch calls the default 'Initial'.
:::

::: design
## Design decisions

### Declare inputs and outputs

| ID | Decision |
|----|----------|
| FN-VMGR-1 | Var Manager inside a local Function hosts a PARAMETERS group (above) and the existing VARIABLES group (below). Outside a Function the Var Manager has no PARAMETERS group. |
| FN-VMGR-2 | PARAMETERS group is split by `INPUTS` / `OUTPUTS` sub-separator headers. Both sub-sections are part of the same collapsible parent. |
| FN-VMGR-3 | IN badge (green) marks declared input parameters. OUT badge (indigo) marks declared output parameters. The OUT badge is the same shape and color the Var Manager already uses for plugin-output-bound variables; the section header (`PARAMETERS → OUTPUTS` vs `VARIABLES`) disambiguates the two meanings. |
| FN-VMGR-4 | "+ Add" becomes "+ Add ▾" when inside a Function. The dropdown is Input parameter (→ glyph) / Output parameter (← glyph) / divider / Variable (x glyph). Outside a Function the button reverts to the single-action "+ Add" form. |
| FN-VMGR-5 | Inside a Function the Variable Manager hides all external scopes (system / regression / suite / test); only PARAMETERS and VARIABLES are visible. Expression autocomplete is gated the same way. |
| FN-PARAM-1 | Parameter creation reuses the existing Create Variable component (same source files; no separate parameter-editor component). A `mode` prop ('variable' \| 'input' \| 'output') drives per-mode customizations. There is no parallel codebase to maintain. |
| FN-PARAM-2 | Modal title varies by mode. |
| FN-PARAM-3 | A Required flag is rendered in Input mode only. When checked: the Function Block must set a value; Test execution blocks if no value is set, and a default, if any, applies only when the Function runs on its own (VMGR-113). When unchecked (default): the Function Block may leave it unset; the default applies. Output mode and Variable mode never render the Required flag. |
| FN-PARAM-4 | Duplicate-name validation: inputs, outputs, and locals share a single per-Function namespace, so duplicate names are rejected regardless of category (two Inputs named `x`, two Outputs named `x`, an Input + Output sharing a name, or an Input + local sharing a name all surface as inline errors with Save disabled). |
| FN-VAR-1 | Inside a Function, variables are referenced by bare name (no `input.` or `output.` prefix). The IN / OUT row badges in the Variable Manager and the matching badges in expression autocomplete identify each name's role; the runtime resolves direction via the declared schema. Local variables at the Test level work the same way - one name, no prefix. |

### Function Blocks and their values

| ID | Decision |
|----|----------|
| FNCFG-1 | INPUT and OUTPUT parameter tables share one column template (both reserve the info column) so the two sections align |
| FNCFG-2 | The `(i)` info icon shows on inputs AND outputs that carry a Description; hover/focus -> tooltip |
| FNCFG-3 | The param-create dialog has an optional Description field that feeds the `(i)` |
| FNCFG-4 | Declared params render in the config modal for shared edit-mode and published instances (resolved/draft I/O, not only localDefinition) |
| FNCFG-5 | An input no block in the Function uses and an output no block writes produce a WARN in the run console log only, once per run of a Function Block when it starts, naming the parameter and the Function, with the Function Block as the entry's source, for Local and Published Functions alike, whatever the Function Block sets and whether or not the parameter has a default. Nothing but the `Unused` badge of the Variable Manager (VMGR-105) marks them in the Function editor and nothing blocks save, run or publish. A muted block counts as neither a use nor a write; a Variable Setter row that targets an output writes it; an expression output counts as written |
| FNCFG-6 | Function Block window: an enum input is a choice list of its allowed values, like any Block's choice list, with its required star and {x} beside it, and it holds the Function's default from the moment the Block is created (FIELD-8). A pick stores a value typed by the input's Type (VMGR-112); a picked value is checked on Save, a variable or expression when the run starts. |
| FNCFG-7 | Function Block window: a secret input is drawn as a block's secret field (pencil, masked dots, lock, expression button); an output declared secret seeds its outputs-table row with Secret ticked, which the author may untick. |
| FNCFG-8 | Running a Function alone uses each input's Current value as the run starts: a Current value the author set before the run is used, also right after Reset; a Required input with no value stops the run before the first block and names it |
| FNCFG-9 | When a Local Function's inputs change in a way that breaks a Function Block's stored value - an input retyped, or its allowed values no longer holding the value the Block picked - WAVE drops that value from every Function Block of the Function and leaves the field empty with the required error, never switching it to another value. A literal is dropped exactly when it no longer fits the input's type or allowed values; a literal that still fits stays. An expression is kept as written and is judged only when the run starts, with no extra check. A new choice-list or true / false input starts on its default on every Function Block, written at that moment; a new free-entry input starts not set. Any Required field left empty shows the Block's alert icon, the same as an unset Required input, so the Test save refuses it until it is set. A rename carries the value to the new name. A Published Function changes only by a new version; switching a Block to another version applies the same rule. |
:::
