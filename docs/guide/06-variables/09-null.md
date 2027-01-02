# Null

::: basics
Null means 'no value'. It is not the same as empty text, zero or an empty array.

A variable of any type can hold null. For example, a query gives null for a cell with nothing in it.

::: details
Null is WAVE's one value for 'nothing'. Every type can hold it: String, Integer, Float, Boolean, Array, Map and Table. A variable that holds null keeps its type.

Null is different from empty text, from zero, and from an empty array, map or table.

There is no separate 'not set' state. A variable that a Test, a Function or a recipe declares with no value holds null.

An array item, a map value and a table cell can be null too. Null fits every type of item and column.

::: design
**REQ-3.1.3.6** Return values from plugins

Null is WAVE's one value for "nothing". This page holds the whole null design; the variable, Function, block and Web UI pages link here instead of repeating it.

**REQ-3.1.3.20** Null is the only empty value

**One value for nothing**: Every variable always holds a value. Null is a value of every type - string, integer, float, boolean, array, map and table - distinct from empty text, an empty collection and zero, and a variable holding null keeps its declared type. There is no separate "not set" state: a variable declared with no value, in a test, a Function or a recipe, holds null.

**Null inside collections**: A null array item, map value or table cell stays null and fits any declared element or column type (REQ-3.1.3.19).
:::

## Where null comes from

::: basics
A variable that WAVE creates for you holds null until a Block writes to it. A variable that you add yourself starts with a value of its type, such as empty text or zero.

::: details
**A value that you create** starts with the default of its type: empty text, zero, `false`, or an empty array, map or table. This is true for variables, and for the inputs and outputs of a Function.

**A variable that WAVE creates** starts as null. It takes its type from what created it, and holds null until something writes it. WAVE creates these:

- A variable that you name for the output of a Block, when it does not exist yet. See [Block outputs](10-block-outputs.md).
- A new name in a row of a [Variable Setter](../../blocks/02-controls/11-variable-setter.md). WAVE declares it with the type of the row when you save the Block.
- The item and the index of a [loop](../../blocks/02-controls/05-loops.md).
- A name that a [recipe](../13-ai-assistants/02-recipes.md) stores an output in, when nothing declares that name.
- A missing variable that WAVE adds when it fixes a Test.

**A Block** can write null into a variable too. The null stays null, whatever the type of the variable. These all become WAVE's null, and null becomes each of them on the way back:

- `None` that a [Python](../../blocks/06-system/02-python.md) Block exports.
- NULL in the result of a query, or in the out values of a procedure.
- `null` in JSON that a Block reads.
- `null` in a recipe or from an MCP client, for a value of any type.

::: design
**REQ-3.1.3.20**

**Where a value starts**: A value created by hand starts at the type's default (empty string, zero, false, empty collection): the one window for a variable, a Function local variable, a Function input and a Function output, in Add, and the suite, regression and system variable editors all preset it; in that window the author can set it to null instead, in Add and in Edit (REQ-3.1.3.24). A variable WAVE creates starts as null: an output bound to a name that is not a variable yet, a new Variable Setter target (declared when the block is saved, with the row's type), a loop's item and index, a recipe capture into an undeclared name, and a variable the test fix action declares. Each takes its type from what created it and holds null until something writes it.

**REQ-3.1.3.23** One null across languages

**One null**: Python's `None`, SQL's NULL and JSON's `null` all become WAVE's null, and WAVE's null becomes each of them on the way back. A null a block writes into a variable stays null whatever the variable's type, and the variable keeps its type: a Python export of `None`, a NULL in a query result or in a procedure's out values, a JSON `null` a parser reads, and a `null` in a recipe or from an MCP client, where it is valid for every type. In an expression null is written `None`, as Python writes it.
:::

### Secrets that hold null

::: details
A secret can hold null after an import or a restore, in two cases:

- The value is locked with a key that WAVE does not have.
- The file is a masked export, so it holds only a placeholder. If a real secret is already stored in the same place, WAVE keeps that one.

Such a secret shows `null` in the Variable Manager. A Block that uses it fails before it sends anything, and names the field. A secret that you typed into a Block setting can hold null in the same way. That Block fails before it runs, and names the setting.

