# Conditions

::: basics
A condition is a check that is true or false, such as 'the status equals 200'. If / Else, Switch, Assert, While Loop and Wait Until use conditions to decide what happens next.

You build conditions from rows. Click 'Add Assertion' to add a row. WAVE joins two rows with AND. Click AND to change it to OR.

::: details
You build conditions in the same way in every Block that has them:

- The branches of an [If / Else](02-if-else.md) and the cases of a [Switch](03-switch.md)
- [Assert](04-assert.md), [While Loop](05-loops.md) and [Wait Until](08-wait-until.md)
- The filters of [CSV](../09-data/01-csv.md) and [Excel](../09-data/02-excel.md)

Under the list of a control are two buttons:

- **'Add Assertion'** adds a row. Pick 'Literal' to [compare a variable with a value](#compare-a-variable-with-a-value), or 'Expression' to [write the whole condition yourself](#use-an-expression-as-a-condition).
- **'Add Group'** adds a group that holds rows of its own. At the bottom of a group, the + button adds a row to it. The button next to it adds a group inside it.

AND or OR joins a row to the next one. A new row gets AND. Click AND to change it to OR, and click again to change it back. WAVE applies AND before OR. To change that order, put rows in a group.

A filter of CSV or Excel uses the same rows, but AND always joins them. It has no OR and no groups. A filter row has no variable: it checks the column that the [filter](../09-data/01-csv.md#filters) names. The buttons are 'Add Literal' and 'Add Expression'.

A While Loop checks its conditions in every iteration, and a Wait Until in every round. A Switch checks each case when it gets to it.

::: design
If/Else branches, Switch cases, Assert, While and Wait Until build their conditions from one condition row, and the CSV and Excel filters use the same row (CSV-12). In the five control Blocks, rows are joined by AND / OR pills and can be nested in groups; Add Assertion and Add Group sit under each control's list. A filter's rows are always joined by AND, with no OR and no groups.

Add Assertion asks for Literal or Expression. A new row is joined with AND, and a click on the AND / OR pill changes one into the other. AND binds before OR, and a group sets another order.

A group has two buttons of its own at its bottom: a + button that adds a row to it, and a button that adds a nested group.

A filter row has no variable: it checks the column of its filter. The buttons of a filter are Add Literal and Add Expression.
:::

![The window of an Assert with one condition: status_code equals 200](../pictures/conditions.webp)

## Compare a variable with a value

::: basics
Pick a variable, pick an operator such as 'equals', and enter the value to compare with. To check that a variable has no value at all, pick 'is null'.

::: details
A literal row compares one variable. It has these parts, from left to right:

| Part | What it does |
|---|---|
| Variable | The variable that you check. |
| Type | Shows the type of the variable. A new row shows `string` until you pick a variable. |
| Operator | How to compare. The page of Assert has [the operators for each type](04-assert.md#operators-for-each-type). |
| Value | What to compare with. |
| Expand button | Opens an editor for a text or an expression. A number has none. |
| '{x}' button | Changes the value from plain text or a number to an expression. |
| Delete, up and down | Delete the row or move it. The arrows also move a row into a group and out of it. |

The variable and the operator set the type of the value. A number variable compares with a number, 'length equals' takes a whole number, and 'has key' takes text.

A text value can also be a template. Click the expand button and pick 'Template'. WAVE fills in the `{{ }}` parts each time it checks the row.

Six operators take no value: 'is null', 'not null', 'is empty', 'is not empty', 'is true' and 'is false'. With one of them, the row shows no value, and 'Save' removes a value that the row still held. A recipe, an import and the REST API remove it too.

The value itself is never null. To check for [null](../../guide/06-variables/09-null.md#conditions-and-loops), use 'is null' or 'not null'.

::: design
**A literal row**, left to right: the variable box (the shared variable picker, VARPICK-1), the type pill showing the picked variable's type, or `string`, its start type, on a new row with no variable yet, the operator list, the compare value, its expand, its {x}, then delete and the up / down pair. The compare value is the one value field (FIELD-1), typed by the variable and the operator: a number variable compares with a number, `length equals` takes a whole number, `has key` takes text. It takes the free width of the row. Text and an {x} value have expand; a number has none, and its empty expand slot keeps the {x} column in line with the rows above and below it. Within one nesting level the expand and {x} columns line up on every row. A text compare value can be a template: expand opens the string editor with Literal / Template, and the template's `{{ }}` parts are filled in each time the row is checked. The compare value never takes null and has no null icon; `is null` and `not null` are the way to check for null (REQ-3.1.3.25). An operator that takes no compare value - is null, not null, is empty, is not empty, is true, is false - shows no value, expand or {x}, and Save drops a value or an {x} mark such a row still holds. A Test or Function saved another way, by a recipe, an import or the REST API, is stored the same way, and its recipe readback shows no value for such a row.

The up / down pair also moves a row into the group next to it, and out of its group from the first or the last place.
:::

## Use an expression as a condition

::: basics
Instead of a comparison, a row can hold one [expression](../../guide/06-variables/07-expressions.md) that you write yourself.

::: details
An expression row starts with a braces sign and has one box for the whole [expression](../../guide/06-variables/07-expressions.md). Click the expand button to write it in the expression editor. The row has no '{x}' button. You delete and move it like any other row. When you leave the box empty, it shows `Condition is required`.

::: design
**An expression row** keeps its braces marker at the left and its expression box, and has expand in the same column as the literal rows' expand, which opens the expression editor; its {x} slot stays empty, so delete and the up / down pair stay in their column.

An empty expression box shows `Condition is required` once the author leaves it or presses Save.
:::

## Change the variable or the operator

::: basics
You can pick another variable or operator at any time. WAVE keeps your value when it still fits, and asks before it clears one.

::: details
When a change would clear the value of a row, WAVE asks you first:

| What you change | What WAVE does |
|---|---|
| The variable | Keeps a value that fits the new type. If the value does not fit, WAVE asks about the change of type. |
| The operator | Keeps a value that fits. If the value would go, the window 'Change operator?' opens. |
| The '{x}' button | Asks when the row holds a value. A switch never moves the value to the other mode. |

The window 'Change operator?' names the new operator and what it clears, and says that you cannot undo the change. Click 'Change operator' to go on.

::: design
**Switching and re-picking**: Switching the compare value's {x} while it holds a value asks first and never carries the value across (FIELD-7). Picking another variable or operator keeps the compare value when it still fits the new type. When a variable pick would drop a value, the shared type-change question asks first (FIELD-13). When an operator change would drop a held compare value, the shared value-loss dialog asks first, titled `Change operator?`, with the body `Changing operator to <operator> will clear <what>. This cannot be undone.` and the confirm button `Change operator`.
:::

## Messages on a row

::: basics
WAVE marks a row that is not complete or not right, with a message under the box. Fix every marked row, then save.

::: details
| Message | What it means | When it shows |
|---|---|---|
| `Choose a variable.` | The row has no variable. | After you leave the box, or after 'Save' |
| `Value is required` | The value is empty, or its expression is empty. | After you leave the box, or after 'Save' |
| A message about the value | The value is wrong, such as a number that is not valid. | At once, while you type |
| `Condition is required` | The box of an expression row is empty. | After you leave the box, or after 'Save' |
| `At least one assertion is required` | The list, or a group in it, has no row. | After 'Save' |

The box with the problem gets a red border, and the message shows under it.

Empty text is a valid value when you enter it on purpose. The box then shows `<empty string>`, and WAVE compares with empty text.

A branch or a case with a message shows a warning sign on its card. A card with no condition shows the sign only after 'Save'.

When 'Save' finds a problem that no message showed yet, it saves nothing. The window stays open and scrolls to the first message, but the cursor stays where it was. While a message shows, you cannot click 'Save', and the bottom of the window reads `Save is disabled: the settings have errors`.

::: design
**Errors**: A row's problems show on the row by the one error rule (FIELDERR-1, FIELDERR-3). A fresh window and a just-added row stay quiet: a row with no variable or an empty compare value shows its message once the author leaves that box or presses Save, and a value typed that is wrong shows its message at once, while the author types. An empty condition list has no box to leave and shows its message only after Save. A Save that reveals hidden problems saves nothing, keeps the window open and scrolls the first message into view; focus stays where it was. A shown message: the box takes the destructive border and a one-line message sits under it, and the row grows so the message never covers the AND / OR pill below. A row with no variable shows `Choose a variable.` under the variable box. A compare value nobody filled in - an empty box, or an empty expression in {x} - shows `Value is required` under the value; empty text typed on purpose shows `<empty string>` and compares with empty text (FIELD-4). A number that breaks the one number rule shows the one field's message. A branch or case card holding a shown error shows the warning mark after its badge, and a case card with no condition shows it only after Save. An empty condition list shows `At least one assertion is required`. Save stays enabled while every problem is still hidden; once a message shows, Save is disabled and the footer note reads `Save is disabled: the settings have errors` until the problems are fixed.

A group with no row shows the message of an empty list too.
:::

## What Save refuses

::: basics
The window saves a condition only when it is complete. When you save or run the Test, WAVE also checks that each variable in it exists.

::: details
WAVE reads every row, also the rows inside groups. 'Save' in the Block's window refuses these:

- A row with no variable, or with no value when its operator takes one.
- An expression row with an empty box.
- A number that is not valid.
- A list or a group with no row.

When you save or run the Test, WAVE also refuses these:

- A variable that does not exist, in a row or in an expression.
- An expression that would change data. [Expressions](../../guide/06-variables/07-expressions.md#an-expression-only-reads) only read.

You can still save the window with such an expression. It shows an amber message at most.

WAVE also refuses rows that are not joined correctly. The window joins each row that you add, so this problem comes only from an import or a recipe. You then see one of these messages:

| Message | What is wrong |
|---|---|
| `Condition items in '<list place>' must be joined by 'and' or 'or'` | Two rows have nothing between them. |
| `'and' and 'or' go between two conditions` | An AND or an OR is first, last or next to another one. |

WAVE reports only the first such problem in each list. The run refuses the list with the same message.

::: design
**Save check**: The save check reads every condition row at any group depth as it reads a Block field: a row needs a variable, and a compare value when its operator takes one; a compare value must fit its type; a checked variable, an expression row or a compare-to expression that names a variable that is not declared, or an expression that would change data, is refused ([Expressions Are Read-Only](../../guide/06-variables/07-expressions.md#an-expression-only-reads)). The rows of one list are joined by AND / OR: two rows side by side with nothing between them are refused with `Condition items in '<list place>' must be joined by 'and' or 'or'`, and an AND / OR that stands first, last or next to another one is refused with `'and' and 'or' go between two conditions`. The save reports one finding per list, at its first break, and the run refuses such a list with the same message. The window always joins the rows it adds, so only a Test written another way, by an import or a recipe, can hold such a list. Conditions keep their own evaluator at run, because a While, a Wait Until and a Switch check them again each time they reach them.
:::
