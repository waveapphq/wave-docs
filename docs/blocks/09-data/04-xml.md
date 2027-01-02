# XML

::: basics
XML reads an XML document and takes values out of it, such as the total of an invoice. You say which values you want with XPath, a language that points at places in an XML document.

Use it when a service answers in XML, or to check what an XML document contains.

::: details
XML reads an XML document and runs XPath queries on it. XPath is a language that points at places in an XML document. Use the Block for work like this:

- Read the XML response of a SOAP API or a REST service.
- Take single values out of a document, also from deep inside it.
- Check that a document has the structure and the content that you expect.

Its [window](../../guide/05-workbench/05-block-window.md) has these parts:

| Part | What you set there |
|---|---|
| XML Content | [The document](#set-the-xml). |
| Queries | [What to take out of it](#write-the-queries). |
| Output Mode | [How the results come back](#choose-the-output-mode). |
| Output Variables | The variables for [the outputs](#outputs-and-errors). |

For other formats, use [JSON](03-json.md) or [CSV](01-csv.md).

::: design
**REQ-3.4.1.11** XML processing with XPath support

The XML processing plugin provides comprehensive XML document parsing and querying capabilities through XPath expressions, enabling workflows to extract data from XML responses and validate XML structure.

**Plugin Purpose and Use Cases**: The XML plugin enables workflows to interact with XML data in structured ways. Primary use cases include parsing XML responses from SOAP APIs and REST services, extracting specific values from XML documents using XPath queries, validating XML document structure and content against expected patterns, transforming XML data into WAVE-compatible data types for workflow consumption, and querying complex nested XML hierarchies without manual string parsing. This plugin eliminates the need for brittle string manipulation when working with XML data.

The XML Parser is a data plugin that parses XML documents and executes XPath queries to extract values for workflow variables. Its config modal replaces the generic parameter table for queries with a purpose-built inline query editor, and provides a client-side XPath testing feature.

**Config Modal Layout**: The config modal organizes into four sections and a footer:

| Section | Content |
|---------|---------|
| Input Parameters | XML Content (a one-line value field, whose expand opens the shared "Edit value" sheet) |
| Queries | Custom inline query editor with add/delete rows |
| Output Mode | Combined / Individual option group |
| Output Variables | Standard output binding table (success, errors, results) |
| Footer | Changelog, Details, Profiles (left), Cancel/Save (right) |

The `queries` and `query_output_types` parameters are hidden from the generic parameter table and rendered by the custom query editor instead.
:::

## Set the XML

::: basics
'XML Content' holds the document. You can type it, or take it from a variable, such as one with the body of an HTTP response.

::: details
'XML Content' is text. Click the expand button beside it to open the [editor](../../guide/05-workbench/06-values-in-a-block.md#edit-a-long-text). The document can come from these places:

- **Your own text**: Type or paste the XML.
- **A variable**: Use a string variable that holds XML. The response body of an [HTTP](../03-network/01-http.md) Block and a file that [File I/O](../06-system/03-file-io.md) reads are both strings.
- **A template**: Mix fixed XML with values from the run. See [Templates](../../guide/06-variables/08-templates.md).

The document must be well-formed XML. When it is not, [the Block fails](#outputs-and-errors).

::: design
**REQ-3.4.1.11**

**XML Document Sources**: The plugin accepts XML content from multiple sources to support different workflow patterns. Direct string input enables processing of XML from previous plugin return values, HTTP response bodies, or file I/O operations. The input parameter accepts WAVE string variables containing XML text. Template mode allows constructing XML content with embedded expressions. This flexible input model integrates naturally with other plugins - HTTP plugins return response bodies as strings, file I/O plugins read files as strings, and variable references pass XML content between workflow steps.

**XML Parsing and Validation**: The plugin accepts XML content as string input and parses it into an internal representation for querying. The parser validates XML well-formedness during parsing, rejecting malformed XML with detailed error messages indicating parse failures, line numbers, and syntax issues. Namespace-aware parsing supports XML documents with namespace prefixes and declarations. XML parse errors are fatal - without a valid document, no queries can execute. The parse error is reported via the standard execution error mechanism.
:::

## Write the queries

::: basics
A query is an XPath expression and a name for its result. For example, `//item/text()` takes the text of each `item` in the document. Click 'Add Query' for each further query.

::: details
Each query is a row in 'Queries':

| Part of a row | What it does |
|---|---|
| XPath field | Holds the XPath expression, such as `//item/text()`. |
| `{x}` | Switches the XPath field between plain XPath and an expression. |
| 'Assign to' | Names the result. In the output mode 'Individual', it is the name of a variable. |
| Type | Sets [the type of the result](#choose-the-output-mode). It shows only in 'Individual'. |
| Play button | [Tests the query](#test-a-query). |
| Trash icon | Removes the row. |

**Add and delete.** A new Block starts with one empty row, and 'Add Query' adds another. The Block needs at least one query, so one row always stays.

**Names.** Each query needs a name of its own. When two rows have the same name, `Duplicate query name` shows below them, and 'Save' stays disabled until you change one. The [rules for a name](03-json.md#write-queries) are the same as in JSON.

**Syntax.** The window checks plain XPath while you type.

**Expressions.** Click `{x}` to work out the XPath in the run, with a Python [expression](../../guide/06-variables/07-expressions.md). The field then suggests your variables, and WAVE checks the XPath only in the run. Each row has its own `{x}`, so you can mix plain XPath and expressions in one Block.

**Speed.** The Block reads the document once and runs all its queries on it. So put the queries for one document into one Block. Simple paths run fast. Complex conditions, and queries that search the whole document, can take longer.

::: design
**REQ-3.4.1.11**

**Multiple Query Support**: A single plugin instance can execute multiple XPath queries against the same XML document, enabling efficient extraction of multiple values without re-parsing. Each query is configured with an alias (query name) and an XPath expression. All queries execute against the same parsed document. This multi-query capability supports workflows that need to extract several related values from complex XML responses such as extracting multiple fields from a SOAP response or gathering data from different sections of an XML configuration file.

**Inline Query Rows**: Each query row uses a two-line layout:

| Line | Content |
|------|---------|
| Line 1 | XPath expression input (full width) + expression toggle button |
| Line 2 | Alias/variable name field + type dropdown (individual mode only) + test button + delete button |

The XPath input provides a placeholder hint (`XPath expression (e.g. //item/text())`). The alias field label shows "Assign to" with placeholder "Result alias" in combined mode or "Variable name" in individual mode.

**Expression Toggle Per Query**: Each query's XPath field has its own expression toggle. When activated, the text input is replaced with a CodeMirror expression editor supporting variable autocomplete and Python expression syntax. Expression-mode queries cannot be tested client-side (test button is disabled).

**XPath Expression Fields and Per-Entry Expression Tracking**: Individual XPath entries within the queries map can be toggled between literal and expression mode independently. The expression tracking system uses dotted notation (`queries.alias_name`) to record which map entries are expressions. This enables mixing literal XPath queries (testable client-side) with dynamic expression-based queries (evaluated at runtime) in the same plugin instance.

**Add and Delete**: The "+ Add Query" button inserts a new empty row. The delete button removes a row. When only one query remains, its delete button is disabled (at least one query is required). An empty state starts with one empty row.

**Duplicate Alias Validation**: When multiple rows share the same alias/variable name, an inline alert appears below the affected rows with "Duplicate query name". This is a blocking validation error - the save action is disabled until duplicates are resolved.

**XPath Syntax Validation**: The query editor validates XPath syntax on change using a lightweight validation function. When XML content is available as a literal (not template/expression), the validator parses the XML to extract namespace declarations and builds a resolver, preventing false "unresolvable namespace" errors for prefixed queries. When XML is in template mode, namespace-dependent validation is deferred to runtime.

**Performance Considerations**: The plugin parses XML documents once and evaluates all configured XPath queries against the same parsed DOM, avoiding redundant parsing overhead. For workflows that need to query the same XML document multiple times across different blocks, consider consolidating queries into a single plugin instance. XPath evaluation performance depends on query complexity and document size - simple path expressions execute quickly while complex predicates or recursive queries may have higher overhead.
:::

## Names with a prefix

::: basics
Some XML names have a prefix, such as `inv:total`. Write the same prefix in your query. The document itself tells WAVE what the prefix stands for.

When 'XML Content' is a variable, click `{x}` on the query and put the path in quotes: `'//inv:total/text()'`.

::: details
A prefix such as `inv` stands for a namespace, which keeps apart elements with the same name. The Block reads the namespaces from the root element of the document. In a query, use the prefix that the root element declares.

For example, take this document:

```xml
<root xmlns:inv="http://example.com/invoice"><inv:total>99.50</inv:total></root>
```

The query `//inv:total/text()` finds `99.50`.

When 'XML Content' is plain text, the window reads the prefixes from it to check your queries. A prefix that the root element does not declare makes [that query fail](#outputs-and-errors).

When 'XML Content' is a variable, another expression or a template, the window cannot read the prefixes. A plain XPath with a prefix then shows an error, and 'Save' stays disabled, also when the XPath is right. You have two ways out:

- Click `{x}` on the query and write the XPath as an expression, in quotes: `'//inv:total/text()'`. WAVE then checks it only in the run.
- Use `local-name()` in place of the prefix, as in `//*[local-name()='total']/text()`. It finds the name with any prefix or with none.

A namespace can also have no prefix, as in `<root xmlns="http://example.com/invoice">`. A plain name such as `//total` does not find its elements. Use `local-name()` for them too.

::: design
**REQ-3.4.1.11**

**Namespace Handling**: XML documents frequently use namespaces for element disambiguation. The plugin auto-extracts namespace declarations from the root element (e.g., `xmlns:ex="http://example.com"` produces the mapping `{ex: "http://example.com"}`). These auto-extracted namespaces are used to resolve prefixed names in XPath expressions without requiring any user configuration. For example, given `<root xmlns:inv="http://example.com/invoice"><inv:total>99.50</inv:total></root>`, the query `//inv:total/text()` resolves correctly because the `inv` prefix is auto-extracted from the root element. A query names a namespace by the prefix the document declares on its root element.

A default namespace, declared with no prefix, has no name in a query. `//*[local-name()='total']` finds an element in it.
:::

## Test a query

::: basics
Click the play button of a query to try it before you run the Test. A window shows the type and the value that the query finds.

::: details
The play button runs the query on the current 'XML Content' in your browser, with no run. A window then shows the name of the query with the type and the value of its result.

For an element that has other elements in it, the test can show more text than [the run gives](#result-types).

When the query fails, the window says `XPath evaluation failed`. It names the error and gives the details. The error is one of these:

- `XML Parse Error`: The document is not well-formed.
- `Invalid XPath`: The query is wrong.

The play button is disabled in these cases:

- 'XML Content' is empty.
- 'XML Content' is a template or an expression, because its values come from the run.
- The XPath of the query is an expression.

::: design
**REQ-3.4.1.11**

**Client-Side XPath Testing**: Each query row has a test button (play icon) that evaluates the XPath expression against the current XML content entirely in the browser. The test button is disabled when: (a) the XML content is empty, (b) the XPath field is in expression mode, or (c) the XML content is in template mode (contains runtime expressions that cannot be evaluated client-side).

**Test Result Dialog**: Clicking the test button opens a dialog showing the evaluation result. Successful evaluations display the query alias, type, and value. Failed evaluations display the query alias, an "XPath evaluation failed" description, the error category (XML Parse Error or Invalid XPath), and the error detail message.
:::

## Result types

::: basics
WAVE picks the type of a result. A query that finds one place in the document gives a string. A query that finds several gives an array of strings.

::: details
WAVE turns each result into one of its own [types](../../guide/06-variables/05-value-types.md). The XPath of the query decides which one. A path such as `//item/text()` finds places in the document, and the result is the text of those places.

For an element, such as `//item`, the run gives only the text before its first child element. That text is often empty. To get all the text inside the first `item`, use `string(//item)`.

| What the XPath gives | Type of the result |
|---|---|
| A whole number, such as a count | Integer |
| A number with decimals | Float |
| A text | String |
| True or false | Boolean |
| One place in the document | String |
| Several places | An array of strings |
| No place | An empty array |

In the output mode 'Individual', WAVE converts the result once more, to [the type that you pick](#choose-the-output-mode).

::: design
**REQ-3.4.1.11**

**XPath Query Engine**: The plugin implements XPath expression evaluation enabling precise data extraction from parsed XML documents. Workflows provide one or more XPath expressions as a map parameter (query name to XPath expression). The plugin evaluates each XPath expression against the parsed XML document. XPath query results are automatically converted to WAVE-compatible types: text nodes become strings, numeric XPath results become integers or floats, boolean XPath results become booleans, a node-set of one node becomes a string (text content), and any other node-set becomes an array of strings (text content). This automatic type mapping enables natural consumption of XML data in subsequent workflow steps.

**XPath Test Evaluation**: The client-side evaluator uses the browser's native `DOMParser` and `document.evaluate` API. It parses the XML content, auto-extracts namespace declarations from root element attributes, builds a namespace resolver, and evaluates the XPath expression. Results are classified by XPath result type:

| XPath Result Type | WAVE Type | Display |
|-------------------|-----------|---------|
| Number (integer) | integer | Numeric value |
| Number (float) | float | Decimal value |
| String | string | Quoted string |
| Boolean | boolean | true/false |
| Node set (single) | string | Text content |
| Node set (multiple) | array | Indexed items [0], [1], ... |
| Empty node set | array | Empty array [] |
:::

## Choose the output mode

::: basics
'Combined' puts all results into one map. 'Individual' puts each result into a variable of its own, and you pick the type of each one.

::: details
'Combined', the default, gives one map, the output 'Results'. 'Individual' gives one variable for each query, and you pick its type. Both work as in JSON, where you find [the output modes](03-json.md#choose-the-output-mode) and [what WAVE converts to each type](03-json.md#types-of-the-results).

Only the words for the types in the map differ. In XML, the `type` of an entry is `string`, `int`, `float`, `bool` or `array`. So a check of a whole number compares `results["total"]["type"]` with `int`, not with `integer`.

::: design
**REQ-3.4.1.11**

**Output Modes**: The plugin supports two output modes that control how query results are structured:

- **Combined mode** (default): All query results are collected into a single `results` map. Each entry is keyed by the query alias and contains a map with `type` (the WAVE type) and `value` (the extracted data). Downstream steps access results via `results["alias"]["value"]`.

- **Individual mode**: Each query result is stored as a separate output variable using the query alias as the variable name. This mode supports optional type coercion - each query can declare an expected output type (string, integer, float, boolean) and the plugin converts the raw XPath result accordingly. Failed coercions produce an entry in the errors array without stopping other queries. Each query name is an output of the block while Output Mode is Individual, typed by the query's declared output type, or a string when that type is not set or the XPath is an expression, and the results output is not one then. A recipe captures a query only into the variable of the same name, written as the query name bound to itself, because the canvas binds each query to the variable it names; a recipe that captures it under another name is refused, and so is a query named success or errors, a repeated name, or a name that is not a valid variable name (REQ-5.2.7.3).

In individual mode, a query that finds several nodes or none fails, because its result is an array and an array cannot be converted.

In individual mode, query results are stored directly as named output variables (one per query) rather than in the results map.

**Output Mode Switching**: The Output Mode option group controls query row layout and output variable visibility:

| Mode | Line 2 Fields | Output Variables |
|------|---------------|------------------|
| Combined (default) | Alias + test + delete | success, errors, results |
| Individual | Variable name + type dropdown + test + delete | success, errors (no results - queries are outputs) |

In individual mode, the queries stay in their own section and each query row has a type dropdown (String, Integer, Float, Boolean) that controls backend type coercion. Query aliases in individual mode become output variable names with self-bound output bindings.
:::

## Outputs and errors

::: basics
When a query fails, the other queries still run, and the output 'Success' is false. When the document itself is not valid XML, the Block fails.

::: details
The Block has the outputs 'Success' and 'Errors' in both output modes, and 'Results' in 'Combined' only. They [hold the same as in JSON](03-json.md#choose-the-output-mode).

What happens on an error depends on where it is:

| What is wrong | What happens |
|---|---|
| The document is not well-formed XML. | The Block fails, and no query runs. The message says what is wrong and in which line. |
| The XPath of a query is not valid, or WAVE cannot find a prefix in it. | That query gets an entry in 'Errors', and 'Success' is false. The other queries still run. |
| In 'Individual', WAVE cannot convert a result to the type that you picked. | The same as for a wrong XPath. |

So a wrong query does not stop the Test. To notice one, check 'Success' or 'Errors' in an [Assert](../02-controls/04-assert.md). To go on after a document that is not valid, use a [Try / Catch](../02-controls/06-try-catch.md).

::: design
**REQ-3.4.1.11**

**Structured Return Data**: The plugin returns three standard output variables:

| Output | Type | Description |
|--------|------|-------------|
| success | boolean | True when all queries executed without errors |
| errors | array | Per-query error details as `[{query, error}]` - empty when all queries succeed |
| results | map | Query results map with `{alias: {type, value}}` entries (combined mode only) |

**Per-Query Error Collection**: XPath evaluation errors are handled per-query rather than failing the entire plugin. When a query produces an XPath syntax error, namespace resolution error, or other evaluation failure, that error is recorded in the `errors` array with the query name and error message. The remaining queries continue executing. The `success` flag is set to false when any query produces an error. This resilient approach ensures that one bad query does not prevent other valid queries from returning their results.

**Error Handling and Reporting**: The plugin distinguishes between fatal and non-fatal errors. XML parse errors are fatal - without a parsed document, no queries can execute. Per-query XPath errors (invalid syntax, unresolved namespaces, evaluation failures) are non-fatal and collected in the errors array. Type coercion failures in individual mode are also non-fatal. This structured error reporting enables workflows to distinguish between document-level failures (requiring error handling blocks) and query-level issues (which can be inspected via the errors array).
:::
