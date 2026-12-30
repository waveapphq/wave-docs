# Logging

::: basics
WAVE writes two logs. The log of a run tells you what each Block did. The log of the server is for the person who looks after WAVE, and tells what the server does.

::: details
WAVE writes two separate logs, for two kinds of readers:

| Log | Who reads it | Where it shows | What it holds |
|---|---|---|---|
| Log of a run | The person who runs a Test | In the [Console](../../guide/09-run-and-debug/07-console.md), live | What the run, its Blocks and its Functions do |
| Log of the server | The person who looks after WAVE | In the terminal of the server | Requests, the lines of all runs, and the start of the server |

Each line of both logs starts with the time and the level. The time uses the 24-hour clock and shows milliseconds, such as `14:05:09.120`. In the log of the server, it is in UTC.

::: design
- **REQ-3.7.2.5** Custom logging from tests/blocks
- **REQ-3.7.2.6** Log levels (DEBUG, INFO, WARN, ERROR, FATAL)
- **REQ-5.2.3.5** Request/response logging middleware for audit trail

**Two Log Streams**: Backend produces two distinct log streams for different audiences. The test console stream delivers execution logs to the frontend via WebSocket - format is `HH:MM:SS.mmm LEVEL [SOURCE] message` where SOURCE names what wrote the line: `SYSTEM` for the engine's own lines, `FUNCTION` for the lines a Function writes about itself, and for a block the block type's name as the palette shows it, alone when the block's Name matches it (`SQL`) and followed by the Name when it does not (`SQL : Run PSQL Proc`). A block's Description never appears in SOURCE. The engine's own lines name a block by its Name (`Block 'PSQL' failed: ...`), never by its Description. The backend terminal stream shows server operations to developers via stdout - format is `HH:MM:SS.mmm LEVEL message` with self-describing messages (no artificial source category). Both use 24-hour timestamps with milliseconds and right-padded 5-character log levels.

The lines of the server show the time in UTC.
:::

## Lines of a run

::: basics
Each line shows the time, the level, what wrote the line, and a message. So you can see which Block a line belongs to.

::: details
A line of a run has the form `HH:MM:SS.mmm LEVEL [SOURCE] message`. The source tells what wrote the line:

| Source | What wrote the line |
|---|---|
| `[SYSTEM]` | WAVE itself: the start and the end of the run and of each Block, and errors. |
| `[FUNCTION]` | A Function, about itself. |
| `[SQL]` | A Block that still has the name of its type. The source is that name, as the [Tools Palette](../../guide/05-workbench/02-tools-palette.md) shows it. |
| `[SQL : Run PSQL Proc]` | A Block with a name of its own. The source is the type, then the name. |

