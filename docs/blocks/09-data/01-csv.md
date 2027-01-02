# CSV

::: basics
CSV turns text with separated values into a table, and a table back into text. CSV text has one line for each row, and a comma or another character between the values.

Use it to work with the rows and columns of CSV text, such as an HTTP response.

::: details
The CSV Block converts between text and a [table](../../guide/06-variables/06-tables.md). It reads CSV and TSV text, such as the output of an earlier Block, the body of an HTTP response or a variable. You can also sort and filter the rows on the way.

The Block works with variables only. It never reads or writes a file, and it stores nothing of its own. To work with a CSV file, use it together with [File I/O](../06-system/03-file-io.md). For spreadsheet files, use [Excel](02-excel.md). For other formats, use [JSON](03-json.md) or [XML](04-xml.md).

::: design
**REQ-3.4.1.12** CSV parser plugin (read and parse to table)

The CSV plugin converts between delimited text and WAVE's table type. It parses CSV/TSV text - from a prior plugin's output, an HTTP response body, or a variable - into a typed table for downstream workflow consumption, and serializes a table back into CSV text. It is the table peer of the JSON and XML parsers: a pure format converter that reads and writes variables, never files (file access is the File I/O plugin's responsibility) and never persists anything of its own.

- Parse delimited text into a WAVE table with a configurable delimiter and header handling.
- Assign column names from a header row, from a supplied table schema, or positionally.
- Type each column by inference, keep everything as text, or conform to a supplied table schema.
- Represent missing fields faithfully and choose how empty fields and type mismatches are handled.
- Optionally sort and filter the table by one or more columns, on the way in or on the way out.
- Serialize a table back to CSV text with the same delimiter and header controls.
:::

## Choose an operation

::: basics
Pick 'Parse' to turn text into a table. Pick 'Serialize' to turn a table into text. Then set the character between the values, and say if the first row holds the names of the columns.

::: details
'Operation' sets what the Block does. 'Parse', the default, makes a table from text. 'Serialize' makes text from a table. The window shows only the settings of the operation that you pick.

These settings are for both operations:

| Setting | What it does | Default |
|---|---|---|
| Delimiter | The character between two values. It is always one character. | A comma |
| Has header row | For 'Parse', the first row holds the names of the columns. For 'Serialize', the text starts with a row of the column names. | On |

For text with tabs between the values, click `{x}` beside 'Delimiter' and type `'\t'`.

'Serialize' has one more setting, 'Table'. It is required. Pick a table variable, or use an expression.

'Parse' has these settings of its own:

| Setting | What it does | Default |
|---|---|---|
| CSV Content | The text to read. It is required. Type it, or use a variable or an expression. | |
| Column types | Sets how each column gets its [type](#column-types). | Auto |
| Schema source | The table variable that gives the names and types of the columns. It shows only when 'Column types' is 'Schema', and it is then required. | |
| Empty cells | Sets what an [empty field](#empty-cells-and-type-mismatches) becomes. | Null |
| On type mismatch | Sets what happens when a cell does not fit its [type](#empty-cells-and-type-mismatches). | Fail |

With 'Has header row' off, 'Parse' names the columns by their position: `Column 0`, `Column 1` and so on.

::: design
**REQ-3.4.1.12**

The plugin performs one of two operations per instance. **Parse** takes CSV text and produces a table (plus row count and resolved schema). **Serialize** takes a table and produces CSV text. The two operations share the delimiter, header and sort/filter controls; the typing, empty-value and mismatch controls apply to Parse.

Operation starts as Parse, Delimiter as a comma, Has header row as on, and On type mismatch as Fail. Delimiter takes one character; the expression `'\t'` gives a tab.

With Has header row off, Parse names the columns `Column 0`, `Column 1` and so on.

Parse accepts its CSV text as a string value - a literal, a variable reference, or an expression - exactly as the JSON and XML parsers accept their content. Serialize accepts its table as a table-typed variable reference. The plugin performs no file access; a workflow that needs to read or write a file pairs the CSV plugin with the File I/O plugin.
:::

## Column types

::: basics
CSV text does not say if a value is a number or a word. WAVE looks at the values in each column and picks a type that fits all of them. You can also keep everything as text, or give the types yourself.

::: details
'Column types' has three choices:

| Choice | What each column gets |
|---|---|
| Auto (the default) | The narrowest type that fits all values of the column. |
| String | Text. Every value stays as it is in the CSV text. |
| Schema | The name and type of a column in the table that you pick in 'Schema source'. |

'Auto' follows these rules:

- A column of whole numbers is an integer column. With a decimal number in it, it is a float column. With any other value in it, it is a string column.
- A column is boolean only when all its values are the words true or false. Any other value makes it a string column.
- A column with no values at all is a string column.
- A number with zeros in front, such as `007`, stays text, so a code keeps its zeros. A number with a plus sign in front stays text too.
- Infinity and 'not a number' values stay text.

'Auto' never fails, but it can pick a type that you do not expect. Check the types yourself, or use 'Schema' when they must be exact.

With 'Schema', the result has exactly the column names and types of the table in 'Schema source':

- With a header row, WAVE finds each column by its name. The Block fails when a column of the schema is not in the header row.
- With no header row, WAVE goes by position.

You can store the result in the same variable that gives the schema.

::: design
**REQ-3.4.1.12**

A column-typing mode governs the parsed table's column types, because CSV is untyped on the wire:

- **Auto** (default): each column is typed from its data in a single pass, taking the narrowest type that fits and widening as needed - integer to float to string, with boolean treated as its own type that falls back to string on any non-boolean value. Columns that are entirely missing resolve to text. Guards keep ambiguous values as text rather than silently losing fidelity: leading-zero (and leading-sign) numeric strings stay text, booleans are recognized only from explicit true/false words, and non-finite floats are not auto-detected.
- **String**: every column stays a string. Predictable and lossless.
- **Schema**: a supplied table variable provides the column names and types, and the parsed data conforms to them exactly. Columns map by header name when a header row is present, otherwise by position. This is the complete answer to auto-typing ambiguity, and the same variable may receive the parsed result.

Column typing is best-effort and validation is the user's responsibility, consistent with the table type contract - except where a type is explicitly declared (see [Empty cells and type mismatches](#empty-cells-and-type-mismatches)), which is enforced.

With Schema and a header row, the Block fails when a column of the schema is not in the header row.
:::

## Empty cells and type mismatches

::: basics
An empty field becomes null, which means 'no value'. When a value does not fit a type that you gave, the Block fails or goes on, as you choose.

::: details
'Empty cells' decides what a missing field becomes:

| Choice | What the cell gets |
|---|---|
| Null (the default) | [Null](../../guide/06-variables/09-null.md), in a column of any type. Null is not the same as empty text. |
| Default | The default of the column type: `0`, `0.0`, `false` or empty text. |

CSV text cannot tell a missing field from an empty one in quotes, so WAVE takes both as missing. A row that is shorter than the others has missing fields at its end.

With a header row, WAVE leaves out the values that a row has past the last column.

With a schema, a cell may not fit the type of its column. 'On type mismatch' decides what happens then:

| Choice | What happens |
|---|---|
| Fail (the default) | The Block fails, and there is no table. |
| Skip row | WAVE leaves the row out and goes on. |
| Replace with default | The cell gets the default of the column type, and WAVE goes on. |

With 'Skip row' and 'Replace with default', 'Success' is false after a bad cell, and the good rows are still in the table. The output 'Errors' then has entries with `row`, `column` and `error`. The first row of data is row 0.

::: design
**REQ-3.4.1.12**

A missing field becomes a null cell in every column by default, distinct from an empty string; standard CSV cannot distinguish a missing field from a quoted empty one, so missing is the honest default. An empty-value mode can instead substitute the column type's default. A null cell in a filter follows the check rule every block uses (REQ-3.1.3.25), with is null and not null among the operators.

A declared type (from-schema mode, or a filter's declared type) is enforced against the data; auto-typing is inferred and never fails. When a cell will not fit a declared type, a mismatch mode chooses the reaction: fail the run, skip the offending row, or replace the cell with the empty-value default. Under a continue mode the offending cells are reported per row without aborting, and the operation reports overall failure while returning the rows that succeeded.

With a header row, a row that is shorter than the header gets missing fields at its end, and the values past the last column are left out.

Each entry of the errors has `row`, `column` and `error`, and `row` counts the data rows from 0.
:::

## Sort and filter the rows

::: basics
Put the rows in order, or keep only the rows that you need. Open 'Sorts' or 'Filters' in the Block's window, and name a column. The variable that you started from does not change.

::: details
Both operations can sort and filter, in the part 'Transform' of the window. 'Parse' does this to the table that it returns. 'Serialize' does it to the rows that it writes, and leaves the source variable as it was.

### Sorts

Click 'Add Sort', name the column and pick 'Ascending' or 'Descending'. The column at the top counts first. You can move and delete the entries.

### Filters

Each filter is a card for one column. Click 'Add Filter' and name the column. After 'as', pick the type that fits its values: String, Integer, Float or Boolean. Then add conditions:

- 'Add Literal' compares the value of the column. Pick an operator and give the value. The type of the filter decides which [operators](../02-controls/04-assert.md#operators-for-each-type) you get. To find empty or filled cells, use 'is null' or 'not null'.
- 'Add Expression' takes an [expression](../../guide/06-variables/07-expressions.md) that WAVE checks for each row. `_cell` is the value of this column in the row, as in `_cell != None`. You can also use the variables of the Test.

The Block fails when a condition compares a filled cell that does not fit the type of the filter. An example is the text `n/a` in a filter 'as Integer'. 'On type mismatch' does not change that, so 'Skip row' does not leave such a row out.

To leave such rows out with 'Parse', set the type of the column with a [schema](#column-types) and pick 'Skip row'. WAVE then leaves them out before it filters.

A row stays only when it meets every condition of every filter. There is no 'or' and there are no groups. A condition gives the same answer as in the [control Blocks](../02-controls/01-conditions.md), also for a cell that is null.

### Name a column

You name a column in one of two ways:

- **Name**: The name of the column.
- **Index**: The position of the column, counted from 0.

For 'Parse' with 'Has header row' off, you cannot switch between the two. The names are then `Column 0`, `Column 1` and so on. For 'Serialize' you can always switch, because a table always has column names.

### Beyond sorts and filters

For a rule that needs several columns at once, use an expression with the [operations of the table](../../guide/06-variables/06-tables.md#filter-and-sort-rows) itself. A [recipe](../../guide/13-ai-assistants/02-recipes.md) writes sorts and filters in the same form as the window.

::: design
**REQ-3.4.1.12**

Either operation can optionally sort and filter the table it handles: Parse shapes the table it returns, Serialize shapes the table it writes out, leaving the source variable untouched. Sorting is an ordered list of column keys, each with a direction, applied in priority order. Filtering is expressed per column: each filter targets one column (by name or zero-based index) with a declared type, and holds one or more conditions on that column's value - either a comparison (operator plus value) or a per-row expression over the column's value. Conditions within a column are always joined by AND, with no OR and no groups; separate columns combine conjunctively. A filter or sort built in the configuration sheet is stored in one shape - a filter condition is the same condition item the check blocks use - and runs exactly as built (CSV-12); the block catalog describes that shape to an assistant with its fields typed, so a recipe writes a filter the way the sheet builds it. Both sorting and filtering are backed by the table type's own filtering and ordering operations, so the same semantics are available to expressions. Cross-column or set-based logic beyond this declarative surface is expressed with the table's fluent operations in an expression.
:::

## Outputs

::: basics
'Parse' gives you the table and the number of its rows. 'Serialize' gives you the text. Store each output in a variable, so that later Blocks can use it.

::: details
| Output | Operation | Type | What it holds |
|---|---|---|---|
| Table | Parse | Table | The rows, with a name and a type for each column. |
| Row Count | Parse | Integer | The number of rows, after the sorts and filters. |
| Schema | Parse | Array | The name and the type of each column. |
| CSV Content | Serialize | String | The text. |
| Success | Both | Boolean | For 'Parse', true when WAVE read the text and every checked cell fits its type. |
| Errors | Both | Array | For 'Parse', the [cells that do not fit their type](#empty-cells-and-type-mismatches). It is empty when all went well. |

Under 'Output Variables', give the variable for each output in 'Assign to'. See [Block outputs](../../guide/06-variables/10-block-outputs.md).

::: design
**REQ-3.4.1.12**

Parse returns:

| Output | Type | Description |
|--------|------|-------------|
| table | table | The parsed rows and typed columns |
| row_count | integer | Number of rows in the returned table (after sort/filter) |
| schema | array | The resolved columns as name / type pairs |
| success | boolean | True when parsing and every declared-type check succeeded |
| errors | array | Per-row problems (type mismatches under a continue mode); empty on full success |

Serialize returns the CSV text, a success flag, and any errors. Each output binds to a workflow variable through the standard output-binding surface.
:::

## When the Block fails

::: basics
The Block fails when it cannot read the text as rows and values. A value that does not fit its column fails it too, unless you choose to go on. One that does not fit a filter always does.

::: details
When WAVE cannot read the text as separated values at all, the Block fails, and there is no table. One value can have up to 131,072 characters, and a longer one fails the Block.

A cell that does not fit the type from a schema fails the Block only when 'On type mismatch' is 'Fail'. With the [other choices](#empty-cells-and-type-mismatches), WAVE reads on.

A filled cell that does not fit the type of a [filter](#filters) fails the Block with each of these choices.

No setting of this Block is a credential. WAVE masks secret values in its log lines, as it does for every Block. See [Masking and reveal](../../guide/07-secrets/01-masking-and-reveal.md).

::: design
**REQ-3.4.1.12**

- **Fatal errors**: input that cannot be read as delimited text at all yields no table and fails the operation.
- **Per-row errors**: a declared-type mismatch under a continue mode is collected in the errors output; parsing continues, success reflects whether every row succeeded. This mirrors the JSON and XML parsers' fatal-versus-collected distinction.

One field can have up to 131,072 characters, and a longer one fails the Block.

Secret masking and I/O logging are inherited from the plugin execution harness; the plugin carries no credentials and declares no secret fields.
:::

::: design
## The window of the Block

**REQ-3.4.1.12**

Input parameters and outputs render through the standard element-configuration table (info tooltip, parameter, type, value, expression toggle). The sort and filter controls render as a Transform section of two collapsible sub-sections built on the assertion control's condition-building primitives, with a filter's rows always joined by AND and never grouped: a filter's comparison is the check Blocks' condition row without the variable box, its value the one value field with expand and {x} (CSV-12); without the variable box a filter row fits on one line in the window at its standard width (FIELD-16). Type-driven behavior is visible in the form: a column reference is chosen by name or by index, becoming a searchable picker only when a schema supplies the column set, and a filter's declared type is fixed automatically under schema mode.

UI components follow the Design System. Design decisions: CSV-1 through CSV-12.

## Design decisions

| ID | Decision |
|----|----------|
| CSV-1 | The CSV plugin is a pure format converter between a CSV/TSV text value and a WAVE table value - the table peer of the JSON / XML parsers. It has exactly two operations: Parse (text -> table) and Serialize (table -> text). It never reads or writes files (File I/O owns files) and never transforms data beyond the optional sort / filter below. |
| CSV-2 | The config is organized into three section groups in execution order (consistent with the query-parser layout, VMGR-92): Input Parameters (the standard element-config table), Transform (collapsible Sorts and Filters), and Output Variables. |
| CSV-3 | Input Parameters use the standard element-config table columns (CANVAS-129: info, Parameter with required asterisk, Type, Value, plus the {x} toggle CANVAS-138). Parse parameters in order: Operation, CSV Content (required), Delimiter, Has header row (boolean checkbox in the Value cell), Column types, Empty cells, On type mismatch. Every parameter's help text lives in its `(i)` tooltip, not inline. |
| CSV-4 | Column types is an enumeration - Auto (default), String, Schema. Auto infers each column's type in one pass, widening integer -> float -> string, with guards that keep leading-zero codes and otherwise ambiguous values as text. String keeps every column as text. Schema takes a table variable and applies its column names and types verbatim (mapped by header name when a header row is present, else by position); the same variable may be bound as the output. |
| CSV-5 | Empty cells is an enumeration governing what a missing field becomes: null (default, a real missing value, distinct from an empty string) or the column type's default (0 / 0.0 / false / ""). The same default is what a "replace with default" mismatch (CSV-6) substitutes. |
| CSV-6 | A declared type (Column types = Schema, or a filter's "as Type", CSV-9) is enforced against the data; Auto is inferred and never fails. On type mismatch governs the reaction when a cell will not fit a declared type: Fail (the run fails), Continue - skip row, or Continue - replace with default (the CSV-5 default). Mismatches under a Continue mode are reported per-row in the errors surface with success = false, keeping the good rows (consistent with the JSON / XML parsers). |
| CSV-7 | Sorts is a collapsible section holding an ordered priority list (top = highest priority). Each row is a column reference (CSV-9) plus a direction (Ascending / Descending) and is reorderable / removable. Add Sort appends a row. |
| CSV-8 | Filters is a collapsible section of per-column blocks. Add Filter creates a block whose header is a column reference (CSV-9) plus an "as Type". Inside a block, Add Literal adds an operator + value condition (operators come from the block type, reusing the assertion control's per-type operator sets, is null and not null included; a null cell follows the check rule of REQ-3.1.3.25) and Add Expression adds a per-row predicate (CSV-10); conditions use the same condition row (FIELD-15; no duplicate builder) and are always joined by AND, with no OR and no groups. Blocks AND together. |
| CSV-9 | The column reference (Sorts and Filters) is a Name / Index mode selector plus a value field, because at design time the column names are not known. The value is free text by default; it is forced to Index and the selector disabled when Has header row is off; it becomes a searchable dropdown only when a schema is provided (Column types = Schema). Index is 0-based, matching the Table type and the table visualization. Fixed-width mode / direction / as-Type dropdowns keep the value fields aligned across rows. Where the Transform's source is a bound table (Serialize, and Excel Write) the column names always exist, so Name stays available whatever the header setting says - there the header control only decides whether the names are written out. |
| CSV-10 | A filter Expression condition is a per-row predicate over its block's column, exposed as the scoped variable `_cell` (this column's value in the current row); workflow variables remain in scope. `_cell` is surfaced by the row's `(i)` hint and the expression editor autocomplete, with placeholder `_cell != None`. A block's "as Type" is auto-set and disabled when a schema is provided. |
| CSV-11 | Output Variables use the standard outputs table (info, Parameter, Type, Secret, Assign to). Parse outputs: Table (Table), Row Count (Integer), Schema (Array of column name / type), Success (Boolean), Errors (Array). Serialize outputs: CSV Content (String), Success (Boolean) and Errors (Array). |
| CSV-12 | Filters and sorts built in the config sheet are stored and run in one shape: a filter condition is the same condition item the check blocks use (Assert, If/Else, Switch, While, Wait Until), so a filter runs exactly as built. A filter's literal condition is drawn by the check Blocks' condition row (FIELD-15) without the variable box, since its column comes from the filter's header: the operator list, then the value as the one field with its expand and {x}, with its errors under it; without the variable box the row fits the window at its standard width (FIELD-16). |
:::
