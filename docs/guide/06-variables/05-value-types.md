# Value types

::: basics
Every value in WAVE has a type, such as text, a number or a table. You pick the type, and the type decides what the value is when a Test runs.

::: details
The type of a variable decides what it can hold:

| Type | What it holds |
|---|---|
| String | Text. |
| Integer | A whole number. |
| Float | A number that can have a decimal point. |
| Boolean | `true` or `false`. |
| Array | Items in a fixed order. Each item has its own type. |
| Map | Keys, each with a value. Each value has its own type. |
| Table | Rows and named columns. Each column has its own type. See [Tables](06-tables.md). |

A value of any type can also be [null](09-null.md). Null is not the same as empty text or zero, and a value that is null keeps its type.

::: design
WAVE has these types:

- **Scalar Types**: string, integer, float, boolean
- **Collection Types**: array (ordered items), map/hash (key-value pairs); each item and value carries its own declared element type
- **Structured Types**: table (two-dimensional with named, typed columns)
- **Null**: every type also holds null, a value distinct from empty and zero that keeps the declared type (see [Null](09-null.md))
:::

## Write a number

::: basics
Write a number with digits only. A minus sign can come first, and a Float can have a decimal point. WAVE keeps each digit that you type.

::: details
One rule holds for every field that takes a number: variables, table cells, items of arrays and maps, Block settings, Function inputs, profile values, WAVE's settings and recipes.

| Type | How to write it | Limit | Examples |
|---|---|---|---|
| Integer | Digits, with a minus sign in front if you need one. | 19 digits, without the sign | `42`, `-7` |
| Float | The same, and optionally a decimal point with digits after it. | 28 significant digits | `3.5`, `-2123.213123213123699999` |

A number has no plus sign, no exponent, no space and no separator between the digits. `NaN` and infinity are not numbers.

When you type a character that breaks the rule, the field ignores it. WAVE checks each number again when you save, and refuses one that breaks the rule. When a field has a smallest or a largest value, WAVE compares it with the exact number.

::: design
**REQ-3.1.3.14** Exact numeric precision for integer and float variables

Numeric values are represented and preserved with exact precision, independent of the rounding inherent to platform double-precision (IEEE-754) arithmetic. A numeric value a test author types is the value the system stores, evaluates, compares, and displays - with no silent truncation introduced by any layer. This applies to scalar integer and float variables, to integer and float table cells, to integer and float elements of arrays and maps (REQ-3.1.3.19), and to every other field that takes a number: Block fields, Function inputs, profile values, settings, configuration values and recipe values.

**Exact representation**: Integer values hold at most 19 digits, the sign aside. Float values preserve their exact decimal digits up to a fixed precision of 28 significant digits. Because a double-precision number carries only about 15-17 significant digits, a value such as `-2123.123213123123699999` would otherwise be corrupted on entry; under exact precision it is retained verbatim.

**One number rule**: Every field that takes an integer or a float follows the same rule on every surface and on the server. An integer is an optional leading minus and digits; a float is an optional leading minus, digits, and optionally a decimal point followed by digits. No exponent, sign plus, separator, space or other symbol is part of a number, and NaN or an infinity is never a number. A number written as exact text that follows the rule is that number, so a value too long for a native number keeps every digit. The editors refuse a keystroke that would break the rule, and the server refuses on save any value that breaks it, whatever surface sent it. A field's minimum and maximum are compared on the exact values.

**Single precision everywhere**: The 28-significant-digit bound is uniform across the UI input boundary and the backend evaluation context. A value that is accepted is a value that arithmetic preserves; there is no boundary at which a previously accepted value is silently re-rounded the first time it participates in a computation.
:::

## Exact arithmetic

::: basics
WAVE calculates with the exact numbers that you type. A number that you save looks the same when you open it again.

::: details
- **Calculate**: Arithmetic with a Float is exact, up to 28 significant digits. It stays exact when an expression also has a plain number in it, such as `price * 1.2`.
- **Compare**: Comparisons and checks use the exact number.
- **Save and run**: A number loses no digit when you save it, when a run uses it or when WAVE shows it. A number that the run does not change is the same in its Initial value and its Current value.
- **Read data**: The result of an expression, and a number from a file or another system, lose no digit either.
- **Display**: WAVE always shows a Float in plain digits, never with an exponent such as `1e-7`.

::: design
**REQ-3.1.3.14**

