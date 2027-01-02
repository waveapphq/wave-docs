# Parallel

::: basics
Parallel runs several parts of a Test at the same time. Each part is a branch with its own Blocks. When the branches are done, the Test goes on from one place.

Use it when two things must happen together. For example, one branch sends orders while another branch checks that they arrive.

::: details
Parallel is a control that runs two or more branches at the same time and then brings the flow back together. Use it for work that must overlap:

- One branch produces data while another branch waits for it.
- One branch keeps a system busy while another branch checks how the system behaves.
- Several branches try different ways to get one result, and the first one to finish ends the race.

Parallel has no outputs. What a branch produces reaches later Blocks through the variables that the branch wrote.

::: design
The Parallel control runs several parts of a test at the same time and brings them back together at one point. It is the control for work that is genuinely concurrent: a producer and a consumer, load held while behavior is probed under it, redundant approaches raced against each other, and any pairing where one part of the flow waits for something another part brings about.

Parallel execution extends the sequential model with concurrent work inside a single test. A parallel section forks the flow into named branches that run alongside each other and rejoins at a single exit, which is the section's synchronization point. This serves what a sequential walk cannot express: driving a producer and a consumer at the same time, holding load while probing behavior under it, racing redundant approaches, and satisfying a condition one part of the flow waits on while another part brings it about.

The system comprises branch execution for running several sub-flows concurrently, synchronization for the join and what releases it, shared variable access for the state branches read and write together, and termination control for failure, time limits and debugging.

The governing principle is that a branch is an ordinary sub-flow. Everything a block does outside a parallel section it does the same way inside one, including nesting further parallel sections, Functions, loops and error handling. Branches are concurrent, not isolated: they share the test's variables and see each other's writes, which is what makes cross-branch coordination possible.

**Authoring surface**: The control is expressible in recipes with the same vocabulary the canvas uses - named branches each holding their own steps, the join mode, and the time limits - so a compiled test and a hand-built one are indistinguishable.
:::

## Branches

::: basics
A branch is a lane on the Parallel Block. Connect the first Block of the branch to its lane, then build the branch like any other part of a Test. One more lane leads out of the Parallel, and the Test goes on from there.

::: details
Each branch is a card in the Block's window, and each card is one lane on the Block. The button 'Branch' under the cards adds a branch. You can also name, reorder and delete branches. A Parallel has at least two branches, so you cannot delete the last two.

- **Name**: The run log, the reports and the tooltip of the lane show the name, so give each branch a name that says what it does. A branch with no name gets a default one, such as `Branch 1`.
- **Order**: The lanes follow the order of the cards.
- **Blocks**: A branch can hold every kind of Block: plugins, controls, Functions and another Parallel. A branch with a Parallel inside it goes on only when that inner Parallel is done.

Connect one Block to each branch lane. The branch ends at its last Block, and that Block connects to nothing after the Parallel. A branch with no Blocks is done at once. The exit lane, `then`, is always there, and it is the only way out of the Parallel.

::: basics details
```mermaid
flowchart TD
  accTitle: A Parallel with two branches
  P[Parallel] -->|Orders| A[Send the orders]
  P -->|Check| B[Check that they arrive]
  P -->|then| C[Block after the Parallel]
```

::: design
- **REQ-3.1.1.3** Parallel branch creation and merging
- **REQ-3.2.3.1** Execute parallel branches within single test

Parallel branches are created on the Parallel control, which carries one lane per branch plus an always-present exit lane. The lanes are the fork; the exit lane is the merge. Because the control owns both, a concurrent region is visible on the canvas as a bounded shape rather than inferred from where edges happen to converge.

**Creating a branch**: Branches are an ordered list on the control's configuration sheet - a card per branch carrying its BRANCH badge, its name, its optional time limit, reorder controls and delete. The name is a plain text box with no {x}: it names the lane and is not a value. It is as wide as an If/Else branch name, at most 201 pixels, and gives up what the row lacks, so it is 199 pixels in the window's 880. The time limit is the one value field for a whole number of milliseconds, its box as wide as a Variable Setter row's value, 357 pixels, in plain and in {x} mode, followed by its expand column and its {x} (PARALLEL-3). The expand column stays empty for a number and holds the expand in {x} mode, so the {x} sits in one place on every lane and an expression reads whole. Left empty the time limit means no limit and shows no hint, and a limit below 1 shows `Time Limit must be at least 1` under the box and holds Save. A time limit in {x} mode left blank shows `Time Limit is required` under the box and holds Save, and the save refuses it too; the Section Time Limit follows the general not-set rule. Adding a row adds a lane; removing one removes its lane and the edge that used it. Branch order in the list is lane order on the block, so the canvas and the list never disagree. A section holds at least two branches, so the last two rows cannot be deleted.

