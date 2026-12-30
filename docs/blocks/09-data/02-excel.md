# Excel

::: basics
Excel reads a sheet of a spreadsheet file into a table, and writes a table into a sheet. Such a file is a workbook, and it can hold many sheets.

Use it to read test data from a spreadsheet, or to write results into a report.

::: details
The Excel Block converts between a workbook and a [table](../../guide/06-variables/06-tables.md). A workbook is a spreadsheet file, and it can hold many sheets. Use the Block to read test data from a sheet, or to write results into a report.

'Operation' sets what the Block does. 'Read', the default, makes a table from a sheet. 'Write' puts a table into a sheet. You can sort and filter the rows on the way.

Excel works on a file, while [CSV](01-csv.md) works on text in a variable. Both have the same settings for column types, sorts and filters.

::: design
**REQ-3.4.1.13** Excel parser plugin (XLSX/XLS support)

The Excel plugin converts between spreadsheet workbooks and WAVE's table type. It reads a sheet - optionally a cell range within it - into a typed table for downstream workflow consumption, and writes a table into a sheet of a workbook. It is the file peer of the CSV converter: the same table semantics, the same typing and transform controls, addressed at a file rather than at a text value.

Unlike the text parsers, the Excel plugin owns its file access. A workbook is a binary, multi-sheet document with no faithful representation as a string value, and every producer of a workbook inside a run - a downloaded response, a transferred file, a file written by an earlier step - already hands over a file. The plugin therefore resolves a workbook path through the same artifact, test-data, and absolute- or relative-path resolution the file I/O plugin uses, including its read-only Test Data rule, and performs no other file operations.

- Read one sheet of a workbook, chosen by name or position, into a typed table.
- Restrict the read to a cell range, with the header row addressed independently of that range.
- Type each column from the cells' own stored types, keep everything as text, or conform to a supplied table schema.
- Represent empty cells faithfully and choose how empty cells and type mismatches are handled.
- Optionally sort and filter the table, on the way in or on the way out.
- Report the workbook's sheet names, so a workflow can iterate every sheet.
- Write a table into a named sheet, creating the workbook or adding to an existing one.

