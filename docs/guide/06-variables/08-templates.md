# Templates

::: basics
A template is a text with places that WAVE fills in for you. You write each place as `{{ }}` with the name of a variable inside it, such as `Hello {{ user }}`.

Use a template when most of a text stays the same and only a few parts change.

::: details
A template is one of the three kinds of value that a String variable can have:

| Kind | What it gives |
|---|---|
| Literal | The text exactly as you wrote it. |
| Expression | A value that one [expression](07-expressions.md) works out. |
| Template | Your text, with the result of an expression in the place of each `{{ }}` marker. |

Use a template for a text that mostly stays the same, such as a message or the body of a request. A value of another type can be a Literal or an Expression, but not a Template.

::: design
**REQ-3.1.3.15** Template variables

The template variable system establishes a string value kind whose content is composed from literal text interleaved with `{{ expression }}` markers that render when the value is used. Templates are a peer of literal and expression values: where a literal string is used verbatim and an expression yields a typed value computed from a single Python expression, a template yields a string produced by substituting each `{{ }}` marker with the rendered result of the expression it contains while preserving the surrounding literal text. This gives workflows a readable, text-first way to compose mostly-static strings with a few dynamic insertions, complementing the code-first expression form.
:::

## Write a template

::: basics
Open the window of a variable and pick the kind 'Template'. Then write your text, and put `{{ }}` around each part that WAVE must fill in.

::: details
1. Open the [window of the variable](02-add-and-edit-a-variable.md). Its type must be String, because a template always gives a text.
2. Under 'Kind', pick 'Template'.
3. Write the text. Put an expression between `{{` and `}}` wherever a value must go.

For example, this template builds a small JSON text:

```text
{"user": "{{ name }}", "items": {{ len(cart) }}}
```

In a field of a Block that can hold a template, click the two diagonal arrows and pick 'Template' under 'Kind'. See [Values in a Block](../05-workbench/06-values-in-a-block.md).

You can change the type and the kind of a variable later in its window. When you rename a variable there, WAVE also changes its name in every marker. A template variable has a cyan `{{ }}` badge in its row and in the header of its window.

::: design
**REQ-3.1.3.15**

**Template as a value kind**: Template is intrinsic to the value and chosen where the value is authored, not imposed by the surface that consumes it. A string value carries exactly one kind - literal, expression, or template - as part of its definition, so a template renders identically wherever it is referenced. Because a rendered template always produces a string, the template kind is available only for string-typed values; non-string values are literal or expression. A value's kind and type are chosen in the variable's window when it is defined and stay editable there, like every other field of the variable (VMGR-108); a value edit leaves them as they are and changes only the source text.
:::

### Help while you type

