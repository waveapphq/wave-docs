# Expressions

::: basics
An expression is a short piece of Python that works out a value. For example, `f"http://{host}:{port}/api"` builds an address from two variables.

Use one when a value depends on other values. You can give a variable an expression, or write one in a field of a Block.

::: details
An expression is a short piece of Python that gives one value. Use it to build a text, to calculate a number or to pick data out of a larger value. You need no script and no extra Block for that.

You can write an expression in all of these places:

- The value of a variable in the [Variable Manager](01-variable-manager.md). Such a variable is an expression variable.
- A [field of a Block](../05-workbench/06-values-in-a-block.md), and an input field of a Function Block.
- An entry of a [Variable Setter](../../blocks/02-controls/11-variable-setter.md).
- A condition of an Assert, If, Switch, While or Wait Until, and a filter of CSV or Excel.
- The `{{ }}` markers of a [template](08-templates.md).

An expression variable has the sign `{x}` wherever it shows, so you can tell it from a plain variable.

::: design
**REQ-3.1.3.13** Computed variables with expressions and runtime evaluation

The computed variable system provides dynamic value composition capabilities enabling workflows to define variables whose values are derived from other variables through expression evaluation at runtime. This design establishes a declarative expression language for variable interpolation and computation while maintaining type safety, scope integration, and efficient evaluation semantics that align with the hierarchical variable scoping model.

**Core Concept and Purpose**: Computed variables represent values that are not directly assigned but instead calculated from expressions that reference other variables. Rather than requiring explicit assignment operations or intermediate plugin executions to compose strings, format URLs, compute derived values, or construct complex data from constituent parts, workflows declare computed variables with expressions that describe how the final value should be constructed. The variable system evaluates these expressions at runtime when the computed variable's value is accessed, resolving variable references from the current scope context and producing the final value. This declarative approach eliminates boilerplate variable manipulation logic, enables clear expression of derived data relationships, and maintains a clean separation between data definition and data transformation.
:::

## Write an expression

::: basics
Write the names of your variables as they are, with no special marks around them. To put values into a text, start the text with `f"` and write each name in curly braces.

::: details
An expression follows the rules of Python. A variable is there by its name, with no marks around it.