The plugin performs one of two operations per instance. **Read** takes a workbook path and produces a table (plus row count, resolved schema, and the workbook's sheet names). **Write** takes a table and produces a workbook file. The workbook, sheet and sort/filter controls are shared; the range, typing, empty-cell and mismatch controls apply to Read, while the placement and existing-file controls apply to Write.

Operation starts as Read, Has header row and Write header row as on, and On type mismatch as Fail.

Input parameters and outputs render through the standard element-configuration table (info tooltip, parameter, type, value, expression toggle), with no bespoke Excel UI. The parameter list is flat: how cells become typed data is the element's purpose, not an advanced detail. The Transform section is the CSV converter's sort and filter builder, rendered for any element whose schema exposes a sort parameter, so the shared configuration body carries no per-plugin identity check.

UI components follow the Design System. Design decisions: XLS-1 through XLS-15.
:::

## Pick a workbook

::: basics
Give the path of the workbook, such as a file in Test Data or a file that an earlier Block made. The Block works with `.xlsx` and `.xlsm` files.

::: details
'Workbook' is required for both operations. It takes one of these paths:

- **An `artifact://` path**: A file in the [artifacts](../../guide/11-results/03-artifacts.md) of the run, such as one that an earlier Block made.
- **A `testdata://` path**: A file in [Test Data](../../guide/11-results/04-test-data.md#use-a-file-in-a-block). Blocks cannot write to Test Data, so this works for 'Read' only.
- **An absolute or a relative path**: Any other file on the WAVE host.

On the WAVE host, these paths work as in [File I/O](../06-system/03-file-io.md#paths). Excel does nothing else with files.

Inside a [Remote Execution](../04-remote/04-remote-execution.md), Excel shows the badge `L` and still runs on the WAVE host. So it takes `testdata://` and `artifact://` paths there too, and any other path names a file on the WAVE host. To read a workbook of the remote host, first download it with [SFTP](../04-remote/03-sftp.md).

The Block works with `.xlsx` and `.xlsm` workbooks. It refuses the older `.xls` format before it opens the file, and the message tells you to save the workbook as `.xlsx`.

Excel moves data only. It does not convert the formatting, styles, charts, images or macros of a workbook.

::: design
**REQ-3.4.1.13**

The plugin reads and writes the modern spreadsheet formats, macro-enabled workbooks included. The pre-2007 binary format is an unrelated file format internally; a workbook in that format is rejected during validation with a message naming the remedy, rather than failing obscurely inside the reader. Cell formatting, styling, charts, images, and macros are outside the plugin's scope: it converts data, and a macro-enabled workbook it writes to keeps whatever it already held.

Inside a Remote Execution the block still runs on the WAVE host, and its paths name files there, `testdata://` and `artifact://` paths included.
:::

## Choose the sheet and the cells

::: basics
Pick a sheet by its name or its position. When you pick none, 'Read' takes the first one. You can read the whole sheet or only a range of cells, such as `A1:F200`.

::: details
These settings tell 'Read' where the data is:

| Setting | What it does | Default |
|---|---|---|
| Sheet | The name of the sheet, or its position, counted from 1. | The first sheet |
| Range | The cells to read, such as `A1:F200`. | All cells that the sheet uses |
| Has header row | Takes the names of the columns from a row of the sheet. | On |
| Header row | The number of that row in the sheet. It shows only while 'Has header row' is on. | `1` |

The header row does not depend on the range. For example, with the names in row 1 and the range `A12:F12`, you read one row of data and still get named columns. In a loop, you can read one row after the other this way.

With 'Has header row' off, the columns take their letters from the spreadsheet: `A`, `B`, `C`.

To read every sheet, use the output 'Sheets'. It holds the names of all sheets. Go through it with a [For Each](../02-controls/05-loops.md#for-each), and read one sheet in each turn.

::: design
**REQ-3.4.1.13**

A workbook holds many sheets, so a sheet is selected per instance - by name, or by position when names are not stable. Selecting nothing reads the first sheet. Reading every sheet is expressed as a workflow: the sheet-names output feeds a loop that runs one read per sheet.

A range restricts the read to a rectangle in A1 notation; leaving it unset reads the sheet's used area. Real spreadsheets rarely place their data at the top-left corner, so the header row is addressed independently of the range: a read of a single data row far down the sheet still names its columns from the header row above. With no header row, columns take their spreadsheet letters, matching what the user sees in the spreadsheet application.
:::

## Column types

::: basics
The cells of a spreadsheet already have types, so WAVE takes each column's type from its cells. You can also read everything as text, or give the types yourself.

::: details
'Column types' has three choices for 'Read':

| Choice | What each column gets |
|---|---|
| Auto (the default) | The type of its cells: integer, float, boolean or string. A column with mixed cells gets the narrowest type that fits all of them. |
| String | Text for every cell. |
| Schema | The name and type of a column in the table variable that you pick in 'Schema source'. |

- Dates and times become text in the ISO 8601 form, because WAVE has no date type.
- A column with only empty cells is a string column.
- 'Schema' works as in [CSV](01-csv.md#column-types). WAVE finds each column by its name in the header row, or by its position when there is no header row.

A cell with a formula gives the result that is stored in the workbook. Some tools write formulas and never calculate them. Such a cell has no result, so WAVE reports it in the output 'Errors'. This way, you can tell a missing calculation from missing data.

::: design
**REQ-3.4.1.13**

Spreadsheet cells carry their own types, so typing is a mapping rather than an inference. A column-typing mode governs the result:

- **Auto** (default): each column takes the type of the cells it holds - numbers, whole numbers, booleans and text mapping to the corresponding column types, and a column of mixed types widening to the narrowest type that fits all of them. Dates and times become ISO 8601 text, WAVE having no date type. Columns that are entirely empty resolve to text.
- **String**: every column stays a string, each cell rendered as the spreadsheet displays it.
- **Schema**: a supplied table variable provides the column names and types, and the read data conforms to them exactly. Columns map by header name when a header row is present, otherwise by position.

A formula cell is read as its stored result. A workbook written by a tool that never computed its formulas carries no result for such a cell; that condition is reported in the errors output rather than silently returned as an empty cell, so a missing calculation is never mistaken for missing data.
:::

## Empty cells and type mismatches

::: basics
An empty cell becomes null, which means 'no value'. When you give the types yourself, a value may not fit. You choose if the Block then fails or goes on.

::: details
Two settings of 'Read' work as in [CSV](01-csv.md#empty-cells-and-type-mismatches), where you find each choice explained:

- **Empty cells**: An empty cell becomes [null](../../guide/06-variables/09-null.md), which is not the same as empty text. Pick 'Default' to get the default of the column type.
- **On type mismatch**: A cell may not fit the type that a schema gives it. With 'Fail', the default, the Block then fails. 'Skip row' leaves the row out, and 'Replace with default' puts in the default of the column type.

After a bad cell that did not fail the Block, 'Success' is false and the good rows are still in the table. 'Errors' has an entry for the cell, with `row`, `column` and `error`. The first row of data is row 0, whatever its number in the sheet. With 'Auto', every cell fits its column.

::: design
**REQ-3.4.1.13**

An empty cell becomes a null cell in every column by default, distinct from an empty string; an empty-value mode can instead substitute the column type's default. A null cell in a filter follows the check rule every block uses (REQ-3.1.3.25), with is null and not null among the operators.

A declared type (from-schema mode, or a filter's declared type) is enforced against the data; automatic typing is derived from the cells and never fails. When a cell will not fit a declared type, a mismatch mode chooses the reaction: fail the run, skip the offending row, or replace the cell with the empty-value default. Under a continue mode the offending cells are reported per row without aborting, and the operation reports overall failure while returning the rows that succeeded. This mirrors the CSV, JSON and XML parsers' fatal-versus-collected distinction.

Each entry of the errors has `row`, `column` and `error`, and `row` counts the data rows from 0, not the rows of the sheet.
:::

## Sort and filter the rows

::: basics
Put the rows in order, or keep only the rows that you need. This works for 'Read' and for 'Write'.

::: details
The part 'Transform' of the window has 'Sorts' and 'Filters', for both operations. You set them up [as in CSV](01-csv.md#sort-and-filter-the-rows). The first sort counts most, and a row stays only when it meets every condition of every filter.

'Read' sorts and filters the table that it returns. 'Write' does it to the rows that go into the sheet, and leaves the source variable as it was.

For 'Read' with 'Has header row' off, name a column by its letter, such as `B`.

For a rule that needs several columns at once, use an expression with the [operations of the table](../../guide/06-variables/06-tables.md#filter-and-sort-rows) itself. The setting 'Table' of 'Write' takes such an expression: click `{x}` beside it.

::: design
**REQ-3.4.1.13**

Either operation can optionally sort and filter the table it handles, using the same declarative Transform the CSV converter offers: an ordered list of sort keys applied in priority order, and per-column filter blocks whose conditions are always joined by AND, with no OR and no groups. Both are backed by the table type's own filtering and ordering operations, and both are stored and run in the one shape the CSV converter uses (CSV-12). Cross-column or set-based logic beyond this declarative surface is expressed with the table's fluent operations in an expression.
:::

## Write a table

::: basics
Pick the table, the workbook and the sheet. WAVE makes the workbook when it does not exist. When it exists, WAVE keeps its other sheets, unless you choose to replace the whole file.

::: details
'Write' has these settings:

| Setting | What it does | Default |
|---|---|---|
| Workbook | The file to write. It is required. | |
| Sheet | The name of the sheet to write. | `Sheet1` |
| Table | The table to write. It is required. Pick a table variable, or use an expression. | |
| Write header row | Writes the names of the columns as a row above the data. | On |
| Start cell | The cell for the top left corner of the table. | `A1` |
| If the file exists | What to do with a workbook that is already there. | Keep other sheets |

When the workbook does not exist, WAVE makes it. When it exists, 'If the file exists' has two choices:

- **Keep other sheets**: WAVE adds the sheet that you name. When the workbook has a sheet with this name, WAVE replaces that whole sheet. The other sheets stay, so several Blocks can build one report, sheet by sheet. You can also add a sheet to a workbook that has a cover page.
- **Replace the file**: WAVE writes a new workbook in place of the old one.

Numbers stay numbers in the workbook, and true and false stay booleans.

::: design
**REQ-3.4.1.13**

Write places a table into a named sheet, starting at a chosen cell so a table can be dropped into a prepared template beneath its titles, and optionally writes the column names as a header row above it. When the target file does not exist it is created. When it does exist, the default is non-destructive: the named sheet is added, or replaced if a sheet of that name is already there, and the rest of the workbook is left intact - so a run can assemble a multi-sheet report across several steps, or fill a sheet in a workbook that carries a cover page and branding. Replacing the whole file is an explicit choice.

Write takes Sheet as a name, never as a position, and writes to `Sheet1` when Sheet is blank.

Cell values are written in their native types, so numbers stay numeric and booleans stay boolean in the resulting workbook.
:::

## Outputs and failures

::: basics
'Read' gives you the table, the number of its rows and the names of all sheets. 'Write' gives you the path of the file. The Block fails when it cannot find the workbook to read.

::: details
| Output | Operation | Type | What it holds |
|---|---|---|---|
| Table | Read | Table | The rows, with a name and a type for each column. |
| Row Count | Read | Integer | The number of rows, after the sorts and filters. |
| Schema | Read | Array | The name and the type of each column. |
| Sheets | Read | Array | The names of all sheets, in the order of the workbook. |
| File | Write | String | The path of the workbook that WAVE wrote. |
| Success | Both | Boolean | For 'Read', true when every checked cell fits its type and every formula has a result. |
| Errors | Both | Array | For 'Read', the cells that do not fit their type, and the formulas with no result. It is empty when all went well. |

Under 'Output Variables', give the variable for each output in 'Assign to'. See [Block outputs](../../guide/06-variables/10-block-outputs.md).

The Block fails, and 'Read' gives no table, in each of these cases:

- The workbook to read does not exist.
- 'Write' gets a path in Test Data, which is read-only for Blocks.
- The file is not an `.xlsx` or `.xlsm` workbook.
- The sheet to read does not exist, or the range has none of the cells that the sheet uses.
- The workbook to read is above a limit.
- A filled cell does not fit the type of a [filter](01-csv.md#filters).

A workbook is a compressed file, so its content can be much larger than the file. 'Read' has these limits, so that a broken or harmful file cannot use up the WAVE host:

| What | Limit |
|---|---|
| The file | 50 MiB |
| Its content, not compressed | 500 MiB |
| The cells to read | 5,000,000 |

The message names the limit that the workbook is above.

No setting of this Block is a credential. WAVE masks secret values in its log lines, as it does for every Block. See [Masking and reveal](../../guide/07-secrets/01-masking-and-reveal.md).

::: design
**REQ-3.4.1.13**

Read returns:

| Output | Type | Description |
|--------|------|-------------|
| table | table | The rows and typed columns read from the sheet |
| row_count | integer | Number of rows in the returned table (after sort/filter) |
| schema | array | The resolved columns as name / type pairs |
| sheets | array | The workbook's sheet names, in workbook order |
| success | boolean | True when reading and every declared-type check succeeded |
| errors | array | Per-row problems (type mismatches under a continue mode, uncomputed formulas); empty on full success |

Write returns the path of the written workbook, a success flag, and any errors. Each output binds to a workflow variable through the standard output-binding surface.

- **Fatal errors**: a missing file, a path outside the permitted areas, an unsupported format, a sheet or range that does not exist, or a workbook exceeding the resource guards yields no table and fails the operation.
- **Per-row errors**: a declared-type mismatch under a continue mode, or a formula cell with no stored result, is collected in the errors output; reading continues and success reflects whether every row succeeded.

A workbook is a compressed archive whose expanded size is not evident from the file. The plugin bounds what it will open and what it will produce, and fails with a clear message when a workbook exceeds those bounds, so a malformed or hostile file cannot exhaust the backend. Reading streams the sheet and writing streams rows out, so a large sheet is never held twice in memory.

Read refuses a workbook over 50 MiB, one whose content is over 500 MiB when expanded, and a read of over 5,000,000 cells.

Secret masking and I/O logging are inherited from the plugin execution harness; the plugin carries no credentials and declares no secret fields.
:::

::: design
## Design decisions

| ID | Decision |
|----|----------|
| XLS-1 | The Excel plugin is a file-addressed converter between a workbook file and the WAVE table type - the file peer of the CSV converter (CSV-1). Two operations: Read (workbook -> table) and Write (table -> workbook). It owns file access, unlike CSV, because a workbook is binary and multi-sheet and cannot be carried in a string variable; paths resolve through the same `artifact://` / `testdata://` / absolute- or relative-path resolution File I/O uses. |
| XLS-2 | Formats: `.xlsx` and `.xlsm` are read and written. A pre-2007 `.xls` workbook is rejected at validation with an actionable message naming the fix (save as `.xlsx`), rather than failing obscurely inside the reader. |
| XLS-3 | The config uses the same three section groups as CSV (CSV-2): Input Parameters, Transform, Output Variables. Transform is offered on both operations (XLS-11). |
| XLS-4 | Read parameters, in order: Operation, Workbook (required), Sheet, Range, Has header row, Header row, Column types, Empty cells, On type mismatch. The list is flat with no collapsible groups - deciding how cells become typed data is this element's purpose, not an advanced detail, and the flat list keeps Excel reading identically to CSV (CSV-3). |
| XLS-5 | Sheet accepts a sheet name or a 1-based position. Blank selects the first sheet. |
| XLS-6 | Range accepts A1 notation (`A1:F200`). Blank selects the sheet's used area. |
| XLS-7 | Header row is an integer defaulting to 1, visible only while Has header row is checked. It is independent of Range, so reading a single data row still yields named columns (headers in row 1, Range `A12:F12`) - the pattern behind "loop, then read row N". With Has header row unchecked, columns take their spreadsheet letters (A, B, C), matching what the user sees in the spreadsheet application rather than CSV's positional `Column 0`. |
| XLS-8 | Column types is the CSV enumeration (CSV-4) - Auto (default), String, Schema - with Auto mapping each cell's stored type instead of inferring from text, since spreadsheet cells are already typed. Dates and times become ISO 8601 strings, WAVE having no date type. Empty cells (CSV-5) and On type mismatch (CSV-6) behave exactly as they do for CSV. |
| XLS-9 | A formula cell whose result was never stored by the writing application is reported in the errors output, never silently returned as an empty cell. |
| XLS-10 | Transform reuses the CSV Sorts and Filters sections verbatim (CSV-7 through CSV-10). The section renders whenever an element's parameter schema exposes a currently-visible sort parameter, so the shared config body carries no per-plugin identity check. |
| XLS-11 | Write parameters, in order: Operation, Workbook (required), Sheet, Table (required), Write header row, Start cell, If the file exists. Write carries the same Transform section as Read: its sorts and filters shape the rows on their way into the sheet and leave the bound source variable untouched. The Table parameter also carries the {x} toggle, so a table can be shaped inline instead. The CSV converter's Serialize operation follows the same rule, so the two converters never diverge. |
| XLS-12 | "If the file exists" governs an existing target: Keep other sheets (default - adds the named sheet, or replaces one of the same name, leaving the rest of the workbook intact, so a run can build a multi-sheet report or fill a template) or Replace the file. The non-destructive option is the default. |
| XLS-13 | Start cell (default `A1`) is where the table's top-left cell lands, so a table can be dropped into a prepared template beneath its titles. |
| XLS-14 | Outputs use the standard outputs table (CSV-11). Read: Table (Table), Row Count (Integer), Schema (Array), Sheets (Array of the workbook's sheet names, so a loop can walk every sheet), Success (Boolean), Errors (Array). Write: File (String, the written path), Success (Boolean), Errors (Array). |
| XLS-15 | The Excel element takes the grid Sheet icon, distinct from the CSV element's FileSpreadsheet; both stay in the Data category. |
:::
