# Runs and live updates API

::: basics
Use this API to run a Test, a Suite or a Regression from another program. For example, a CI/CD system can start a run, follow it and read its result. The API calls a run an execution.

::: details
These endpoints start a run of a Test, a Suite or a Regression, follow it, stop it and read its result. The API calls a run an execution. A CI/CD system can use them, and so can a person who debugs a Test.

Two ways lead to the state of a run:

- REST endpoints answer when you ask.
- A WebSocket connection sends you each change when it happens, as [Live updates](#live-updates) tells.

A run that you start here is a tracked run: WAVE keeps its record. Each run has its own state, variables and results. No run sees the variables of another run.

[Run Suites and Regressions](../../guide/09-run-and-debug/03-run-suites-and-regressions.md) and [Past runs](../../guide/11-results/01-past-runs.md) show the same work in the app. To see the address and the fields of each request, [open the pages of the API](index.md#read-and-try-the-api).

::: design
**REQ-5.2.4.6** Execution control and monitoring endpoints

Execution control and monitoring endpoints provide lifecycle operations for test, suite, and regression executions enabling initiation, state management, progress tracking, and observability. Executions represent runtime instances of defined workflows with independent state, variable contexts, and result capture, supporting both automated CI/CD integration and interactive debugging scenarios.
:::

## Start a run

::: basics
Send the type and the ID of what you want to run, and the ID of an environment. WAVE starts the run and gives you its ID. It does one run at a time, for everybody who uses it.

::: details
A request to start a run has these parts:

| Part | What it holds |
|---|---|
| Type | Test, Suite or Regression. |
| ID | The ID of that Test, Suite or Regression. |
| Environment | The ID of the [environment](../../guide/09-run-and-debug/02-environments.md) to run in. |
| Variables | Optional. Values that replace the values of variables for this run. |
| Subset | Optional. The [Tests of a Suite or a Regression](#run-part-of-a-suite-or-regression) to run. |

WAVE checks the request before the run starts:

- The Test, Suite or Regression exists.
- A Test has at least one Block, and [the check before a run](../../guide/05-workbench/10-check-a-test.md) finds no error in it.
- A Suite has at least one Test.
- A Regression has at least one Suite.

The run gets an ID of its own. Use this ID in every later request about the run.

WAVE does one run at a time, for everybody who uses it. It refuses every other start with a conflict until that run ends.

Two requests tell you beforehand, and neither starts anything:

| Request | What it answers |
|---|---|
| `GET /executions/in-progress` | `in_progress`: true while a run is in progress, else false. |
| `POST /executions/check` | Takes the same body as a start. It answers `ready`: true, or exactly the refusal that the start would give. |

When something that the start names is gone, the refusal lists all of it at once, as [Errors](#errors) tells.

::: design
**REQ-5.2.4.6** Entity resolution for execution

When an execution request is received, the execution service must resolve the entity reference to retrieve the complete entity definition before execution can proceed. This entity retrieval bridges the execution layer with the entity management layer.

**Entity Type Dispatch**: Execution requests specify both an entity type (test, suite, or regression) and an entity identifier. The execution service uses the entity type to dispatch the retrieval request to the appropriate entity service. Test executions retrieve from the test service, suite executions from the suite service, and regression executions from the regression service. This dispatch pattern maintains separation of concerns between execution orchestration and entity storage.

A start request also names the environment of the run by its ID.

**Service Integration**: The execution service integrates with entity services through their public interfaces. Each entity service provides a retrieval operation that accepts an identifier and returns the complete entity definition or raises an appropriate error if not found. The execution service delegates retrieval entirely to these services, avoiding direct storage access and ensuring consistent entity resolution behavior across all access paths.

**Entity Validation**: Upon successful retrieval, the execution service validates that the entity is in an executable state. Tests must have at least one workflow block defined. Suites must reference at least one test. Regressions must reference at least one suite. Invalid entities return appropriate error responses before execution initialization occurs.

A Test with a validation error is refused too, with the messages of the errors.

**Concurrency Management**: A person runs one thing at a time: while a run of theirs is in progress, every other start of a run by the same person is refused (REQ-5.2.7.10). Each execution instance has independent state isolation. Variable contexts maintain per-execution scope preventing cross-contamination.

**Asking Before a Start**: `GET /executions/in-progress` answers `{"in_progress": <boolean>}` from the same check that refuses a start, so the two never differ: true for a tracked run, between two tests of a suite too, and for a Workbench run that is running or paused; false for a Workbench that is only open. `POST /executions/check` takes the body of a start and answers `{"ready": true}`, or the refusal the start would give, with its status code and details. It writes nothing.

**What Is Gone**: A start looks for everything that no longer exists before any other check, and is refused once. The status code and the message are those of the first cause, in the order entity, environment, suite or test. The error's `details.missing` names all of it:

| Field | Meaning |
|-------|---------|
| `entity` | The test, suite, regression or Function to run is gone; the other fields are then empty |
| `environment` | The environment is gone |
| `suites` | Each picked suite that is gone, as `suite_id` and `deleted` |
| `tests` | Each picked test that is gone, as `suite_id`, empty for a suite's own start, `test_id` and `deleted` |

`deleted` is false for a suite or a test that still exists and only left its regression or suite. A test under a missing suite is not listed again. The start of a run in the Workbench, `POST /workbench/run`, and the start of a Function's own run, `POST /functions/{id}/run`, answer the same way; a Function whose environment is gone does not run and answers 404 `Environment with ID '<id>' not found`.
:::

## Run part of a Suite or Regression

::: basics
To run only some of the Tests, name them when you start the run.

::: details
Add a subset to the request:

- For a Suite, the subset is an ordered list of the IDs of its Tests.
- For a Regression, the subset is an ordered list of pairs: `(suite_id, test_id)`. When a Test is in several Suites, you pick it in each Suite separately.

Without a subset, the whole Suite or Regression runs. WAVE refuses a subset that names an unknown Test or Suite, or that has a wrong form.

The run keeps its subset, so you can start the same selection again later. The record of the run also lists each Test that you left out. Such a Test has the status `excluded`, a duration of zero, no log lines and no variables.

When you read a Regression, the answer lists each Test that is in more than one of its Suites, with the IDs of those Suites. This explains why a Test can run several times in one run.

::: design
**REQ-5.2.4.6**

**Subset Execution for Suites and Regressions**: Suite and regression execution requests may include an optional test subset that restricts which tests run. For a suite, the subset is an ordered collection of test identifiers belonging to the suite. For a regression, the subset is an ordered collection of `(suite_id, test_id)` pairs, allowing per-context selection when the same test belongs to multiple suites within the regression. The execution service validates that every referenced identifier exists in the target entity before initiation and rejects malformed or unknown references with a validation error. The requested subset is persisted on the execution record so clients can reconstruct exact selection state for a subsequent re-run without recomputation. Executions created without an explicit subset run the full entity. Tests excluded by the subset are recorded in the timeline with status `excluded` (zero duration, no log entries, no variable capture) so the execution's shape reflects the parent entity while the runtime cost is confined to what the user asked for. The `excluded` status participates in timeline retrieval and history responses the same way as other terminal statuses.

**Regression Duplicate-Test Awareness**: Regression retrieval responses include a duplicate-test map identifying tests that appear in more than one suite of the regression. Each entry pairs a test identifier with the list of suite identifiers that reference it. This map supports client affordances such as in-dialog badges and execution-detail indicators explaining why a test may run multiple times within a single regression execution.
:::

## States of a run

::: basics
The state of a run, such as running, passed or failed, tells you if the run is done and how it ended.

::: details
| State | Meaning |
|---|---|
| Pending | A Test in the run has not started yet. The run itself is running from its start. |
| Running | The run is active. |
| Paused | The run waits for your next command. A debug run can pause at a breakpoint, at the first Block or at an error, and a normal run only at an error. |
| Passed | The run ended with success. |
| Failed | The run ended with an error. |
| Stopped | Someone stopped the run, or WAVE restarted while it went on. |
| Skipped | A [Halt](../../blocks/02-controls/10-halt.md) with the status `skipped` ended the run, or all its Tests were skipped. A Test is also skipped when a Halt or a stop comes before it. |
| Excluded | Only a Test has this state: the [subset](#run-part-of-a-suite-or-regression) left it out. |

Passed, failed, stopped and skipped are final. A program that waits for the end of a run must look for all four. Excluded is final too, for a Test. Each operation works only in the states that fit it. In any other state, WAVE refuses it with a conflict. For example, you can stop a run only while it is running or paused.

::: details design
```mermaid
stateDiagram-v2
  accTitle: States of a run and of a Test in it
  [*] --> running: the run starts
  [*] --> pending: a Test waits
  [*] --> excluded: the subset leaves a Test out
  pending --> running: the Test starts
  pending --> skipped: a Halt or a stop comes first
  running --> paused: breakpoint, error or first Block
  paused --> running: step or continue
  running --> passed: success
  running --> failed: error
  running --> stopped: stop or restart
  running --> skipped: Halt with the status skipped
  paused --> stopped: stop
```

::: design
**REQ-5.2.4.6**

**Lifecycle Management**: The system supports full execution lifecycle operations from initiation through completion or stop. Execution creation accepts the target entity type and identifier along with optional variable overrides and debug configuration. Each execution receives a unique identifier enabling subsequent state queries and control operations. Executions progress through defined states including pending during initialization, running during active processing, passed on successful termination, failed on error conditions, and stopped on explicit termination requests or orphan recovery after backend restart.

**State Transitions**: Execution state management follows a deterministic state machine model. State transitions validate preconditions ensuring operations apply only to executions in appropriate states.

A run can also end as `skipped`: when a Halt with that status ends it, or when all its Tests were skipped. This state is final too. A Test that the subset leaves out has the status `excluded`.
:::

## Follow a run

::: basics
While a run goes on, you can ask for its progress, the Block that runs now, its variables and its log lines.

::: details
| What you ask for | What you get |
|---|---|
| Progress | How many Tests of the run are done, out of the total, and the percentage. |
| Current position | For a run of one Test, the ID and the name of the Block that runs now. |
| Variables | The values in the run, with the outputs of plugins and computed results. A secret shows as a masked placeholder. |
| Logs | The lines of the run. Each line has a time, a level and the Block or plugin that wrote it. They come in pages, from the latest lines back to the first. |

The levels of a log line are `DEBUG`, `INFO`, `WARN`, `ERROR` and `FATAL`. Write a level in capital letters, as here. You can filter the lines in three ways:

- Only the lines of a level and the levels above it.
- Only the errors.
- Without the lines that WAVE itself writes.

WAVE filters the lines first and then cuts them into pages. Each answer also has three counts: all lines, the lines that the filter shows, and the errors. For the [live log lines](#live-updates), name the level when you subscribe.

A run of one Test is also a Workbench session, and its ID is the ID of that session. While it goes on, ask the endpoints of the Workbench session for the current position and the live values of the variables.

To read the variables that you defined, not their values in a run, use the [Variables, profiles and environments API](02-variables-profiles-and-environments.md). The timeline of a run is in its report. The [Files and reports API](04-files-and-reports.md) gives you the report.

::: design
**REQ-5.2.4.6**

**Progress Tracking**: Progress endpoints expose real-time execution advancement through plugin sequences. Progress responses include current position within the total plugin count and calculated percentage completion. Progress updates occur at plugin boundaries providing granular visibility into long-running executions. Current position endpoints return the actively executing block and plugin identifiers with their names and processing status enabling UI synchronization with execution flow.

The progress of a tracked run counts the Tests that are done.

A tracked run of one Test is also a Workbench session with the same ID. The endpoints of that session give the current Block and the live values of the variables.

**Runtime Variable Snapshot**: Execution-specific variable endpoints return the current runtime state of variables within an active execution context. Unlike static variable management endpoints that operate on entity definitions, runtime snapshots reflect values as modified during execution including plugin outputs and computed results. Secret variables return masked placeholders preserving security while indicating presence. Runtime snapshots support debugging scenarios where current state inspection guides troubleshooting decisions.

**Log Retrieval**: Log endpoints provide access to execution output captured during processing. Log responses include timestamped entries with severity levels spanning debug, info, warning, error, and fatal classifications. Filtering by level, by errors only and without system lines enables focused retrieval of significant events; the filter applies before a page is cut, and each response carries the counts of all, visible and error lines. Log entries include source attribution identifying the originating block or plugin. Log retention follows artifact lifecycle policies.

**Timeline Analysis**: The report carries the execution timeline (see [Files and reports API](04-files-and-reports.md)).
:::

## The Workbench session

::: basics
A run in the Workbench belongs to the Workbench session. You can ask which run the session holds, who holds the session, and how a run ended.

::: details
| Request | What it answers |
|---|---|
| `GET /workbench/session` | The session, with the state of each Block. `started_by` says if a `person` or an `assistant` started its run. |
| `GET /workbench/{session_id}/status` | The state of a run in the Workbench. For a session that has ended, was replaced or was reset, it gives the state at its end. |
| `GET /workbench/ownership` | Who holds the session, and the run that goes on there: its Test, its session, its execution if WAVE keeps the run, and who started it. It does not name a run of a Suite or a Regression, or a run inside a Function. |
| `POST /workbench/ownership/claim` | Takes the session, if it is free. `started` is false when the caller already held it. |

The answer 404 to a request for a state has one meaning: WAVE does not know this session since its last start. So a run that you followed was cut off by a restart of WAVE, and it is stopped.

::: design
**REQ-5.2.4.6** Workbench session endpoints

These endpoints carry what a tab needs to show the run in the Workbench truthfully ([Work in the same Test](../../guide/13-ai-assistants/03-work-in-the-same-test.md#watch-a-run)).

**Status of a session**: `GET /workbench/{session_id}/status` answers for the live session as it stands. The server also remembers the end status of the newest 1,000 sessions of its current start, in memory; for a session that ended, was replaced or was cleared under its run, the answer is that end status, with the other fields null. HTTP 404 `Workbench session '<id>' not found or expired` therefore means that this start of WAVE never had the session, which is how a tab tells a restart from any other end. The memory is gone at a restart, on purpose.

**Who started the run**: `GET /workbench/session` and the `run` of `GET /workbench/ownership` carry `started_by`, `person` or `assistant`. The `run` also carries `execution_id`, or null for a run with no execution record. Suite and regression runs, a run an assistant started that is not mirrored, and a run inside a Function are not announced there. A run inside a Function is a Function opened on its own, Run Scope in a Function, and Run Current or Run from Here on a Block of a Function's body.

**Claims**: A claim by the participant that already holds the session succeeds and answers `started: false`. Only the claim that began a holding ends it.
:::

## Past runs and statistics

::: basics
List past runs, and filter them by state, type or time. Statistics tell you how many runs passed and how long they took. You can delete a run that has ended.

::: details
You can filter the list of runs:

| Filter | Which runs it keeps |
|---|---|
| Status | Runs in the states that you pick. |
| Type | Runs of Tests, of Suites or of Regressions. |
| One Test, Suite or Regression | The history of that one. |
| Time range | Runs between two times. |

The list comes in pages, with the oldest or the newest run first. A page has 20 runs by default and 100 at most. Each entry has a summary, so you see results and times without a request for each run.

You can export one run or several as JSON or YAML. Several runs come as one zip file.

`GET /executions/history/{run_id}` returns one Test as it ran. It also gives `test_name`, the name of the Test in that run. The name is there even when the Test was deleted since.

Statistics cover many runs at once. They give the number of runs, the rates of success and failure, and the average duration. You choose the time window, and you can limit them to one type or to one Test or Suite. A dashboard or an automated quality gate can use these numbers.

You can delete a run that passed, failed, was stopped or was skipped. This removes its record, logs, variables, timeline and breakpoints. It removes the artifacts and reports of the run too. You cannot undo it. Stop a running or paused run before you delete it.

::: design
**REQ-5.2.4.6**

**Listing and Filtering**: Execution listing supports comprehensive filtering enabling discovery of relevant executions. Filters include status selection, entity type restriction, specific entity targeting, and temporal range bounding. Pagination ensures scalable retrieval across large execution histories. Sort ordering supports chronological and reverse-chronological access patterns. List responses include essential metadata enabling assessment without individual retrieval.

A page of the list has 20 runs by default and 100 at most.

**Execution History**: The execution listing filtered to one test, suite, or regression returns that entity's previous executions. History responses support pagination for entities with extensive execution records. History entries include summary information enabling quick assessment of recent execution patterns, success rates, and timing trends without requiring individual execution retrieval.

**Statistics Aggregation**: Statistics endpoints provide aggregate metrics across execution populations. Statistics responses include total execution counts, success and failure rates, and average durations over configurable time windows. Statistics filtering by entity type and identifier enables focused analysis of specific tests or suites. Statistics support dashboard displays and automated quality gate assessments.

One run or several can be exported as JSON or YAML, and several runs come as one zip file.

The history read of one test run, `GET /executions/history/{run_id}`, carries `test_name`, the name stored with the run, so a client can name a test that was deleted since.

**Execution Deletion**: Terminal executions (passed, failed, or stopped) can be permanently removed from storage via deletion operations. Delete requests for running or paused executions return conflict status requiring stop operation first. Deletion removes execution records, logs, variables, timelines, and breakpoints from storage. This operation is irreversible and intended for history cleanup.

The deletion of a run also removes its artifacts and reports. A skipped run can be deleted too.
:::

## Debug a run

::: basics
In a debug run in the Workbench, you can pause a Test at a Block, look at its state and go on Block by Block.

::: details
Start a debug run with `POST /workbench/run`, and send the breakpoints and the debug options with the start. The run pauses for one of these reasons:

- **A breakpoint**: The run pauses at a Block that has a breakpoint, before the Block starts. One call replaces the whole set of breakpoints. You can also send it while the run goes on or is paused, and the set stays until the run ends.
- **The first Block**: Set the debug option `pause_on_first_block`, and the run starts paused at its first Block. You need no breakpoint for this.
- **An error**: Set the debug option `pause_on_errors`, and the run pauses when a Block fails.

Every debug operation works in a paused run, whatever paused it.

A run that you start outside the Workbench never pauses. WAVE refuses a change of its breakpoints, its pause options or its log level with a conflict.

In a [Parallel](../../blocks/02-controls/07-parallel.md), the first branch that reaches a breakpoint pauses the whole Parallel. The other branches finish the Block that they are running, and then they wait. A step moves only the paused branch. When a step ends that branch, the other branches go on. Continue lets all branches go on. If another branch was also waiting at a breakpoint, it is the next one to pause. The branches share the variables of the Test, so a request for variables or progress does not name a branch.

[Debug a Test](../../guide/09-run-and-debug/05-debug-a-test.md) shows the same work in the Workbench.

::: design
**REQ-5.2.5.2** Debug execution control endpoints

Debug execution control endpoints provide interactive debugging capabilities for test executions enabling breakpoint management, step-by-step navigation, block re-execution, and block skipping. Debug endpoints extend execution control with fine-grained flow control, supporting interactive troubleshooting where engineers inspect state and modify behavior without restarting entire test sequences.

**Start Paused Mode**: Executions may be started in paused mode to enable step-by-step navigation from the first block without requiring a breakpoint. When the `pause_on_first_block` debug option is set, execution begins in paused state at the first block ready for stepping. Debug operations (breakpoints, step-over, step-into, repeat-step, skip, continue) are available on any paused execution regardless of how it became paused.

**Breakpoint Management**: Breakpoint endpoints enable dynamic control over execution pause points. One call replaces the whole set of breakpoints; each is a pause point halting execution before its block begins. Breakpoints may be set before or during execution and persist throughout execution lifetime. A run started outside the Workbench never pauses: a change of its breakpoints, pause options or log level is refused with a conflict.

A debug run is a run in the Workbench: `POST /workbench/run` takes the breakpoints and the options `pause_on_first_block` and `pause_on_errors`. A normal run takes only `pause_on_errors` of these.

**Parallel Branch Debugging**: Debugging a parallel section keeps a single cursor. Breakpoints target blocks by identifier anywhere inside the section. The first branch to reach a pause trigger becomes the paused block and the section parks: every sibling stops advancing at its next block boundary and holds there instead of running on while the engineer inspects state. Step operations advance the paused branch alone, and a step that ends a branch releases the section rather than leaving its siblings held. Continue releases the whole section and every parked branch resumes concurrently; a sibling that was itself holding at a trigger becomes the paused block next, so several breakpoints inside one section surface one after another. Variable and progress queries carry no branch context, because branches share the test's live variables and therefore have one variable state rather than per-branch scopes.
:::

## Step, repeat and skip

::: basics
From a pause, you can run the Block, repeat it, skip it, or let the run go on.

::: details
| Operation | What it does |
|---|---|
| Step over | Runs the paused Block, then pauses before the next one. A control runs as a whole, with every Block inside it. |
| Step into | Goes into a control or a Function and pauses before the first Block there. On a Block with no Blocks inside it, it works as step over. |
| Repeat step | Runs the paused Block again and stays paused on it. |
| Continue | Runs until the next breakpoint or the end. It also pauses at an error, if the option to pause on errors is on. |
| Skip | Goes past the paused Block without running it, and pauses before the next one. WAVE marks it as skipped, whatever its result was. |

Step into depends on the control. In a Loop, a Try / Catch or a Parallel, it pauses before the first Block of the body. In an If / Else, a Switch or an Assert with two lanes, it pauses before the first Block of the lane that the run takes.

After a step, the run is paused again. When the Block was the last one, the run ends.

You can repeat a Block as often as you like:

- What the Block writes to variables stays, and you see it before your next step.
- A repeat that fails does not end the run. The run stays in the same pause.
- When you continue or step over, the Block does not run once more. Its latest result decides where the run goes.
- Step into on a control or a Function runs it again, Block by Block. The result of that run replaces the result of the repeat.

You can skip a Loop, a Try / Catch, a Parallel, a Switch or an Assert with one lane. WAVE then also skips every Block inside it. WAVE refuses to skip an If / Else or an Assert with two lanes, because it cannot tell which way to go on. Step into a lane and skip a Block there.

::: design
**REQ-5.2.5.2**

**Step Navigation**: Step-over runs the currently paused block to completion and pauses before its sibling-after. On control-flow parents (loops, try-catch, parallel, assert-split, if-else, switch), the entire sub-graph under the parent runs atomically and the next pause lands on the first node beyond the parent's post-control egress. Step-into runs the paused block's entry logic and pauses before the first inner-body node on parents that have a body (loops, try-catch, parallel) or before the first node along the selected egress on evaluation-routing parents (if-else, assert-split, switch). On leaves, Step-into collapses to Step-over semantics. Both operations transition from paused through running back to paused at the next boundary, or through to a terminal status when the stepped block is the last reachable node.

**Block Re-execution (Repeat Step)**: Re-execute runs the currently paused block in place and re-pauses on the same block after the run completes. Variable writes produced by the re-run are permanent and are reflected in the Variable Manager before the next user action. The re-run may produce a pass or a fail; in either case, the session status stays `paused`, the paused-node identifier is unchanged and the Paused Toolbar controls remain active. A repeat that fails, during any kind of pause, stays in the same single pause and never opens a second one. Repeat Step may be invoked multiple times in succession. When the user advances via Continue or Step Over, the latest result drives successor routing; intermediate attempts are not aggregated. Step Into on a container or a Function instance runs the block again, step by step, and the outcome of that stepped run replaces the repeat's result. Skip Block marks the block skipped whatever its result.

**Continue and Skip**: Continue resumes execution running until the next enabled breakpoint, pause-on-errors trigger, or terminal status, respecting dynamically added breakpoints. Skip advances past the current block without execution. On leaf plugins and on single-post-control-egress parents (loops, try-catch, parallel, switch, assert-single), Skip marks the current node skipped, cascades the skipped status to every node on its non-egress branches or inner body, and re-pauses before the first node on the single post-control egress. On diverging parents with multiple mutually-exclusive egresses and no unambiguous sibling-after (if-else, assert-split), Skip is rejected with a conflict error instructing the engineer to step into a branch and skip a leaf.
:::

## Live updates

::: basics
Open a WebSocket connection, and WAVE sends you each change in a run at once. Subscribe to the topics that you want.

::: details
Connect to the address `/ws` of WAVE. The connection works in both directions. You subscribe to topics, and WAVE sends you only the events of those topics. You can subscribe and unsubscribe at any time without a new connection. This message subscribes to the log lines of a run, from the level `WARN` up:

::: details design
```json
{ "type": "subscribe", "topic": "log:<run ID>", "level": "WARN" }
```

These topics carry the events. For a run of one Test, the session ID is the ID of the run:

| Topic | What it sends |
|---|---|
| `workbench:<session ID>` | The status of each Block, each new pass of a loop, each pause of a debug run, and the end of the run. |
| `variable:<session ID>` | Each new value of a variable in the run. |
| `log:<run ID>` | The log lines of a run. This works for a Test, a Suite and a Regression. |
| `testdata:<Test ID>` | Changes to the test data of a Test, and the progress of uploads. |
| `workbench:draft` | Who holds the Workbench session, and what is open there. |

::: details
Some events carry a field that tells more about a run or the session:

| Event | Field | What it tells |
|---|---|---|
| `run_state_changed` | `run`, with `execution_id` and `started_by` | Which run goes on in the Workbench, and if a `person` or an `assistant` started it. WAVE does not send it for a run inside a Function. |
| `holder_changed` | `wrote` | True when an assistant hands the session back after it saved a Test. Read your open Test again. |
| `takeover_resolved` | `holder_left` | True when you got the session because the tab of the holder was closed. |
| `execution_completed` | `interrupted` | True when a shutdown of WAVE ended the run. |

WAVE sends an event to every client that subscribed to its topic. To follow a Suite or a Regression as a whole, ask for its [progress](#follow-a-run).

Each message is JSON. It has the type of the message, the topic, the time and the data of the event.

WAVE sends a message of the type `ping` every 30 seconds. Answer it with `{"type": "pong"}`. WAVE closes a connection that gives no answer for 60 seconds. It accepts up to 1000 connections at a time.

::: design
**REQ-5.2.5.1** Real-time updates via WebSocket protocol

The WebSocket server provides bidirectional, real-time communication between the WAVE backend and connected clients enabling instant delivery of execution events, status updates, and system notifications without the overhead and latency of HTTP polling. The WebSocket infrastructure serves as the foundation for live flow visualization, real-time dashboards, and interactive debugging capabilities.

**Connection Management**: The WebSocket endpoint integrates with the FastAPI application accepting connections at a dedicated path. Each connection receives a unique identifier for tracking and targeted messaging. Connection metadata stores client type, subscription preferences, and connection timestamp. Heartbeat messages detect stale connections enabling automatic cleanup. Connection limits prevent resource exhaustion under high client load. Reconnection support allows session continuity where applicable.

The endpoint is `/ws`. The server sends a ping every 30 seconds, closes a connection with no pong for 60 seconds, and accepts up to 1000 connections.

**Subscription Model**: Clients subscribe to topics to receive only relevant events. Subscription topics organize by category including execution events, system events, and debug events. Dynamic subscription management allows clients to subscribe and unsubscribe at runtime without reconnecting. Execution-scoped subscriptions tie to specific execution identifiers delivering events only for monitored executions. Global subscriptions receive system-wide events and notifications applicable to all clients.

**Event Categories**: Block events report block status changes and loop iterations. Test and execution events signal overall workflow transitions including execution start, execution progress, and execution complete. Variable events signal variable creation, update, and deletion during execution. Debug events report breakpoint hits and step completion. System events communicate server status and configuration changes. Error events propagate execution failures, connection errors, and subscription errors to interested clients.

**Workbench Events**: The events that keep every tab's picture of the session and its run true:

| Event | Payload | When it fires |
|-------|---------|---------------|
| `run_state_changed` | `run` names the test and the session of the run, its `execution_id` or null, and `started_by`, `person` or `assistant` | When a run in the Workbench starts or ends; not for a run that is not mirrored, nor for a run inside a Function |
| `holder_changed` | `wrote: true` | On a hand-back after the assistant wrote a test during its holding; the tab that gets the session reads its open test again |
| `takeover_resolved` | `holder_left: true` | When a request was granted because the holder's tab was gone |
| `execution_completed` | `interrupted: true` | When a shutdown that WAVE can still announce ends the run. For a run of one test the server has then written the restart line itself (RUN-19), and a client adds none. For a test of a suite or regression run the server has written its two shutdown lines instead, and a tab that shows the test adds the one restart line under them once it is connected again |

**Message Protocol**: Messages use JSON format for broad client compatibility. Each message contains a standardized envelope with event type, topic, timestamp, and event-specific payload.

**Broadcasting**: System-wide announcements broadcast to all connected clients. Topic-based broadcasting delivers events to all subscribers of a specific topic. Execution-scoped broadcasting reaches all clients monitoring a specific execution. Message queuing buffers events for temporarily disconnected clients with configurable buffer size and expiration.
:::

## Errors

::: basics
When WAVE refuses a request, the answer says why. For example, the request names a run that does not exist, or the run is in the wrong state.

::: details
| Answer | When you get it |
|---|---|
| Bad request | A request to start a run has a wrong parameter. The answer names it. |
| Bad request | The ID of the run has a wrong form. |
| Not found | No run, Test, Suite, Regression or environment has the ID that you sent. The answer is HTTP 404 and names the type and the ID. For a start, `details.missing` lists everything that is gone. |
| Bad request | A Test or a Suite of the subset is not part of what you run. `details.missing` lists each one, and says if it was deleted. |
| Not found | WAVE does not know the Workbench session since its last start. |
| Not found | You repeat a step in a paused run that has no paused Block. |
| Conflict | The run is in the wrong state. Examples are a step in a run that is not paused, or a delete of a run that goes on. The answer names the state and what you can do. |
| Conflict | You start a run while another one goes on. |
| Conflict | You change the breakpoints, the pause options or the log level of a run that you started outside the Workbench. |
| Conflict | You skip an If / Else or an Assert with two lanes. |
| Server error | Something went wrong inside WAVE. The answer has an ID of the request, which helps you to [find the cause in the log](index.md#find-a-request-in-the-log). |

On a WebSocket connection:

- When the connection breaks, wait longer before each new try to connect.
- When you send a message that is not valid JSON, you get an error, and the connection stays open.
- An error of one client does not touch the other connections.

::: design
**REQ-5.2.4.6**

**Error Handling**: Operations enforce validation through consistent error responses. Invalid execution identifiers return not found with context information. State transition violations return conflict status indicating current state and valid transitions. Invalid execution requests return bad request with parameter validation details. Entity references to non-existent tests, suites, or regressions return not found with resolution guidance. Internal execution failures return server error with correlation identifiers enabling log correlation and issue investigation.

**Error Handling**: When entity retrieval fails, the execution service returns HTTP 404 Not Found with context identifying the entity type and identifier that could not be resolved. This error response enables clients to distinguish between invalid execution requests (malformed parameters) and missing entity references (valid request for non-existent entity).

**REQ-5.2.5.2**

**Error Handling**: Operations enforce validation through consistent error responses. A change of the breakpoints, the pause options or the log level of a run started outside the Workbench returns conflict. Invalid block identifiers return not found. Step, repeat-step, and skip on non-paused executions return conflict. Skip on diverging parents returns conflict with a specific guidance message. Repeat-step on a session whose paused-node id is null returns not found. Operations on terminal states (passed, failed, stopped) return conflict with valid operation guidance.

**REQ-5.2.5.1**

**Error Handling**: Connection errors recommend exponential backoff for client reconnection attempts. Subscription errors return clear error codes and messages enabling client-side error handling. Malformed messages trigger error notifications without connection termination. Server-side error containment prevents single client issues from affecting other connections. Connection health monitoring terminates stale connections automatically freeing server resources.
:::
