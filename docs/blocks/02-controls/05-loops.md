# Loops

::: basics
A loop runs the same Blocks again and again. These Blocks are the body of the loop, and one pass through them is an iteration.

There are three loops:

- **For Loop** repeats a number of times.
- **For Each** repeats once for each item of an array, a map or a table.
- **While Loop** repeats while a condition is true.

::: details
A loop runs the same Blocks again and again. These Blocks are the body of the loop, and one pass through them is an iteration. WAVE has three loops, and they differ in how long they repeat:

| Loop | How long it repeats | Use it for |
|---|---|---|
| [For Loop](#for-loop) | A number of times, or through a range of numbers | Sending a request many times, creating many records, trying the ports 8080 to 8085 |
| [For Each](#for-each) | Once for each item of an array, a map or a table | The servers in an array, the items of an API response, a table of test data |
| [While Loop](#while-loop) | While its conditions are true | Waiting for a service to become healthy, trying again until it works, emptying a queue |

Two more controls, [Break and Continue](#break-and-continue), change the course of a loop from inside its body.

Every loop has two lanes at the bottom of the Block:

| Lane | Color | What it does |
|---|---|---|
| `body`, at the left | Cyan | Leads to the Blocks that repeat. |
| `then`, at the right | Gray | Leads to the rest of the Test. It is the only way out of the loop, and the flow takes it when the loop is done. |

::: design
The following applies to all loop controls (For, For Each, While).

**Path Architecture**: All loops follow the scoped dead-end chain pattern from try/catch. Two named output handles:

- **Body** (cyan): Dead-end chain executed on each iteration. Engine traces and re-executes the chain per iteration.
- **Then** (gray): Egress handle. Only exit point. Engine follows this after the loop completes normally.
:::

## Build the body

::: basics
Connect the lane `body` to the first Block that repeats. Connect the lane `then` to the Block that comes after the loop.

::: details
The body starts at the lane `body` and ends at its last Block. That last Block connects to nothing after the loop. WAVE goes back to the start of the body by itself.

- You cannot connect a Block of the body with a Block outside it, in either direction. A red sign shows, and WAVE refuses the connection.
- Inside the body you can connect Blocks freely, also to branch and to come together again.

An [If / Else](02-if-else.md), an [Assert](04-assert.md) with two lanes or a [Switch](03-switch.md) works in a body as it does elsewhere in a Test. The Blocks of a branch that did not run show as skipped. When the branches lead to one shared Block, that Block runs in every iteration, whichever branch ran.

When a loop runs its body zero times, the Blocks of the body show as skipped and the connection to the body is dimmed. The flow goes on at `then`.

::: basics details
```mermaid
flowchart TD
  accTitle: The two lanes of a loop
  L[Loop] -->|body| B[First Block that repeats]
  B --> C[Last Block that repeats]
  C -.->|next iteration| L
  L -->|then| D[Block after the loop]
```

::: design
**Scope Isolation**: Same rules as try/catch path scopes. Body-to-outer, outer-to-body, and cross-scope edges rejected. Same-scope edges (branching within the body) allowed. Rejected edges show the red indicator. Scope tracking reuses path color tag infrastructure.

**Branching Inside a Body**: A branching control in the body (If/Else, split Assert or Switch/Case) routes exactly as it does at test level. The branches not taken paint skipped, but a block that the taken branch also reaches - the point where branches rejoin a shared continuation - runs as part of the taken path. Skipping stops where the two paths merge, so a body that forks and rejoins executes its continuation on every iteration regardless of which branch fired.

**Canvas Rendering**: Two bottom handles: body (cyan, left) and then (gray, right). Body-chain nodes inherit cyan left border. Each loop type has a distinct Lucide icon: For (Repeat), For Each (IterationCw), While (RefreshCw). All share the cyan loop category color.
:::

## For Loop

::: basics
Enter how many times to repeat, or a range of numbers. The output 'Index' holds the current number, and you can use it in the body.

::: details
A For Loop counts with whole numbers and runs its body once for each number. 'Mode' sets how you give the numbers:

- **`count`**: The numbers start at 0 and stop before 'Count'. With 3, they are 0, 1 and 2.
- **`range`**: The numbers start at 'Start' and stop before 'End'. To try the ports 8080 to 8085, set 'End' to 8086.

| Setting | Required | Default | What it does |
|---|---|---|---|
| 'Mode' | Yes | `count` | Sets if you give a count or a range. |
| 'Count' | With `count` | None | Where the numbers stop, 0 or more. With a step of 1, this is how many times the body runs. |
| 'Start' | With `range` | None | The first number. |
| 'End' | With `range` | None | Where the numbers stop. The loop does not use this number itself. |
| 'Step' | Yes | 1 | What WAVE adds to the number after each iteration. It is never 0. In `range`, a negative step counts down. You find it under 'Advanced'. |
| 'Timeout' | No | None | The [longest time](#limit-the-time-of-a-loop) that the loop can run, in seconds. You find it under 'Advanced'. |

The output 'Index' is a whole number: the current number of the loop. The Blocks of the body can use it.

'Count' can be [null](../../guide/06-variables/09-null.md), and has a null icon in its field for that. A null count runs the body zero times. 'Start', 'End' and 'Step' cannot be null. If one of them is null in a run, the Block fails and names the setting.

'Save' refuses a 'Count' below 0 and a 'Step' of 0. When an expression gives such a number, the Block fails in the run with the same message.

::: design
**REQ-3.5.1.15** For loop with counter variable

The For loop control provides count-based and range-based iteration within visual workflows, executing a body chain of nodes repeatedly with a counter variable that increments on each iteration.

**Control Purpose and Use Cases**: Repeating a sequence of operations a deterministic number of times. Stress/consistency testing (repeat HTTP requests), data generation (create N records), numeric range traversal (ports 8080-8085), and parameterized test variations.

**Iteration Modes**: Two modes selected with the Mode choice list:

- **Count mode**: Iteration count provided. Sequence: 0 (inclusive) to count (exclusive) with configurable step.
- **Range mode**: Explicit start and end. Sequence: start (inclusive) to end (exclusive) with configurable step.

Both modes share step (default 1) and timeout parameters. All iteration values are integers. The count is a data field: a null count runs zero times, the same "holds nothing" rule checks use (see REQ-3.1.3.25). A loop that runs zero times paints every block of its body skipped ([Lanes not run](../../architecture/06-run-engine/02-branches.md#blocks-that-did-not-run)). In range mode the start, end and step are settings, not data fields, so a null start, end or step still fails the block and names it (REQ-3.1.3.21).

**Parameter Schema**:

| Parameter | Type | Required | Default | Visibility | Group | Description |
|-----------|------|----------|---------|-----------|-------|-------------|
| `mode` | string enum (count, range) | yes | count | always | - | Iteration mode |
| `count` | integer | yes (count) | - | mode = count | - | Exclusive end of the sequence that starts at 0, so the number of iterations when step is 1; 0 or more; accepts null (a null count runs zero times) |
| `start` | integer | yes (range) | - | mode = range | - | Starting value (inclusive) |
| `end` | integer | yes (range) | - | mode = range | - | Ending value (exclusive) |
| `step` | integer | yes | 1 | always | Advanced | Increment per iteration; never 0 |
| `timeout` | float | no | - | always | Advanced | Max execution time in seconds |

**Output Variables**:

| Output | Type | Description |
|--------|------|-------------|
| `index` | integer | Current iteration value |

**Field checks**: The Count field carries the null icon (FIELD-5), since Count is a data field that accepts null; a null count runs zero times. The save check refuses a written negative count and a written step of 0 with the messages the run gives for those values, so a For that cannot run is never saved; an expression whose result breaks one of these rules fails at run with the run's own line.

In range mode, a negative step counts down from the start and stops before the end.
:::

## For Each

::: basics
Pick a variable that holds an array, a map or a table. The body runs once for each item. The output 'Item' holds the current item, and 'Index' holds its position.

::: details
A For Each goes through a collection from its first item to its last. The type of the collection decides what an item is:

| Collection | One item is |
|---|---|
| Array | One element |
| Map | One key of its top level, as text |
| Table | One row, as a map of its column values |

| Setting | Required | What it does |
|---|---|---|
| 'Collection' | Yes | The collection to go through. Pick a variable from the list, which shows only arrays, maps and tables, each with its type. Or switch to an [expression](../../guide/06-variables/07-expressions.md), for example to sort or filter an array first. |
| Type of the collection | No | Array, map or table. You pick it in the 'Type' column of the 'Collection' row. |
| 'Timeout' | No | The [longest time](#limit-the-time-of-a-loop) that the loop can run, in seconds. You find it under 'Advanced'. |

The Block has two outputs, and the Blocks of the body can use both:

- **'Item'**: A map with two keys. `type` names a type, such as `string` or `map`, and `value` holds the item. For example, when you assign 'Item' to a variable `server`, the expression `server['value']` gives the item.
- **'Index'**: The position of the item. The first item has position 0.

An empty collection or a null one runs the body zero times. The variable of 'Item' then keeps the value that it had before. A null item of an array stays null in the body, and does not turn into text.

::: design
**REQ-3.5.1.16** For Each loop over collections

The For Each control iterates over collection elements (arrays, maps, tables), executing a body chain for each element with a typed item envelope and iteration index.

**Control Purpose and Use Cases**: Iterating over dynamic collections - server lists, API response arrays, configuration maps, test data tables. The test engineer selects a collection variable and the control iterates its elements, exposing each as a typed envelope to body nodes.

**Supported Collection Types**: Three iterable types, matching WAVE's variable type system:

- **Array**: Iterates over elements sequentially. Item envelope contains each element with its inferred type.
- **Map**: Iterates over root-level keys. Item envelope contains each key as a string.
- **Table**: Iterates over rows. Item envelope contains each row as a map of column values.

Empty collections produce zero iterations; the body paints skipped and execution continues via the then-path. A null collection also runs zero times, and a null item inside a list reaches the body as null, never as text (see REQ-3.1.3.25). After zero runs the item variable keeps the value it had, wherever the loop sits - in the main flow or inside a loop, Switch, Try/Catch, Parallel or Function.

**Collection Input**: The collection parameter uses a variable-reference combobox filtered to iterable variable types (array, map, table). The combobox shows available variables with type badges. An expression toggle switches to a full expression editor for computed collections (e.g., sorted lists, filtered subsets, API response fields).

**Typed Item Envelope**: Each iteration's item is wrapped in a self-describing map with `type` (WAVE type string) and `value` (the actual element). This provides a consistent output structure regardless of collection content. The item output type is `map`.

**Parameter Schema**:

| Parameter | Type | Required | Default | Visibility | Group | Description |
|-----------|------|----------|---------|-----------|-------|-------------|
| `collection` | variable ref (array, map, table) | yes | - | always | - | Collection variable to iterate over |
| `collection_type` | string enum (array, map, table) | no | - | always | - | The collection's type, picked in the Collection row's Type column |
| `timeout` | float | no | - | always | Advanced | Max execution time in seconds |

**Output Variables**:

| Output | Type | Description |
|--------|------|-------------|
| `item` | map | Current item envelope: {"type": "...", "value": ...} |
| `index` | integer | Current iteration index (0-based) |
:::

## While Loop

::: basics
Set [conditions](01-conditions.md), and the body repeats while they are true. Set 'Max Iterations' too, so that it cannot go on forever: a loop that reaches this number fails.

::: details
A While Loop checks its [conditions](01-conditions.md) in every iteration. You build them from the same rows as in an If / Else, and you need at least one. AND or OR joins the rows, and WAVE applies AND before OR. The page Null tells [what each operator answers](../../guide/06-variables/09-null.md#conditions-and-loops) when a variable is null.

'Mode' sets when WAVE checks the conditions:

- **`while-do`**: Before each iteration, also the first one. When the conditions are false at the first check, the body runs zero times.
- **`do-while`**: After each iteration. The body always runs at least once. Use it when the body makes the value that you check, such as the status of a request.

| Setting | Required | Default | What it does |
|---|---|---|---|
| 'Mode' | Yes | `while-do` | Sets when WAVE checks the conditions. |
| 'Max Iterations' | No | None | The highest number of iterations, 1 or more. |
| 'Timeout' | No | None | The [longest time](#limit-the-time-of-a-loop) that the loop can run, in seconds. |
| Conditions | Yes | None | What must be true for the loop to repeat. |

'Max Iterations' and 'Timeout' are under 'Advanced'. They stop a loop that would go on forever. Neither has a default, so set at least one of them when you wait for something or try again.

When the loop reaches 'Max Iterations' and its conditions are still true, the loop fails, and the Test fails. What you waited for did not happen. A 'Timeout' that runs out fails the loop in the same way.

'Save' refuses a 'Max Iterations' below 1. When an expression gives such a number, the Block fails in the run with the same message.

The output 'Index' counts the iterations and starts at 0.

After a run, the connection to the body is highlighted when the loop ran its body. A loop inside another loop shows this for its last pass.

::: design
**REQ-3.5.1.17** While loop with condition

The While loop control provides condition-based iteration within visual workflows, repeating a body chain of nodes while a boolean condition remains true. It supports two evaluation modes - pre-check and post-check - covering both standard while-loop and do-while-loop semantics.

**Control Purpose and Use Cases**: Repeating operations until a dynamic condition is met. Polling/waiting patterns (wait for a service to become healthy), convergence checks (retry until error rate drops below threshold), queue draining (process items until queue is empty), and conditional retry loops (re-attempt until success or limit reached).

**Evaluation Modes**: Two modes selected via a configuration dropdown:

- **While-Do** (pre-check, default): Condition evaluated before each iteration including the first. If false on the first check, body executes zero times, its blocks paint skipped, and flow proceeds to the then-path. Standard while-loop semantics matching every programming language's `while`.
- **Do-While** (post-check): Body executes first, then the condition is checked. The body always runs at least once. Useful when the first iteration produces the state that the condition evaluates - for example, making an HTTP request before checking the response status.

**Condition System**: The condition uses the same assertion evaluator as If/Else branching. Conditions are an ordered list of assertion items interleaved with AND/OR operators:

- **Literal assertions**: Variable comparison with operator and reference value (e.g., pod_status not_equals "Running").
- **Expression assertions**: Freeform Python expression evaluating to boolean.
- **Groups**: Nested assertion lists for complex precedence.
- **Operators**: AND (higher precedence) and OR connecting assertion items.

The config window renders the same condition rows If/Else uses ([Conditions](01-conditions.md)), under the table of Mode, Max Iterations and Timeout, giving test engineers a familiar interface for constructing boolean logic without writing raw expressions. A condition row on a null value follows the check rule of REQ-3.1.3.25.

**Safety Guards**: Two optional limits prevent runaway loops:

- **Max iterations**: When the iteration count reaches this limit and the condition is still true, the loop terminates and the session fails. This is a hard failure - hitting the limit means the expected condition was never satisfied.
- **Timeout**: When execution time exceeds this limit, the loop terminates and the session fails. Same failure semantics as max iterations.

Both guards are optional with no default values, placed in a collapsible Advanced configuration group. Max iterations is at least 1; the save check refuses a lower written number with the message the run gives for it, and an expression whose result is lower fails at run with the run's own line. Test engineers set these explicitly when building polling or retry workflows.

**Parameter Schema**:

| Parameter | Type | Required | Default | Visibility | Group | Description |
|-----------|------|----------|---------|-----------|-------|-------------|
| `mode` | string enum (while-do, do-while) | yes | while-do | always | - | Evaluation mode: pre-check or post-check |
| `conditions` | array (assertion items) | yes | - | always | - | Condition to evaluate (same format as If/Else) |
| `max_iterations` | integer | no | - | always | Advanced | Maximum iteration count, at least 1 (session fails if reached) |
| `timeout` | float | no | - | always | Advanced | Max execution time in seconds (session fails if reached) |

**Output Variables**:

| Output | Type | Description |
|--------|------|-------------|
| `index` | integer | Current iteration counter (0-based, updates each iteration) |

**While Block Rendering**: After execution, the body wire is highlighted when the loop ran its body in its last pass; a body that never ran, because the condition was false at the first check, paints skipped and its wire is dimmed, as for every loop.

**While Configuration**: The rows table holds Mode and, in its Advanced group, Max Iterations and Timeout, all on the one value field; Max Iterations is at least 1. The While's condition rows sit under the table ([Conditions](01-conditions.md)), with Add Assertion and Add Group, and at least one condition is required. OUTPUT VARIABLES offers Index.
:::

## Limit the time of a loop

::: basics
Each loop has a 'Timeout'. When the time runs out, the loop stops and the Test fails.

::: details
'Timeout' is under 'Advanced' in all three loops. It is the longest time that the whole loop can run, in seconds, not the time of one iteration. With no value, there is no limit.

When the time runs out, WAVE stops the Block of the body that is running. The loop fails, the lane `then` does not run, and the Test fails. The run log shows the reason, such as `[FOR] Loop timed out after 2.5s`.

::: design
The timeout covers the whole loop. When the timeout of a For, a For Each or a While runs out, the Block of the body that is running stops, the loop fails and the Test fails. The run log gets the line `[<loop>] Loop timed out after <seconds>s`.
:::

## Break and Continue

::: basics
Break ends a loop early, and the Test goes on after the loop. Continue skips the rest of the current iteration and starts the next one. Put either one inside the body.

::: details
Both are Blocks that you put in the body of a loop. They have no conditions of their own and act each time the run reaches them. To act only sometimes, put them in a branch of an [If / Else](02-if-else.md).

| Block | What happens |
|---|---|
| Break | The loop ends at once. The flow goes on at the lane `then` of the loop. |
| Continue | The rest of the body is skipped. The loop goes on with its next iteration, or ends when there is none. |

Both have one setting, and it is required: 'Target Loop', the loop to act on. The list shows every loop around the Block, such as `For Each: Iterate Servers`. A loop with no name shows `No Title` after its type. The innermost loop is already picked.

Outside a loop, the list is empty and shows 'No loops detected', with `This Block is not inside a loop.` below it. WAVE refuses to save a Test or a Function with a Break or a Continue whose target is not a loop around it.

**Loops inside loops**: Pick an outer loop to leave several loops at one time. Each loop in between ends, and its lane `then` does not run. Then the target loop ends or starts its next iteration.

**Inside a Try / Catch**: Break and Continue work from every path of a Try / Catch, and its finally path runs first. [Try / Catch](06-try-catch.md#break-and-continue) has the full rules.

Break and Continue have no outputs.

::: design
- **REQ-3.5.1.2** Break out of the chosen enclosing loop
- **REQ-3.5.1.3** Continue with the next iteration of the chosen enclosing loop

**Break and Continue** are loop modifier controls - separate sequential nodes placed inside loop body chains. They carry no condition logic and no expression evaluation. They are pure signal controls: when execution reaches a Break or Continue node, the signal fires unconditionally.

- **Break**: Exits the target loop immediately. Remaining body nodes and remaining iterations are skipped. Execution continues via the target loop's then-path.
- **Continue**: Skips the remaining body nodes in the current iteration of the target loop. The target loop advances to its next iteration (or completes if no iterations remain).

**Through a Try/Catch**: A Break or Continue inside a Try/Catch path (try, catch or finally, at any depth inside it) reaches its target loop the same way. The rest of that path does not run, the catch path does not run because of it, and every finally path the signal crosses runs once, innermost first, before the target loop acts. A loop between the Try/Catch and the target does not consume the signal. If a finally path fails while carrying the signal, the failure wins: the Try/Catch fails, and the loop holding it fails as for any body failure ([Try / Catch](06-try-catch.md), REQ-3.2.2.10).

**Target Loop Selection**: Break and Continue have a single required parameter: `target_loop`, which stores the node ID of the loop to control. This enables multi-level break/continue in nested loop scenarios.

The config modal renders this as a dropdown populated by traversing the workflow graph upstream from the break/continue node through body-handle edges, collecting enclosing loop nodes. Only ancestor loops reachable via body handles are included - no southbound, eastbound, or parallel-branch loops appear. The dropdown label format is "[Type]: [Name]" (e.g., "For Each: Iterate Servers") or "[Type]: No Title" for unnamed loops. The innermost enclosing loop is pre-selected by default.

When placed outside any loop body, the dropdown is empty with "No loops detected" text. Since `target_loop` is required, workflow validation fails, preventing execution of invalid workflows.

**Parameter Schema**:

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `target_loop` | string (loop node ID) | yes | Node ID of the enclosing loop to target |

**Output Variables**: None.

**Multi-Level Signal Propagation**: When a break or continue targets a loop that is not the immediately enclosing loop, the signal propagates upward through intermediate loops. Each intermediate loop exits its iteration cycle and, instead of queuing its then-path successors, stores the signal and target in the session for the next enclosing loop to consume. This continues until the target loop is reached, which then processes the signal normally (break: queue then-path; continue: advance iteration).

**Backend Validation**: The Test save and the Function save refuse a Break or Continue whose target is not a loop whose body holds it; a loop's body holds every Block reached forward from its first Block.

**Canvas Rendering**: Standard sequential control nodes with cyan loop category color. Break uses the LogOut icon; Continue uses the SkipForward icon. Single input and output handles. No special rendering treatment beyond the standard control node appearance.
:::

## When a Block in the body fails

::: basics
The loop stops at once, and the Test fails. To go on after an error, put a [Try / Catch](06-try-catch.md) in the body.

::: details
When a Block in the body fails, the loop ends at once:

- The Blocks after it in the body do not run.
- The iterations that are left do not run.
- The lane `then` does not run.
- The loop fails, and the Test fails. A Try / Catch around the loop can catch this failure. It can also catch a loop that ran out of time or reached 'Max Iterations'.

To go on with the next iteration after an error, put the Blocks that can fail in a [Try / Catch](06-try-catch.md) inside the body.

::: design
**Error Handling**: Body node failure aborts the loop immediately. Remaining nodes, remaining iterations, and then-path are skipped. Session fails. For resilience, wrap body nodes in try/catch.

A Try / Catch around a loop catches the failure of the loop, also after a timeout or at Max Iterations.
:::

## Slow down and follow a loop

::: basics
To wait between two iterations, put a [Delay](09-delay.md) in the body. To see what each iteration does, put a [Log](../06-system/04-log.md) in the body.

::: details
A loop has no setting for its speed. Put a [Delay](09-delay.md) in the body, and every iteration waits for the time that you set there.

WAVE writes a line for each iteration at the level `DEBUG`, so that a long loop does not fill the [Console](../../guide/09-run-and-debug/07-console.md). To see your own line in each iteration, put a [Log](../06-system/04-log.md) in the body.

::: design
**REQ-3.5.1.19** Optional rate limiting in loops

**Rate Limiting**: Rate limiting between loop iterations is achieved by placing a Delay control inside the loop body chain. The Delay control's configurable duration provides per-iteration throttling without requiring a dedicated rate limit parameter on the loop itself.

**Iteration Logging**: Loop iteration events are broadcast at DEBUG level to avoid console spam in production workflows. Test engineers who need per-iteration visibility place Log nodes inside the body chain.
:::