| You want to | Write |
|---|---|
| Build a text | `f"{base_url}/{endpoint}"` |
| Build a connection string | `f"{protocol}://{host}:{port}/{path}"` |
| Calculate a number | `base_timeout * retry_count` |
| Clean up a text | `var.strip().upper()` |
| Count the items of an array | `len(items)` |
| Take one value from each row of a [table](06-tables.md#read-a-table-in-an-expression) | `[row['name'] for row in table]` |
| Add up a column of a table | `sum(my_table.col('amount'))` |

These rules help you to get the value that you expect:

- **Values in a text**: Start the text with `f"` and write each variable in curly braces.
- **Calculations**: You can add, subtract, multiply, divide and take the remainder. Multiplication and division come first, then addition and subtraction. Operations of the same rank go from left to right. Use parentheses to change the order.
- **Types**: Each value keeps its type. In a text that starts with `f"`, a number turns into text by itself, and a true or false value becomes `True` or `False`.
- **Arrays and maps in a text**: They turn into text too, but the text may not be useful.
- **Curly braces**: To show a curly brace in such a text, write it twice. `f"value is {{not_a_var}}"` gives `value is {not_a_var}`.
- **Quotes and backslashes**: Escape them as in Python.
- **No variable at all**: An expression can hold fixed values only. It then always gives the same value.
- **Empty**: An empty expression is not valid.

Keep each expression short. Break a long calculation into several expression variables, so that you can read each part.

::: design
**REQ-3.1.3.13**

**Expression Syntax**: Computed variable expressions are pure Python expressions evaluated at runtime. Variables from the current scope are available directly by name in the expression - no special delimiters or interpolation syntax is needed. When the expression evaluates, all variables from the active scope context are injected into the evaluation namespace, and the expression is executed via `eval()` with safe builtins. For string composition, Python f-strings provide natural interpolation: `f"http://{host}:{port}/api"`. For arithmetic, standard Python operators work directly: `base_timeout * retry_count`. This approach uses standard Python syntax familiar to developers and test engineers, eliminating custom interpolation syntax in favor of the language's native capabilities.

**String Composition**: The foundational use case for computed variables involves string composition where multiple string variables or string literals combine into a composite string value. Using Python f-strings, a base URL variable and an endpoint path variable compose into a full URL: `f"{base_url}/{endpoint}"`. A protocol, hostname, port, and path combine into a connection string: `f"{protocol}://{host}:{port}/{path}"`. A prefix, identifier, and suffix merge into a formatted key: `f"{prefix}_{identifier}_{suffix}"`. These string composition patterns eliminate the need for dedicated string concatenation plugins or bash scripts, enabling clean declarative expression of derived string values directly in variable definitions.

**Numeric Expression Evaluation**: Beyond simple string interpolation, computed variables support arithmetic expressions enabling numeric calculations directly within variable definitions. Expressions incorporate standard arithmetic operators for addition, subtraction, multiplication, division, and modulo operations on numeric variables. Numeric expressions resolve variable references to their numeric values, apply operators according to standard mathematical precedence rules, and produce numeric results. This numeric computation capability enables workflows to derive calculated values such as timeouts computed from base values and multipliers, offsets calculated from reference points and deltas, or totals accumulated from component values, all without requiring dedicated calculation plugins or scripting.

**Type-Aware Expression Evaluation**: The expression evaluation engine operates with awareness of variable types, preserving type information through interpolation and computation operations. When expressions reference typed variables, each value keeps its type, enabling appropriate handling based on types. String interpolation of numeric variables converts numbers to string representation automatically. Boolean variables referenced in string interpolation convert to Python's own `True` and `False` text. This type-aware behavior prevents ambiguity and type errors while maintaining intuitive semantics aligned with common programming language expectations.

**Operator Precedence and Expression Complexity**: The expression language supports standard operator precedence for arithmetic operations ensuring mathematical expressions evaluate correctly without requiring excessive parentheses. Multiplication and division operators have higher precedence than addition and subtraction, so expressions combine terms before adding them as mathematically expected. Operators of equal precedence evaluate left-to-right. Parentheses override default precedence enabling explicit grouping for complex calculations. While the expression language supports these standard mathematical semantics, the design intentionally limits expression complexity to maintain clarity and debuggability. Expressions spanning multiple lines, deeply nested parentheses, or complex logical operations are discouraged in favor of intermediate computed variables that break complex calculations into clear sequential steps. This design philosophy balances expressiveness with maintainability, ensuring expressions remain readable and understandable for test engineers.

**String Escaping**: Since computed variable expressions are pure Python, standard Python string escaping rules apply. Curly braces in f-strings are escaped by doubling: `f"value is {{not_a_var}}"` produces the literal string `value is {not_a_var}`. Backslashes, quotes, and other special characters follow standard Python string literal escaping conventions. No custom escape mechanism is needed.

**Boundary Conditions and Edge Cases**: The computed variable system handles various boundary conditions with well-defined semantics. Computed variables with expressions that reference only literals and no variables evaluate to constant values, essentially functioning as constant definitions. Computed variables with empty expressions are invalid and rejected during validation. Computed variables that reference arrays or hashes perform string interpolation by converting complex structures to string representations, though this pattern is discouraged as the string representation may not be semantically meaningful. Computed variables in parallel execution branches resolve variables from the test's live variables, which branches share (REQ-3.2.3.3). These boundary cases receive explicit handling ensuring predictable behavior across all workflow patterns.
:::

## Functions you can use

::: basics
An expression can call a set of Python functions, such as `len` to count items. Any other function gives an error.

::: details
Besides your variables, an expression can use these names:

| For | Names |
|---|---|
| Types | `str`, `int`, `float`, `bool`, `type` |
| Arrays | `len`, `sorted`, `reversed`, `range`, `slice` |
| Numbers | `abs`, `round`, `min`, `max`, `sum`, `avg` |
| Going through items | `map`, `filter`, `any`, `all` |
| Text | `format` |
| Fixed values | `True`, `False`, `None` |
| [Tables](06-tables.md) | `Table`, `TableRowView`, `ColumnType` |

Any other name of Python gives an error, such as `tuple`, `enumerate`, `zip`, `pow`, `divmod`, `chr` and `ord`.

WAVE also refuses these in every expression:

- Two underscores in a row, anywhere in the expression, such as `__class__`.
- A call to `import`, `exec`, `eval`, `compile`, `open`, `file`, `input` or `breakpoint`.
- A call to `globals`, `locals`, `vars`, `getattr`, `setattr` or `delattr`.

A variable can still have such a word in its name, as `my_import_var` does.

To build an array, a map or a set, write it out or use a comprehension such as `[x for x in items]`. WAVE refuses the calls `list()`, `dict()` and `set()`.

::: design
**REQ-3.1.3.13**

**Safe Builtins Whitelist**: The evaluation context contains only these explicitly allowed names:

| Category | Allowed Names |
|----------|---------------|
| Types | `str`, `int`, `float`, `bool`, `type`, `list`, `dict`, `set` |
| Collection operations | `len`, `sorted`, `reversed`, `range`, `slice` |
| Math functions | `abs`, `round`, `min`, `max`, `sum`, `avg` |
| Iteration helpers | `map`, `filter`, `any`, `all` |
| Formatting | `format` |
| Constants | `True`, `False`, `None` |
| Table types | `Table`, `TableRowView`, `ColumnType` |

Any name not in this whitelist raises `NameError` during evaluation, even if it's a valid Python builtin (`tuple`, `enumerate`, `zip`, `pow`, `divmod`, `chr` and `ord` among them). The canvas checks, the suggestion list and the Unused scan read the same list, so a name the canvas accepts is a name the run accepts.

**Table Types in Safe Context**: The Table class and related types are included in safe builtins to enable table operations within expressions:

```python
# Allowed: Table operations
len(my_table)                    # Row count
sum(my_table.col('amount'))      # Column aggregation
[row['name'] for row in table]   # Row iteration
```
:::

### Empty items

::: details
`min`, `max`, `sum` and `avg` skip empty (null) items. So `max(t.col('x'))` reads only the cells that hold a value. When no item is left, `min`, `max` and `avg` give null, and `sum` gives 0.

`len` and `t.col()` count and return every cell, also the empty ones. See [Null](09-null.md) for what null does elsewhere.

`avg` gives the mean as an exact decimal. It belongs to WAVE and not to Python, so a [Python](../../blocks/06-system/02-python.md) script does not have it.

::: design
**REQ-3.1.3.13**

**Empty items in min, max, sum and avg**: `max`, `min`, `sum` and `avg` skip empty (null) items, so `max(t.col('x'))` over a column with empty cells reads the cells that hold a value. `avg` is WAVE's own helper, not a Python builtin: it gives the mean of the items that hold a value as a WAVE float, an exact decimal (REQ-3.1.3.14). When no item is left, because every item is empty or the list is empty, `max`, `min` and `avg` give an empty value (null) and `sum` gives 0. `len` and `t.col()` count and return every cell, empty ones included. `avg` is offered by the expression suggestion list, not by the Python script editor's, because a Python script has no `avg` builtin.
:::

## Use other variables

::: basics
An expression can read any variable of the Test, also one that is an expression itself. Two expressions cannot need each other, because neither could ever get a value.

::: details
| Variable | How an expression reads it |
|---|---|
| Of the Test | By its name, such as `host`. |
| Of a Suite, a Regression or the system | With the [level](index.md#read-a-variable) in front, such as `system.timeout`. |
| Of a [connection profile](../12-connection-profiles.md#use-a-profile-in-a-block) of the Block | With the alias in front, such as `db.host`. |

A variable of a Suite, a Regression or the system is never an expression itself. An expression inside a [Function](../08-functions/index.md) reads only the variables, inputs and outputs of that Function.

An expression variable can read other expression variables. WAVE works out the inner ones first, at any depth, so you need not put them in order.

A name that the expression makes for itself is not a variable. In `[x for x in items]`, `x` belongs to the expression and only `items` must exist. The same holds for the names after `lambda`.

::: design
**REQ-3.1.3.13**

**Scope Resolution for Referenced Variables**: Computed variables exist only at test scope. Their expressions reference test variables by name and suite, regression and system variables through namespace objects (REQ-3.1.3.2), and each reference resolves at runtime when the expression evaluates.

A Block's expression reads a parameter of a connection profile through the alias of the profile, such as `db.host`. An expression inside a Function reads only the Function's own variables, inputs and outputs.

**Nested Computed Variable References**: Computed variables can reference other computed variables in their expressions, enabling layered composition where base computed variables provide intermediate values that higher-level computed variables build upon. When a computed variable A's expression references computed variable B, evaluating A triggers evaluation of B, which in turn produces its value based on current variable values in scope. This transitive evaluation propagates through multiple levels of computed variable dependencies, enabling complex derived value chains without requiring explicit ordering or manual evaluation sequencing. The evaluation engine handles nested evaluation transparently, ensuring each computed variable in the dependency chain evaluates based on current values of all transitively referenced variables.
:::

### Circles

::: details
Two expression variables make a circle when each one needs the other, directly or through more variables. The [window of the variable](02-add-and-edit-a-variable.md#save) does not save a circle, and WAVE refuses to start a run with one. The message names the variables and the way from one to the next.

::: design
**REQ-3.1.3.13**

**Circular Dependency Detection and Prevention**: The computed variable system must prevent circular dependency scenarios where computed variable A's expression references computed variable B, and computed variable B's expression references computed variable A, either directly or through a chain of intermediate computed variables. Such circular dependencies would cause infinite evaluation loops where each variable's evaluation triggers the other's evaluation indefinitely. The system detects circular dependencies during workflow validation through static dependency graph analysis: the validation engine parses all computed variable expressions, identifies all variable references in each expression, constructs a directed graph where edges represent dependency relationships between computed variables, and applies cycle detection algorithms to identify any circular paths in the graph. When circular dependencies are detected, workflow validation fails immediately with a clear error message identifying the variables involved in the dependency cycle and the reference chain forming the circle. The same cycle detection runs at every other entry point where computed variable definitions are introduced or modified, including the variable management API endpoints that set or update variables on a scope. The storage layer therefore cannot reach a state with circular dependencies regardless of which path was used to introduce the definition, and the runtime evaluation guard additionally detects any cycle introduced after validation, so no evaluation runs in an infinite loop.
:::

## When WAVE works out the value

::: basics
WAVE works out an expression variable when something reads it for the first time in a run. It then keeps that value.

::: details
WAVE works out an expression variable once, at the first read, and keeps the result:

- The expression sees the values that the other variables have at that moment, with every change that came before.
- A change to those variables after the first read does not change the result.
- When nothing reads the variable, WAVE never works it out.

In [parallel branches](../../blocks/02-controls/07-parallel.md), an expression reads the variables of the Test that all branches share.

The result must fit the type of the variable, or the Block that reads it fails. For example, `10 / 2` gives a Float, so it does not fit an Integer variable.

When a Block writes a value to an expression variable, that value replaces the expression in the run. So you can start with an expression and set a fixed value when you need one.

When you [inspect the variable](03-inspect-a-variable.md#change-the-view), you can switch between the expression and its result. Before the first read, WAVE tells you that the variable has no result yet.

::: design
**REQ-3.1.3.13**

**Evaluation Timing and Lazy Evaluation**: Computed variable expressions are evaluated lazily at the point when the variable's value is accessed rather than eagerly when the variable is defined or when referenced variables change. This lazy evaluation strategy provides several benefits: expressions only evaluate when actually needed, avoiding computation overhead for unused variables; an expression sees the values of referenced variables as they are at first access, including updates made before then; evaluation happens in the runtime scope context ensuring proper variable resolution from the active scope hierarchy. Lazy evaluation means that a computed variable defined early in a workflow but accessed later will use the values of referenced variables as they exist at access time, not definition time. If referenced variables are modified between definition and access, the computed variable's evaluation incorporates those modifications automatically. A computed variable is evaluated once, at first access, and the result is kept.

The result must fit the declared type of the variable, else the Block that reads the variable fails.

**Integration with Variable Assignment**: Computed variables store expressions rather than direct values. When assignment operations target computed variables (unusual but permitted), the assignment replaces the expression with a direct value and converts the variable from computed type to the assigned value's type. This conversion enables workflows to initially define variables as computed but override them with direct assignments when specific values are needed, providing flexibility for default-with-override patterns.

**Debugging and Introspection Support**: The variable watching UI and debugging interfaces provide special support for computed variables, giving developers access to both the source expression and the evaluated result. A computed variable carries a clear expression indicator wherever it appears, and its per-variable inspect surface offers the source and the evaluated runtime value as explicit, switchable views: the source view shows the original expression text, while the evaluated views render the realized value exactly like a regular variable of the declared type. A computed variable that has not yet been referenced - and therefore has not evaluated - presents an explicit not-evaluated state rather than a stand-in value. During step-through debugging, when execution pauses and variable state is inspected, computed variables display with the same indicators, distinguishing them from regular assigned variables.
:::

## An expression only reads

::: basics
An expression never changes your data. To change a variable, use a Variable Setter or a Python Block.

::: details
Every Block that uses a variable shares its value, so an expression must not change what it reads. This holds in every place where you can write one.

| In an expression | What happens |
|---|---|
| A method that changes a value in place, such as `.append()`, `.pop()` or `.sort()` | WAVE refuses it. |
| An assignment: `x = 5`, `x += 5` or `x := 5` | WAVE refuses it. |
| An operation that gives a new value, such as `sorted(items)` | It works. The variable stays as it was. |

WAVE looks for such a method when you save the Test, and again in the run. The message names the method and says what to use instead. When you save, it also names the Block and the field, or the variable.

To change a variable, use a [Variable Setter](../../blocks/02-controls/11-variable-setter.md). When one expression is not enough, use a [Python](../../blocks/06-system/02-python.md) Block.

::: design
**REQ-3.1.3.13**

Every place an author writes an expression is a read. That covers a Block's expression fields and `{{ }}` template markers, the per-entry values of a Variable Setter, expression and template variables in the Variable Manager, assertions and every If, Switch, While and Wait Until condition, every CSV and Excel filter condition, and a Function Block's input fields. None of them may change the data they inspect, because the value a Block reads is shared with every other Block holding the same variable. Changing a variable is the job of the Variable Setter Block, or of the Python Block for anything a single expression cannot express.

The rule is a single check over the expression's parsed form: a call to a method that changes its receiver in place, or a call to one of the mutable-data constructors, is refused. Building data from a literal or a comprehension is unaffected, and so is any operation that returns a new value rather than changing an existing one.

The rule is enforced twice. At save, the validator walks the same fields, markers and variable declarations it already walks for undeclared references, and refuses the write with a user-actionable error that names the Block and the field. At run, the expression evaluator refuses again, so a test that reached storage another way still cannot change a variable through a read. The refusal an author reads names the offending method or function and says what to use instead; it never nests quotes and never cites security as the reason, because the reason is that the surface only reads.
:::

## Use the editor

::: basics
While you type a name, a list shows the variables and functions that fit. Press `Tab` to take one, or `Esc` to close the list.

::: details
Press `Ctrl+E` in an expression field to open the full editor. In a Block, the two diagonal arrows beside the field do the same. 'Apply' or `Ctrl+Enter` puts your text back into the field.

The suggestion list offers the names of your variables and the functions that you can use. It works the same in every expression field, in the `{{ }}` markers of a [template](08-templates.md) and in the editor for [Python](../../blocks/06-system/02-python.md).

| What you do | What the list does |
|---|---|
| Type a name, or a dot after a name | It opens. |
| Type the words of a text in quotes | It stays closed. |
| Type a space, a closing quote, a number or an operator | It stays closed. |
| Press `Ctrl+Space` | It opens, wherever the cursor is. In a template, the cursor must be inside a marker. |
| Press `Tab` or `Enter` | It puts in the selected name. |
| Press `Esc` | It closes, and the window behind it stays open. |

For a table variable, the list also offers the names of the columns. It opens when you type the opening quote in one of these places:

- `t[<row>]["` or `t[<row>]['`
- `t.col("`
- `t.cell(<row>, "`

The column names stand under 'Fields', each with its type when WAVE knows it. They come from the initial value of the table, or from the value that the last run left. When the table has no known value, the list offers no columns.

::: design
**REQ-3.1.3.13**

**Suggestion List**: One rule decides when the suggestion list opens while the author types, in every expression field, in `{{ }}` template bodies and in the Python editor's name catalog, which all share one completion source. The list opens only when the cursor ends a name being typed or follows a dot. It does not open inside a string literal, or after a space, a closing quote, a digit or an operator, so typing a literal, a comparison or the end of an expression never raises a list over the controls below the field, such as Save in the Edit variable window. Ctrl+Space opens the list anywhere, and Esc closes it. The one exception is a table variable's column places, below, where typing the opening quote opens the column list.

Enter takes the selected name too. `Ctrl+E` in an expression field opens the full editor, where Apply or `Ctrl+Enter` puts the text back into the field.

**Table Column Suggestions**: After a table variable, the list offers the table's columns in the places a column name goes: inside `t[<row>]["` and `t[<row>]['`, and in the column argument of `t.col("` and `t.cell(<row>, "`. Typing the opening quote in one of these places opens the list. The names come from the table variable's value as the Workbench holds it, its initial value or the value the last run left; when no value is known, no column is suggested. The list keeps the existing `Fields` header, and each column shows its type when the table declares one, otherwise the type of the first row's value in that column, otherwise no type.
:::

## Errors in an expression

::: basics
WAVE checks an expression while you type and underlines a problem. Point at the line to read what is wrong. A red line is an error, and an amber line is a warning.

::: details
The editor marks a problem at once, and the message shows when you point at it:

| Problem | Line | Message |
|---|---|---|
| A variable that does not exist | Amber | `Variable 'my_vra' is not defined. Did you mean 'my_var'?` |
| An operator that does not fit the types | Amber | `Cannot use '+' with str and int - use str() to convert` |
| A function that expressions do not have | Red | `Function 'custom_func' is not recognized` |
| A function that WAVE refuses | Red | `Function 'eval' is not supported in expression context` |
| An assignment | Red | `Assignment statements are not allowed in expressions - use Var Setter control instead` |
| A bracket that is missing or too many | Red | `Unbalanced braces: unexpected }` |
| A method on a number | Red | `Numbers cannot have methods - use a variable instead` |
| A method that does not fit the type of the variable, such as `.upper()` on an array | Red | `'upper' is not a valid method for type 'array'` |

The editor offers a similar name only when it differs by one or two letters. It reads a name inside plain quotes as text, not as a variable.

In the full editor, the messages also show under the text, and 'Apply' stays off while one of them is red. In a Block's window, the first message also shows in amber under the field, and you can still save the window.

When the part of WAVE that checks expressions does not load, the editor says that it did not check yours.

::: design
**REQ-5.2.4.8** Client-side expression validation

The frontend provides comprehensive expression validation for expression-mode parameter fields and computed variable definitions. This client-side validation provides immediate feedback without requiring backend round-trips, improving the editing experience.

**Validation Categories**: Expression validation detects three types of issues:

| Category | Code | Severity | Description |
|----------|------|----------|-------------|
| Unknown variable | `unknown_variable` | Warning | Variable not in available variables list |
| Invalid function | `invalid_function` | Error | Function not in allowed builtins |
| Blocked function | `blocked_function` | Error | Security-blocked pattern detected |

**Expression Classification**: The validator identifies expression types for appropriate validation:

| Pattern | Example | Classification |
|---------|---------|----------------|
| Simple variable | `my_var` | Variable reference |
| Method chain | `var.strip().upper()` | Method call |
| Function call | `len(items)` | Function invocation |
| Arithmetic | `a + b * c` | Binary operation |
| Comprehension | `[x for x in items]` | List comprehension |
| Lambda | `filter(lambda x: x > 0, items)` | Lambda expression |

**Variable Name Suggestions**: When an unknown variable is detected, the validator suggests similar variable names using Levenshtein distance:

| Setting | Value | Purpose |
|---------|-------|---------|
| Maximum distance | 2 | Catches typos, not unrelated names |
| Suggestion limit | 1 | Only the closest name is offered |

For example, `my_vra` with available `my_var` produces: "Variable 'my_vra' is not defined. Did you mean 'my_var'?"

**Local Scope Detection**: The validator correctly identifies local variables that should not trigger undefined variable errors:

| Construct | Local Variables | Example |
|-----------|-----------------|---------|
| List comprehension | Loop target | `[x.name for x in items]` - `x` is local |
| Dict comprehension | Key and value targets | `{k: v for k, v in pairs}` - `k`, `v` are local |
| Generator expression | Loop target | `(x for x in items)` - `x` is local |
| Lambda parameters | All parameters | `lambda x, y: x + y` - `x`, `y` are local |
| Tuple unpacking | All unpacked names | `[a + b for a, b in pairs]` - `a`, `b` are local |

**Keyword Argument Detection**: Named arguments in function calls are not variable references:

```
sorted(items, key=name, reverse=True)
#             ^^^       ^^^^^^^
#             These are keywords, not variable references
```

**Type-Aware Method Validation**: The validator checks method compatibility with variable types when type information is available:

| Variable Type | Valid Methods | Invalid Example |
|---------------|---------------|-----------------|
| string | `.strip()`, `.upper()`, `.split()` | `.append()` (list method) |
| array | `.index()`, `.count()`, `.copy()` | `.upper()` (string method) |
| integer | None (use functions) | `.upper()` (string method) |

**Security Pattern Blocking**: The frontend mirrors backend security rules:

| Pattern Type | Examples |
|--------------|----------|
| Dunder access | `__class__`, `__import__` |
| Dangerous functions | `import`, `exec`, `eval`, `open` |
| Introspection | `globals`, `locals`, `vars` |
| Attribute manipulation | `getattr`, `setattr`, `delattr` |

**Syntax Validation**: The validator rejects invalid Python constructs:

| Rejected Construct | Example | Error |
|--------------------|---------|-------|
| Assignment statement | `x = 5` | "Assignment statements are not allowed in expressions - use Var Setter control instead" |
| Walrus operator | `x := 5` | "Assignment expressions (:=) are not allowed - use Var Setter control instead" |
| Unbalanced brackets | `func(arg}` | "Unbalanced braces: unexpected }" (likewise for parentheses and brackets, with "missing" when a closing one is absent) |
| Invalid method call | `1.upper()` | "Numbers cannot have methods - use a variable instead" |

**String Literal Handling**: Variable references inside string literals are not validated as variables:

```
f"Hello {name}"  # 'name' inside f-string IS a reference
"name"           # 'name' inside regular string is NOT a reference
```

**Validation Result Format**: Each validation issue includes:

| Field | Type | Purpose |
|-------|------|---------|
| type | `"unknown_variable"`, `"invalid_function"`, `"blocked_function"` or `"not_validated"` | Issue classification; `not_validated` means the parser never loaded, so nothing was checked |
| from | number | Start position in expression |
| to | number | End position for range highlight |
| message | string | Human-readable description |
| identifier | string | The name the issue is about |
| suggestion | string (optional) | The closest variable name (for unknown_variable) |

**Integration with Expression Input**: The `ExpressionInput` component uses validation to provide:

| Feature | Behavior |
|---------|----------|
| Inline error highlighting | Red underline on invalid portions |
| Error tooltip | Hover reveals full error message |
| Autocomplete filtering | Suggestions exclude blocked functions |
| Save prevention | Cannot save with validation errors |

An operator that does not fit the types of its values is marked in amber.
:::

### Before and during a run

::: details
WAVE refuses some expressions before a Block runs:

| When | What WAVE refuses |
|---|---|
| You save, run or debug the [Test](../05-workbench/10-check-a-test.md) | An expression in a Block that reads a variable that does not exist. Any expression that changes data. |
| A run starts | [A circle](#circles) of variables. |
| You save or [publish](../08-functions/04-publish-and-versions.md) a Function | A name that the Function does not have, in its Blocks and in its own variables. A circle of its variables. |

Some errors show only when WAVE works out the value, and they fail the Block that needs it:

- The expression of a variable reads a name that does not exist.
- A calculation meets a value of the wrong type, such as a text.
- A number is divided by zero.

The message shows the expression and what went wrong, such as `Expression evaluation failed for 'total / count': division by zero`.

::: design
**REQ-3.1.3.13**

**Validation and Static Analysis**: The computed variable system performs static validation during workflow validation phase before any execution begins, catching common errors early. Expression syntax validation ensures expressions are well-formed with balanced braces, valid operator usage, and correct escape sequences. Circular dependency detection runs during workflow validation by constructing the dependency graph from all computed variable expressions and checking for cycles. Variable reference validation confirms that all referenced variables are defined in accessible scopes at the points where computed variables will be evaluated, preventing runtime undefined variable errors for statically analyzable workflows. Type compatibility validation checks that arithmetic operations reference numeric variables, preventing type errors in expressions. These static validation steps provide early error detection and clear diagnostic feedback during workflow design and development, shifting error detection left and improving workflow quality.

**Error Handling for Undefined Variable References**: The system detects undefined variable references during workflow validation through static analysis of variable scopes and computed variable expressions. The validation engine examines each computed variable's expression to identify all variable references, and verifies that every referenced variable exists among the test's variables or is a namespace reference. When validation detects references to undefined variables, workflow validation fails immediately with a clear error message identifying the computed variable name, the undefined variable reference name, the expression containing the reference, and the scope context where the reference occurs. This static validation approach prevents misconfigured workflows from reaching execution, catching common errors such as misspelled variable names, references to variables not yet defined, or incorrect scope assumptions during workflow design rather than during test execution.

**Error Handling for Type Incompatibility**: When a computed variable's expression attempts operations that are incompatible with the types of referenced variables, the evaluation engine raises type compatibility errors with diagnostic details. Arithmetic operations on variables containing non-numeric values trigger clear errors identifying which variable contains incompatible data and what operation was attempted. Division by zero in arithmetic expressions triggers explicit division-by-zero errors. String interpolation succeeds for all variable types through automatic type-to-string conversion, so type errors arise primarily in arithmetic and logical operations. Error messages include the computed variable name, the expression being evaluated, the specific operation that failed, the variable references involved, and the actual types encountered, providing sufficient context for debugging and correction.

**Error Message Formatting**: When evaluation fails due to an undefined name, the system provides user-friendly error messages rather than raw Python tracebacks:

| Scenario | Raw Error | Formatted Message |
|----------|-----------|-------------------|
| Blocked function | `NameError: name 'eval' is not defined` | "Function 'eval' is not supported in expressions (security restriction)" |
| Unknown variable | `NameError: name 'my_vra' is not defined` | "Undefined variable 'my_vra'. Did you mean: my_var?" |
| Unknown function | `NameError: name 'custom_func' is not defined` | "Function 'custom_func' is not recognized" |
:::

## Secrets in an expression

::: basics
An expression can read a secret. Its result is not a secret until you mark it as one, so mark each variable that is made from a secret.

::: details
WAVE does not pass the secret mark on. What happens to the result depends on the expression variable itself:

| The expression variable is | Its value in logs, reports and artifacts |
|---|---|
| Marked as secret | Masked, like every other secret. |
| Not marked as secret | Masked only where the secret stands unchanged. The rest shows in plain text. |

For example, `f"Bearer {token}"` shows as `Bearer ********` when `token` is a secret. A new form of the secret, such as an encoded value or a part of it, shows in plain text. See [What WAVE does not hide](../07-secrets/index.md#what-wave-does-not-hide).

So mark an expression variable as secret when it reads one. An AI assistant that saves such a variable without the mark gets a warning.

::: design
**REQ-3.1.3.13**

**Integration with Secret Masking**: Computed variables integrate with the secret masking system following the same responsibility model established for all derived values: users must explicitly mark computed variables as secret if they derive values from secret variables. When a computed variable's expression references secret variables, evaluation proceeds normally regardless of whether the computed variable itself is marked as secret. If the computed variable is marked as secret, the evaluated result receives secret masking in all output contexts (logs, reports, artifacts, WebSocket messages) just like any other secret variable. If the computed variable is not marked as secret, the evaluated result appears unmasked in outputs, except for each byte-identical copy of the secret in it, which value-based masking still catches, placing responsibility on test engineers to properly designate computed variables that derive from secrets. This approach maintains consistency with the broader secret masking design principle that secret designation does not automatically propagate through variable transformations or operations, and users control which derived values require protection. To point at such a variable, a read marks a saved expression variable that reads a secret with `contains_secret: true`, and an MCP write that saves one warns with `SECRET_DERIVED_VALUE` (REQ-5.2.4.7); the mark is a read indicator only and does not set `secret`, which stays the person's choice.
:::

::: design
## How the check works

### The validator in the backend

**REQ-3.1.3.13**

The expression validator provides comprehensive static analysis of expressions before runtime evaluation, using Python's Abstract Syntax Tree (AST) parsing for accurate syntax validation and scope analysis.

**AST-Based Parsing**: Rather than using simple string matching or regular expressions for validation, the expression validator leverages Python's built-in `ast.parse()` function to parse expressions into Abstract Syntax Trees. This approach provides accurate syntax validation that matches Python's actual parsing behavior, correct identification of variable references versus string literals, proper handling of complex expressions including nested calls and operators, and accurate position tracking for error reporting.

**Expression Validation**: The validator validates pure Python expressions. Expressions are parsed as Python `eval`-mode AST nodes, enabling full scope analysis, type inference, and security checks. The validator receives the raw expression string and the set of available variable names, performing comprehensive analysis in a single pass.

**Validation Result Structure**: Validation produces a structured result containing:
- `valid`: Boolean indicating whether validation passed (no errors)
- `issues`: List of issue objects, each containing:
  - `type`: "error" (fails validation) or "warning" (informational only)
  - `code`: Issue classification (syntax_error, undefined_variable, blocked_pattern, statement_not_allowed)
  - `message`: Human-readable description
  - `line`, `column`: Start position within the expression
  - `end_line`, `end_column`: End position for range highlighting

**Comprehension Scope Handling**: Python comprehensions (list, dict, set, generator) create local scope for their loop variables. The validator correctly identifies that variables defined as loop targets are local to the comprehension and should not trigger undefined variable errors:

```
[item.name for item in items]  # 'item' is local, 'items' must be defined
{k: v for k, v in pairs}       # 'k' and 'v' are local, 'pairs' must be defined
```

The validator tracks nested comprehension scopes, handling complex patterns like nested comprehensions where outer loop variables are available to inner comprehensions.

**Lambda Expression Scope**: Lambda parameters are local to the lambda body. The validator detects lambda parameter names and excludes them from undefined variable checks within the lambda:

```
filter(lambda x: x > threshold, items)  # 'x' is local, 'threshold' and 'items' must be defined
```

**Tuple Unpacking Detection**: Loop targets and lambda parameters may use tuple unpacking syntax. The validator correctly extracts all unpacked names:

```
[a + b for a, b in pairs]           # Both 'a' and 'b' are local
sorted(items, key=lambda a, b: a)   # Both 'a' and 'b' are local
```

**Assignment Statement Detection**: Expressions should not contain assignment statements. The validator detects and rejects:
- Direct assignments: `x = 5`
- Augmented assignments: `x += 5`
- Walrus operator (assignment expressions): `x := 5`

**Blocked Pattern Detection**: The validator enforces security by detecting dangerous patterns:
- **Substring patterns**: `__` (dunder method access)
- **Function calls with word boundaries**: `import`, `exec`, `eval`, `compile`, `open`, `file`, `input`, `globals`, `locals`, `vars`, `getattr`, `setattr`, `delattr`, `breakpoint`

Blocked patterns are detected regardless of where they appear in the expression, preventing bypass attempts through method chaining or nested calls.

**Position Tracking for Error Highlighting**: The AST parser provides precise position information for each node, enabling accurate error highlighting in editor UIs. The validator preserves and reports:
- Line number (1-indexed for display)
- Column number (0-indexed)
- End line and end column for range selection

This position information enables editors to underline the specific portion of an expression that contains an error, rather than highlighting the entire expression.

### The validator in the browser

The expression validator uses Abstract Syntax Tree (AST) parsing to provide accurate Python syntax validation in the browser. This approach ensures validation behavior aligns with Python's actual parsing rules, avoiding edge cases that regex-based patterns cannot handle.

**Parser Selection**: The frontend uses tree-sitter with a Python grammar compiled to WebAssembly (WASM). Tree-sitter provides incremental parsing, error recovery, and precise position tracking for syntax errors.

**Architecture Layers**:

| Layer | Responsibility |
|-------|----------------|
| WASM Loader | Lazy initialization of tree-sitter runtime and Python grammar |
| AST Parser | Parses expression content into syntax tree |
| Node Visitor | Traverses AST to extract identifiers, function calls, method chains |
| Semantic Validator | Checks extracted elements against available variables and allowed functions |
| Issue Reporter | Formats validation issues with positions for UI highlighting |

**Lazy Loading Strategy**: The WASM files load on-demand when expression validation is first invoked, avoiding impact on initial page load performance. The grammar is cached after first load for subsequent validations.

| Asset | Approximate Size | Loading Trigger |
|-------|------------------|-----------------|
| tree-sitter.wasm | ~200KB | First expression validation |
| tree-sitter-python.wasm | ~200-300KB | First expression validation |

**Error Handling**: If WASM loading fails, the validator displays an error state indicating validation is unavailable. No fallback implementation is maintained since all modern browsers support WebAssembly.

The parser extracts semantic information from AST nodes:

| Node Type | Extracted Information |
|-----------|----------------------|
| `identifier` | Variable or function name with position |
| `call` | Function name and argument expressions |
| `attribute` | Object and method name for chain validation |
| `list_comprehension` | Loop variable names (local scope) |
| `lambda` | Parameter names (local scope) |
| `assignment` | Detected as invalid in expression context |

**Scope Tracking**: The visitor maintains a scope stack to correctly identify local variables introduced by comprehensions and lambdas, preventing false "undefined variable" errors.

| Metric | Target |
|--------|--------|
| Parse latency (typical expression) | < 5ms |
| Memory overhead | < 2MB for cached parser |
| First validation (cold start) | < 100ms including WASM load |
| Subsequent validations | < 10ms |

The parser is designed for interactive use during typing. Validation debouncing prevents excessive parsing during rapid input.

The frontend AST-based validation mirrors the backend's Python `ast.parse()` behavior. Both systems use the same validation rules, ensuring consistent error messages between immediate client-side feedback and authoritative server-side validation.

### Security model

**REQ-3.1.3.13**

The expression evaluation system implements a defense-in-depth security architecture to prevent malicious code execution while enabling legitimate variable expressions. Security operates at multiple layers, with each layer providing independent protection.

**Two-Layer Security Architecture**: Expression security uses a dual-layer approach:

1. **Blacklist Layer (Pre-Evaluation)**: Fast pattern rejection before any evaluation occurs. This layer catches obviously dangerous patterns quickly without the overhead of full expression parsing. Patterns are checked against the raw expression string.

2. **Whitelist Layer (Evaluation Context)**: The primary security boundary. Only explicitly whitelisted functions and types exist in the evaluation namespace. Even if a dangerous pattern somehow bypasses the blacklist, it cannot execute because the required names simply don't exist.

**Blacklist Patterns**: The blacklist detects two categories of dangerous patterns:

| Category | Pattern | Detection Method | Blocked Examples |
|----------|---------|------------------|------------------|
| Dunder access | `__` | Substring match | `__class__`, `__import__`, `obj.__dict__` |
| Dangerous functions | Function names | Word boundary match | `import()`, `eval()`, `exec()` |

Word boundary matching prevents false positives. The pattern `import` blocks `import(x)` and `__import__` but not `my_import_var` or `reimport`.

**Complete Blocked Function List**:

| Function | Risk | Example Attack Vector |
|----------|------|----------------------|
| `import` | Code import | `__import__('os').system('rm -rf /')` |
| `exec` | Code execution | `exec('malicious code')` |
| `eval` | Expression evaluation | `eval('__import__("os")')` |
| `compile` | Code compilation | `compile('code', '', 'exec')` |
| `open` | File access | `open('/etc/passwd').read()` |
| `file` | File access (Python 2) | Legacy file access |
| `input` | User input | `input()` in server context |
| `globals` | Global namespace access | `globals()['__builtins__']` |
| `locals` | Local namespace access | Scope inspection |
| `vars` | Object attribute access | `vars(obj)` |
| `getattr` | Dynamic attribute access | `getattr(obj, '__class__')` |
| `setattr` | Dynamic attribute setting | `setattr(obj, 'attr', value)` |
| `delattr` | Dynamic attribute deletion | `delattr(obj, 'attr')` |
| `breakpoint` | Debugger invocation | `breakpoint()` stops execution |

**Defense in Depth Rationale**: The dual-layer approach provides defense in depth:

1. **If blacklist fails**: Whitelist still blocks dangerous operations (primary security)
2. **If whitelist has gap**: Blacklist catches common attack patterns (secondary security)
3. **If both fail**: Python's sandboxed eval with restricted `__builtins__` limits damage

This layered approach ensures that multiple independent failures would be required to compromise security, rather than a single point of failure.
:::