[Console](../../guide/09-run-and-debug/07-console.md#read-a-line) lists a few more sources. The description of a Block never shows in the source. When WAVE writes a line about a Block, it uses the name of the Block, as in `Block 'PSQL' failed: ...`.

::: design
**REQ-3.7.2.5, REQ-3.7.2.6, REQ-5.2.3.5**

**Test Console Format**: `[SYSTEM]` for execution lifecycle messages (start, complete, errors). `[Type]` for a block whose Name matches its type's name, where Type is the name the palette shows for the block type. `[Type : Name]` for a block whose Name differs from its type's name. This format enables filtering by source in the UI.
:::

## Block start and end

::: basics
WAVE can log when a Block starts and when it is done, so you can see how long it took. A run writes these lines only at the level `DEBUG`. To get them, set 'Log Level' to `DEBUG` under 'Runtime Options' in the Workbench.

::: details
WAVE writes a line when a Block starts and a line when it is complete. The second line shows how long the Block took. Both have the level `DEBUG`, so a run writes them only when [its level](#set-the-log-level) is `DEBUG`.

At `DEBUG`, a run also writes one line with the settings that a Block started with, and one with its outputs. WAVE cuts long values in these two lines.

When a Block fails, a line with the level `ERROR` tells why.

WAVE [masks](../../guide/07-secrets/index.md) secret values in all lines of a run.

::: design
**REQ-3.7.2.5, REQ-3.7.2.6, REQ-5.2.3.5**

**Lifecycle Events**: Block execution emits start and completion logs with duration. Plugin execution logs initialization, outcome, and cleanup. Parameters and return values are summarized with automatic secret masking. Errors include stack traces and relevant variable context.

The start and completion lines of a block have the level DEBUG, so a run writes them only when its level is DEBUG.
:::

## Follow the log live

::: basics
The lines of a run arrive on the page while the run goes on, so you can watch what happens.

::: details
WAVE sends each new line to the page through a WebSocket connection. A line that arrives this way has the same form as every other line in the Console.

Each line also carries its level, its source and the Block that it is about.

Two things decide which lines you see:

1. The [level of the run](#set-the-log-level) decides which lines WAVE writes.
2. The [filter of the Console](../../guide/09-run-and-debug/07-console.md#filter-by-level) picks from the written lines, before WAVE sends them.

::: design
**REQ-3.7.2.5, REQ-3.7.2.6**

**Real-time Broadcasting**: Backend logs flow through the WebSocket-based streaming service for real-time frontend delivery. The unified format applies to both console output and streamed entries. Context fields enable frontend filtering by block, plugin, or log level. Two layers decide which lines reach a viewer: the run's level decides at the source which lines are written, and the viewer's filter picks among the written lines before they are sent (REQ-3.7.2.6, REQ-3.7.2.8).
:::

## Lines of the server

::: basics
The server writes a line for every request that it gets, and for its own start. Each request has a short code, so you can find all its lines.

::: details
A line of the server has the form `HH:MM:SS.mmm LEVEL message`. The message says what happened. When the server starts, one line gives its address.

The message of a request looks like this: `[1a2b3c4d] GET /path → 200 (1.23ms)`. It shows the method, the path, the status code and the time that the request took. A failed request gets a line too. The level tells how the request went:

| Level | When |
|---|---|
| `INFO` | The request worked. |
| `WARN` | The status is from 400 to 499, such as for an item that does not exist. |
| `ERROR` | The status is 500 or above: something failed in WAVE. |

When ['WAVE Log Level'](#set-the-log-level) is `DEBUG`, more lines give the headers and the JSON bodies of the request.

The code in brackets, here `1a2b3c4d`, is the start of the ID of the request. It stands before every line that WAVE writes while it handles this request. [REST API](../07-rest-api/index.md#find-a-request-in-the-log) tells where you get the ID.

One log entry is always one line. Text from a request, such as a name or a reason, shows as it is when it is plain text. When it holds a line break or another control character, the log shows `base64:` and the text in Base64. A character that changes the direction of the text has the same effect.

No line holds the content of a file that you send, or a secret from a request. Names and IDs stay readable, so you can find what a line is about.

When you import a file of Tests or Blocks that has a typo, the answer quotes the broken line. The log gives only the number of the line, such as `Invalid YAML: could not parse file (line 12)`. For Blocks, it also gives the name of the file.

::: design
**REQ-3.7.2.5, REQ-3.7.2.6, REQ-5.2.3.5**

**Backend Terminal Format**: Messages are self-describing without forced source brackets. Every HTTP request, failed ones included, shows `[1a2b3c4d] GET /path → 200 (1.23ms)`. The bracketed value is the start of the request's identifier and prefixes every line logged while the request is handled. Execution events show `Execution[abc12] Test 'name' started (3 blocks)`. Server lifecycle shows `Server started on http://...`. ASGI access logs are suppressed - all HTTP logging flows through middleware only. Values that come from a request follow REQ-6.4.1.

A request line has the level INFO when the request worked, WARN for a status from 400 to 499, and ERROR for 500 and above. The headers and the JSON bodies of a request are logged at DEBUG.
:::

## Set the log level

::: basics
Two levels set how much WAVE writes. 'WAVE Log Level' is for the log of the server, and 'Run Log Level' is for the logs of your runs. Change them in 'Settings > General > Logging' and click 'Save'.

::: details
Each log has a level of its own:

- **WAVE Log Level**: What the server writes to its own log, the lines of requests and runs too. Lines about the start and end of a WebSocket connection have the level `DEBUG`, so they do not show at `INFO`.
- **Run Log Level**: What Tests, Suites, Regressions and Functions write when they run. WAVE writes a line below this level to neither log.

The levels are `DEBUG`, `INFO`, `WARN`, `ERROR` and `FATAL`, from the most lines to the fewest. The default of both is `INFO`. You can set them in these places:

| Where | Which level | When it takes effect |
|---|---|---|
| The [config file](../../guide/14-settings/01-config-file-and-data-folder.md) | Both | When WAVE starts. |
| The environment variable `WAVE_LOG_LEVEL` | 'WAVE Log Level' | When WAVE starts. It wins over the config file. |
| ['Settings > General > Logging'](../../guide/14-settings/index.md#log-levels) | Both | When you click 'Save': 'WAVE Log Level' at once, and 'Run Log Level' for the runs that start from then on. WAVE also writes both to the config file. |

In the Workbench, you can set [another level](../../guide/09-run-and-debug/07-console.md#filter-by-level) for the open Test or Function.

::: design
**Log Level Control**: Two levels rule the two streams, both settings of the config file, changed at runtime in Settings > General > Logging, where Save applies them at once and writes them back to the config file (REQ-4.7.18). WAVE Log Level rules the server's own log and is overridden at startup by an environment variable; a change applies to all backend loggers including HTTP middleware and uvicorn. Run Log Level rules what Tests, Suites, Regressions and Functions write when they run: a line below it is written to neither stream. The Workbench can set another level for the open Test or Function. Supported levels are DEBUG, INFO, WARN, ERROR, FATAL. WebSocket lifecycle messages are DEBUG level to reduce noise at INFO.

The environment variable is `WAVE_LOG_LEVEL`, and the default of both levels is INFO. A saved Run Log Level counts for the runs that start after the save.
:::

## Logs and times after a run

::: basics
A report holds the log lines of the run in the order of time. WAVE also measures how long each Test and each Block took.

::: details
A [report](../../guide/11-results/02-reports.md) holds the lines that WAVE wrote and the lines that your Test wrote. They stand in one list, in the order of time.

WAVE also measures how long each Test and each Block ran, and which share of the runs passed and failed. The [statistics](../07-rest-api/03-runs-and-live-updates.md#past-runs-and-statistics) of the API give these shares and the average time of a run.

::: design
**REQ-3.7.2.5, REQ-3.7.2.6**

**Execution Metrics**
- Test execution time
- Block execution duration
- Success/failure rates

**REQ-3.7.2.5, REQ-3.7.2.6, REQ-5.2.3.5**

**Report Content**: Both persisted streams - framework entries and custom test entries - merge chronologically into generated report content (see [Reports](../../guide/11-results/02-reports.md)).

**Request Values in the Server Log**

**REQ-6.4.1** Metadata field sanitization for security

**One Entry, One Line**: A value that comes from a request, such as a reason, a key, a name or an identifier, is written to the server log as it is when it is plain text, and as `base64:` followed by the Base64 of its UTF-8 bytes when it holds a line break, another control character or a bidirectional control, so one log entry is always one line.

**No File Content and No Secrets**: No server log line holds the content of a file a person sent or a secret from a request, neither plain nor as Base64. Names and identifiers stay readable, because they are what makes a log line useful.

**Import Files That Cannot Be Read**: The answer to an import of Tests or Blocks with a typo quotes the broken line, so the person sees where it is. The log entry names only the line number: `Invalid YAML: could not parse file (line {n})` for Tests and `Invalid YAML in '{filename}': could not parse file (line {n})` for Blocks, without the part in parentheses when the line is not known. The parser's own reason is left out of the log, because it can quote a value from the file.
:::