**Exact transport**: Numeric values cross every boundary - UI input to storage, storage to runtime, runtime to the monitoring surfaces - without losing a digit. A value travels as a native number only when that native number keeps every typed digit and prints in plain notation; otherwise it travels as its exact textual representation, and every receiver accepts both forms. A saved value is stored in that same form, whatever surface or client sent it. No serialization or deserialization step re-introduces rounding or truncation. As a direct consequence, a precise numeric value that a test never modifies shows no difference between its defined (Initial) and runtime (Current) views, and comparison surfaces report no phantom delta.

**Values a run produces**: The rule above governs values a person or a recipe enters. A value a run produces - an Expression result, the checked side of a condition, data read from a file, a system or a plugin - keeps the conversion of the surface that reads it, and that conversion never loses a digit.

**Plain notation only**: Float values are represented in plain decimal notation. Scientific or exponential notation is never produced on any surface or wire.

**Exact arithmetic and operand promotion**: Arithmetic on float values is exact within the 28-significant-digit context. When an expression combines an exact float value with a lower-precision numeric operand (for example a numeric literal written in an expression), the operand is promoted into the exact-precision domain so the result remains exact rather than failing or degrading to double precision. Comparisons and assertions on float values are evaluated in the exact-precision domain.
:::

## Numbers that a Block receives

::: basics
Some Blocks work with less exact numbers than WAVE does. The variable that you pass to such a Block keeps all its digits.

::: details
| Where you pass a Float | What the Block gets |
|---|---|
| A setting of a plugin Block | A floating-point number, with only about 15 to 17 significant digits. |
| An entry of 'Driver options' in the [SQL](../../blocks/05-databases/01-sql.md) Block, at any depth | The same. |
| 'Input Variables' of a [Python](../../blocks/06-system/02-python.md) Block | The exact number. |
| An input of a [Function](../08-functions/index.md) Block | The exact number. |

The variable, or the saved setting, keeps the exact number. A number that a Block returns is exact again when WAVE stores it in a Float variable.

::: design
**REQ-3.1.3.14**

**Plugin boundary**: Plugins operate in platform double precision by nature (network clients, database drivers, shell and scripting runtimes). When an exact float value is passed into a plugin as a parameter it is reduced to a platform floating-point number at the call boundary; the variable's own stored value is unaffected. A Function Block is not such a boundary: its fields reach the Function's inputs as exact numbers. The Input Variables of the Python Block are not one either: a float among them reaches the script as an exact Decimal. Numeric values that plugins return re-enter the exact-precision domain when they are stored back into a float-typed variable, keeping the variable space uniform.

**REQ-3.1.3.19** Declared element types for array and map values

**Plugin boundary**: when a block setting's typed entries reach a plugin, float elements, top-level or nested, are reduced to platform floating-point numbers at the call, the same boundary rule a float parameter follows (REQ-3.1.3.14). The rule holds however the entries were written: literal rows, a row whose expression yields an exact decimal, or the whole setting supplied by a bound profile's field. The setting's stored value is unaffected.
:::

## Types of items in arrays and maps

::: basics
Each item of an array and each value of a map has a type of its own. The type is the one that you pick, not what the text looks like. So a zip code such as `02134` can stay text.

::: details
An item can be a String, an Integer, a Float, a Boolean, an Array or a Map. You choose the type, and WAVE saves it with the value. WAVE never takes it from the look of the text. A zip code `02134`, a version `1.10` or an application with the name `2024` stays text for as long as its type is String.

Inside a nested array or map, each item takes its type from how it is written:

| In a nested array or map | Type |
|---|---|
| `"3"` | String |
| `3` | Integer |
| `3.0` | Float |

So write a whole Float with `.0` at the end. The editors show and change these types too, up to 10 levels deep.

An item that is null fits every type.

::: design
**REQ-3.1.3.19** Declared element types for array and map values

Every item of an array and every value of a map carries a declared type, the same way a scalar variable carries its declared type and a table carries the types of its columns. The declared type is chosen by the author, stored with the value, and decides what the element is at run time. It is never taken from how the element's text looks: a zip code `02134`, a version `1.10` or an application name `2024` is text for as long as its element is declared text.

**Element types**: the six types an element can declare are string, integer, float, boolean, array and map. The record keeps these six entry types for the items of an array and the values of a map; a Variable Setter row's own type is its variable's declared type and is not kept in the record. A nested array or map is itself typed by its structure: its leaves are numbers, text, booleans or further structures exactly as written, so a nested number stays a number and nested quoted text stays text.

