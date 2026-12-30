# JSON

::: basics
JSON takes values out of JSON text. JSON is a form of text that holds data, such as the answer of an API or a configuration file.

Give the Block the text, and write one query for each value that you need. For example, a query can read the status of an order from the answer of an API.

::: details
The JSON Block reads a JSON document and runs queries on it. You write the queries in JSONPath, a language that points at places in a JSON document. Use it to take data out of the answer of an API, a configuration file or any other JSON text.

It does these things:

- It checks that the document is well-formed JSON.
- It runs one or more queries on one document.
- It gives each result with its type, and can convert it to the type that you need.

The window has four parts, in the order in which the Block works: 'JSON Content', 'Queries', 'Output Mode' and 'Output Variables'.

For other formats, use [XML](04-xml.md) or [CSV](01-csv.md).

::: design
**REQ-3.4.1.16** JSON parser plugin (read, parse, query with JSONPath)

The JSON Parser plugin provides JSON document parsing and JSONPath query capabilities for workflow automation. It enables workflows to extract structured data from JSON API responses, configuration files, and other JSON sources using standard JSONPath expressions.

- Parse JSON documents and validate well-formedness
- Execute multiple JSONPath queries against a single parsed document
- Return typed results with optional type coercion
- Collect per-query errors without stopping execution of other queries

**REQ-3.4.2.2** Plugin parameter definition