The button 'Branch' under the cards adds a branch. A branch with no name is called `Branch` and its number, such as `Branch 1`.

**Wiring a branch**: Each branch lane accepts one outgoing edge, the head of that branch's sub-flow, following the same single-egress-per-handle rule as every other lane in the builder. The sub-flow is authored exactly like any other stretch of canvas and dead-ends at its last block - branch bodies do not connect onward to blocks after the section.

A branch with no Blocks is done at once.

**Block presentation**: Lane color distinguishes roles: branch lanes take a color reserved for concurrent sub-flows, the exit keeps the container-exit neutral. Lanes carry no text labels - each lane's name is its hover tooltip - and the block widens by one lane width per branch, as the other multi-lane controls do. During a run, several branch lanes and several blocks inside them carry live status at once; the block itself shows no branch counter or countdown.

**Lanes**: Parallel is a container control. The node carries one lane per branch plus an always-present exit lane, in the same shape as Try/Catch, Switch and Wait Until. Branch lanes hold the concurrent sub-flows; the exit lane is the join and the only continuation out of the control, so a parallel section never dead-ends the flow.

| Lane | Role |
|------|------|
| branch | One per branch, in authored order. Holds a sub-flow that runs alongside its siblings and dead-ends at its own end |
| then | Always present. The join - the flow leaves the control only here |

Lanes carry no text on the canvas; each lane's name is its hover tooltip, the same convention the other container controls use. Branch lanes take a color of their own so a fan-out is distinguishable at a glance from a try path, a case lane or a loop body; the exit keeps the container-exit neutral.

**Branch creation**: Branches are authored as an ordered list on the control's configuration. Each branch has a name, used on its lane tooltip, in the run log and in reports, and an optional time limit of its own, a whole number of milliseconds of at least 1, written as a number or as an expression. Branches can be added, renamed, reordered and removed; reordering moves the lanes with them so the canvas keeps matching the list. A parallel section holds at least two branches - one branch is a sequence, which the canvas already expresses without a control.

**Fork**: A parallel section declares an ordered list of named branches. Each branch owns one lane out of the section; the sub-flow wired to that lane is the branch body. When the flow reaches the section, every branch body starts, and they proceed alongside each other until the join releases.

**A branch is an ordinary sub-flow**: Within a branch, blocks run in sequence exactly as they do on the main flow. Every element type is admissible - plugins, Functions, controls, further parallel sections - and every mechanism behaves identically: variable reads and writes, output bindings, profile bindings, error handling through Try/Catch, loop break and continue targeting a loop inside the branch, and Halt with its declared scope.

**Concurrency model**: Branch progress interleaves at block boundaries. The engine advances whichever branches are ready while others wait on their own work, which is what makes concurrent I/O - requests, queries, remote commands, waits - overlap in wall-clock time. A branch never observes a sibling mid-block: an effect a sibling has becomes visible at block boundaries, which is the granularity every cross-branch guarantee in this section is stated at.

**Branch identity**: Each branch carries a name, chosen by the author and defaulted when left blank. The name identifies the branch on the block's lane, in the run log and in reports, so a section with several lanes stays readable long after it was authored. Branch order is the authored order and is stable: it determines lane order on the block and the order branches appear wherever the section is reported.

