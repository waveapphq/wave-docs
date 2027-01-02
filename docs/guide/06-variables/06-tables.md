# Tables

::: basics
A table holds rows and columns, like a sheet in a spreadsheet program. Use one for test data, for the result of a query, or for a list of cases to go through one by one.

::: details
A table has named columns, and every row has the same columns. Use one for test data, for the result of a query or for any other output with rows. A [loop](../../blocks/02-controls/05-loops.md) can go through the rows one by one. A map is different: it can hold any keys and values.

::: design
- **REQ-3.5.5.1** Table Structure and Schema
- **REQ-3.5.5.1** Data table support

The table type provides two-dimensional structured data storage with named columns and typed cells, enabling spreadsheet-like data structures for test data, query results, and tabular outputs. Tables enforce schema consistency across all rows ensuring every row conforms to the declared column structure, unlike hashes which provide arbitrary key-value mapping.
:::

## Columns and types

::: basics
Each column has a name and a type: text, a whole number, a decimal number, or true and false. WAVE refuses a value that does not fit the type of its column. A cell can also be empty.

::: details
Each column name can be in the table only once. 'Add Column' in the [editor](02-add-and-edit-a-variable.md#rules-for-a-table) gives a new column a name, such as `Column 3`, that you can change. The columns keep their order. Each column has one of four types:

| Type | What a cell takes |
|---|---|
| String | Text, also empty text. |
| Integer | Whole numbers. |
| Float | Numbers with or without decimals. |
| Boolean | `true` or `false`, but not `1` or `0`. |

A cell of any type can be null, which means that the value is missing. This page calls such a cell empty. Empty text is a value, so it is not the same.

WAVE checks each value that goes into a cell. When a value does not fit in a run, the message names the column, the type that it needs and the type that it got.

A table with no rows keeps its columns and their types. So you can tell a query that found no rows, which gives an empty table, from no table at all, which is null.

::: design
**REQ-3.5.5.1**

**Column Schema Definition**: Tables consist of column definitions specifying column names and data types. Each column has a unique name within the table (duplicate column names are rejected) and an explicit type from the supported set: string, integer, float, boolean. Column types enforce type safety for cell values, with None allowed for any column type to represent missing data. Column ordering is significant and preserved throughout the table's lifecycle, enabling both positional (index-based) and named access patterns.

**Column Type Semantics**: The four supported column types have strict validation rules:
- **String**: Textual data including empty strings, UTF-8 encoded
- **Integer**: Whole numbers without fractional components (Python `int`, excludes `bool`)
- **Float**: Numbers with decimal precision (accepts both `int` and `float` values, excludes `bool`)
- **Boolean**: Logical true/false values (Python `bool` only, not numeric interpretations)

Type validation occurs on every cell assignment, preventing type mismatches from entering the table structure. Values that do not match the column type raise TypeError with a descriptive message identifying the column name, expected type, and actual type received.

**Default Column Naming**: When columns are added without explicit names, the system generates default names following the pattern "Column N" where N is the zero-based column index at insertion time. This ensures every column has a name for associative access while supporting programmatic table construction without requiring manual naming.

**Empty Tables and Schema Preservation**: Tables support zero-row states while preserving their complete column schema. An empty table with defined columns maintains column names and types, enabling proper initialization of table variables and type-safe empty state handling. This distinguishes "query returned zero rows" (empty table with schema) from "no table" (null value).
:::

## Use an array as a table

::: basics
An array of rows works as a table. Each row is a map with the names of the columns and their values.

::: details
A variable, an input, an output or a setting of the type Table also takes an array in which every item is a row. A row is a map from column names to cells. WAVE turns the array into a table before it stores it or passes it on. An array with anything else in it, such as `[1, 2]`, is not a table, and WAVE refuses it. This is true for an array that you type, for the result of an expression and for a value that a Function returns.

An array of rows looks like this:

::: design
**REQ-3.5.5.1**

**What counts as a table**: A value of a table-typed variable, input, output or setting is a table or a list whose every item is a row (a map of column name to cell). A list holding anything other than rows, such as `[1, 2]`, is not a table and is refused with the same type message as any other mismatch, whether it was typed, computed by an expression or returned by a Function; a list of rows is realized as a table before it is stored or handed on.

- **REQ-3.5.5.4** Serialization and Deserialization
- **REQ-3.5.5.4** Data-driven test iteration

Tables support bidirectional serialization for storage, transmission, and interoperability with external data sources.

**List-of-Dictionaries Serialization** (`to_list()` / `from_list()`): For interoperability with common data formats (JSON APIs, pandas-style data), tables convert to/from lists of row dictionaries:

::: details design
```
[
  {"id": 1, "name": "Alice", "active": true},
  {"id": 2, "name": "Bob", "active": false}
]
```

::: details
The first row decides the columns, their order and their types:

| Value in the first row | Type of the column |
|---|---|
| `true` or `false` | Boolean |
| A whole number | Integer |
| A number with decimals | Float |
| Anything else, also null | String |

The values in the other rows must fit these types. A cell can be null in any column.

In an expression, `Table.from_list(items)` makes a table from such an array, and `orders.to_list()` makes an array from the table `orders`. The array does not keep the types of the columns. To keep them, use `orders.to_dict()`, and `Table.from_dict(data)` to get the table back. That form names each column with its type, and then gives the rows:

::: design
The `to_list()` method produces this format for output. The `from_list()` class method creates tables from this format with automatic type inference:
- Boolean values in first row → boolean column
- Integer values in first row → integer column
- Float values in first row → float column
- All other values → string column

Column order in `from_list()` matches key order from the first row dictionary.

**Type Inference Behavior**: When creating tables from list-of-dictionaries format, column types are inferred from the first row's values. Subsequent rows must contain values compatible with the inferred types. None values are allowed in any column regardless of inferred type. This inference enables convenient table construction from untyped data sources while maintaining type safety after construction.

**Dictionary Serialization** (`to_dict()` / `from_dict()`): The canonical serialization format represents tables as dictionaries with explicit schema:

::: details design
```
{
  "columns": [
    {"name": "id", "type": "integer"},
    {"name": "name", "type": "string"},
    {"name": "active", "type": "boolean"}
  ],
  "rows": [
    [1, "Alice", true],
    [2, "Bob", false]
  ]
}
```

::: design
This format preserves complete type information and column ordering, enabling lossless round-trip serialization. The `from_dict()` class method reconstructs tables from this format.
:::

## Read a table in an expression

::: basics
An [expression](07-expressions.md) can read one cell, one row or a whole column. For example, `orders[0]['sku']` is the cell `sku` in the first row of the table `orders`.

::: details
Count rows and columns from 0. A negative number counts from the end: -1 is the last one, and -2 is the one before it. You can name a column by its name or by its number.

| Expression | What it gives |
|---|---|
| `orders[0]['sku']` | The cell in the column `sku` of the first row. |
| `orders[0][1]` | The cell in the second column of the first row. |
| `orders.cell(0, 'sku')` | The same cell as `orders[0]['sku']`. |
| `orders[-1]` | The last row. `orders.row(-1)` gives the same. |
| `orders.col('sku')` | An array of all cells in the column, empty ones included. |
| `len(orders)` | The number of rows. `orders.row_count()` gives the same. |
| `orders.col_count()` | The number of columns. |
| `orders.cell_count()` | The number of cells: rows times columns. |
| `orders.col_names()` | An array of the column names. |
| `orders.col_types()` | An array of the column types. |

An expression can also go through the rows, in order. This one gives the names of all active users: `[row['name'] for row in users if row['active']]`.

In a condition, a table with at least one row counts as true, and a table with no rows as false.

::: design
**REQ-3.5.5.3** Cell Access Patterns

Tables support multiple access patterns for reading and writing cell values, accommodating both positional and named access requirements.

**Row Access**: Accessing a table by row index returns a TableRowView, a read-only view of the row that supports further indexing by column name or column index:
- `table[row_idx]` returns TableRowView
- `table[row_idx][col_name]` returns cell value by column name
- `table[row_idx][col_idx]` returns cell value by column index

**Read-Only Row Views**: TableRowView prevents direct assignment through indexing syntax. Attempting `table[row][col] = value` raises TypeError with guidance to use `set_cell()` instead. This design prevents accidental mutations through chained indexing while maintaining intuitive read access patterns.

**Direct Cell Access Methods**:
- **cell(row_idx, col)**: Returns the cell value at the specified row and column (name or index)
- **set_cell(value, row_idx, col)**: Sets a single cell value with type validation
- **row(row_idx)**: Alias for `table[row_idx]`, returns TableRowView

**Column Extraction**:
- **col(col)**: Returns the entire column as a list of values. Accepts column name (string) or column index (integer). Enables column-wise operations with the expression helpers: `sum(table.col('amount'))`, `max(table.col('score'))`, `avg(table.col('score'))`; `max`, `min`, `sum` and `avg` skip empty cells (REQ-3.1.3.13).

**Iteration**: Tables support iteration over rows, yielding TableRowView for each row in order. This enables for-loop patterns: `for row in table: process(row['name'])`.

**Length and Metadata**:
- `len(table)` returns row count
- `row_count()` returns row count
- `col_count()` returns column count
- `cell_count()` returns total cells (rows * columns)
- `col_names()` returns list of column names
- `col_types()` returns list of column types as strings

**Boolean Evaluation**: Tables are truthy if they contain at least one row, falsy if empty. This enables conditional patterns: `if table: process(table)`.

**REQ-3.5.5.1**

Tables integrate with the computed variable and expression evaluation system, enabling tables to be used in expressions and enabling expression results to include table data.

**Table in Safe Builtins**: The Table class, TableRowView class, and ColumnType enum are included in the safe builtins whitelist for expression evaluation. This enables expressions to construct tables, access table data, and perform table operations within the sandboxed evaluation context.
:::

## Calculate with a column

::: basics
You can get the total, the average, the smallest or the largest value of a column. WAVE leaves out the empty cells.

::: details
Take the column with `col`, and give it to one of these functions:

| Expression | What it gives | When every cell is empty |
|---|---|---|
| `sum(orders.col('quantity'))` | The total. | 0 |
| `avg(orders.col('quantity'))` | The average. | Null |
| `min(orders.col('quantity'))` | The smallest value. | Null |
| `max(orders.col('quantity'))` | The largest value. | Null |

These four functions skip empty cells. `len(orders.col('quantity'))` counts every cell, also the empty ones. `sorted(orders.col('sku'))` gives the values in order.

An expression fails when it calculates with an empty cell, or compares it with `<`, `<=`, `>` or `>=`. `==` works on an empty cell. See [Null](09-null.md#null-in-expressions).

::: design
**REQ-3.5.5.1**

**Empty cells in column math**: A cell may be empty (null) in any column. The expression helpers `max`, `min`, `sum` and `avg` over a column skip its empty cells, so a column with gaps still gives the largest, smallest, total or average of the values it holds; a column with no value at all gives an empty value for `max`, `min` and `avg` and 0 for `sum`. Comparing an empty cell itself with `<`, `<=`, `>` or `>=`, or calculating with it, fails with the plain empty-value message of REQ-3.1.3.23 ([Null](09-null.md)).

**Column Operations in Expressions**: Table columns extracted via `col()` return standard Python lists, every cell included, enabling use of the expression helpers. `max`, `min`, `sum` and `avg` skip empty cells; when no cell holds a value, `max`, `min` and `avg` give an empty value (null) and `sum` gives 0:
- `sum(table.col('quantity'))` - sum of the non-empty values
- `max(table.col('score'))` - largest non-empty value
- `min(table.col('timestamp'))` - smallest non-empty value
- `avg(table.col('score'))` - average of the non-empty values
- `len(table.col('items'))` - count every cell, empty ones included
- `sorted(table.col('name'))` - sort column values
- `[row['name'] for row in table if row['active']]` - filtered extraction
:::

## Filter and sort rows

::: basics
Use `filter` to keep only the rows that you want, and `order_by` to sort them. Both give you a new table. The table that you started from stays the same.

::: details
**Filter**: Name the column first, by its name or its number, then compare: `orders.filter('quantity').greater_than(5)`. The type of the column decides which comparisons you can use:

| Type of the column | Comparisons |
|---|---|
| Integer, Float | `equals`, `not_equals`, `less_than`, `greater_than`, `less_or_equal`, `greater_or_equal` |
| String | `equals`, `not_equals`, `contains`, `does_not_contain`, `starts_with`, `ends_with`, `matches_regex` |
| Boolean | `is_true`, `is_false` |
| All types | `is_empty`, `is_not_empty`, `is_null`, `is_not_null` |

They mean the same as the operators of an [Assert](../../blocks/02-controls/04-assert.md), except `is_empty` and `is_not_empty`. In a filter, `is_empty` means the same as `is_null`, so it does not find empty text. `is_not_empty` means the same as `is_not_null`. The last six in the table take no value, so write `orders.filter('sku').is_null()`. WAVE refuses a comparison that the type of the column does not have, and the message names it. Write several filters one after the other to keep the rows that pass all of them.

An empty cell holds nothing to compare. These comparisons keep its row: `not_equals`, `does_not_contain`, `is_empty` and `is_null`. All others leave the row out.

A pattern for `matches_regex` can take very long on some texts. Only the run that uses it waits. The filter keeps the same rows in the same order, however long it takes. The filters of [CSV](../../blocks/09-data/01-csv.md) and [Excel](../../blocks/09-data/02-excel.md) work the same way.

**Sort**: Name one or more columns, the most important one first. For each column, `'asc'` puts the smallest value first, and `'desc'` the largest. Rows that are equal keep their order. Rows with an empty cell come last, in both directions.

You can put both in one expression, because each step gives a new table. This one keeps the large orders and sorts them, the largest first and then by `sku`:

```
orders.filter('quantity').greater_than(5).order_by(('quantity', 'desc'), ('sku', 'asc'))
```

::: design
**REQ-3.5.5.1**

Beyond the in-place mutation operations, the table type provides two non-mutating query operations that return a NEW table, leaving the source unchanged. Because each returns a table they chain fluently, and because one implementation backs them, a plugin's declarative sort/filter and a hand-written expression share identical semantics.

**Filtering**: filtering is two steps. `filter(column)` names a column, by name or zero-based index, and returns the comparison step; that step's operator selects the rows and returns a new table. The operator vocabulary is the type-appropriate set shared with the assertion control (equality, ordering, string containment / prefix / suffix, regex, emptiness, null), so a comparison means the same thing whether authored as a filter condition or an assertion, and an operator that does not apply to the column's type is refused by name. A null cell follows the check rule (REQ-3.1.3.25): equality, ordering, containment, prefix, suffix and regex operators do not keep its row, not equals and does not contain do, is empty keeps it and is not empty drops it, and is null and not null find or exclude it. The regex operator follows the matching rules of REQ-3.3.1.2, in an expression and in a CSV or Excel filter alike: a slow pattern holds up only its own run, and the filter keeps the same rows in the same order however long it takes. Filters chain to express conjunction: each successive filter narrows the previous result. Naming the column before the comparison is what lets the expression editor offer only the operators that column's type accepts.

A number column takes `equals`, `not_equals`, `less_than`, `greater_than`, `less_or_equal` and `greater_or_equal`; a string column takes `equals`, `not_equals`, `contains`, `does_not_contain`, `starts_with`, `ends_with` and `matches_regex`; a boolean column takes `is_true` and `is_false`; every column takes `is_empty`, `is_not_empty`, `is_null` and `is_not_null`.

In a filter, `is_empty` means the same as `is_null`, and `is_not_empty` the same as `is_not_null`. A cell with empty text holds a value, so `is_empty` does not keep its row.

**Ordering**: `order_by(keys)` returns a new table sorted by one or more column keys in priority order, the first key most significant, each carrying an ascending or descending direction. Sorting is stable, so equal keys preserve source order; missing cells sort last regardless of direction. Multiple keys in a single call express a composite ordering (primary, then tiebreakers).

**Non-mutating contract**: Both operations deep-copy the rows they carry forward, so the returned table shares no row storage with the source - mutating one never affects the other. This is the property that makes fluent chaining safe, and it distinguishes these query operations from the in-place row / column operations (REQ-3.5.5.2).

**Expression availability**: Both are ordinary table methods, callable inside expressions with no additional registration (see [Read a table in an expression](#read-a-table-in-an-expression)), and the expression editor offers them and the comparison step's operators as it does any other method. The ordering operation is named to avoid the mutation-guard vocabulary the expression validator applies to field expressions, so a chained filter-then-order expression is accepted on every expression surface.
:::

## Change a table

::: basics
An expression reads a table and never changes it. To change the rows in a run, use a [Python](../../blocks/06-system/02-python.md) Block. To change them by hand, [edit the variable](02-add-and-edit-a-variable.md).

::: details
WAVE refuses an expression that calls one of the methods that change a table:

- For rows: `add_row`, `insert_row`, `remove_row`, `set_row` and `clear`.
- For columns: `add_col`, `insert_col` and `remove_col`.
- For one cell: `set_cell`.

[`filter` and `order_by`](#filter-and-sort-rows) work in every expression, because they give a new table.

To add or change rows in a run, use a [Python](../../blocks/06-system/02-python.md) Block. Its script reads the table, builds the new rows and gives them back. A [Variable Setter](../../blocks/02-controls/11-variable-setter.md) can store a new table that an expression gives, such as a filtered one.

To change the rows and columns of a variable by hand, [edit the variable](02-add-and-edit-a-variable.md#rules-for-a-table).

::: design
**REQ-3.5.5.2** Row and Column Operations

The table type provides mutable operations for adding, inserting, and removing both rows and columns, enabling dynamic table construction and modification during workflow execution.

**Row Operations**:
- **add_row(values)**: Appends a row to the table. If the values list is shorter than the column count, remaining columns are filled with None. If values is None, all columns receive None.
- **insert_row(values, row_idx)**: Inserts a row at the specified index. Supports negative indexing where -1 inserts before the last row, -2 before the second-to-last, etc.
- **remove_row(row_idx)**: Removes the row at the specified index. Supports negative indexing.
- **set_row(values, row_idx)**: Updates multiple column values in an existing row starting from column 0. Extra values beyond column count are ignored; missing values leave columns unchanged.
- **clear()**: Removes all rows while preserving the column schema.

**Column Operations**:
- **add_col(values, name, col_type)**: Appends a column to the table. Default type is string. If values list is shorter than row count, remaining rows receive None.
- **insert_col(values, col_idx, name, col_type)**: Inserts a column at the specified index with negative indexing support.
- **remove_col(col)**: Removes a column by name (string) or index (integer). Supports negative indexing for index-based removal.

**Negative Indexing**: All row and column operations support Python-style negative indexing. Index -1 refers to the last element, -2 to the second-to-last, and so forth. This applies to both read operations (cell access, row retrieval) and write operations (insert, remove, set).

**Type Validation on Mutation**: All mutation operations validate values against column types before modifying the table. Invalid values are rejected with TypeError before any changes occur, ensuring tables always maintain type consistency.

To add or change rows in a run, use a Python Block: its script reads the table, builds the new rows and gives them back. A Variable Setter can store a new table that an expression gives.
:::

## Tables in the log and in reports

::: basics
Put a table in a text, such as the message of a [Log](../../blocks/06-system/04-log.md), and you see its columns with their names. WAVE cuts a large table and says how much is missing.

::: details
To print a table, put it in a text with an expression, such as `f"Found {orders}"` as the message of a [Log](../../blocks/06-system/04-log.md). It looks the same in the [Console](../09-run-and-debug/07-console.md), in the saved log and in a report.

The first line gives the full number of rows and columns. The names and the types of the columns follow, then the rows. Numbers stand on the right of their column, and all other values on the left:

```
Table (2 rows x 3 columns)
     id  name    active
integer  string  boolean
-------  ------  -------
      1  Alice   true
      2  Bob     false
```

The Log prints JSON text instead when the whole message is the table, as with the expression `orders`. The marker `{{ orders }}` in the message gives JSON text too.

WAVE cuts a large table, and always says so:

| What | Limit | Past the limit |
|---|---|---|
| Rows | The first 10 | A line says how many more there are. |
| Columns | The first 12 | A line says how many more there are. |
| Width of a column | 40 characters | The cell ends in `...`. |
| Text of a cell | 200 characters | The cell shows only the size of the text. |

To see the whole table, [inspect the variable](03-inspect-a-variable.md) and pick the view 'Code'.

WAVE masks a secret value before it sets the width of the columns. So the width does not tell how long the secret is. Neither the switch 'Reveal secrets in run output' nor the choice 'Always reveal' of a Block shows the secrets in such a table. When you clear a field in 'Mask specific fields' of a Block, the tables that this Block prints do show its value. See [Masking and reveal](../07-secrets/01-masking-and-reveal.md).

::: design
**REQ-3.5.5.1**

A table printed as text - in a log message, in the run console, in the persisted log, in a report - renders as aligned columns rather than a run of separated values. A title line states the table's true shape (its full row and column counts, whatever the rendering shows). Below it, one line of column names, one line of column types named in full, and one rule of dashes as wide as each column. Numeric columns (integer, float) are right-aligned; string and boolean columns are left-aligned. Every column is as wide as the widest thing in it - its name, its type name, or one of the shown cells - and the last column is never padded, so no line carries trailing whitespace.

A table inside an f-string, such as `f"Found {orders}"`, renders as aligned columns. A Log message whose whole value is a table prints it as JSON text, and so does a `{{ }}` piece of the message.

**Bounded, and never silently**: four bounds keep one block's output from flooding a console, and each one states what it left out. The rendering shows the first ten rows and then says how many more there are; it shows the first twelve columns and then says how many more there are; a single column is never wider than forty characters, and a cell over that width ends in an ellipsis; and a cell whose text runs past two hundred characters is replaced by a plain statement of its size, because past that length a fragment misinforms more than it informs. The whole table is always available unshortened in the variable inspection surface.

**Masked before measured**: a cell is masked while it is being rendered, against the run's secret registry for the block doing the rendering, and its width is measured from the masked text. A protected value therefore contributes the width of the placeholder and nothing else, so no column width and no alignment can disclose how long the real value was. Because masking happens first, every bound above cuts text that is already masked and can never strand a fragment that a later masking step would no longer recognize. A rendered table shows its at-rest form: a block's own declared per-field reveal still shows that block's cells, while a system-wide reveal does not reach inside a rendered table.

The choice 'Always reveal' of a Block does not reach inside a rendered table either.
:::

::: design
## Live updates

**REQ-3.5.5.1**

**WebSocket Push Optimization**: When tables are watched variables, WebSocket updates send summary payloads rather than full table data to prevent flooding: `{rows: M, cols: N, changed: true}`. Full table data is fetched on-demand when the user expands the variable view.
:::
