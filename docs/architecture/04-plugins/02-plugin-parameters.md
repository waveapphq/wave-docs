# Plugin parameters

::: basics
A parameter is one setting of a plugin, such as a time limit or a script. The plugin lists its parameters, and WAVE builds the window of the Block from this list.

::: details
A parameter is one setting of a plugin. Each plugin declares its parameters, and WAVE uses this list to build the window of the Block and to check the values.

The declarations cover only the type of a value and a few rules. Any other check is part of your Test, where you can see it and change it.

::: design
**REQ-3.4.2.2** Plugin parameter definition

Plugins declare structured parameter schemas that define their input interface, enabling GUI form generation and basic type checking. WAVE keeps parameter definitions simple while users build custom validation logic visually in their workflows.
:::

## What a parameter declares

::: basics
Each parameter has a name, a type and a description. It can have a default, which the run uses when you set nothing.

::: details
| Part | What it says |
|---|---|
| Identifier | The name of the parameter inside the plugin. No other parameter of the plugin has it. |
| Display name | The name that the window of the Block shows. |
| Type | The kind of value, as [Types](#types) lists. |
| Required or optional | Whether the parameter must have a value. |
| Default | The value of an optional parameter that you do not set. |
| Minimum and maximum | Optional limits for a number. |
| Description | What the parameter is for, and which limits its value has. |

A field that you type into shows its default in gray while you have not set it. The Block stores nothing for it, and the run fills in the default of that moment.

A parameter that holds a secret never has a default.

::: design
**REQ-3.4.2.2**

**Schema-Driven Parameter Declaration**: Each plugin declares its parameters through minimal schemas specifying: parameter identifier (unique within the plugin), display name for GUI presentation, data type (string, integer, float, boolean, array, map, table), whether the parameter is required or optional, default values for optional parameters, an optional minimum and maximum for a number, and human-readable descriptions explaining the parameter's purpose and any constraints. A default is never written into a Block: a free-entry field the user has not set shows its default in gray and stores nothing, and the run fills it from the default current at run time (FIELD-2). Descriptions serve as documentation for users who then implement their own validation logic using Assert blocks or scripts. A parameter that carries a secret never declares a default (SECUI-13).
:::

## Types

::: basics
The type says what a value can be, such as text, a number or an array. WAVE refuses a value of another type.

::: details
WAVE checks that each value has the type that its parameter declares:

| Type | Value |
|---|---|
| String | Text |
| Integer | A whole number. A decimal number is refused. |
| Float | A decimal number. Any number is accepted. |
| Boolean | True or false |
| Array | A list of values in order |
| Map | Pairs of a key and a value |
| Table | Rows and columns, for test data |

Null is not a type of its own: it can be a value of every type. Each field declares two things about null:

- whether the whole value can be null in a run. Only then does the field show the null icon.
- whether a `{{ }}` piece that gives null prints `null`

An entry of an array or a map, or a row of a table, can be null too. The Block gets it as it is, and decides what it means. [Null](../../guide/06-variables/09-null.md) has the rules.

A field can also accept a value of any type. WAVE does not check the type there. Only the message of the [Log](../../blocks/06-system/04-log.md) Block does this. When an expression there gives another type, the Log prints the value as text.

::: design
**REQ-3.4.2.2**

**Type System Support**: The parameter system supports both simple and complex data types. Simple types include strings (text values), integers (whole numbers), floats (decimal numbers), and booleans (true/false flags). Complex types include arrays (ordered lists), maps (key-value structures), and tables (two-dimensional matrices for test data). Null is a value of every type, not a data type of its own. A field declares two things about null in its block's definition: whether its whole value accepts null at run time, which also decides whether its value field offers the null icon - only a field that accepts a whole null offers it, never one that refuses one (FIELD-5) - and whether a null `{{ }}` piece prints `null`; each entry or row of a list or map reaches the block as given, null included, and the block decides what a null entry means (FIELD-13); the rules they feed are in Null Values (see REQ-3.1.3.21 and REQ-3.1.3.22). A field may also declare that it accepts a value of any type, which only the Log message does: an expression giving a whole value of another type is not refused, and the field prints it in WAVE's print form (see REQ-3.1.3.23). WAVE validates that values match the declared type, except in a field that accepts any type (integer parameters reject decimals, float parameters accept any numeric value). Beyond the declared type and the declared rules below, validation is the user's responsibility.
:::

## Lists of allowed values

::: basics
Some parameters let you pick from a fixed list. The Block starts with the default of the list.

::: details
A parameter with a list of allowed values shows as a dropdown. It always has a default, and a new Block holds that value from the start.

You can switch the dropdown to an expression, unless the choice is a [fixed one](#expressions-and-templates). In the run, WAVE checks the result and refuses a value that is not in the list.

::: design
**REQ-3.4.2.2**

**Enumerated Values**: Parameters may declare enumerated values for strict selection. When a parameter specifies enum values, the GUI renders a dropdown as the default input widget. Every enumerated parameter declares a default, and a new Block holds that value from the moment it is created (FIELD-8). Enum parameters support the expression toggle, allowing switching from the dropdown to a Python expression input. At runtime, the resolved value is validated against the allowed enum list, rejecting values not in the list. The info icon displays allowed values as documentation for the user.
:::

## Other rules for a value

::: basics
A few parameters have one more rule. For example, 'Minimum replies' of the Ping Block cannot be higher than its 'Count'.

::: details
| Rule | What it means |
|---|---|
| Ordered list | The parameter is an array that shows as rows. Each row is a value or an expression, and the rows keep their order. |
| Names of keys | The keys of a map follow a pattern, and cannot start with certain prefixes. Each rule has its own message, the same in the window and in the run. |
| At least one | One or more parameters of a group must have a value. The rule can depend on a condition. The group has one message, the same in the window and in the run. |
| Extra outputs | The entries of an array, or the keys of a map, become outputs of the Block. |
| Limit from another setting | A number cannot be higher than the value of another setting of the same Block. |

**Extra outputs** work like every other output: they have a type, you bind them to a variable, and you can mark them as secret. A recipe can capture them too. A plugin can offer them only while a condition holds. These Blocks have extra outputs:

- **Shell Script and Python**: Each variable that you export is an output. The names of the variables follow rules, and a save checks them with the same messages as the run.
- **JSON and XML**: While 'Output Mode' is Individual, each query is an output with the result type of the query. The type is String when you set none, or when the path of the query is an expression. While the mode is Combined, the Block has the output 'Results' instead. When a recipe gives 'Output Mode' as an expression, the queries give no outputs.

**The limit from another setting** holds for 'Minimum replies' of the Ping Block, which cannot be higher than 'Count'. WAVE checks this limit only while the setting is in use, and only when both values are plain values, not expressions. A setting that you left empty counts as its default. When the other setting has an error of its own, you see only that error.

WAVE makes the same check when you save a Test or a Function, on the canvas or from a recipe. It refuses the save with this message and this fix:

- `Setting 'min_replies' of block 'ping' must be at most the value of setting 'count' ({count}), got {value}`
- `Provide a value of at most {count}`

::: design
**REQ-3.4.2.2**

**Rules beyond type**: A parameter can also declare that it is an ordered list of rows, each row a value or an expression, kept in row order; that a map's keys follow a name pattern and may not start with given prefixes, each rule with its own message; that it belongs to a group of which at least one must hold a value, optionally only while a condition holds, with one message for the group; that its entries name extra outputs of the block, which are bound, typed and marked secret like any output, and which recipe validation accepts as capture targets; and that a number may not exceed the value of another setting of the same block. Extra outputs come from a list's entries or a map's keys, and a parameter may declare them only while a condition holds, in the same form as conditional visibility. The Shell Script and Python blocks declare their variable exports this way; the JSON Parser and XML Parser declare their queries this way while Output Mode is Individual, each query name an output typed by the query's result type, or a string when that type is not set or the query path is an expression, and their results output is shown only while Output Mode is Combined. A parser whose Output Mode is an expression declares no query output. The ceiling at another setting is checked only while the setting is in effect and only when both values are literals; a setting left unset counts as its default, and when the other setting fails its own checks only that setting's finding shows. Ping declares it for Minimum replies, capped at Count. The ordered list, the key name pattern and prefixes, and the at-least-one group are declared in the configuration sheet's descriptor; the backend descriptor carries the extra-outputs marker, its condition, the ceiling at another setting and the variable name rules of the Shell Script and Python blocks, which the save checks with the run's messages, and the block's own validation enforces the key and at-least-one rules with the same messages the configuration sheet shows. The Test save and the Function save, the canvas Save and every recipe tool among them, run the same field check, so a Minimum replies above Count is refused before it is stored with `Setting 'min_replies' of block 'ping' must be at most the value of setting 'count' ({count}), got {value}` and the fix `Provide a value of at most {count}`.
:::

## Show, hide and group parameters

::: basics
The window shows a parameter only when you need it. Parameters that belong together are in a group that you can open and close.

::: details
A parameter can depend on another one. It then shows only while the other parameter has a certain value, which keeps the window short.

A plugin with many parameters puts them in groups. A group has a name and a description, and you can collapse and expand it.

::: design
**REQ-3.4.2.2**

**Conditional Parameters**: The schema system supports conditional parameter visibility where certain parameters only appear when related parameters have specific values. This UI optimization keeps forms simple without hiding validation logic.

**Parameter Groups and Organization**: For plugins with many parameters, the schema supports logical grouping organizing related parameters together. Groups have display names and descriptions providing structure to parameter forms. Parameters within groups can be collapsed/expanded in the GUI.
:::

## How WAVE builds the window

::: basics
The type of a parameter decides the field that you see in the window. So the windows of all Blocks work in the same way.

::: details
No plugin has a window of its own design. WAVE makes one row for each parameter, and the type of the parameter decides the field. [The Block window](../../guide/05-workbench/05-block-window.md) shows the field of each type.

The types are the same as those of variables and connection profiles, and so is the editor for a complex value, such as a map. A required parameter is marked, and you cannot save while it is empty.

The web app keeps three lists about its plugins:

| List | What it holds | Where you see it |
|---|---|---|
| Plugins | The ID, name, category, icon and color | In the Tools Palette and on the canvas |
| Parameters | The parameters, with their types, defaults and checks | In the fields of the window |
| Versions and documentation | The history of the versions, the changelog and the documentation | In the list of versions, the changelog and the documentation of the Block |

::: design
**REQ-3.4.1.4** HTTP/HTTPS client operations

Plugin configuration follows a schema-driven pattern. Each plugin defines a parameter schema in the frontend registry, and the element configuration modal ([The Block window](../../guide/05-workbench/05-block-window.md), REQ-3.1.1.5) renders the appropriate input controls automatically. No plugin-specific UI components are needed - the generic parameter table handles all parameter types using WAVE's established type system.

**Plugin Configuration Architecture**: Plugin configuration uses three coordinated registries:

| Registry | Content | Purpose |
|----------|---------|---------|
| Plugin definitions | ID, name, category, icon, color | Palette rendering and node display |
| Parameter schemas | Parameter list with types, defaults, validation | Config modal form generation |
| Plugin metadata | Version history, changelog, documentation | Version selector and info dialogs |

**Schema-to-Form Mapping**: The parameter schema drives the config modal form. Each parameter's type determines which input control renders (see [The Block window](../../guide/05-workbench/05-block-window.md) for the complete type-to-component mapping). Parameter types align with WAVE's canonical type system used in the variable manager and profile schemas - including complex types like `map` that render as a one-line value field whose expand button opens the same "Edit value" sheet used throughout the application. Required parameters display validation indicators and prevent saving when empty. A default shows in gray while a field is not set and is filled in by the run; a dropdown or checkbox holds it from creation.
:::

## Expressions and templates

::: basics
Instead of a fixed value, you can give an expression that WAVE works out in the run. In a text, you can put expressions between other words.

::: details
A value has one of three kinds. A parameter has one kind at a time:

| Kind | What you write | What the Block gets |
|---|---|---|
| Literal | The value itself | The value as you wrote it |
| Expression | One Python expression | The result of the expression |
| Template | Text with `{{ expression }}` markers | The text, with each marker replaced by its result |

The `{x}` button of a field switches between a literal and an expression. A template is for a string only, on one line or on several, and you pick 'Template' in the full editor of a text. [Values in a Block](../../guide/05-workbench/06-values-in-a-block.md) shows where. A template works the same in a parameter and in a variable.

Some parameters take no expression, because WAVE only stores the value or because the choice is fixed. Examples are 'Wait Mode', 'Join Mode' and 'Fail Current Scope' of a control. A path of a Try / Catch and the scope and status of a Halt take none either.

An expression can use variables and the safe built-in functions of Python. The expression editor colors the expression and suggests variables and functions. WAVE checks the syntax while you build the Test. In the run, it checks the type of the result, and a wrong type fails as an expression type error.

A number can come from any expression that gives the right type. An Integer parameter refuses a decimal result, and a Float parameter accepts any number:

| Expression | What it does |
|---|---|
| `delay_ms` | Reads a variable. |
| `base * 2` | Calculates. |
| `int(config_value)` | Converts to an integer. |

[Expressions](../../guide/06-variables/07-expressions.md) and [Templates](../../guide/06-variables/08-templates.md) tell more.

::: design
**REQ-3.4.2.2**

**Expression Mode**: Every parameter WAVE evaluates at run can be put in expression mode, and a parameter may declare that it never takes one - a value WAVE only stores, or a choice a Block declares fixed, such as a control's mode, join or failure scope, a Try/Catch path, or Halt's scope and status. In expression mode the parameter value is a pure Python expression evaluated at runtime with safe builtins. The configuration window offers the {x} toggle on every such field (FIELD-1), switching between literal input and expression mode. In expression mode, the editor provides syntax highlighting for the full expression and autocomplete for available variables and functions. At design time, the system validates expression syntax via AST parsing. At execution time, the expression is evaluated and the result type is checked against the declared parameter type - a mismatch fails as an expression type error.

**Numeric Expression Rules**: Numeric parameters in expression mode accept any Python expression that evaluates to the correct numeric type. Examples: `delay_ms` (variable reference), `base * 2` (arithmetic), `int(config_value)` (type conversion). The resolved value must match the declared type: `integer` parameters reject float results, while `float` parameters accept any valid numeric value.

**Template Mode**: String parameters support a template kind alongside literal and expression modes. A template parameter holds a string containing `{{ expression }}` markers that are rendered at execution time using the same safe expression evaluator as expression parameters, with each marker replaced inline by its evaluated result. The template kind is symmetric with the variable template kind, so a `{{ }}` value behaves identically whether it lives in a variable or a parameter. Single-line and multiline string parameters both support all three kinds; the kinds are mutually exclusive for a given parameter, and the GUI surfaces the choice through the value editor (literal or template) together with the expression toggle.
:::

## Spaces around a value

::: basics
A space or a new line before or after an address or a file path does no harm. WAVE removes it before the Block runs.

::: details
WAVE removes spaces and new lines at the start and the end of a value, when the plugin asks for this. It does so after it works out expressions and templates, so the source of the value does not matter.

| Values | Spaces at the start and the end |
|---|---|
| Short values with a strict form: a URL, a file path, a hostname, a file mode, an encoding, a choice from a list | Removed |
| Free text: the body of a request or a response, the content of a file, a script or code, JSON, XML or a query, a log message, a certificate | Kept |

When a plugin does not ask for it, WAVE keeps the value as you gave it.

::: design
**REQ-3.4.2.2**

**Input Trimming**: A parameter that holds a strictly-formatted single-line value declares a trim flag. For a flagged parameter the system strips leading and trailing whitespace from the resolved value before the plugin receives it. Trimming is applied after resolution, so it normalizes literal, expression, and template results uniformly: an accidental newline or stray space, whether typed into the value editor or produced by an expression, cannot reach the plugin and break a URL, file path, hostname, file mode, encoding, or enumerated selection. Free-form and multiline payloads are never trimmed, because leading or trailing whitespace can be significant there: request and response bodies, file content, scripts and code, structured document content (JSON, XML, and query bodies), log messages, and certificates preserve their value verbatim. Trimming is opt-in per parameter; the default preserves the value exactly as provided.
:::

## From the window to the plugin

::: basics
WAVE saves your values with the Test. In a run, it works out your expressions first, so the plugin gets finished values.

::: details
A value takes this way from the window to the plugin:

1. You enter a literal or an expression in the window.
2. The Block on the canvas keeps the value, and a mark on each parameter that holds an expression.
3. A save stores both with the Test.
4. In the run, WAVE works out the expressions and checks the types of the results.
5. The plugin checks the values.
6. The plugin runs with them.

WAVE converts no units on this way. A time limit in seconds in the window is in seconds for the plugin too.

::: design
**REQ-3.4.1.4**

**Plugin Parameter Flow**: Configuration values flow from the frontend config modal to backend plugin execution. The frontend stores parameter values and an `expressionFields` array in the workflow node's configuration state. During execution, the backend extracts these values, evaluates expression-flagged parameters as Python expressions with safe builtins, validates result types against declared parameter types, and passes the resolved values to the plugin's execute method.

| Stage | Location | Action |
|-------|----------|--------|
| Configuration | Config modal | User enters parameter values (literal or expression) |
| Persistence | Workflow store | Values and expressionFields stored in node config state |
| Save | Test API | Config serialized with workflow structure |
| Execution | Backend service | Expression parameters evaluated, result types validated |
| Validation | Plugin validate method | Type checking and constraint verification |
| Execution | Plugin execute method | Receives resolved, validated parameters |

**Unit Alignment**: Parameter units in the frontend schema must match backend expectations exactly. There is no conversion layer between the config modal and backend plugin execution - values pass through as-is. For example, timeout values are specified in seconds (matching the backend), not milliseconds.
:::

## Your own checks

::: basics
For any other rule, put a check in your Test, such as an Assert at its start.

::: details
WAVE checks the type, the list of allowed values, the limits of a number and the [other rules](#other-rules-for-a-value). It checks nothing more. The description of a parameter tells you its other limits.

To check those limits, put Blocks at the start of your Test: an [Assert](../../blocks/02-controls/04-assert.md), an [If / Else](../../blocks/02-controls/02-if-else.md) or a script Block. The check is then part of the Test, so you can see it and change it.

::: design
**REQ-3.4.2.2**

**Validation Philosophy**: Beyond the declared type, the enumerated values, a number's minimum and maximum, a number's ceiling at another setting's value, and the rules beyond type described above, WAVE avoids further validation schemas. Users document other constraints in parameter descriptions and build explicit validation at workflow start using Assert blocks, If/Else conditionals, or script blocks, which keeps that logic visible, editable and flexible.
:::