**Stored beside the value**: an array or map value keeps its elements' declared types in a companion record held where the value's own declared type is held - beside the value of a variable declaration at every scope (test, Function, suite, regression, system), beside a Function parameter's default, beside a profile field's value in each environment, beside a Variable Setter row (the element types of its list or map value, in the Block's one element-type record keyed by row name), and beside a block setting that accepts typed entries. For a map the record names each key's type; for an array it lists each item's type in item order. The value itself stays a plain array or map, so every reader that does not need the types sees the same value as before. Numbers inside the value are held as their exact text, as scalar numbers are (REQ-3.1.3.14), so a large integer or a float such as `1.0` keeps its exact digits through every hop.

**Nested items**: items nested inside a List or Map item take their type from the stored value itself, so a whole Float is written with `.0` (`3.0`) and an Integer without it; the editors show and change those types at every nested level.

The editors open a nested array or map up to 10 levels deep.
:::

## Change the type of an item

::: basics
In the editor of an array or a map, each row shows its type. Pick another type on the row to change it. The row then starts again with the default value of that type.

::: details
You can pick the types of items in these places:

- The variables of a Test, a Function, a Suite or a Regression, and the system variables.
- The default value of a Function input.
- The values in a [connection profile](../12-connection-profiles.md), for each environment.
- The rows of a [Variable Setter](../../blocks/02-controls/11-variable-setter.md).
- The Block [settings with typed entries](#settings-with-typed-entries).

A type changes only when you pick another one. When you type digits into a row, the row does not become a number.

- **A row with no type yet**: `true` or `false` makes it a Boolean. An opening bracket makes it an Array or a Map.
- **A row with a type**: It keeps the type while you edit its text. WAVE marks text that does not fit the type, and refuses to save it.
- **A new type**: The row starts again with the default of that type, such as `0` or empty text. WAVE asks first when you would lose a value.

In the 'Code' view, the JSON decides: a value in quotes is text, and a number without quotes is a number. This view puts each nested array and map two spaces further in, while a field of one line shows the whole value on that line.

The types stay with the value when you save it, export and import it, or back it up and restore it. A [recipe](../13-ai-assistants/02-recipes.md) that you read back has them too.

::: design
**REQ-3.1.3.19**

**Editing**: every row of an array or map editor shows its declared type and offers the six types. A row's type changes only when the author picks one: typing digits into a row never turns it into a number. Typing `true` / `false` or an opening bracket into a row whose type is not yet declared selects boolean, array or map. A row whose type was declared - stored with the value or picked in the editor - keeps it while its text is edited, and text that does not fit the declared type is flagged. The raw JSON view types elements by JSON syntax: a quoted value is text and an unquoted number is a number.

When an author picks another type on a row, the row starts again with the default of that type, and WAVE asks first when a value would be lost.

**Every surface keeps the types**: the variable editors (the variable window and its "Edit value" editor, the entity variable tables, the Variable Setter, profile fields, typed block settings; the watcher shows the same record), saving and loading, the run-time override of a paused run's value, import and export of every entity, backup and restore, and recipe authoring and readback all carry the record unchanged. Changing only an element's declared type is a real edit: it saves, and it changes the run-time value.

**Code view layout**: the watcher's read-only Code view and the variable window's Code view write a value in the same pretty layout: every nested map and list is indented at its depth, two spaces per level, so a deep value reads level by level instead of on one long line. A value shown in a one-line field of the window keeps its one-line layout.
:::

## Settings with typed entries

::: basics
In some settings of a Block, you pick a type for each entry. In others, such as HTTP headers, each entry is always text.

::: details
| Setting | Type of an entry |
|---|---|
| 'Driver options' of the [SQL](../../blocks/05-databases/01-sql.md) Block | You pick it on each row. |
| An Array or Map input of a [Function](../08-functions/index.md) Block | You pick it on each row. |
| Headers and query parameters of the [HTTP](../../blocks/03-network/01-http.md) Block | Always text. |
| 'Retryable Codes' of the HTTP Block, the status codes that lead to a retry | Always text. |
| Entries for the environment of a script, such as 'Environment' of the [Python](../../blocks/06-system/02-python.md) Block | Always text. |
| 'Parameters' of the SQL Block, the values for the names in your SQL | Always text. |

On a row that is always text, you see the type but cannot change it. You can also switch a row to an expression. The row then shows no type, because the result of the expression is the value.

::: design
**REQ-3.1.3.19**

**Typed block settings**: a block setting that feeds a system taking typed values declares that its entries are typed; the SQL block's Driver options is one (REQ-3.4.1.6). Its rows show the type picker beside the per-row expression toggle; an expression row shows no type, because its expression's result is the value. Settings whose values are always text for the system they feed - HTTP headers and query parameters, the HTTP retryable status codes, environment entries, SQL bind values - stay text-only and show their fixed type as a read-only pill: a map setting's values and a list setting's items are saved as text.

An array or map input of a Function Block also has the type picker on each row.
:::

## Types from recipes and other clients

::: details
A recipe or another client can save an array or a map with a type for each item, or with no types at all.

| An item with no type | What it becomes |
|---|---|
| `true` or `false`, with no quotes | A Boolean. |
| An array or a map, or the JSON text of one | An Array or a Map. |
| Any other text | Text, also when it holds only digits. |
| A number in the YAML of a recipe | An Integer, or a Float when it has a decimal point. |

The types of a map go by key. The types of an array are a list, in the order of its items. WAVE refuses to save:

- Types in any other form.
- A type that is not one of the six.
- Types for a value that is not an array or a map.
- A Float item in a recipe that is `NaN` or infinity.

These checks also cover the settings of a Block and the rows of a [Variable Setter](../../blocks/02-controls/11-variable-setter.md).

A field that takes a number also takes the number as text, such as `"0.1234567890123456789"`. This way, a long number keeps every digit. The text follows [the same rule](#write-a-number) as a number that you type.

::: design
**REQ-3.1.3.19**

**An element with no declared type**: a value may carry no record at all, for instance one written by a client that sends none, and a record may omit an element. Each such element is typed by its stored shape: a stored boolean is a boolean, a stored structure (or its exact structural text) is an array or map, and everything else is text.

**Validation**: a stored record must match the value it describes: a map's record is a mapping of keys to element types, an array's record is a list, and each named type is one of the six. A record on a value that is neither an array nor a map, or a type it does not know, is rejected where the value is saved, a Block's and a Variable Setter's record included, so a record on a Setter row whose variable is not an array or a map is refused at Save. A recipe's float element must be a finite number, whether its type is declared or taken from the YAML.

In a recipe, a number with no declared type is an integer, or a float when its YAML has a decimal point.
:::

## Types during a run

::: basics
In a run, each value has the type that you gave it. When you pause the run, you see the real type of each item.

::: details
WAVE uses the same rule for a single value and for an item of an array or a map:

| Type | Value in the run |
|---|---|
| String | The text as you wrote it, whatever it looks like. |
| Integer | The exact whole number. |
| Float | The exact decimal number, up to 28 significant digits. |
| Boolean | `true` or `false`. |
| Array, Map | The items inside it. Nested numbers are exact too. |

Null stays null. Text that does not fit its type stays text in the run. The editors and the check at save refuse such text, so you see the problem before the run.

While a run is paused, the Current value shows the type that each item has at that moment. When you [change a value during a run](04-change-a-value-in-a-run.md), you pick the types of its items in the same way. WAVE shows every digit of a very large whole number, and never rounds an item that you did not edit.

::: design
**REQ-3.1.3.19**

**Run-time realization**: one realization rule serves every scope, identical to the scalar rule. A whole-number element becomes an exact integer; a float element becomes an exact decimal with the uniform 28-significant-digit precision, so arithmetic with it stays exact and mixes with plain numbers; a boolean is a boolean; a string is the text unchanged, whatever it resembles; an array or map element becomes its structure, with nested floats and integers exact. Text that is not a valid value of its declared type stays text rather than failing the realization, as a scalar's does, and the editors and the server's save check refuse it before it is saved (REQ-3.1.3.14 one number rule). A null item or map value stays null and fits any declared element type (see REQ-3.1.3.20).

**Run-time views**: a value read from a running session reports its elements' real run-time types, so a paused run's current value shows a float element as a float and a whole number as a whole number, and a current-value override declares its elements' types just as a saved value does. A whole number beyond the range a browser holds exactly is read as its exact digits, so viewing or overriding a current value never rounds an element nobody edited.
:::

## Secret arrays and maps

::: basics
A secret array or map hides everything about its items: the values, the keys, the types and how many there are.

::: details
WAVE hides the types of the items together with the value. So a masked secret names no key and does not tell how many items it holds. This is true on each screen that reads the value, and in every masked export.

When you leave the masked value as it is and save, WAVE keeps the secret and the types of its items. A row of a Variable Setter that you mark as secret works the same way.

::: design
**REQ-3.1.3.19**

**Secrets**: a secret array or map hides its elements' declared types together with its value on every read and every masked export, so a masked secret names no key and counts no element. A save that sends the masked value back keeps the stored value and its element types together; a Variable Setter row marked secret keeps its element types sealed together with its value at rest, so no read of the Test names its keys or counts its elements, and a masked export leaves them out the same way.
:::