::: details
Each marker shows in cyan, from the first brace to the last. Inside a marker, you get the same help as in an [expression](07-expressions.md#use-the-editor):

- **Suggestions**: The list offers names while you type one. `Ctrl+Space` opens it anywhere inside the marker, `Tab` takes a name, and `Esc` closes the list.
- **Mistakes**: WAVE checks each marker on its own. A variable that does not exist gets an amber line, and a wrong function a red one. Point at the line to read the message.

A template has no 'Format' button, because a text with markers cannot be read as JSON, YAML or XML.

::: design
The shared string value editor provides a Template mode (selected via the value's Kind control, where the surface offers one) that supports `{{expression}}` markers within structured content. Template validation reuses the same AST-based expression validator as expression fields:

**Validation Flow**: The modal scans content for `{{...}}` regions using regex, extracts the expression content between delimiters, validates each expression independently, then maps expression-local positions back to document-global positions for inline display.

**Visual Feedback**: Template expressions are highlighted with cyan styling that covers the full `{{ expr }}` region including delimiters. Unknown variables show amber wavy underlines; invalid functions show red wavy underlines. Hover tooltips display error messages on validation issues.

**Autocomplete**: Inside `{{ }}` the suggestion list uses the same completion source as expression fields and follows their opening rule (REQ-3.1.3.13): while typing it opens only when the cursor ends a name or follows a dot, never inside a string literal or after a space, a closing quote, a digit or an operator, and typing the opening quote of a table variable's column place, `t[<row>]["`, `t[<row>]['`, `t.col("` or `t.cell(<row>, "`, opens the table's columns under the `Fields` header. `Ctrl+Space` opens the list anywhere inside the markers. Tab accepts the selected completion; Escape closes the dropdown before closing the modal.

**Format Interaction**: Template mode has no Format button since `{{expression}}` markers would break JSON/YAML/XML parsers. Syntax highlighting for the underlying content format (auto-detected) remains active.
:::

### Curly braces that are not markers

::: details
You can write JSON, YAML and XML in a template without any escape signs:

- A single `{` or `}` stays as it is.
- An empty `{{}}` stays as the text `{{}}`.

Keep each marker on one line. A marker with a line break inside it stays in the text as you wrote it.

::: design
**REQ-3.1.3.15**

**Literal braces and empty markers**: Single braces and empty marker pairs are not rendered. An empty `{{}}` is left as the literal text `{{}}`, and single `{` or `}` characters are preserved, so JSON, YAML, and XML payloads that legitimately contain braces remain safe in template values without escaping.

A marker with a line break inside it is not rendered either.
:::

## How WAVE fills in the markers

::: basics
WAVE fills in a template when something reads it for the first time in a run. The result is always a text.

::: details
WAVE fills in a template variable once, at the first read, and keeps the result. It uses the values that the variables have at that moment. When nothing reads the template, WAVE never fills it in.

- **Expressions**: A marker holds an [expression](07-expressions.md), with the same functions and the same limits as everywhere else.
- **Result**: The result of each marker turns into text, and the text around the markers does not change. A true or false value becomes `True` or `False`. An array or a map becomes text in Python's form, such as `{'a': 1}`, which is not JSON.
- **Null**: When a marker gives null, the template fails, and the error names that marker.
- **Templates in templates**: A marker can read a variable that is a template or an expression. WAVE works out that variable first and puts its result in.
- **Braces in a value**: WAVE goes over the text once. When a value that it puts in has curly braces, they stay as they are.

Two places write a value in their own form, also a null:

- A [Log](../../blocks/06-system/04-log.md) message prints `null`, `true` or `false`, and an array or a map as JSON.
- A query of [OpenSearch](../../blocks/05-databases/02-opensearch.md) writes each value to fit its place. The Query DSL writes `null` where the marker is a whole value.

::: design
**REQ-3.1.3.15**

**Render-on-use and lazy evaluation**: A template renders lazily at the point its value is accessed, on the same model computed (expression) variables use (REQ-3.1.3.13). A template variable that is never referenced never renders; one that is referenced renders against the variable values in scope at first access and caches the result. Rendering substitutes each `{{ expression }}` marker by evaluating the contained expression through the shared expression evaluator - the same evaluator, security model (safe builtins, blocked patterns), and scope resolution described in REQ-3.1.3.13 - and converting the result to its string representation; the literal text between markers is preserved unchanged. A `{{ }}` piece whose result is null fails and names the piece; only the Log message prints `null` for it, and the OpenSearch Query DSL writes JSON `null` where the piece stands alone as a value (see REQ-3.1.3.22). A template's value is therefore always a string regardless of the types its markers evaluate to.

Python writes the text of a value: a boolean gives `True` or `False`, and an array or a map gives its Python form. The Log message prints them in WAVE's form, and an OpenSearch query writes each value to fit its place.

**Single-pass substitution and reference recursion**: Marker substitution is a single pass over the template text - the rendered output is not re-scanned for further markers, so literal brace sequences that appear inside a substituted value are never reinterpreted. Layered composition across templates is achieved through variable references rather than output re-scanning: when a `{{ }}` marker references another variable that is itself a template or an expression, resolving that reference renders it and its result is substituted. This keeps each template's own rendering bounded to a single pass while still allowing templates to build on one another transitively.
:::

## Missing variables and circles

::: basics
WAVE marks a name in a marker that does not exist. It also refuses to start a run when two variables need each other, because neither could ever get a value.

::: details
**A name that does not exist** gets an amber line in the editor. What happens next depends on the place of the template:

| Place | What happens |
|---|---|
| A field of a Block | WAVE refuses to save or run the Test, and the message names the variable. See [Checks before a run](../05-workbench/10-check-a-test.md). |
| A template variable | The run fails when it reads the variable. |

**A circle**: A template and another template or expression can need each other, directly or through more variables. WAVE looks for such a circle when a run starts, and refuses to start it. The message names the variables. WAVE looks again when it works out a variable, to find a circle that came in after the start.

::: design
**REQ-3.1.3.15**

**Circular dependency and reference validation**: Templates participate in the same static dependency analysis as computed variables. The validation engine extracts the variable references inside each template's `{{ }}` markers, includes templates in the dependency graph alongside expression variables, and rejects any cycle or undefined reference at validation time with a clear diagnostic - so a template referencing a missing variable, or a template/expression cycle, is caught during workflow design rather than at execution. The runtime evaluation guard additionally detects any cycle introduced after validation.
:::

## See the text and the result

::: basics
Open the variable to look at it. You can switch between the template that you wrote and the text that it gave.

::: details
When you [inspect a template variable](03-inspect-a-variable.md), the mode 'Current' has two views:

| View | What it shows |
|---|---|
| 'Rendered' | The finished text. Before the first read, it says `Not rendered yet.` |
| 'Template' | The text that you wrote, with its markers in cyan. |

The window opens in 'Rendered'. After you pick a view, WAVE remembers it for that variable while your browser session lasts. The modes 'Initial' and 'Compare' always show the text that you wrote.

::: design
**REQ-3.1.3.15**

**Debugging and introspection**: A template variable carries a distinct template-kind indicator wherever it appears and, in its per-variable inspect surface, offers the source and the rendered result as switchable views: the source view shows the `{{ }}`-highlighted template text, while the rendered view shows the realized string. A template that has not yet been referenced - and therefore has not rendered - presents an explicit not-rendered state rather than a stand-in value, mirroring the unevaluated-expression presentation.

The modes Initial and Compare always show the source of a template.
:::

## Templates in a Variable Setter or a condition

::: basics
You can also write a template in a Variable Setter or in a condition. There, WAVE fills it in at once, when the Block runs.

::: details
A Variable Setter and a condition use the same markers and rules as a template variable. Only the moment differs:

| Place | When WAVE fills in the template |
|---|---|
| A template variable | At the first read. |
| An entry of a [Variable Setter](../../blocks/02-controls/11-variable-setter.md) | When the Variable Setter runs. |
| The value that a [condition](../../blocks/02-controls/01-conditions.md) compares with | Each time that WAVE checks the condition. |

In a Variable Setter, you can use a template for a String, and for a text entry of an Array or a Map. An entry is either a template or an expression, never both. The variable then holds the finished text, and it is not a template itself.

::: design
**REQ-3.1.3.15**

**Templates in explicit assignment**: Beyond the lazy template-variable kind, the same template syntax and renderer are available as a per-assignment value kind in the Variable Setter control (REQ-3.4.1.14), alongside its per-assignment expression kind. There a template is rendered eagerly at the moment the setter executes, substituting the variable values then in scope, and the assigned target receives the resulting string. This reuses the identical marker substitution, reference recursion, and security rules described in [How WAVE fills in the markers](#how-wave-fills-in-the-markers) and mirrors the setter's eager expression evaluation; it differs from a template variable only in timing and binding - rendered once at assignment rather than lazily at the first reference - so the target holds a plain string rather than a template kind. Authoring a setter assignment as a template is offered for string-typed assignments and for a text entry inside a list or map assignment, and is mutually exclusive with the expression kind, consistent with the template-as-a-value-kind rule. The same eager rendering serves a condition's compare value written as a template: its pieces are filled in each time the condition is checked, with the variable values then in scope.
:::

::: design
## Design decisions

| ID | Decision |
|----|----------|
| VMGR-72 | Template is a first-class value kind for string variables - a peer of Literal and Expression. Its value is a string carrying `{{ expression }}` markers that render lazily on reference (the same render-on-use model an expression variable uses), so a string variable holding a template renders wherever it is referenced. A template variable carries a cyan `{{ }}` kind badge in its panel row and modal header - the slot the expression `{x}` badge occupies - and its type is STRING. The kind is intrinsic to the value and is chosen in the variable's window, where it stays editable (VMGR-108). |
| VMGR-73 | The template watcher's View selector offers Rendered (the realized string; a centered muted `Not rendered yet.` with a `no value yet` metric before the first render) and Template (the cyan-highlighted source, metric `template`), opening in Rendered until a View is picked, then in the View picked last for that variable, for the browser session - mirroring the expression watcher's Last Evaluated / Expression pair (VMGR-35 through VMGR-39). |
| VMGR-74 | Editing a template happens in the variable's window: the name is a rename-with-refactoring input (which also rewrites `{{ }}` references), and the value is the `{{ }}`-highlighted source field with in-scope variable autocomplete, the way an expression's value is its source field (VMGR-110). The type and the kind stay editable there like every other field of the variable (VMGR-108). |
| VMGR-75 | The Format selector (VMGR-65) does not include Template; Template is a value kind, not a transient display format. The `{{ }}` highlight and in-scope variable autocomplete belong to the template kind's source body (read and edit), not to a format mode. |
:::
