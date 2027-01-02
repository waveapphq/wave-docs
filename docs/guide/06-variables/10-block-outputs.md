# Block outputs

::: basics
An output is a result that a Block gives, such as the status code of a request. Store it in a variable, and the Blocks that run later can use it.

::: details
A Block can give several results in one run. Each one is an output of its own, with a name and a type, so you do not have to take one long text apart. For example:

| Block | Outputs |
|---|---|
| A shell script | The exit code, the standard output and the standard error |
| A database query | The rows, the number of rows and the number of rows changed |
| An HTTP request | The status code, the headers and the body |

You choose which outputs go into variables. The page of each Block tells which outputs it has.

::: design
**REQ-3.1.3.6** Return values from plugins

The plugin return value system provides structured output capabilities enabling plugins to produce typed data that flows into the variable system for subsequent workflow consumption. This design establishes a consistent interface for plugin outputs while preserving type information across execution boundaries and enabling seamless integration with the hierarchical variable scoping model.

**Multiple Output Variables**: Plugins declare and return multiple named output variables in a single execution, enabling extraction of related but distinct data elements from one operation. A bash script might return status code, stdout content, and stderr content as separate variables. A database query might return row count, execution time, and result set as separate variables. An HTTP client might return status code, headers, and body as separate variables. This multi-variable pattern eliminates the need for artificial output concatenation or complex parsing in downstream steps, as each semantic output has its own type and identifier. Named output variables map directly to variable system identifiers enabling automatic population of workflow variables without intermediate extraction logic.
:::

## Store an output in a variable

::: basics
Open the window of the Block. Under 'Output Variables', type the name of a variable next to the output that you want to keep.

::: details
In the [window of the Block](../05-workbench/05-block-window.md), each output has a row under 'Output Variables'. Type or pick the name of a variable in 'Assign to'. The list offers only variables of a type that fits the output.

