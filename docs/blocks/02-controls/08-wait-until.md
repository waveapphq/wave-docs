# Wait Until

::: basics
Wait Until holds the Test at one point until a condition is true. When the time that you set runs out first, the wait gives up.

Use it when a system is not ready yet. For example, wait until a new deployment answers, or until a queue is empty.

::: details
Wait Until is a control that checks a [condition](01-conditions.md) again and again until it is true or until the time limit is reached. Use it when another system needs time:

- A deployment that needs a moment to come up
- A queue that must become empty
- An address that answers only when another service is ready

::: design
The Wait Until control holds execution at a point in the workflow until a stated condition becomes true, or until a time limit expires. It is the control for the "the system is not ready yet" problem: a deployment that needs a moment to come up, a queue that needs to drain, an endpoint that answers only once a dependency has settled.
:::

## Set up the wait

::: basics
In the Block's window, enter the longest time to wait and add the condition. The time is in milliseconds, so `60000` is one minute.

::: details
| Setting | Default | What it does |
|---|---|---|
| 'Timeout (ms)' | None. You must set it. | The time limit of the whole wait, in milliseconds. One minute is `60000`. |
| 'Check Interval (ms)' | `1000`, one second | The pause between two checks, in milliseconds. |
| 'Timeout Message' | None | Optional. Says what the wait was for. The run log prints it when the wait gives up. |
| 'Wait Mode' | 'Retry' | What happens between two checks. See [Pick the wait mode](#pick-the-wait-mode). |
| 'Fail Current Scope' | On | What happens [when the time runs out](#when-the-time-runs-out). |

'Wait Mode' and 'Fail Current Scope' take no expression.

Both times are whole numbers, 1 or more, or expressions that give one.

Below the times and the message is the condition that must become true. You build it from the same rows as in Assert, If / Else, Switch and While Loop. A row compares a variable with a value or holds an expression, and you can join rows with AND and OR or put them in groups. The page [Conditions](01-conditions.md) tells how.

A check on a variable that is null answers as it does in an [Assert](04-assert.md). For example, `status equals 'ready'` is false while `status` is null, so WAVE keeps waiting. It also keeps waiting while a field that the condition reads is not there yet. The page [Null](../../guide/06-variables/09-null.md) has the rules.

The Block has two outputs that you can assign to variables. 'Passed' says whether the condition came true. 'Elapsed' says how long the wait took, in milliseconds.

A [recipe](../../guide/13-ai-assistants/02-recipes.md) can hold a Wait Until too, with its condition, times, message and retry branch. The Block is the same as one that you build by hand.

::: design
**REQ-3.5.4.3** Wait until condition with timeout

**Condition**: The condition is an assertion set, authored and evaluated with the same assertion machinery the Assert, If/Else, Switch and While controls use. It carries literal comparisons, expression rows, and AND/OR groups, and it is evaluated against the variable context visible at the wait's position in the workflow. Wait Until introduces no condition form of its own. A check on a null value answers as the Assert control's null rule says, so `status equals 'ready'` on a null `status` answers false and the wait keeps waiting, as it does for a field that is not there yet (see REQ-3.1.3.25).

**Wait Until Configuration**: The configuration window renders the standard input-parameter table above the Wait Until's condition rows ([Conditions](01-conditions.md)), the same composition the While loop uses. The table leads with the required `Timeout (ms)` and the `Check Interval (ms)`, each label carrying its unit (WAIT-12), and carries an optional message describing what the wait was for. Output variables offer the two values the control produces - whether the condition came true and how long the wait took. A wait-mode radio section sits where Assert's branching-mode section sits, offering Retry and Watch with a one-line description each, and below its divider the same fail-current-scope checkbox Assert offers, which decides whether reaching the time limit fails the block and stops the flow or is informational only. Retry's description reads, in both modes, `Two outputs - a retry branch that runs on every round to try to make the condition true, and the exit the flow continues down. A Block that fails in the retry branch ends the wait at once. To keep retrying, set its On error to Record and continue, or put it in a Try/Catch.` (WAIT-10). Wait Mode starts on Retry and Fail Current Scope starts on for every new Wait Until, however it is made (WAIT-11); a saved Test keeps the value it stored. Neither takes {x}. Assert and Wait Until render this radio-plus-checkbox section through one shared component rather than each hand-rolling it.

'Timeout (ms)' and 'Check Interval (ms)' are whole numbers, 1 or more, or expressions that give one.

**Values produced**: The control reports whether the condition came true and how long the wait took, both bindable to variables. Which round satisfied the condition is visible in the run log rather than exposed as a value.

'Elapsed' is a whole number of milliseconds.

**REQ-3.5.4.4** Poll-based condition checking

**Authoring parity**: The recipe format expresses a Wait Until as a container step carrying the condition, the time limit, the optional interval and message, and - in Retry mode - the retry sub-flow, so a compiled wait and a hand-built one are indistinguishable and the round trip back to a recipe is lossless.
:::

## Pick the wait mode

::: basics
In Retry mode, the Block runs a branch of its own before each new check. Put the Blocks there that read the system again, such as a request. In Watch mode, WAVE only checks the condition again.

::: details
'Wait Mode' sets what happens between two checks:

| Mode | Lanes | What it does | Use it for |
|---|---|---|---|
| 'Retry' | `retry` and `then` | Runs the Blocks of the retry branch in every round, and then checks again. | A wait that needs no other branch. The retry branch reads the other system and puts the answer in the variables that the condition checks. |
| 'Watch' | `then` | Only checks the condition again. | A condition that another branch makes true while this one waits, such as a branch of a [Parallel](07-parallel.md). |

In a Test with no branches at the same time, nothing else runs during the wait. So a condition on your variables changes only when the retry branch changes them.

When a Block in the retry branch fails, the wait fails at once. To keep trying after such a failure, do one of these:

- When that Block has the setting 'On error', set it to 'Record and continue'.
- Put the Block in a [Try / Catch](06-try-catch.md) inside the retry branch.

::: design
**REQ-3.5.4.3**

**Structure**: Wait Until is a container control with an always-present egress, so a wait never dead-ends the flow. A mode setting selects its shape:

| Mode | Lanes | Meaning |
|------|-------|---------|
| Retry | a retry sub-flow lane plus the egress | The retry sub-flow runs on every round; its steps are what make the condition eventually true. When the condition holds at the first check the retry lane never runs and its blocks paint skipped |
| Watch | the egress alone | The wait only re-evaluates the condition; nothing inside the wait changes it |

Retry is the mode that stands on its own: because the workflow is otherwise idle for the duration of the wait, a condition over the test's own variables cannot change unless something re-reads the system under test. The retry sub-flow is where that read lives - a request, a query, a command whose captured values the condition then tests. Watch is the shape for a condition another concurrently executing flow will satisfy.
:::

## Lanes on the canvas

::: basics
Connect the first Block of the retry branch to the lane `retry`. Connect the rest of the Test to the lane `then`.

::: details
The lane `then` is always there and is the only way out of a Wait Until. Connect the rest of the Test to it. In Retry mode, the lane `retry` comes before it, and the Block is wider. Connect the first Block of the retry branch to `retry`.

In Retry mode, point at a lane to see its name. `retry` has the same color as the body of a loop. After a run, the lanes that ran are highlighted, and the others are dimmed.

When you change the mode, `then` keeps its connection. A change from Retry to Watch removes the lane `retry`. If that lane has a connection, 'Save' first asks 'Remove links?' and says that only the main connection stays:

- 'Cancel' goes back to the window. Nothing is saved, and all connections stay.
- 'Remove and save' saves the Block and removes the connection. One undo brings it back.

The `Esc` key does nothing in this question. A change that removes no connection saves with no question.

A Wait Until that you disable does not wait. WAVE skips its retry branch, and the flow goes on at `then`. You can also skip it while the run is paused.

::: design
**REQ-3.5.4.3**

**Wait Until Block Rendering**: The Wait Until block renders its output handles according to the wait mode. In Retry mode it carries a retry lane followed by the always-present `then` lane; in Watch mode it carries `then` alone and reads as a sequential block. Block width follows the same handle-slot rule the other container controls use, so it widens only in Retry mode. Lane color encodes role: the retry lane takes the repeated-sub-flow color the loop bodies use, and `then` takes the container-exit neutral. Handles carry no rendered text; the lane name is the handle's accessible name and surfaces in a hover tooltip. After execution, the lanes that ran are highlighted and untaken lanes are dimmed.

**Switching modes**: Changing from Retry to Watch removes the retry lane and keeps the exit, `then`, with its connection. When the retry lane carries a connection, Save asks first in the shared confirmation dialog's warning look (WAIT-13): title `Remove links?`, body `The new mode keeps only the main link out of this Block. Its other links are removed.`, buttons `Cancel` and `Remove and save`. Cancel goes back to the sheet with nothing saved and every connection as it was; Remove and save saves and removes the retry lane's connection, and one undo step brings it back. Escape does nothing, as on every shared dialog. Watch to Retry, or a switch that removes no connection, saves with no question. Assert's Split to Single asks the same question for its fail connection.

**Disabled behavior**: A disabled Wait Until skips its retry sub-flow and continues through its egress, identical to a disabled Try/Catch, loop or Switch, which is what allows skip-while-paused to operate on it.
:::

## How WAVE checks

::: basics
WAVE checks the condition first. If it is already true, the Test goes on at once. If not, WAVE runs the retry branch, waits one second unless you set another time, and checks again. This goes on until the condition is true or the time runs out.

::: details design
```mermaid
flowchart TD
  accTitle: The rounds of a Wait Until
  A([The run reaches the Wait Until]) --> B{Is the condition true?}
  B -->|yes| C([The flow goes on at then])
  B -->|no| D{Is the time limit reached?}
  D -->|yes| E([The wait gives up])
  D -->|no| F[The retry branch runs, in Retry mode]
  F --> G[The check interval passes]
  G --> B
```

::: details
Each round starts with the check. When the condition is true at the first check, the wait costs nothing. The retry branch then never runs, and its Blocks show as skipped.

The check interval gives the other system time to change. It starts when the retry branch is done, not when the round starts. The wait uses no processing time during the interval. When you stop the run, the wait ends at once.

The time limit covers the whole wait, also while the retry branch runs. When the time runs out, WAVE stops the Blocks of the branch that still run and shows them as stopped.

A slow [regular expression](04-assert.md#match-text-with-a-pattern) in the condition does not make the wait longer. When the time runs out during a match, the match ends. The wait then gives up in the normal way, with the same message.

::: design
**REQ-3.5.4.4** Poll-based condition checking

**Round order**: A round evaluates the condition first and leaves immediately if it already holds, so a wait whose condition is already satisfied costs nothing and runs no retry sub-flow. Otherwise the retry sub-flow runs, the check interval elapses, and the condition is evaluated again. Rounds repeat until the condition holds or the time limit is reached.

**Check interval**: The interval spaces consecutive checks and defaults to one second. It is the recovery time given to the system being waited on, so it is measured after the retry sub-flow completes rather than between the start of one round and the next. The wait yields while the interval elapses and consumes no processing while idle, and it stops waiting the moment the run is stopped.

**REQ-3.5.4.3**

**Time limit**: The timeout is required and bounds the entire wait, including a retry sub-flow still in progress when the deadline arrives. Blocks left running inside the retry sub-flow at that moment are reported as stopped by the wait, the same way a loop reports the blocks its own time limit cut short. A slow regular expression in the condition does not extend the wait: when the deadline arrives during a match, the match ends and the wait gives up with its ordinary outcome and message (see REQ-3.3.1.2).
:::

## When the time runs out

::: basics
The wait fails, and the flow stops there. To go on without the condition, turn off 'Fail Current Scope'. The scope is the Test, or the Function that the Block is in. To react to the failure, put the Wait Until in a Try / Catch.

::: details
'Fail Current Scope' decides what happens then, in the same way in both modes. The scope is the Test, or the Function that the Block is in.

| 'Fail Current Scope' | The Block | The run log | The flow |
|---|---|---|---|
| On (the default) | Shows as failed, in red | Prints your timeout message | Stops at the wait |
| Off | Shows in amber | Prints your timeout message as a warning | Goes on at `then` |

With the setting on, the wait fails like any other Block:

- A [Try / Catch](06-try-catch.md) around it catches the failure and runs its catch path.
- With no Try / Catch, the Function that holds the wait stops, and its Block reports that it failed.
- In a Test, with no Try / Catch and no Function around it, the Test ends as failed.

Every new Wait Until has the setting on, however you make it. A saved Test keeps the value that it has.

::: design
**REQ-3.5.4.3**

**Outcome when the limit is reached**: A per-control setting decides what running out of time weighs, the same in Retry and Watch mode. It is enabled for every new Wait Until, however the Block is made, and a saved Test keeps the value it stored. When it is disabled the timeout is informational: the block paints amber, the run log warns, and execution continues through the egress. When it is enabled the timeout is a block failure, exactly like any failed block: the block paints failed and the flow stops at the wait. A surrounding Try/Catch catches it through its catch path, which is the way to react to a wait that never landed; otherwise it ends the enclosing Function, whose Function Block reports failed, or the root Test, which ends failed. In Retry mode the blocks still running in the retry sub-flow at the deadline are reported stopped first, then the wait fails. A block that fails inside the retry sub-flow fails the wait at once, like a failed block inside any container. Two settings keep a wait polling past a round that failed: that block's On error set to Record and continue, or a Try/Catch around it inside the sub-flow. The Retry option's description in the configuration window says so (WAIT-10). An optional message names what the wait was for and is what the run log prints when it gives up.
:::

## Follow a long wait

::: basics
The Block shows that it is running for as long as it waits. The run log gets a line for each check that was not true yet.

::: details
The Block keeps its running badge for the whole wait. The badge does not show how far the wait is. For that, read the [Console](../../guide/09-run-and-debug/07-console.md), which gets one line for each round:

```text
[WAIT] Round 3 - condition not met
```

These lines have the level `INFO`, so they show by default. The number in the last of them tells how many rounds WAVE ran before the condition came true. No output holds this number. Times in the lines of a wait are in `ms`.

::: design
**REQ-3.5.4.4**

**Observability**: Every round that finds the condition not yet met is reported to the run log at INFO, as `[WAIT] Round <n> - condition not met`, so it shows at the default log level; the block carries the ordinary running badge for the whole wait, so a long wait reads as alive rather than hung. The time limit and the check interval are given in milliseconds, and the run log lines that report them keep their `ms`.

**REQ-3.5.4.4** Poll-based condition checking

**Progress while waiting**: A Wait Until legitimately occupies the canvas for a long time. The block carries the ordinary running badge for the whole wait, and the run log carries the per-round trace, one `[WAIT] Round <n> - condition not met` line per round at INFO, shown at the default log level, so the reader can tell a live wait from a hung one without the canvas putting per-round traffic on the wire.
:::

::: design
## Design decisions

| ID | Decision |
|----|----------|
| WAIT-1 | The condition is authored with the same condition rows (FIELD-15) Assert, If/Else, Switch and While use. Wait Until adds no condition idiom of its own; what an author already knows about writing an assertion is what they use here. |
| WAIT-2 | Two timing parameters lead the panel: a required Timeout that bounds the whole wait, and an optional Check Interval that spaces the rounds, defaulting to one second. An optional Timeout Message names, in the author's own words, what the wait was for; it is what the run log prints when the wait gives up. |
| WAIT-3 | Wait Mode selects the block's shape the way Assert's Single / Split selects its handles. Retry gives the block a `retry` lane holding a sub-flow that runs on every round to try to make the condition true, plus the always-present `then` exit. Watch gives it `then` alone: the wait only re-checks. Execution leaves a Wait Until only through `then` in both modes, so it never dead-ends the flow. |
| WAIT-4 | Running out of time is weighed by Fail Current Scope, the same in Retry and Watch mode. Enabled, the timeout is a block failure: the block paints red and the flow stops at the wait like any failed block, so a surrounding Try/Catch is the way to react to a wait that never landed, and otherwise the Function or Test it runs in ends failed. Disabled, it is informational: the block paints amber and the flow continues down `then`. |
| WAIT-5 | Lane colors encode role, as they do on every other container control: `retry` takes the repeated-sub-flow cyan the loop bodies use, `then` takes the container-exit neutral. Lanes render no text; the lane name is the handle's accessible name and shows in a hover tooltip. |
| WAIT-6 | Wait Until produces two values an author can bind: whether the condition came true, and how long the wait took. Nothing else needs binding - which round satisfied the condition is visible in the run log. |
| WAIT-7 | A running Wait Until reads as alive the same way every other running block does - the RUNNING badge and the canvas run pulse - and carries nothing block-specific beside them. How far along a wait is comes from the run log, which prints a line per round, and the final duration binds through the elapsed output. Elapsed-against-limit is a canvas-wide timing concern rather than one control's badge, and a block card has no room for a second badge next to RUNNING. |
| WAIT-8 | A round checks the condition first and leaves immediately if it is already true, so a satisfied Wait Until costs nothing. Otherwise the retry sub-flow runs, the check interval elapses, and the condition is checked again. The timeout bounds the whole wait, including a retry sub-flow still in progress. |
| WAIT-9 | A disabled Wait Until skips its retry sub-flow and continues through `then`, identical to a disabled Try/Catch, For Loop or Switch, so Skip-while-paused works on it. |
| WAIT-10 | The Retry option's description in Wait Mode reads, in both modes: `Two outputs - a retry branch that runs on every round to try to make the condition true, and the exit the flow continues down. A Block that fails in the retry branch ends the wait at once. To keep retrying, set its On error to Record and continue, or put it in a Try/Catch.` A failing Block in the retry branch fails the wait like any failed Block, so the note names the two ways to keep polling. |
| WAIT-11 | Fail Current Scope is checked for every new Wait Until, however it is made: a palette drop, Quick Insert, a recipe or an MCP call. A saved Test keeps the value it stored, and a stored Wait Until without the setting runs with the default, on (FIELD-8). |
| WAIT-12 | The timing fields carry their unit in the label (PING-6): `Timeout (ms)` and `Check Interval (ms)`. The run log lines keep their `ms`. |
| WAIT-13 | A Branching Mode or Wait Mode switch keeps the Block's main link: Wait Until's exit (`then`) and Assert's pass link. Wait Until Retry to Watch removes the retry branch link; Watch to Retry keeps the exit link. Assert Split to Single moves the pass link to the single output and removes the fail link; Single to Split moves the single output's link to pass. When the switch would remove a link, the sheet's Save asks first, in the shared confirmation dialog's warning look (SECUI-12: alert triangle icon, red confirm button): title `Remove links?`, body `The new mode keeps only the main link out of this Block. Its other links are removed.`, buttons `Cancel` (back to the sheet, nothing saved, every link as it was) and `Remove and save`. A switch that removes no link saves with no dialog. Escape does nothing, as on every shared dialog (REQ-5.2.1.23); the focus order is Cancel, then Remove and save. The removal and the save are one undo step. |
:::