A query-parser configuration (JSON or XML) is organized into four sections in execution order, each a peer of the others: the input content, the queries, the output mode, and the output bindings. The content field is the only input parameter. The queries are their own section (an alias, a path that can itself be a literal or an expression, and - in individual output mode - a per-query result type). The output mode is its own section presenting the combined-versus-individual choice as a labeled option group, consistent with the branching-mode option group used by the assertion control; combined returns one results map, individual emits each query result as its own output variable. The output bindings (the parser's success, errors, and results outputs) are the final section, with the results binding hidden in individual mode. The output mode is a fixed enumeration, not an expression-bearing field.
:::

## Write queries

::: basics
Put the JSON text into 'JSON Content'. Then add a query: a path to the value, and a name for the result. The path `$.order.status` reads the field `status` inside `order`. You can test the path in the window, before you run anything.

::: details
'JSON Content' takes the document. Under 'Queries', click 'Add Query' for each further query. A query has two parts:

| Part | What you give |
|---|---|
| Path | The JSONPath to the value in the document, such as `$.order.status`. Click `{x}` to write an [expression](../../guide/06-variables/07-expressions.md) that gives the path during the run. |
| Assign to | The name of the result. |

Each query needs a name of its own. A name has only letters, numbers and underscores, and does not start with a number. You cannot save the Block while a name breaks this rule.

When the Block runs, it reads the document once and then runs all queries on it. Each query runs on its own, so a query that fails does not stop the others.

What a query gives depends on how many places its path finds:

| The path finds | Result |
|---|---|
| One value | That value, with its own type. |
| Several values, as with `$.items[*].name` | An array of the values. |
| Nothing | An empty array. This is not an error. |

The window helps you to get a path right. It checks the path while you type, and shows an error under the query. Click the play button to run the path in your browser. A window then shows the value that it found, with its type.

The run does not take a filter in a path, such as `$.items[?(@.price>1)]`. That query fails in the run, even when the test in the window shows a value. To pick items by a condition, read the whole array in the output mode 'Combined'. Then filter it with an [expression](../../guide/06-variables/07-expressions.md#write-an-expression) or a [Python](../06-system/02-python.md) Block.

The play button is disabled when 'JSON Content' is empty, a template or an expression. It is also disabled when the path is an expression.

::: design
**REQ-3.4.1.16**

The plugin follows a parse-once, query-many approach:

1. The JSON document is parsed once at the start of execution
2. All queries execute against the parsed document structure
3. Each query runs independently - a failure in one does not stop others
4. Results are collected and returned according to the configured output mode

Parse failures are fatal since there is no document to query. Individual query failures are non-fatal and captured in the errors array.

A path that finds one value gives that value. A path that finds several values gives an array of them, and a path that finds nothing gives an empty array and no error.

The plugin uses a dedicated query editor component in the configuration modal, following the same pattern as the XML Parser. The editor provides:

- Tabular query editing with alias and JSONPath expression per row
- Expression toggle per query for dynamic JSONPath expressions
- Client-side JSONPath testing using a browser-compatible evaluation library
- Result display dialog showing extracted values with type information
- JSONPath syntax validation with inline error feedback

A query name has only letters, numbers and underscores, does not start with a number and is used once. A name that breaks this blocks Save.

The test button is disabled when JSON Content is empty, a template or an expression, and when the path of the query is an expression.

UI components follow the Design System.
:::

## Choose the output mode

::: basics
'Combined' puts all results together in one map. 'Individual' puts each result into its own variable, so the next Blocks can use it by its name.

::: details
'Output Mode' decides how you get the results:

| Mode | What you get | Use it when |
|---|---|---|
| Combined (the default) | One output, 'Results'. It is a map with an entry for each query, and each entry holds the value and its type. | A later Block works with all results together. |
| Individual | One output for each query, with the name of the query. There is no output 'Results'. | You want each result in a variable. |

In 'Combined', each entry of the map holds `type` and `value`. When the map is in the variable `results`, the expression `results["status"]["value"]` gives the value of the query `status`. `type` is one of these words: `string`, `integer`, `float`, `boolean`, `array`, `map` or `null`.

In 'Individual', the name of a query is also the variable that gets its value. You can set a [type](#types-of-the-results) for each query. The output has the type that you set. It is a string when you set none, or when the path of the query is an expression.

Both modes also have these [outputs](../../guide/06-variables/10-block-outputs.md):

| Output | Type | What it holds |
|---|---|---|
| Success | Boolean | True when every query worked. |
| Errors | Array | An entry for each query that failed, with its name in `query` and the message in `error`. It is empty when no query failed. |

In a recipe, you capture a query of the 'Individual' mode only into the variable of the same name. The query cannot have the name `success` or `errors`. See [Capture outputs](../../guide/13-ai-assistants/02-recipes.md#capture-outputs).

::: design
### Combined mode (default)

**REQ-3.4.1.16**

All query results are returned in a single `results` map. Each entry contains type metadata and the extracted value. This mode is suitable when downstream logic processes all results together.

Each entry has the keys `type` and `value`, so `results["status"]["value"]` reads the value of the query `status`. The `type` is `string`, `integer`, `float`, `boolean`, `array`, `map` or `null`.

### Individual mode

**REQ-3.4.1.16**

Each query result is returned as a separate top-level output variable. Optional type coercion converts extracted values to the expected type (string, integer, float, boolean). This mode enables direct variable binding to query results. Each query name is an output of the block while Output Mode is Individual, typed by the query's result type, or a string when that type is not set or the query path is an expression, and the results output is not one then. A recipe captures a query only into the variable of the same name, written as the query name bound to itself, because the canvas binds each query to the variable it names; a recipe that captures it under another name is refused, and so is a query named success or errors, a repeated name, or a name that is not a valid variable name (REQ-5.2.7.3).
:::

## Types of the results

::: basics
In 'Individual' mode, you can say what type each result has: text, a whole number, a number with decimals, or true and false. WAVE converts the value for you.

::: details
You set the type of a query only in 'Individual' mode:

| Type | What WAVE converts |
|---|---|
| String (the default) | Any single value. A map becomes text, in the form in which WAVE prints it. True and false become the texts `True` and `False`, so pick Boolean when you want to check one. |
| Integer | Text that holds a whole number, and a float with a whole value. WAVE refuses a value with a fraction. |
| Float | Text that holds a number, and integers. WAVE refuses infinity and 'not a number'. |
| Boolean | The texts `true` and `false`, `yes` and `no`, `1` and `0`, and numbers. |

Integer and float values stay exact. When WAVE cannot convert a value, that [query fails](#when-something-fails).

WAVE cannot convert an array to any of these types. So in 'Individual', a query fails when its path finds an array, several values or nothing. Use 'Combined' for such a path.

::: design
**REQ-3.4.1.16**

When operating in individual mode, query results can be coerced to target types:

- **string**: Default, no conversion needed for scalar values. A map is written in WAVE's print form. Arrays cannot be converted.
- **integer**: Converts whole-number strings and floats to exact integers; a value with a fractional part is refused. Arrays cannot be converted.
- **float**: Converts numeric strings and integers to exact floats; NaN and infinities are refused. Arrays cannot be converted.
- **boolean**: Converts string values (true/false, yes/no, 1/0) and numeric values to boolean. Arrays cannot be converted.

Coercion failures are captured as per-query errors.

As a string, a true or false value reads `True` or `False`.

In individual mode, a query whose path finds nothing or several values fails, because its result is an array.
:::

## When something fails

::: basics
When the text is not valid JSON, the Block fails and no query runs. When one query fails, the others still give their results, and 'Success' is false.

::: details
| Problem | What happens |
|---|---|
| The document is not valid JSON. | The Block fails at once with a message that says what is wrong. No query runs. |
| The path of a query is not valid JSONPath. | 'Errors' gets an entry for the query. The other queries run, and 'Success' is false. |
| WAVE cannot convert a result to its type. | The same as for a path that is not valid. |

A query that fails does not fail the Block. To notice it in the Test, check 'Success' in a later Block, such as an [Assert](../02-controls/04-assert.md).

::: design
**REQ-3.4.1.16**

Two levels of error handling:

- **Fatal errors**: JSON parse failures halt execution immediately with a descriptive error. No queries run.
- **Per-query errors**: Invalid JSONPath expressions or type coercion failures are captured in the errors array. Other queries continue execution. The `success` flag reflects whether all queries succeeded.

Each entry of the errors array has the name of the query in `query` and the message in `error`.
:::