A credential that you leave empty on purpose is empty text, never null. See [Secrets with no value](../07-secrets/02-secret-key.md#secrets-with-no-value).

::: design
**REQ-3.1.3.20**

**Secrets WAVE cannot open**: A stored secret value locked with a key WAVE does not hold, when an import or a restore brings it in, is stored as null (REQ-4.5.19). So is the masked placeholder a masked export leaves, when an import or a restore brings it in, unless a real secret is already stored at the same place. It stays a secret that holds nothing: it shows as owed, listed as a pending action item the same way as a secret declared without a value, and a block that uses it fails before sending anything, naming the field (REQ-3.1.3.21). A secret typed into a block setting that holds null the same way fails the block before it runs and names the setting; a credential left empty on purpose is stored as empty text, never null.
:::

## How null looks

::: basics
WAVE shows null as `null` in gray italics, with no quotes. The Console and the logs print a plain `null`.

::: details
WAVE shows null as `null` in gray italics, without quotes. It looks this way in the [Variable Manager](01-variable-manager.md), in the [inspect window](03-inspect-a-variable.md) and in the window of a variable. The tables of Suite, Regression and system variables do the same. A null item, map value or cell looks the same as a null value.

The text `"null"` never looks like this.

In a value that you can edit, a null cell, item or map value is a button that reads `null`. Its tooltip says `Click to enter a value`. When you click it, the value starts with the default of its type.

The [Console](../09-run-and-debug/07-console.md), the [Log](../../blocks/06-system/04-log.md) message, other messages and the reports print values in this way:

| Value | What WAVE prints |
|---|---|
| Null | `null` |
| Boolean | `true` or `false` |
| Array or map | JSON text, with `null` for a null item or map value |

Text that Python builds inside an expression, with `str()` or an f-string, holds Python's own words instead: `None` and `True`.

::: design
**REQ-3.1.3.20**

**How null looks**: Null has one look wherever a value is shown: the muted gray italic `null` a table cell uses, without quotes, on Variable Manager rows, watchers, the variable window and the suite, regression and system tables, for a whole null array, map or table, for a null item, map value or cell inside one, and for a null string alike (VMGR-93). The text `"null"` as a string value never takes that look. In a watcher, `null` and `no items` sit centered both ways in the body and stay centered as the watcher is resized (VMGR-94). The run console and the logs print a plain `null` (REQ-3.1.3.23).

**REQ-3.1.3.23**

**Printing**: WAVE's own printing writes a value in WAVE's form: null as `null`, a boolean as `true` or `false`, and a list or map as JSON text with `null` inside for a null item or map value. This holds for a whole value in the run console, the Log message and its `{{ }}` pieces, messages and reports. Text Python builds itself inside an expression, with `str()` or an f-string, still writes Python's own `None` and `True`.
:::

## Set a value to null

::: basics
In the window of a variable, tick 'Set to null'. In an expression, write `None`.

::: details
| Where | How you set null |
|---|---|
| A variable, or an input, an output or a variable of a Function | Tick 'Set to null' in its window. |
| A Block setting that takes null, or an input of a Function Block that is optional and has no default | Click the null icon `∅` in the field. |
| Any field in expression mode, or a variable of Kind Expression | Write `None`. |
| An array item, a map value or a table cell | Click `∅` on it in the 'Visual' view, or write `null` in the 'Code' view. |
| A recipe | Write `null`. |

A field that refuses null has no null icon. The variables of a Suite, a Regression or the system have no control that sets the whole value to null.

### The 'Set to null' box

The box is under 'Mark as secret'. It works for the Initial value and for the Current value, in a new variable and in a saved one:

- When you tick it, one gray `null` takes the place of the 'Kind' field and the value. The 'Open editor' button, if there is one, is off.
- When you clear it, the old kind and value come back, unless you saved the null.
- When you empty a number box and leave it, WAVE ticks the box for you, if it is not locked.
- When you open a value that is null, the box is ticked.

On an input, the null is its default, so a Function Block that sets nothing passes null. On an output, null means no default, so an output that nothing wrote returns null.

Some choices change the box:

| Choice | The box |
|---|---|
| Kind is Expression or Template | Hidden. Set 'Kind' back to 'Literal' first. |
| 'Required' is on | Off and locked, with the note `off while Required is set`. |
| 'Create enum' is on | Off and locked, with the note `off while enum is set`. |
| The input is a Boolean | Off and locked for the default, with the note `off for a Boolean input`. Its default is true or false. |
| The input is a secret | On and locked for the default, and a tooltip says why. A secret input has no default. |

### Values that cannot be null

Where you cannot set null, an empty number box keeps you from saving, and never means 0. Only for the default of a Required input, an empty box means no default.

When you open a value that is null in such a place, an input shows an empty field. A variable of a Suite, a Regression or the system shows the default of its type.

In the 'Code' view, every editor refuses `null` as the whole value of an array, a map or a table:

| Type | Message |
|---|---|
| Array | `Must be a JSON array` |
| Map | `Must be a JSON object` |
| Table | `Table must be a list of rows` |
| Table of a Suite, a Regression or the system | `Must be a JSON array of objects` |

::: design
**REQ-3.1.3.24** Set to null by hand

**Where null is set by hand**: In the one window for adding and editing a variable, a Function local variable, a Function input and a Function output, a "Set to null" checkbox offers null, on its own row under "Mark as secret", for the Initial value (an input's default) and for the Current value alike (VMGR-97, VMGR-111). Ticked, the Kind select and the value field give way to one grayed `null` field, whatever the kind, whose editor button stays, disabled, and the window saves a plain null. Unticking brings back the kind and the value from before the tick, unless the null was saved. An emptied number box ticks it when it loses focus, where it is not locked. The checkbox is hidden while Kind is Expression or Template; Kind goes back to Literal first. For an input, null is a null default, so a Function Block that sets nothing passes null; for an output, null means no default, so an output nothing wrote returns null. On a Required input the checkbox is unticked and locked ("off while Required is set"), because a Required input refuses null (REQ-3.1.2.10, REQ-3.1.3.21). On an enum input it is unticked and locked ("off while enum is set"), because an enum input is never null and its default is one of its allowed values (VMGR-112). A secret input has no default: the checkbox is ticked and locked, with a tooltip saying why (VMGR-103).

For the default of a Boolean input, the checkbox is also unticked and locked, with the note "off for a Boolean input". That default is true or false, never null.

**Everywhere else, `None`**: Where a value can be an expression, null is the expression `None`: a new variable of Kind Expression, Variable Setter rows, block fields (Function Block inputs included) through the expression toggle, and a recipe's JSON `null`. Inside a list, map or table, `null` written in the Code view text is a null item, map value or cell, and a table cell keeps its own null control. A whole `null` typed as the Code view text of a list, map or table is refused in every editor with that view's existing message (VMGR-96): the checkbox is the one way to a null whole value.

In the Visual view, each array item, map value and table cell has a null icon (∅) that sets it to null.

**Where a null control is offered**: A null control is offered only where a whole null is allowed: for a variable, a Function local variable, a Function input or a Function output in its window, through Set to null above; and on a Block window, for a Function input that is optional with no default and a block data field that accepts null - a Variable Setter row's value and the For count among them - through the null icon (∅) inside the field (FIELD-5). A field that refuses a whole null - a Required field, an optional field with a default, an enum input - never offers one; whether a block field accepts a whole null is part of its declaration in its block's definition. Suite, regression and system variables offer none. Where the null option is off, an emptied number box blocks Save with the type's existing message and never means 0 (VMGR-95).
:::

## Null in Block settings

::: basics
Most settings of a Block refuse null. The Block then fails, and the message names the setting.

Fields that carry data take null. For example, a Variable Setter can write null into a variable.

::: details
One rule covers every setting of a Block and every input of a Function:

| Field | You leave it empty | You give it null |
|---|---|---|
| Required | WAVE refuses to save. | Refused. |
| Optional, with a default | The field uses its default. | Refused. |
| Optional, with no default | The field is null. | The field is null. |

When you write a null that a field refuses, 'Save' refuses it and names the field. When the null appears only in the run, such as the result of an expression, the Block fails and names the field.

The last row of the table is only for the inputs of Functions. Every optional setting of a Block has a default. It can be empty text, or a value that the Block picks itself, such as the port for the type of an SQL database.

### Data fields

These fields carry data and take null:

| Data field | What null does |
|---|---|
| The value in a row of a [Variable Setter](../../blocks/02-controls/11-variable-setter.md) | Writes null into the variable. |
| The message of a [Log](../../blocks/06-system/04-log.md) | Prints `null`. |
| The value that a condition checks | Counts as holding nothing. See [Conditions and loops](#conditions-and-loops). |
| The value of an SQL parameter or a procedure argument | Goes to the database as NULL. |
| An input variable of a [Python](../../blocks/06-system/02-python.md) Block | Arrives as `None`. |
| The collection of a For Each, or the count of a For | The loop runs zero times. |

For SQL parameters, procedure arguments and Python input variables, each entry can be null. The setting as a whole cannot.

In a Variable Setter, a number, an array, a map or a table becomes null when you clear it. A String holds empty text when you delete the last character. An expression that you leave blank keeps you from saving. The message through the API or MCP is `'<row>' in 'variables' is required`.

### Null inside an array or a map

A null item, map value or row reaches the Block as null. Each Block then uses it in its own way, or fails and names the field and the entry. This covers settings such as HTTP headers, query parameters, form fields, Kubernetes data and SQL driver options.

| Entry | What null does |
|---|---|
| A value that [Helm](../../blocks/08-helm.md) sets | Goes to Helm as `key=null`. |
| The name of an SQL out argument | The Block fails. |
| A sort or a filter of [CSV](../../blocks/09-data/01-csv.md) or [Excel](../../blocks/09-data/02-excel.md) | The Block fails. |
| An entry of Cipher Suites | The Block fails. |

An entry that you leave empty is empty text, not null. An entry in expression mode that you leave blank keeps you from saving.

### Messages

| Message | What is null |
|---|---|
| `'<setting>' is null` | A setting of a Block, or an input of a Function. |
| `'<key>' in '<setting>' is null` | One named entry of a setting. |
| `Row <n> in '<setting>' is null` | One item of an array. The first one is 1. |

::: design
**REQ-3.1.3.21** Settings and inputs refuse null

**The input rule**: One rule serves every block setting and every Function input, and it is the same whether the value is a literal or an expression:

| Field | Left empty or not set | Given null |
|-------|-------------------------|------------|
| Required | A literal left empty blocks Save | A written null is refused at Save, naming the field; a null that appears only at run, such as an expression result, fails at run time and names the field |
| Optional with a default | Uses the default | A written null is refused at Save, naming the field; a null that appears only at run, such as an expression result, fails at run time and names the field |
| Optional with no default | Is null | Is null |

A setting or input can therefore be null only when it is optional with no default, or when it is one of the data fields below. A field whose fallback the block itself picks - the SQL port per database type, the Kubernetes and Helm namespace taken from the session, the HTTP body - counts as a field with a default: left empty it still falls back, and given null it fails. A field whose default is empty text fails on null the same way. Every optional block setting has a default of one of these kinds, so a block setting takes null only when it is a data field; the third row serves Function inputs, whose authors declare it. A Function that wants an input to take null declares it optional with no default; the input's description is where its author says so.

**Data fields**: A few fields carry data rather than configure the block, so null is a value they pass on. They accept null whether or not they are required or have a default:

| Data field | What null does |
|------------|----------------|
| Variable Setter value (each row) | Writes null into the target |
| Log message | Prints `null` |
| The value a check tests (Assert, If, Switch, While, Wait Until) | Is checked as holding nothing (REQ-3.1.3.25) |
| SQL parameter value and procedure argument value | Binds NULL (REQ-3.1.3.22) |
| Python input variable | Arrives as `None` |
| For Each collection | Runs zero times (REQ-3.1.3.25) |
| For count | Runs zero times (REQ-3.1.3.25) |

Where a data field is an entry of a map setting - SQL Parameters, procedure Arguments, Python Input Variables - the entries accept null, while the setting as a whole has an empty map as its default, so a whole null map fails it. The items of a For Each collection are data the same way: a null item, map value or record value passes on as null.

**Named entries**: The entries of a setting that is not data - HTTP headers, query parameters, form fields and parts, Kubernetes Apply data and secret data, Helm set values, SQL driver options and out arguments, OpenSearch fields and stats, CSV and Excel sorts and filters, Cipher Suites - follow each Block's own rule. A null list item, map value or row reaches the Block as null, whether it was stored or came from an expression, and each Block decides per field: it uses the null its own way, or it fails naming the field and the entry, as the script fields do with `'{key}' in '{setting}' is null` and `Row {n} in '{setting}' is null` (REQ-3.1.3.22). Helm set passes a null as `key=null`; a null SQL out-argument name, a null CSV or Excel sort or filter, and a null Cipher Suites entry fail naming the field and the entry. An entry or row left empty stays empty text, and an {x} entry left blank blocks Save (FIELD-13).

**Variable Setter rows**: A row's value is a data field on the one value field (FIELD-5): its null icon writes null, and so does `None` in {x}; clearing a value of any type but text gives null; a text row typed into and emptied writes empty text, which is a value. An {x} row left blank blocks Save in the window with `Value is required`; a save through the API or MCP is refused with `'<row>' in 'variables' is required`, naming the row.

**Failure messages**: A block setting given null fails with `'{setting}' is null`, where `{setting}` is the setting's name as the block declares it, the same name every other block message uses. A Function input is a field of its Function Block, so it fails with the same wording, `'{name}' is null`, where `{name}` is the input's declared name, and a field that fails to evaluate fails with the wording every block setting uses. A Function run on its own uses the same wording.
:::

## Null in Functions

::: basics
An input of a Function can be null only when it is optional and has no default. An output that nothing wrote gives back its default, or null.

::: details
WAVE checks the inputs before the first Block of the Function starts.

| Input | When you set nothing, or leave its expression blank |
|---|---|
| Not Required | It takes its default. With no default, it is null. |
| Required | It never takes its default on a Function Block. The Block must set the value. |

- **To take null**: Declare the input as optional, with no default. Say in its description that it can be null.
- **Entries**: A null item, map value or cell inside an input always reaches the Function, also when the input itself cannot be null.
- **Errors**: An expression that fails makes the Function Block fail, and the message names the input.
- **Run on its own**: When you run a Function on its own, each input takes the value that the Variable Manager shows for it, Required or not.

When a Function finishes, each output gives back what the Function wrote into it, else its default, else null. A Function that fails gives back nothing.

A null output causes no warning. The run log gets a WARN line for an input that no Block in the Function uses, or an output that no Block writes. See [Inputs and outputs](../08-functions/01-inputs-and-outputs.md).

::: design
**REQ-3.1.3.21**

**Function input entries**: A Function input takes null entries: a null item, map value or table cell inside a list, map or table input reaches the Function as null, whether or not the input itself may be null.

**Function inputs**: A Function Block's inputs are its fields, so the input rule applies to them when the Block runs, as it does to any Block's settings, before the first block of the Function starts, and the Function needs no check of its own. Every field is resolved in the flow the Block sits in first; a field that fails to evaluate fails the Function Block and names the input, and its source text is never passed in. A field not set, or holding a blank expression, is nothing given: an input that is not Required takes its default, else null; a Required input is never filled from its default on a Function Block (REQ-3.1.2.10). A Function run on its own - Run or Debug in the library view, or a scoped run with no earlier run to start from - gives each input its own value as its Variable Manager shows it, required or not.

**Function outputs**: A Function that finishes hands back what it wrote into each output, else the output's default, else null; a Function that fails hands back nothing. A null an output returns, such as a null query cell, is never a reason to warn; the warnings are about the Function's definition instead: every run of a Function Block writes a WARN to the run log for an input no block in the Function uses and for an output no block writes (REQ-3.1.2.7).
:::

## Null in text, scripts and SQL

::: basics
WAVE never writes the word 'null' into a URL, a path or a script by accident. The Block fails instead, and the message says which part is null.

::: details
**Text with `{{ }}` parts**: WAVE never writes the word `null` or `None` into a URL, a path, a name or a stored text. When the result of a part is null, the Block fails with `'{{ <expression> }}' in '<setting>' is null`. The same is true in the entries of a map and in a [template](08-templates.md).

To avoid the error, give the part a fallback, such as `{{ x if x is not None else 'default' }}`. Two fields write null instead of failing:

- The message of a [Log](../../blocks/06-system/04-log.md) prints `null`.
- The Query DSL of [OpenSearch](../../blocks/05-databases/02-opensearch.md) writes the JSON value `null`, when the part stands alone as a value. Inside quotes, or in DQL, a null part fails.

**Scripts**: A Block fails before its script starts when one of these is null:

- An input variable or an argument of a Shell Script, or an input variable of a Shell Exec.
- An argument of a Python Block.
- An Environment entry.

An array, map or table arrives as one JSON text, with `null` inside it where a value is null.

**SQL**: Null goes to the database as NULL, and empty text goes as empty text. So a Test can tell the two apart.

::: design
**REQ-3.1.3.22** Null in text, scripts and SQL

**`{{ }}` pieces**: A text with `{{ }}` pieces is never null itself, so the pieces carry the rule: a piece whose result is null fails the block and names the piece, with `'{{ {expression} }}' in '{setting}' is null`. Writing the word `null` or `None` into a URL, a path, a name or a stored text would be a silent conversion, so no field does it. The check is on the result of the whole piece, so a piece that supplies its own fallback, such as `{{ x if x is not None else 'default' }}`, never fails. The same rule covers `{{ }}` entries inside a map setting and a template variable (REQ-3.1.3.15). Two fields write null instead, each declared in its block's definition: the Log message prints `null` for a null piece, and the OpenSearch Query DSL writes JSON `null` where the piece stands alone as a JSON value, while a null piece inside quotes there, or anywhere in DQL, fails like any other.

**Scripts**: A shell has no null, and empty text there is dangerous, so a null value never reaches a script as text. Everything that does - Shell Script input variables and arguments, Shell Exec input variables, Python arguments and Environment entries - passes through one step that turns WAVE values into text, and that step fails the block before the script starts when a value is null. A named entry fails with `'{key}' in '{setting}' is null`; an argument row fails with `Row {n} in '{setting}' is null`, counting rows from 1. An entry or row left empty stays empty text. A list, map or table still arrives as one JSON text, with `null` written inside it for a null item, map value or cell. Python input variables are not text: they arrive as `None`.

**SQL**: A SQL parameter value and a procedure argument value are data fields. Empty text binds as empty text and null binds NULL, so a test can tell the two apart in the database.
:::

## Null in expressions

::: basics
An expression can test for null with `== None`. It fails when it calculates with null or compares null with `<` or `>`.

::: details
| In the expression | What happens on null |
|---|---|
| `==` | Works. `t.cell(1, 'x') == 3` is false on an empty cell, and `t.cell(1, 'x') == None` is true. |
| `max`, `min`, `sum`, `avg` | Skip the empty items. |
| `<`, `<=`, `>`, `>=` | Fails with `A value is empty (null), so '<op>' cannot compare it: <expression>`. |
| `+`, `-`, `*`, `/`, `//`, `%`, `**`, or a minus sign in front of a value | Fails with `A value is empty (null), so '<op>' cannot use it: <expression>`. |
| Anything else that fails on null | Fails with `A value is null: <message>`. The message is Python's own, with `null` in it for the missing value. |

When an [Assert](../../blocks/02-controls/04-assert.md) stops with one of these messages, it also prints the values that the expression read. See [Expressions](07-expressions.md) for the rest of the rules.

::: design
**REQ-3.1.3.23**

**Expressions that meet null**: An empty value met by a comparison or an arithmetic operator fails with one plain message that names the operator and repeats the whole expression as the author wrote it. A comparison (`<`, `<=`, `>`, `>=`) reads `A value is empty (null), so '<op>' cannot compare it: <expression>`, for example `A value is empty (null), so '>' cannot compare it: t.cell(1, 'x') > 3`. An arithmetic operator (`+`, `-`, `*`, `/`, `//`, `%`, `**`, and a minus sign in front of a value) reads `A value is empty (null), so '<op>' cannot use it: <expression>`. Every other failure on an empty value fails with `A value is null: {message}`, where the message is Python's own with every `NoneType` in it written as `null`, quotes kept as Python wrote them, so the author sees which value was missing rather than Python's type name. Equality is no failure: `t.cell(1, 'x') == 3` is false on an empty cell and `t.cell(1, 'x') == None` is true. `max`, `min`, `sum` and `avg` skip empty items rather than fail on them (REQ-3.1.3.13). An Assert whose expression stops with one of these messages prints the values the expression read (REQ-3.5.1.13).
:::

## Conditions and loops

::: basics
Use 'is null' in a condition to find a missing value. A check of a null variable gives true or false, never an error.

A loop over null runs zero times, and the Test goes on after it.

::: details
Assert, If / Else, Switch, While and Wait Until all treat null as a value that holds nothing:

::: design
**REQ-3.1.3.25** Checks and loops on null

**Checks**: A check treats null as a value that holds nothing, the same in every block that checks a value - Assert, If, Switch, While and Wait Until:

::: details design
| Operator on a null value | Result |
|--------------------------|--------|
| equals, less than, greater than, less or equal, greater or equal, contains, starts with, ends with, matches, has key, is true, is false | false |
| not equals, does not contain, does not have key | true |
| is empty, length equals 0 | true |
| is not empty, length equals any other number | false |
| is null | true |
| not null | false |

::: details
A check never fails the Block because the value that it tests is null. For example, `status` not equals `'done'` is true when `status` is null. Other rules:

- **Null or empty**: 'is null' and 'not null' are there for every type. They tell null from empty text and from an empty array.
- **Tables**: A table has only 'is null', 'not null', 'is empty' and 'is not empty'. A table with no rows is empty.
- **The value to compare with**: It cannot be null. If it is, the Block fails and names the variable that you check. 'is null', 'not null', 'is empty', 'is not empty', 'is true' and 'is false' take no such value.
- **Expression rows**: They follow [the rules of expressions](#null-in-expressions), so they can fail on null.

| Block | What it does with null |
|---|---|
| [Assert](../../blocks/02-controls/04-assert.md) | When it fails on a null value, it prints `actual: null`. |
| [Switch](../../blocks/02-controls/03-switch.md) | Goes to Default, unless a case above is true for null. |
| [Wait Until](../../blocks/02-controls/08-wait-until.md) | Keeps waiting, as it does for a field that is not there yet. |
| [CSV](../../blocks/09-data/01-csv.md) and [Excel](../../blocks/09-data/02-excel.md) filters, and the `filter` of a [table](06-tables.md#filter-and-sort-rows) | Follow the same rule as conditions. |

**Loops**: A For Each over null and a For with a null count run zero times. The Test then goes on. A null item of an array reaches the Blocks in the loop as null.

::: design
"is null" and "not null" are offered for every type and tell null from empty; they and the other operators that need nothing to compare with - is empty, is not empty, is true, is false - take no compare-to value. A table offers is null, not null, is empty and is not empty, where empty means no rows. A check never fails the block because the value it tests is null: `status not equals 'done'` is true for a null `status` as for any other value that is not `'done'`. The value it compares with is a setting, not data, so a null there fails the block and names the variable being checked. `length equals` compares the item count as a number, and `contains` on a list compares typed values, so the integer `3` and the text `'3'` differ. A failed assertion on a null value shows `actual: null` on its own line, and a row whose operator takes no compare-to value prints none. A Switch offers the same operators in each case's condition rows; a null goes to Default unless a case above catches it first, as a case using is null, not equals, does not contain, does not have key, is empty or length equals 0 does. The CSV and Excel filter rows and the table filter in expressions follow the same rule. A Wait Until whose condition reads a null value keeps waiting, as it does for a field that is not there yet. An expression condition is Python and follows Python's own rules, with the null message of REQ-3.1.3.23 when it fails.

**Loops**: A loop on null runs zero times by the same rule: a For Each over a null collection and a For with a null count run no iterations and continue past the loop. A null item inside a list reaches the loop body as null, never as text.
:::

::: design
## Design decisions

| ID | Decision |
|----|----------|
| VMGR-93 | One null look for every type: the table cell's muted gray italic mono `null`, no quotes, on Variable Manager rows, watchers, the variable window and the suite / regression / system tables (the run console and logs print plain `null`); a whole null array / map / table, a null item / map value / cell inside one, and a null string included. Read-only variable tables summarize a list, map or table with the Variable Manager row text. The text `"null"` as a string value never takes the null look. A stored null in an editable value - a table cell, a list item, a map value, a suite / regression / system value cell - is a button reading `null` in this look, named `<name> (null)` (a table cell `Row <n> <column> (null)`, a list item `Item <n> (null)`), with the tooltip `Click to enter a value`; a click gives the type's default. |
| VMGR-94 | In a watcher, `null` and `no items` sit centered both ways in the body between header and footer, and stay centered as the watcher is resized. |
| VMGR-95 | The variable's window in Add and the suite / regression / system editors preset the type's default. Where the null option is off, an emptied number box blocks Save with the editor's existing invalid-number message, except a Required input's default, where an emptied box means no default; it never means 0. In the window, a value that is wholly null opens with Set to null ticked where the window offers it (VMGR-111), and as an empty field where it does not (VMGR-112, VMGR-113); the suite / regression / system editors open it on the type's default instead of crashing. |
| VMGR-96 | A whole `null` typed in a list, map or table code view is refused in every editor with the existing messages (`Must be a JSON array`, `Must be a JSON object`, and for a table `Table must be a list of rows`, or `Must be a JSON array of objects` in the suite, regression and system editors); `null` inside the text is a null item, map value or cell. |
:::