- **When**: WAVE stores the outputs after the Block is done.
- **Where**: In a Test, the outputs go into the variables of the Test. All Blocks in the Test can read them. In a [Function](../08-functions/index.md), they go into the variables and the outputs of that Function.
- **A variable that exists**: It gets the new value.
- **A new name**: It becomes a variable when you save the window. It has the type of the output, and holds null until the Block runs.
- **A name of another level**: 'Assign to' refuses `system`, `suite` and `regression`, and a name such as `suite.x`. An error shows under the name. See [Names that you cannot use](index.md#names-that-you-cannot-use).
- **The type**: The value keeps the type that the Block gave it.
- **Outputs with no variable**: WAVE does not keep them.
- **Secret**: Tick 'Secret' on the row to make the variable a [secret](../07-secrets/index.md).
- **The same variable again**: Each new value replaces the one before it. This happens when the Block runs in a [loop](../../blocks/02-controls/05-loops.md), or when two branches of a [Parallel](../../blocks/02-controls/07-parallel.md) write the same variable. A branch never reads a value that is only half written.

To set a variable to a value that is not an output, add a [Variable Setter](../../blocks/02-controls/11-variable-setter.md).

::: design
- **REQ-3.1.3.10** Store return values as variables for reuse
- **REQ-3.1.3.10** Variable assignment from return values

The variable assignment mechanism bridges the return value system with the hierarchical variable scoping system, enabling workflow steps to capture typed outputs from plugin executions into named variables for downstream consumption.

**Variable Naming and Mapping**: Assignment operations use explicit output-to-variable mapping. Workflows specify which plugin outputs to capture and what variable names to use, enabling selective storage and descriptive naming. Outputs not explicitly mapped are discarded. When the same variable name is assigned repeatedly (loops or parallel branches), each assignment overwrites the previous value.

**REQ-3.1.3.6**

**Integration with Variable Scoping**: Plugin return values integrate seamlessly with the hierarchical variable scoping system through variable assignment operations. When a workflow step captures plugin outputs into variables, those variables are created or updated in the appropriate scope (typically the test scope). The returned values become the variable values, preserving types through the assignment boundary. This integration unifies the return value system with the broader variable architecture rather than maintaining separate channels for plugin outputs and variable data.

A new name becomes a variable when the window of the Block is saved. The variable has the type of the output and holds null until the Block runs.

**REQ-3.1.3.10**

**Scope Target Selection**: Test-scoped assignment creates variables visible to all workflow steps in the test.

Inside a Function, an output goes into a variable or a declared output of that Function.

Each output row has a 'Secret' checkbox, which makes the variable of the row secret.

**Type Preservation Through Assignment**: The assignment operation transfers each value with its type into the variable system. Variables created through return value assignment are strongly typed, ensuring type information survives storage and retrieval across scope boundaries.

**REQ-3.4.3.8** Set variables during execution

**Reserved Name Enforcement**: The identifiers `system`, `suite`, and `regression` cannot be used as variable names. Variable name validation rejects these reserved names at creation time, preventing ambiguity between test-local variables and namespace references.

An output cannot be assigned to one of these names, or to a name such as `suite.x`. The window shows an error under the name.

**Atomic Variables for Concurrent Access**: All variables in the system are implemented with atomic access semantics: a read from a parallel branch never observes a half-written value. Atomicity is per variable access, not per block (REQ-3.2.3.4).
:::

## Types of outputs

::: basics
Each output has a type, such as text, a number or a table. WAVE never changes the type, so the text `"123"` stays text and does not become a number.

An array, a map or a table holds many values. An [expression](07-expressions.md) can read one value out of it.

::: details
An output has one of the seven [types of a variable](05-value-types.md). WAVE does not turn one type into another. The text `"123"` is different from the number `123`, and the text `"true"` is different from the Boolean `true`. An Integer is different from a Float too.

An [expression](07-expressions.md) can read one value out of an output that holds many:

- **Array**: The items keep the order in which the Block gave them, and the first item has the number 0. You can read one item, take a part of the array, or go through all items.
- **Map**: You read a value by its key. The keys can differ from run to run, so a key that you expect can be missing. They have no fixed order, so do not build a Test that depends on their order.
- **Table**: You can read a cell, a row or a whole column. [Tables](06-tables.md) tells how, and how to filter and sort the rows.

During a run, a map from a Block can hold a table. The types that you pick for the items of a saved array or map have no Table. See [Types of items in arrays and maps](05-value-types.md#types-of-items-in-arrays-and-maps).

::: design
**REQ-3.1.3.6**

**Return Value Structure and Type Preservation**: Each plugin execution produces a structured return value containing typed data elements organized in a map structure. The return structure maps output variable names to plain values, and each value keeps its own type: a string "123" stays distinct from an integer 123, and a string "true" stays distinct from a boolean true.

**Scalar Return Types**: Plugins support three fundamental scalar return types representing atomic values. String scalars represent textual data including empty strings, single characters, multi-line text, and formatted content. Numeric scalars encompass both integer values (whole numbers without fractional components) and floating-point values (numbers with decimal precision), with explicit type distinction between integers and floats preventing unintended precision loss or format changes. Boolean scalars represent logical true/false states with strict boolean semantics. Each scalar type has clear value domain boundaries and validation rules ensuring type safety. String values may undergo encoding validation ensuring proper UTF-8 representation. Numeric values may undergo range validation preventing overflow or underflow conditions. Boolean values accept only true or false rejecting numeric or string interpretations. Every type also holds null (see [Null](09-null.md)). This strict scalar type system prevents the ambiguity and implicit coercion behaviors that plague weakly-typed systems.

**Array Return Types**: Plugins return array types for ordered collections of elements where sequence matters and each element has its own type. Arrays maintain strict element ordering from plugin execution through variable storage to downstream consumption, enabling positional access patterns and order-dependent processing. Array element types are declared explicitly enabling type-safe element access and iteration. Arrays support nesting enabling multi-dimensional structures where an array's elements are themselves arrays, accommodating matrix-like data or hierarchical lists. Empty arrays are valid return values that keep the type array even when no elements are present. Arrays provide indexed access semantics where elements are retrievable by zero-based numeric position, enabling workflows to extract specific elements, slice ranges, or iterate sequentially. The array type system aligns with common programming language array semantics while maintaining explicit typing.

**Hash Return Types**: Plugins return hash types (also called maps or dictionaries) for unordered key-value collections where associative access matters and keys provide meaningful semantic labels. Hash keys are always strings providing human-readable identifiers for values, while hash values may be any supported type including scalars, arrays, nested hashes, or tables. This enables arbitrarily complex nested structures representing configuration hierarchies, structured records, or document-like data. Hash types support dynamic key sets where the exact keys present may vary based on runtime conditions or plugin logic, enabling plugins to return optional fields, conditional outputs, or extensible structures without rigid schema requirements. Workflows access hash values by key name using associative lookup semantics where a key either maps to a value or is absent. The hash type system prevents key collision through enforcement of unique keys within each hash scope while supporting multiple hash levels for hierarchical data. Hash ordering is undefined and not guaranteed across serialization boundaries, ensuring workflows do not depend on iteration order for hash contents.

**Table Return Types**: Plugins return table types for two-dimensional structured data with named columns and typed cells, providing spreadsheet-like data structures for test data, query results, and tabular outputs. Tables consist of column definitions specifying column names and data types (string, integer, float, boolean), combined with rows of data where each cell conforms to its column's type. This structure enables data-driven testing patterns where workflows iterate over table rows, extract specific columns, or transform tabular data. Table columns maintain strict ordering matching the column definition sequence, while rows maintain insertion order enabling positional row access. Column types enforce type safety for cell values with None allowed for any type to represent missing data. Tables support empty row sets (zero rows) while preserving column schema, enabling proper initialization of table variables and type-safe empty state handling. Cell access uses two-dimensional addressing combining row index and column name or column index, enabling both positional and named access patterns. Row access returns a read-only view that raises TypeError on assignment attempts, ensuring mutations go through explicit methods like `set_cell()`. Negative indexing is supported throughout (e.g., `t[-1]` for the last row, `t.col(-1)` for the last column). Tables are particularly valuable for plugins that parse structured file formats (CSV, Excel), execute database queries returning result sets, or generate multi-record outputs where each record shares a common schema. For filtering and sorting, workflows use the table's own `filter()` and `order_by()`; for aggregation, they use Python's built-in functions on column data (e.g., `sum(t.col('amount'))`, `max(t.col('score'))`). Unlike hashes which provide arbitrary key-value mapping, tables enforce schema consistency across all rows ensuring every row conforms to the declared column structure.
:::

## Empty, zero and null

::: basics
An output can be empty, zero or null, and these are three different things. Null means that there is no result. An empty table means that there is a result with no rows.

::: details
Null means that there is no result. The variable then holds null and keeps its type.

An empty text, array, map or table is a result, and so is `0` or `false`. The variable holds that value, not null. An empty table keeps its columns and their types.

So a Test can tell 'no result' from 'an empty result'. See [Null](09-null.md) for how to check for it.

::: design
**REQ-3.1.3.6**

**Null and Empty Value Semantics**: The return value system distinguishes between null values, empty collections (arrays with zero elements, hashes with zero keys, tables with zero rows), and zero-valued scalars (empty strings, numeric zero, boolean false). Null is a value of every type, distinct from empty and zero, and keeps the declared type, enabling workflows to distinguish between "no result" and "result with empty value." Empty collections are valid typed return values preserving collection type information while containing no elements, enabling proper initialization of collection variables and type-safe empty state handling. Empty tables preserve their column schema even with zero data rows, maintaining type information for all columns. Zero-valued scalars represent actual data values that happen to be empty or zero rather than absence of data. This three-way distinction enables precise modeling of optional outputs, conditional results, and initialization states without conflating different semantic meanings.

**REQ-3.1.3.10**

**Null and Empty Value Assignment**: A null output writes null into the bound variable, which keeps its declared type. Empty collections keep their type. Zero-valued scalars (empty strings, numeric zero, boolean false) create variables with those explicit values rather than null. This three-way distinction (null vs empty vs zero) propagates through assignment.
:::

## When a Block fails

::: basics
A Block that fails stores no outputs, unless you set 'On error' to 'Record and continue'. WAVE then stores them, with the error text, so you can see what went wrong.

::: details
Many Blocks have the setting 'On error', in the group 'Failure Handling'. It decides what WAVE stores after a failure:

| What happens | What WAVE stores |
|---|---|
| The Block passes. | All outputs that have a variable. |
| The Block fails, with 'On error' at 'Record and continue'. | All outputs that have a variable, also 'Error' and 'Reason'. The Block ends with a warning, and the Test goes on. |
| The Block fails, with 'On error' at 'Fail the block' (the default). | Nothing. |
| A Block without this setting fails. | Nothing. |
| You stop the run while the Block works. | Nothing, except for a script that runs on the WAVE host. |

When you stop a [Shell Script, a Shell Exec](../../blocks/06-system/01-shell-script-and-shell-exec.md) or a [Python](../../blocks/06-system/02-python.md) Block on the WAVE host, WAVE still stores 'Stdout', 'Stderr' and 'Exit Code'. They hold what the script printed so far and the exit code `137`. The variables that the script exports get no value.

Some errors fail a Block whatever you pick in 'On error', such as an empty 'Shell' in a Shell Script. The Block then stores nothing.

When WAVE cannot store an output, it treats this like a Block that fails.

::: design
**REQ-3.1.3.10**

**Assignment Operation Semantics**: Each plugin execution step may declare an assignment operation mapping return value output names to target variable names. The assignment specifies both source (output from the return value map) and destination (variable name in scope). Assignments execute atomically after plugin execution completes, regardless of success or failure status, ensuring both success outputs and error information are captured. Plugins that crash before producing return values skip assignments, but plugins that execute and produce return values (even with error status) always execute their assignments.

With 'On error' at 'Record and continue', a failed Block returns its outputs with Error and Reason, and they go into their variables. With 'Fail the block', the default, or in a Block without this setting, a failure returns no outputs and none is stored.

When a stop cuts off a Shell Script, a Shell Exec or a Python Block on the WAVE host, its Stdout, Stderr and Exit Code still go into their variables. Its variable exports do not.

**Return Value to Variable Flow Architecture**: Plugin execution produces typed return value map. Assignment maps outputs to variable names. Variables become visible in target scope. Assignment failures trigger the same error handling as plugin execution failures.
:::

## Checks before a run

::: basics
The type of an output must fit the type of its variable. If it does not, WAVE tells you before the Test runs.

::: details
WAVE knows the outputs of each Block and their types, so it checks them before a run starts:

- Each output that the Test uses must be an output of its Block.
- The type of the output must fit the type of the variable. Each output fits a variable of its own type. A Float output also fits an Integer variable.

WAVE does not round a Float that goes into an Integer variable. The variable then holds the number with its decimals, such as `2.5`. So use a Float variable for a Float output.

When a type does not fit, you see an error at once, and you cannot save or run the Test until you fix it.

::: design
**REQ-3.1.3.10**

**Assignment Validation**: Plugins declare return value types in their metadata, and the workflow validation engine verifies type compatibility before execution begins. The system validates that all referenced output names exist in the plugin's declared output schema. Type mismatches are surfaced as immediate validation errors preventing workflow save or execution.

A Float output fits a Float or an Integer variable. Any other output fits only a variable of its own type. WAVE does not round a Float output, so an Integer variable then holds it with its decimals.
:::