**Section boundaries**: Branch bodies are scoped to the section. A branch body dead-ends when its last block completes; the flow does not leave a branch directly. The only continuation out of a parallel section is its exit lane, which is the join ([Join mode](#join-mode)). A block outside the section is therefore never reachable from inside a branch except through the join.

**REQ-3.2.3.5** Nested parallel sections at any depth

**Nesting**: A parallel section may appear inside a branch of another parallel section, inside a loop body, inside a Try/Catch path, inside a Wait Until retry lane, and inside a Function body at any depth. The inner section forks and joins within the branch that contains it: its join must release before that branch can continue, and the containing section's join accounts only for its own direct branches.

**Composition with Functions**: A Function Block inside a branch runs its own workflow to completion inside that branch, including any parallel section the Function itself contains. Function input and output parameters behave as they do anywhere else; the Function boundary is unaffected by running concurrently with sibling branches.

**Depth and bookkeeping**: Every nested section maintains its own branch set, join state and time limits. Signals that address an enclosing construct - a loop break, a Halt at test scope - traverse outward through the sections that contain them, terminating each section they pass through under the rules in [When a branch fails](#when-a-branch-fails).
:::

## Join mode

::: basics
Choose when the Test goes on: after all branches are done, or as soon as the first one is done.

::: details
'Join Mode' in the Block's window decides when the Test leaves the Parallel:

| Join mode | When the Test goes on | Use it for |
|---|---|---|
| 'Wait for all' (the default) | Every branch is done. | Work that must all happen first. |
| 'First to finish' | The first branch is done. WAVE stops the other branches. | A race between branches, or a check that needs to see something once. |

A branch that WAVE stops because another one finished first is not a failure.

No join mode waits for a condition. To wait for one, put a [Wait Until](08-wait-until.md) in Watch mode inside a branch, and let another branch make its condition true.

::: design
**REQ-3.2.3.2** Synchronization point for branch convergence

**The join is the exit**: Every parallel section carries one always-present exit lane. It is the join: concurrent execution ends there and sequential execution resumes. The exit is the only continuation out of the section, so a section can never dead-end the flow and a reader can always see where the concurrent region stops.

**Release**: The join releases when the section's join mode is satisfied (REQ-3.2.3.6) or when a time limit expires (REQ-3.2.3.7). Until then the flow does not advance past the section, no matter how the branches are progressing.

**Branch states at the join**: A branch reaches the join having completed, failed, or been stopped. The section's own outcome follows from those: it passes when no branch failed and no time limit expired, and fails otherwise. A branch stopped because the join had already released is the join mode working, not a failure - under first-to-finish every loser is stopped by design. A failed section skips its exit lane, so the flow stops there rather than continuing past a section that did not do its work ([When a branch fails](#when-a-branch-fails)).

**REQ-3.1.1.3**

**Merging**: The exit lane carries the flow out of the section. It is present whether or not the branches are wired, so a Parallel can never dead-end a workflow. Convergence by pointing several branch tails at one downstream block is not how a parallel section merges; the exit lane is.

**Merging**: The join releases according to the control's join mode - when every branch has finished, or as soon as the first one does - and the exit lane then runs. What each branch computed is already in the test's variables, because branches share them live rather than working on copies ([Variables in branches](#variables-in-branches)); there is no merge step and no aggregated result object to unpack. A branch that needs to report something names a variable and writes it, exactly as a block outside the section would.

**REQ-3.2.3.6** Configurable join mode (wait-for-all, first-to-finish)

**Wait for all**: The default. The join releases once every branch has reached a terminal state. This is the mode for work that must all happen before the test moves on.

**First to finish**: The join releases as soon as the first branch reaches a terminal state. The remaining branches are stopped as [When a branch fails](#when-a-branch-fails) says. This is the mode for racing redundant approaches, and for a probe that only needs to observe something once.

**No condition mode**: There is no join mode that evaluates a condition over branch statistics. A condition-gated wait is expressed inside a branch with Wait Until in Watch mode, whose condition another branch satisfies - the same mechanism, authored where the condition is meaningful, using the assertion machinery the rest of the product already uses.
:::

## Time limits

::: basics
You can give a time limit to one branch, or to the whole Parallel. When the time runs out, the Parallel fails.

::: details
Both limits are optional, and you can set either one without the other:

| Limit | Where you set it | When it runs out |
|---|---|---|
| 'Time limit (ms)' | On the card of the branch | The branch fails, so the Parallel fails. |
| 'Section Time Limit' | At the top of the Block's settings | WAVE stops every branch that still runs, and the Parallel fails. A branch that was already done keeps its result. |

A limit is a whole number of milliseconds, 1 or more, or an expression that gives one. An empty limit means no limit. With a limit below 1, you see a message under the field, such as `Time Limit must be at least 1`, and you cannot save. When an expression gives a limit below 1, the Parallel fails before any branch starts.

The run log says which limit ran out, so you can tell a slow run from a run that failed for another reason.

::: design
**REQ-3.2.3.7** Optional time limit per branch and per section

**Two independent limits**: A branch may carry its own time limit, and the section may carry one for the whole concurrent region. Both are optional and independent; either may be set without the other. A branch with no limit is bounded only by the section limit, if there is one, and a section with no limit is bounded only by whatever limits its branches carry. Each limit is a whole number of milliseconds, at least 1, written as a number or as an expression evaluated when the section starts; the save refuses a written limit below 1, and an expression that gives one fails the section before any branch starts.

**Branch limit**: A branch that exceeds its own limit is stopped at once and ends as failed. It is a failed branch in every respect, so it ends the section under the failure rule (REQ-3.2.3.8).

**Section limit**: When the section limit expires, every branch still running is stopped at once and the section ends as failed. Branches that had already finished keep the outcome they reached.

**Reporting**: A limit that expires is reported at the block it stopped and at the section, naming which limit expired, so a run that ran out of time is distinguishable from one that failed on its own terms.

**Configuration**: The control carries an optional section-wide time limit, the branch list with its per-branch names and optional limits, and the join mode. It has no output variables: everything a branch produces reaches later blocks through the variables it wrote.
:::

## Variables in branches

::: basics
All branches use the same variables. When one branch changes a variable, the other branches see the new value.

::: details
Branches share the variables of the Test. No branch has a copy of its own, and nothing is merged at the end:

- A branch sees each value that another branch wrote before it reads the variable.
- When two branches write the same variable, the last write wins. If the order matters, use two variables, or make one branch wait for the other with [Wait Until](08-wait-until.md).
- A branch never sees a half-written value, even of a large table.
- A Block that reads a variable, changes it and writes it back can lose a change that another branch makes in between.

These rules cover only WAVE's variables. When two branches write the same file, call the same address or change the same database row, that system decides what happens.

::: design
**REQ-3.2.3.3** Branches share the test's live variables

**One set of variables**: A parallel section does not copy variables at the fork or merge them at the join. Branches read and write the same variables the rest of the test uses, with the same names, the same types and the same scoping rules. Nothing about a variable changes because the block touching it happens to sit inside a branch.

**Writes are visible to siblings**: A value written by one branch is visible to any read a sibling performs afterwards. Ordering is defined at block boundaries: a read that begins after a write completed observes that write. This is the property cross-branch coordination rests on - a Wait Until in Watch mode inside one branch is satisfied by what another branch writes, a consumer branch reads what a producer branch produced, and a probe branch observes state a load branch is generating.

**Writes survive the join**: Because there is no branch-local copy, what a branch wrote is simply the variable's value after the section. Blocks past the join read it exactly as they would read a write from anywhere else, and the variable panel shows the live value during the run rather than a per-branch view that only resolves at the end.

**Concurrent writes are the author's business**: Two branches writing the same variable is last-write-wins. The engine does not arbitrate which write is more correct, and does not silently merge them. Where the order matters, it is expressed in the test - by writing to different variables, or by sequencing the branches against each other with Wait Until.

**Work that is not shared state**: Concurrency guarantees cover WAVE's own variables. They do not extend to the systems a test drives: two branches writing the same file, calling the same endpoint or mutating the same database row race in that system, on that system's terms. Coordination there is expressed in the test, again with Wait Until, and the design does not pretend otherwise.

**REQ-3.2.3.4** Atomic variable access under concurrent branches

**Guarantee**: A read never observes a partially written value. A write to a variable completes before any read of that variable returns, and concurrent reads of the same variable do not block each other. This holds for compound values - a table, a map, a list - as much as for scalars, so a branch reading a table never sees it half-replaced by a sibling's write.

**Reader/writer semantics**: Reads of a variable proceed concurrently; a write to that variable excludes readers for the duration of the write. Access is per variable, so activity on one variable never delays work on another.

**An explicit mechanism, not an ambient one**: The guarantee is provided by an explicit access layer that every variable read and write in the execution path goes through, not by a property of the runtime that happens to hold today.

**Scope of the guarantee**: Atomicity is per variable access, not per block. A block that reads a variable, computes, and writes it back is not atomic as a whole - two branches doing that concurrently can lose one of the updates. Where a read-modify-write must not interleave, the test expresses it, and the same Wait Until coordination applies.
:::

## When a branch fails

::: basics
When one branch fails, WAVE stops the other branches, and the Test ends as failed. To go on after an error, put a Try / Catch inside the branch.

::: details
When a branch fails, the Parallel fails. WAVE stops the other branches at once and skips the exit lane. The Test ends as failed, unless a Try / Catch around the Parallel catches the failure. A Suite goes on with its [next Test](../../guide/09-run-and-debug/03-run-suites-and-regressions.md).

A stopped branch does not finish the Block that it runs at that moment. A request is cut off, but what it already did on the other system stays done. That Block shows as stopped, and the Blocks after it show as skipped.

| In a branch | What happens |
|---|---|
| A [Try / Catch](06-try-catch.md) handles the error | The branch goes on, and the Parallel does not fail. |
| An [Assert](04-assert.md) or a [Wait Until](08-wait-until.md) fails with 'Fail Current Scope' off | The branch goes on. |
| An Assert with 'Branching Mode' set to 'Single', or a Wait Until, fails with 'Fail Current Scope' on | The branch fails, so the Parallel fails. |
| An Assert with 'Branching Mode' set to 'Split' fails with 'Fail Current Scope' on | The branch goes on in the fail lane. The Test or the Function around the Parallel ends as failed. |
| A [Halt](10-halt.md) runs | WAVE stops the other branches and skips the exit lane. The Halt then stops what its scope says. |

When you stop the run, WAVE stops every branch at once. When you disable the Parallel, WAVE skips all its branches, and the Test goes on at the exit lane.

::: design
**REQ-3.2.3.8** Branch failure ends the section and stops running siblings

**Failure ends the section**: When a branch fails, the parallel section fails. Its still-running siblings are stopped, the exit lane is skipped, and the run stops there. This mirrors how a failing sub-flow behaves in the other container controls: a container does not continue past work that did not succeed.

**Tolerating a failure**: A failure that should not end the section is handled the way failures are handled everywhere else in the product - with Try/Catch inside the branch. The catch path absorbs the error, the branch continues or completes normally, and the section never sees a failed branch. There is no separate error strategy on the parallel section, because that would be a second, parallel-only way to express something the product already expresses.

**Stopping a branch**: A branch that is stopped - because a sibling failed, because the join already released under first-to-finish, or because a time limit expired - is canceled at once, even in the middle of the block it is executing, so the section never waits on a long block. That block's work may be left unfinished: a request is cut off, and what it already did on the remote side stays done. The branch's stopped block is reported as stopped, not failed; blocks the branch had not reached are marked skipped.

**Run Stop**: A Stop of the whole run cancels every lane at once, so a block running inside any branch is stopped the same way it would be outside a parallel section, and every process that block started is ended with it (SHRUN-15).

**Assert failure inside a branch**: An Assert or Wait Until that fails inside a branch behaves exactly as it does elsewhere. Without Fail Current Scope it is informational and the branch continues. With Fail Current Scope a single-mode Assert or a Wait Until fails its block, which fails the branch and ends the section like any block failure; a split-mode Assert marks the enclosing Test or Function body failed and the branch continues down its fail branch without stopping the section. Only a block failure, a Halt, or an expired time limit stops a branch or the section.

**Halt inside a branch**: A Halt raised inside a branch ends the section immediately: siblings are stopped the same way and the exit lane is skipped. The Halt then continues outward with the scope and status the author declared, so a Halt at test scope ends the test with that status, and a Halt at suite or regression scope propagates past the test as it would from anywhere else.

**Failure and interruption**: A failed branch fails the control, stops its siblings at once and skips the exit, which stops the run - the same shape as a failing sub-flow in the other containers. Try/Catch inside a branch is how a failure is tolerated. Halt inside a branch ends the section and then carries its declared scope and status outward. A disabled Parallel skips its branch bodies and passes the flow through the exit lane.

**REQ-3.2.3.2**

**Convergence and the disabled case**: A disabled parallel section runs nothing. Its branch bodies cascade to skipped and the flow continues through the exit, which is how every container control behaves when disabled - the exit is the pass-through.

**REQ-3.1.1.3**

**Disabled**: Disabling a Parallel cascades skipped through its branch bodies and passes the flow through the exit lane, matching the pass-through behavior of the other container controls.
:::

## Debug a Parallel

::: basics
Breakpoints work inside branches. When one branch stops at a breakpoint, the other branches wait too.

::: details
The first branch that reaches a breakpoint pauses the whole Parallel. The other branches finish the Block that they are running, and then they wait.

- 'Step Over' and 'Step Into' move only the paused branch. The others keep waiting until a step ends that branch.
- 'Continue' lets every branch go on. If another branch was also waiting at a breakpoint, WAVE pauses there next.

While the Parallel is paused, the canvas, the variables and the Console show the state that each branch reached.

::: design
**REQ-3.2.3.9** Debug pause parks the whole parallel section

**One paused block**: Debugging keeps a single cursor. The first branch to reach a pause trigger - a breakpoint, or a step that lands inside it - becomes the paused block, and the section parks: every sibling stops advancing at its next block boundary and holds there rather than running to completion while the user inspects state.

**Stepping**: Step advances the paused branch alone; parked siblings stay parked, so stepping through a branch is as predictable as stepping through the main flow. Continue releases the whole section, and every parked branch resumes. If a sibling was itself holding at a pause trigger, it becomes the paused block next, so several breakpoints inside one section surface one after another rather than competing.

A step that ends the paused branch lets the other branches go on.

**State while parked**: Variables, the canvas paint and the console show the state the section actually reached - branches that finished carry their outcome, the paused block carries the paused treatment, and parked branches show the last block they completed. Because parked branches are stopped at a block boundary, the variable state a user inspects is a consistent one.

**Debugging**: Breakpoints work inside branch bodies. The first branch to hit one becomes the paused block and the section parks; Step drives that branch while its siblings hold, and Continue releases the section ([Debug a Parallel](#debug-a-parallel)).
:::

::: design
## Design decisions

| ID | Decision |
|----|----------|
| PARALLEL-1 | Parallel is a container control, not a diverging one: one lane per branch plus an always-present `then` lane. Branch sub-flows dead-end at their own end and execution leaves only through `then`, which is the join. Same shape as Try/Catch, Switch and Wait Until, so disable, skip-while-paused and step behave identically on all four. |
| PARALLEL-2 | Branch lanes take violet - a color no other lane role uses - and `then` keeps the container-exit neutral. Blue already means the path Try/Catch attempts, cyan a repeated sub-flow, orange a Switch case and green the Assert pass lane; a fan-out is a distinct role and gets a distinct color rather than overloading one. Lanes render no text, the branch name is the handle's accessible name and its hover tooltip. |
| PARALLEL-3 | Branches are authored as cards on the config sheet: BRANCH badge, name field, an optional per-branch time limit with its expand and {x}, reorder arrows, delete. The name field is a plain text box with no {x}, as wide as an If/Else branch name (at most 201 px) and giving up what the row lacks: 199 px in the 880 px window (FIELD-16). The time limit is the one field (FIELD-1), in milliseconds: its box is 357 px, the width of a Variable Setter row's value, in plain and in {x} mode, followed by the 32 px expand column, empty for a number and holding the expand in {x} mode, and the shared {x}, so the {x} sits at one x on every lane and an expression reads whole with no scrollbar. Empty means no limit and shows no hint, and a limit of 0 shows `Time Limit must be at least 1` under the box and holds Save. A limit in {x} mode left blank shows `Time Limit is required` under the box and holds Save, and the save refuses it too; the Section Time Limit follows the general not-set rule. The JOIN MODE section is as PARALLEL-4 describes. A name rather than a bare count, because the name is what the lane tooltip, the run log and the report print - "branch 2" tells a reader nothing months later. Minimum two branches; the last two rows cannot be deleted, since one branch is a sequence the canvas already expresses. |
| PARALLEL-4 | Join mode is a radio section where Wait Until puts Wait Mode and Assert puts Branching Mode: Wait for all (default) or First to finish. There is no condition-based join - a condition-gated wait is authored inside a branch with Wait Until in Watch mode, using the same condition rows (FIELD-15) the product already has. |
| PARALLEL-5 | Time limits are optional at two levels and independent: one per branch on its card, one for the whole section in Input Parameters; each is at least 1 and may be an expression. A single section-wide limit cannot express "this branch may take 30s, that one may take all day". Running out of time is a branch failure, so it ends the section like any other failure. |
| PARALLEL-6 | Parallel produces no output variables. Branches share the test's live variables, so what a branch computed is already readable after the join; a branch that must report something names a variable and writes it, exactly as a block outside the section would. |
| PARALLEL-7 | A running Parallel carries no branch counter or countdown on the block - several branch lanes and several blocks simply carry live status at once, the same treatment every running block gets. Elapsed-against-limit is a canvas-wide timing concern, not one control's badge, which is also why Wait Until carries no countdown. |
| PARALLEL-8 | Debugging keeps one cursor: the first branch to hit a breakpoint becomes the paused block and the section parks, siblings holding at their next block boundary. Step drives the paused branch, Continue releases the section, and a sibling that was also holding a breakpoint surfaces as the paused block next. Two competing cursors on one canvas would have no coherent Step. |
:::
