# Log

::: basics
Log writes a message of your own to the log of a run. Put one where you want to see how far a Test got, or what value a variable had.

::: details
Log writes a message of your own to the log of a run. Use it for these things:

- Mark how far the run got, for example `Starting the checks`.
- Show a value that the Test worked out, or what a variable holds.
- Say how a check ended.
- Leave a record for an audit.

WAVE writes other lines to the log by itself. A Log Block adds the lines that you choose. It has no output variable.

::: design
**REQ-3.4.1.17** Log plugin (write messages to execution log with configurable level)

The log plugin enables test designers to write explicit messages to the execution log with configurable severity levels, providing workflow progress markers, diagnostic output, and audit trail entries.

**Plugin Purpose and Use Cases**: The log plugin emits explicit log entries at designated workflow points. Primary use cases include progress markers for workflow milestones, diagnostic output displaying computed values or variable states, status messages reporting validation outcomes, and audit trail entries for compliance. Unlike implicit plugin logging (internal diagnostics), log plugin messages are user-authored content appearing prominently in execution artifacts.
:::

## Message

::: basics
Type the text to write. To put a value of the Test in the message, use an expression.

::: details
'Message' is required. You can give it in two ways:

- **As text**: WAVE writes it as you typed it. In a [template](../../guide/06-variables/08-templates.md), WAVE writes the value of each `{{ }}` piece in its place.
- **As an [expression](../../guide/06-variables/07-expressions.md)**: WAVE works out the Python expression during the run and writes the result. An f-string is the usual form, such as `f"Request to {endpoint} returned {status_code}"`.

The result of the expression can have any type:

| Value | What the log shows |
|---|---|
| Text | The text as it is |
| Boolean | `true` or `false` |
| Number | The number as written |
| Array, map or table | JSON text |
| [Null](../../guide/06-variables/09-null.md) | `null` |

A `{{ }}` piece that is null prints `null` too. 'Message' differs from every other text setting in two ways: the others refuse a value of the wrong type, and a null piece in them fails the Block.

Text that Python builds inside the expression follows the rules of Python. So an f-string writes `None` for a null value.

WAVE [masks](../../guide/07-secrets/01-masking-and-reveal.md) secret values in the message, as in every other line of a run.

::: design
**REQ-3.4.1.17**

**Message Content and Expression Support**: The plugin accepts a required message parameter containing text to write. When the expression toggle is enabled, the message is a Python expression evaluated at runtime - typically an f-string for dynamic content (e.g., `f"Request to {endpoint} returned {status_code}"`). In literal mode, the message is static text written as-is. An expression message takes a value of any type: text is written as it is, and any other whole value is written in WAVE's print form - `true` or `false`, a number as written, and a list, map or table as JSON text (see REQ-3.1.3.23). Every other text setting still refuses a value of the wrong type. The message is a data field: a null message, and any null `{{ }}` piece in it, prints `null`, the one field where a null piece prints instead of failing. Text Python builds itself inside an expression, such as an f-string, still writes Python's own `None` (see REQ-3.1.3.23).

Secret values in the message are masked, as in every other line of a run.
:::

## Level

::: basics
The level says how much a message matters, from DEBUG to FATAL. The default is INFO, for the normal progress of a Test.

A run leaves out messages below its own log level. That level is INFO at first, so a DEBUG message shows only after you set it to DEBUG.

::: details
'Level' says how much the message matters:

| Level | Use it for |
|---|---|
| DEBUG | Details that help you find a problem |
| INFO | The normal progress of the Test. This is the default. |
| WARN | Something important to notice |
| ERROR | A serious problem |
| FATAL | A critical problem |

A run writes only the messages at its own log level and above. A message below that level is written nowhere. Where you run the Test decides which setting counts:

- **In the Workbench**: ['Log Level'](../../guide/09-run-and-debug/07-console.md#filter-by-level) of the open Test or Function.
- **Everywhere else**: 'Run Log Level' in [Settings](../../guide/14-settings/index.md#log-levels).

Both are INFO at first. To see a message at DEBUG, set the level to DEBUG before the Block runs.

You can also filter the written messages by level, for example with 'Show' in the Console.

The level never changes the result: the Block passes and the Test goes on, also after an ERROR or a FATAL. To end a Test on purpose, use [Halt](../02-controls/10-halt.md) or [Assert](../02-controls/04-assert.md). When the run fails for another reason, its [failure summary](../../guide/11-results/03-artifacts.md#look-at-the-files-of-a-run) lists your ERROR and FATAL messages too.

::: design
**REQ-3.4.1.17**

**Configurable Log Level**: The plugin accepts a level parameter specifying message severity. Supported levels follow the standard hierarchy: DEBUG for verbose diagnostics, INFO for general progress (default), WARN for important notices, ERROR for significant problems, and FATAL for critical issues. The level determines positioning in filtered log views and attention level during monitoring. A message below the level the run writes at is written nowhere: that level is Run Log Level in Settings, or Log Level of the open Test or Function in the Workbench (REQ-3.7.2.6). The block has no output variable; it only writes its line.

Both levels are INFO at first, so a DEBUG message is written only after the level is set to DEBUG. No level changes the result of the block or of the test. In a failed run, the failure summary also lists the ERROR and FATAL messages of the Log blocks.
:::

## Where the message shows

::: basics
Your message shows in the log of the run, with the time and the level. During a run, you see it in the Console under the canvas.

::: details
Each message that the run writes is one entry in its log. You find it in these places:

- In the [Console](../../guide/09-run-and-debug/07-console.md), during the run and after it.
- In the logs of the [report](../../guide/11-results/02-reports.md#read-the-logs).
- In the log file of the Test, among the [artifacts](../../guide/11-results/03-artifacts.md) of the run.

In the Console and in the report, the line shows its time, its level, its source and the message with the values of the run. The source tells what wrote the line: `Log` for your message, and `SYSTEM` for WAVE itself. When you give the Block a name of its own, the name shows too, so give each Log Block a clear one.

::: design
**REQ-3.4.1.17**

**Execution Artifact Integration**: Messages appear in execution artifacts with standard metadata: timestamp, log level, source context, and resolved content. Log entries are visually distinguishable from framework diagnostics, making workflow messages easy to locate.

The source of a message is `Log`, followed by the name of the block when the user gave it one. The lines of WAVE itself have the source `SYSTEM`.
:::
