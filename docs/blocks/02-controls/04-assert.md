# Assert

::: basics
Assert checks that values are what you expect. The check passes or fails, and you choose what a fail does to the Test.

Put it after a Block that brings a result. For example, an HTTP Block saves the status of an answer in a variable, and an Assert checks that the status is 200.

::: details
Assert is a control that checks the values of variables while the Test runs. It holds one or more assertions, and together they pass or fail.

Assert reads only variables. It does not take a value out of JSON or XML by itself. Let the Block before it, such as [JSON](../09-data/03-json.md), [XML](../09-data/04-xml.md) or [HTTP](../03-network/01-http.md), store the value in a variable, and then check that variable.

The settings of an Assert are:

| Setting | Default | What it does |
|---|---|---|
| Assertions | None, required | [What the Assert checks](#write-the-assertions) |
| 'Branching Mode' | 'Split' | [One lane or two](#choose-one-lane-or-two) out of the Block |
| 'Fail Current Scope' | Off | [If a fail counts](#choose-what-a-fail-does) as a failure of the Test |

'Branching Mode' and 'Fail Current Scope' take no expression.

Assert has one [output](../../guide/06-variables/10-block-outputs.md), 'Passed'. It is true when the assertions pass and false when they fail.

::: design
**REQ-3.5.1.11** Assertion block with success/failure branches

The assert control evaluates a set of typed assertions against runtime variable values and routes execution based on the result. It operates purely on variables already in scope - upstream plugins (JSON, XML, HTTP, etc.) extract and store values; the assert control validates them.

- **REQ-3.3.3.5** Response body validation (JSON/XML)
- **REQ-3.3.3.7** Validate JSON event fields and structure

**Composition with Data Plugins**: Assert contains no JSON/XML extraction. Validation is achieved by composing assert with upstream data plugins that store extracted values as variables.

**Parameter Schema**:

| Parameter | Type | Required | Default | Description |
|-----------|------|----------|---------|-------------|
| `mode` | string enum | yes | `"split"` | `"single"` or `"split"` |
| `assertions` | list | yes | - | Ordered list of assertion rows with AND/OR grouping |
| `fail_current_scope` | boolean | no | `false` | When true, a failed assertion in single mode fails the block and stops the flow; in split mode the flow continues down the fail branch and the Test or Function it runs in ends failed |

**Output Variable**: Single `passed` boolean reflecting the aggregate assertion result.

**REQ-3.5.1.11**

**Assert Configuration**: The Assert's condition rows sit directly under INPUT PARAMETERS ([Conditions](01-conditions.md)), with Add Assertion and Add Group under them; OUTPUT VARIABLES offers Passed. Below it the BRANCHING MODE section offers Single and Split, each with a one-line description, and under a divider the Fail Current Scope checkbox with its description. Branching Mode is required and starts on Split, Fail Current Scope starts off, and neither takes {x}. Assert and Wait Until draw this option section with one shared component. Changing Branching Mode replaces the Assert's handles and keeps its pass connection: Split to Single moves it to the single output and removes the fail connection, after the `Remove links?` question on Save (WAIT-13); Single to Split moves the single output's connection to pass with no question.
:::

## Write the assertions

::: basics
Click 'Add Assertion' to add a check. Each one compares a variable with a value, or holds an [expression](../../guide/06-variables/07-expressions.md) that is true or false. Join them with AND or OR.

::: details
An assertion is a condition, and you build it from the same rows as in every other control. The page [Conditions](01-conditions.md) tells how to add, join and group rows, and [what WAVE refuses](01-conditions.md#what-save-refuses). There are two kinds:

- **Literal**: Compares one variable with a value. The value is plain, an expression, or a text template. WAVE fills in the `{{ }}` parts of a template each time it checks the row.
- **Expression**: Holds one Python expression that is true or false.

All rows together give one result.

### Match text with a pattern

'matches regex' compares a text with a regular expression in the syntax of Python. The rules here hold for every pattern that you write in a Test:

- 'matches regex' in Assert, [If / Else](02-if-else.md), [Switch](03-switch.md), [While Loop](05-loops.md#while-loop) and [Wait Until](08-wait-until.md)
- The filters of [CSV](../09-data/01-csv.md) and [Excel](../09-data/02-excel.md)
- `matches_regex` on a [table](../../guide/06-variables/06-tables.md), in any expression
- 'Pass pattern' and 'Fail pattern' of [Shell Script, Shell Exec](../06-system/01-shell-script-and-shell-exec.md) and [Python](../06-system/02-python.md)
- 'RegEx Pattern' of [File I/O](../06-system/03-file-io.md)

A pattern gives the same result on the WAVE host and on a remote host.

Some patterns take very long on some texts. This is no error, and WAVE shows no message for it. The pattern runs until it finishes, and then gives its normal result:

- **What waits**: Only the run of the Block waits, with all branches of its Parallel. Every other page and run works at normal speed. Log lines and variables keep arriving while the match runs.
- **Time limit**: A match has no limit of its own. When the timeout of a script Block or a Wait Until passes during a match, the match ends. The Block then gives up as after any timeout.
- **Limits around the Block**: The time limit of a [Parallel](07-parallel.md#time-limits) or a [loop](05-loops.md#limit-the-time-of-a-loop) around the Block ends the match too.
- **Expressions in a setting**: WAVE works them out before the Block starts. The timeout of the Block does not cover them.
- **Stop**: The run ends at once and does not wait for the match. The stopped Block writes no variable and no log line. Only a script Block still stores its 'Stdout', 'Stderr' and 'Exit Code'.

The regular expressions in the address list of the [proxy](../../guide/14-settings/04-proxy.md#choose-the-addresses) have a time limit of their own.

::: design
- **REQ-3.3.1.1** Exact string matching
- **REQ-3.3.1.2** Regular expression patterns
- **REQ-3.3.1.4** Count-based validations (equal, less, greater)

**Assertion Row Types**: Each assertion row is either literal (variable + type + operator + value) or expression (a single boolean Python expression). A literal row's compare value is a plain value, an expression, or - where it is text - a template whose `{{ }}` parts are filled in each time the row is checked; it is never null. The rows are drawn and checked as [Conditions](01-conditions.md) describes. Multiple rows are combined using AND/OR logic with optional grouping for precedence. The overall result is a single `passed` boolean.

Expression rows accept any Python boolean expression referencing in-scope variables, with AST-based validation at design time. The save check reads every row at any group depth as it reads a Block field: an expression row or compare-to expression that reads an undeclared variable or would change data is refused at Save, as the run refuses it.

**REQ-3.3.1.2** Regular expression patterns

A "matches regex" check compares text with a regular expression in Python's syntax. The matching rules below are the same for every pattern a person writes: the check in Assert, If/Else, Switch, While and Wait Until, the CSV and Excel filters, a table's `matches_regex` in any expression, the pass and fail patterns of Shell Script, Shell Exec and Python, and the File I/O List pattern. A pattern that is not valid is reported by the message of the place it is used in. The proxy's address list is not part of this and keeps its own guard.

**Slow Patterns**: Some patterns take very long on some texts. Such a pattern runs until it finishes and then gives its ordinary result. It is no error, and WAVE shows no message for it. Only the run it belongs to waits, that run's other Parallel lanes included; every other page, run and request is answered at normal speed.

**Time Limit**: WAVE sets no time limit on a match. The limits are a Timeout set on the Block itself, a script Block's or a Wait Until's, and the time limit of a loop or a Parallel around it, which ends the match too. When the Block's own Timeout passes during a match, the match ends and the Block gives up with its ordinary timeout outcome and message. A Block without a Timeout has no limit, and a setting that is resolved before a Block starts is not under that Block's Timeout.

**Stop**: A Stop during a match ends the run at once, without waiting for the match. Nothing of the stopped Block reaches the run afterwards: no variable, no console line and no failure. A script Block is the exception: it still returns its Stdout, Stderr and Exit Code.

**Pattern Process**: On the WAVE host a pattern is matched in a process of its own, because a match inside WAVE's own process would hold up everything else WAVE does and could not be ended early. The process starts when a Block first needs a pattern, serves all of that Block's patterns and ends with the Block. A container that checks between other Blocks (While, Switch, Wait Until) holds one process from its first pattern until the container ends. An expression evaluated outside a run gets a process for that one evaluation. The process holds only the pattern and the text it is sent, writes nothing to disk, and gets neither on its command line.

**No Process Left Behind**: No pattern process outlives its Block, whichever way the Block ends: a finish, a failure, a Timeout, a Stop, a Parallel lane cut short by another lane or by its time limit, or a round cut short by Wait Until. In each of these WAVE waits until the process is gone. The process runs under the same watchdog as a script Block's, so it also ends when WAVE itself crashes or is killed, even in the middle of a match.

**Results Unchanged by Waiting**: While a match runs, console lines and variable updates keep arriving, and results and their order do not depend on how long a match takes. The expressions of one run are evaluated one at a time and a variable write from another lane waits its turn, so lanes that share variables never disturb each other.

**Remote Host**: On a remote host a Block already runs in a request process of its own, so it matches there and starts no second process. Both places use Python's standard engine, so a pattern gives the same result in both. A Python Block's Timeout ends a match there as well, and a Stop ends the request process.

The time limit of a loop around the Block ends a match too.
:::

## Operators for each type

::: basics
The type of the variable decides which operators you can pick. A number has 'less than', and a text has 'contains'. Every type has 'is null'.

::: details
| Type | Operators |
|---|---|
| Integer, Float | equals, not equals, less than, greater than, less or equal, greater or equal, is null, not null |
| String | equals, not equals, contains, does not contain, starts with, ends with, matches regex, is null, not null |
| Boolean | is true, is false, is null, not null |
| Array | contains, does not contain, is empty, is not empty, length equals, is null, not null |
| Map | has key, does not have key, is empty, is not empty, is null, not null |
| Table | is null, not null, is empty, is not empty |

The page [Value types](../../guide/06-variables/05-value-types.md) tells what each type is. These rules hold for the check:

- The operators for a String treat upper and lower case as different.
- 'matches regex' is true when the pattern fits any part of the text. To test the whole text, start the pattern with `^` and end it with `$`.
- 'length equals' compares the number of items in an array with a number.
- 'contains' and 'does not contain' on an array read a value that you type both as text and as a number. A typed `3` finds the number `3` and the text `'3'`. To look for the number only, enter `3` as an [expression](../../guide/06-variables/07-expressions.md).
- A Table is empty when it has no rows.

::: design
**REQ-3.3.1.1, REQ-3.3.1.2, REQ-3.3.1.4**

| Type | Operators |
|------|-----------|
| integer/float | equals, not equals, less than, greater than, less or equal, greater or equal, is null, not null |
| string | equals, not equals, contains, does not contain, starts with, ends with, matches regex, is null, not null |
| boolean | is true, is false, is null, not null |
| array | contains, does not contain, is empty, is not empty, length equals, is null, not null |
| map | has key, does not have key, is empty, is not empty, is null, not null |
| table | is null, not null, is empty, is not empty |

**Typed values**: `length equals` compares the item count as a number, and `contains` and `does not contain` on an array compare typed values, so the integer `3` and the text `'3'` are different items.

A typed compare value is read as the type of each number item, so a typed `3` finds the integer `3` and the text `'3'`. The expression `3` finds only the number. The string operators are case-sensitive, and `matches regex` is true when the pattern fits any part of the text.
:::

## Check a value that is null

::: basics
A [null](../../guide/06-variables/09-null.md) value holds nothing. To check for it, pick 'is null' or 'not null'.

::: details
When a literal assertion checks a variable that is [null](../../guide/06-variables/09-null.md), it still gives true or false. The page Null has [the answer of each operator](../../guide/06-variables/09-null.md#conditions-and-loops).

'is null' and 'not null' tell a null value from an empty one, and they take no value to compare with.

When an assertion fails on a null value, the log shows `actual: null`.

::: design
**REQ-3.3.1.1, REQ-3.3.1.2, REQ-3.3.1.4**

**Null values**: A literal row treats a null value as holding nothing: equals, every ordering comparison (less, greater, less or equal, greater or equal), contains, starts with, ends with, matches, has key, is true and is false answer false; not equals, does not contain and does not have key answer true; is empty and length equals 0 answer true; is not empty and any other length answer false. "is null" and "not null" tell null from empty, take no compare-to value, and are written `is_null` and `is_not_null` in a recipe. A table is empty when it has no rows. A failed assertion on a null value shows `actual: null`. The rule is the same in every block that checks a value (see REQ-3.1.3.25).
:::

## Choose one lane or two

::: basics
With 'Split', the Block has a lane for a pass and a lane for a fail. With 'Single', it has one lane, which leads to the next Block.

::: details
'Branching Mode' sets the lanes at the bottom of the Block:

| Branching Mode | Lanes | Where the flow goes |
|---|---|---|
| 'Split' (the default) | Pass at the left, with a green check mark. Fail at the right, with a red X. | Down the pass lane after a pass, and down the fail lane after a fail |
| 'Single' | One | On to the next Block after a pass. A fail also goes on, unless 'Fail Current Scope' is on. |

After a run, the connection of the lane that ran is green for a pass and red for a fail. The other one is dimmed.

You can change the mode later, and the main connection stays:

- **From 'Single' to 'Split'**: The connection moves to the pass lane.
- **From 'Split' to 'Single'**: The connection of the pass lane moves to the one lane, and the connection of the fail lane goes away. 'Save' asks 'Remove links?' first.

::: design
**REQ-3.3.1.5** Configurable failure behavior (stop/continue)

**Operating Modes**: The control has two modes; split-output mode is the default:

- **Single-output mode**: One outgoing handle. Pass = green/INFO log, execution continues. Fail = amber/WARN log with failed assertion details, then continues (default); with `fail_current_scope` enabled the failure is a block failure instead - red/ERROR log with failed assertion details, and the flow stops at the Assert.
- **Split-output mode**: Two handles (pass/fail). Pass = follow pass edges. Fail = follow fail edges. With `fail_current_scope` enabled the failure also marks the current scope failed; the flow still follows the fail edges, which is where cleanup belongs.

**REQ-3.3.3.5, REQ-3.3.3.7**

**Canvas Visuals**: Single mode has one bottom handle. Split mode has two bottom handles: left = pass (green checkmark), right = fail (red X). Before execution, pass edges are green and fail edges are red (structural coloring). A mode switch keeps the pass edge, the Assert's main link: Single to Split moves the single handle's edge to pass, and Split to Single moves the pass edge to the single handle and removes the fail edge after the `Remove links?` question on Save (WAIT-13). After execution, only the taken branch retains its color; the untaken branch is dimmed.

- **REQ-3.5.0.8** Structure metadata for visual rendering
- **REQ-3.5.0.9** Branch definitions for container controls

- **Single mode**: returns sequential hint. Pass/fail recorded in output variable but does not affect traversal, unless `fail_current_scope` is on: a failure then fails the block and the flow stops at the Assert.
- **Split mode**: returns branching hint with `__branch: "pass"` or `"fail"`. Engine follows matching edges only.
- **Evaluation error**: bypasses branching entirely, halts execution like any plugin crash.
:::

## Choose what a fail does

::: basics
A failed check gives a warning, and the Test goes on. Turn on 'Fail Current Scope' to make the Test fail. With 'Single', the flow then stops at the Assert. With 'Split', it goes on down the fail lane.

::: details
'Fail Current Scope' decides if a failed check is only a warning or counts as a failure:

| Result | Fail Current Scope | Block color | Log level | With 'Single' | With 'Split' |
|---|---|---|---|---|---|
| Pass | On or off | Green | `INFO` | The flow goes on. | The flow takes the pass lane. |
| Fail | Off (the default) | Amber | `WARN` | The flow goes on. | The flow takes the fail lane. |
| Fail | On | Red | `ERROR` | The Assert fails, and the flow stops there. | The flow takes the fail lane, and the Test or the Function fails at its end. |

**With 'Single'**, the Assert fails like any other Block. A [Try / Catch](06-try-catch.md) around it catches the failure. With no Try / Catch, the Test ends as failed. In a Function, the Function Block reports failed.

**With 'Split'**, the Assert marks the Test or the Function that it runs in as failed. The flow goes on in the fail lane, so you can clean up there.

- The mark always goes to the Test or the Function around the Assert, never to a control or a Remote Execution. An Assert in a loop, a branch, a Try / Catch path or a Parallel marks the Test or the Function around them.
- A marked Test ends as failed.
- A marked Function makes its Function Block fail. The flow stops at that Block, unless a Try / Catch around the Block catches the failure.
- A Try / Catch around the Assert does not run its catch path for the mark, and does not clear it.

To stop a run on purpose with a status that you choose, use [Halt](10-halt.md).

::: design
**REQ-3.3.1.5**

**`fail_current_scope` Toggle**: Controls whether an assertion failure is informational or counts, and how it counts depends on the mode.

- **Single mode - a flow gate**: the failure is a block failure, exactly like any failed block. The Assert paints failed and the flow stops there. A surrounding Try/Catch catches it through its catch path; otherwise the failure ends the enclosing Function, whose Function Block reports failed, or the root Test, which ends failed.
- **Split mode - a scope mark**: the failure marks the current scope failed and the flow continues down the fail branch. The current scope is the innermost enclosing root Test or Function body. Loop bodies, branches, Switch cases, Parallel lanes, Wait Until bodies, Remote Execution bodies and Try/Catch paths are not scopes: a mark made inside any of them lands on the Test or Function body around them. The mark records an expected failure the Assert already handled, so no Try/Catch runs its catch path for it and no Try/Catch clears it.

| Mode | `fail_current_scope` | Assertions | Block Color | Log Level | Scope Result | Execution |
|------|-------------|-----------|------------|-----------|-------------|-----------|
| single or split | false (default) or true | pass | green | INFO | unchanged | continues (pass edges in split mode) |
| single | false (default) | fail | amber | WARN | unchanged | continues |
| single | true | fail | red | ERROR | block failure | stops at the Assert |
| split | false (default) | fail | amber | WARN | unchanged | continues down the fail edges |
| split | true | fail | red | ERROR | scope marked failed | continues down the fail edges |

A mark is observed when its scope ends: a marked root Test ends with terminal status `failed`; a marked Function body makes its Function Block report failed, which is a failed block in the flow the Block sits in - that flow stops at the Function Block unless it sits in a Try/Catch, which catches it. Stopping a run on purpose, with a chosen status and scope, is the Halt control's job.

**REQ-3.5.1.12** Success branch logs and continues

**Pass Semantics**: All assertions true - block turns green, INFO log, follows pass handle (split) or continues (single).

**REQ-3.5.1.13** Failure branch logs with a configurable outcome

**Fail Semantics**: Combined result is false. Behavior depends on `fail_current_scope` and the mode:

- **`fail_current_scope=false` (default)**: Block turns amber (warning), WARN log with per-assertion detail. Scope result is unaffected - the assertion is informational. Single mode continues; split mode follows the fail handle.
- **`fail_current_scope=true`, single mode**: Block turns red (failed), ERROR log with per-assertion detail, and the Assert fails as a block: the flow stops at the Assert and the failure travels outward the way any block failure does.
- **`fail_current_scope=true`, split mode**: Block turns red (failed), ERROR log with per-assertion detail, the current scope is marked failed, and the flow follows the fail handle to the end of the scope.

WARN (not ERROR) is the default because assertion failure is a controlled outcome. ERROR is reserved for `fail_current_scope=true`, where the user explicitly wants the failure to count.

**REQ-3.3.3.5, REQ-3.3.3.7**

Block border color on completion:
- Pass: green (success)
- Fail with `fail_current_scope=false`: amber (warning) - informational failure
- Fail with `fail_current_scope=true`: red (failed) - in single mode a block failure that stops the flow; in split mode a scope mark (the Test ends failed, a Function Block reports failed)
:::

## Read a failed check in the log

::: basics
The log tells how many assertions failed. Under that, it shows each failed one with the value that it found.

::: details
The first line counts the assertions that failed, such as `Assertion failed: 1 of 3 assertions failed`. Under it, the log shows each failed one. After AND, WAVE stops at the first assertion that fails, so it can check fewer assertions than you wrote.

- **Literal**: The log shows the value that the variable had, after `actual:`.
- **Expression**: The log shows the expression. Under it is one line for each variable that it reads, with the name and the value. You see why the expression was false without a new run.

These rules hold for the values:

- Text is in quotes.
- WAVE cuts a value at 1000 characters.
- Secret values are masked, as in every line of the log.

When the Assert fails with 'Single' and 'Fail Current Scope' on, that first line is also the message of the failure. A catch path can read it from [the error that it caught](06-try-catch.md#read-the-error).

::: design
**REQ-3.5.1.13**

**Failure Summary**: The failure log opens with a count of how many of the assertions failed out of how many the author declared, followed by one detail line per failed assertion. AND-connected assertions short-circuit at the first failure, so fewer assertions may be evaluated than declared; the summary always counts what the author wrote, so the reader can locate the block's conditions from the message alone. When a single-mode failure fails the block, the same summary is the failure's message, so a catch path reads it from the caught error.

**Values an expression read**: A failed expression row prints its `  - Expression: <text>` line and, under it, one line per variable the expression reads, in the order the expression first uses them: `    <name>: <value>`. The value is in the run log's print form, a string quoted, cut at 1000 characters as an `actual:` value is, and masked as every run log line is. A name that is not a variable, such as the helper `max`, is not printed. The reader sees why the expression was false without a rerun.
:::

## When an expression stops with an error

::: basics
An expression can also stop with an error, which is not the same as a failed check. The Assert then fails like any other Block that has an error.

::: details
A failed check is a clear answer: false. An error means that the expression is wrong, or that it cannot work with a value, such as an empty one. The Assert then has no result. With 'Split' and with 'Single', it fails like any other Block that has an error, and the flow stops there.

The log shows the expression and the values that it read, at the level `ERROR`. Then it shows `Block '<name>' failed: <message>`. It does not count the failed assertions.

::: design
**REQ-3.3.1.5**

In both modes, a Python evaluation error (exception during assertion evaluation) halts execution like any plugin crash, after the Assert logs the expression and the values it read ([Read a failed check in the log](#read-a-failed-check-in-the-log), under REQ-3.5.1.13). Evaluation errors are distinct from assertion failures: a failure is a deliberate `false` result; an evaluation error is a programming mistake.

**REQ-3.5.1.13**

**An expression that stops with an error**: When an expression row stops with an error, such as the empty-value message of REQ-3.1.3.23, the Assert logs, at ERROR with source Assert, the `  - Expression: <text>` line and under it the same value lines, then the run's line `Block '<name>' failed: <message>`. No `Assertion failed` summary prints, because no result was reached.
:::

## Disable or skip an Assert

::: basics
When you disable an Assert, WAVE does not check anything. The Test goes on as after a pass.

::: details
When you disable or [skip](../../guide/05-workbench/04-blocks-on-the-canvas.md#disable-or-skip-a-block) an Assert, WAVE does not check anything. With 'Split', the flow goes on in the pass lane, and the fail lane is skipped. With 'Single', it goes on to the next Block.

::: design
A disabled or skipped Assert checks nothing. In split mode the flow goes on in the pass lane and the fail lane is skipped. In single mode it goes on to the next Block.
:::
