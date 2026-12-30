# Branches

::: basics
Some controls have more than one way out. An If / Else, for example, has a lane for each branch. This page tells how WAVE picks the lane to follow, and what the canvas shows for each lane.

::: details
Most Blocks have one way out, and the run goes on to the next Block. A control with branches has several named lanes. When the control has run, its result decides which lane the run follows.

::: design
- **REQ-3.5.0.8** Structure metadata for visual rendering
- **REQ-3.5.0.9** Branch definitions for container controls

The branching engine extends execution graph traversal to support conditional edge routing. The standard model assumes one outgoing edge per node (linear BFS). The branching engine adds named edge handles that let a control direct execution down specific paths based on runtime results.
:::

## Two kinds of controls with branches

::: basics
An If / Else sends the run down one branch, and the Test goes on there. A Try / Catch, a loop or a Switch runs its lanes and comes back. Then the Test goes on from one lane, `then`.

::: details
| Kind | Controls | What happens |
|---|---|---|
| Diverging | [If / Else](../../blocks/02-controls/02-if-else.md), and an [Assert](../../blocks/02-controls/04-assert.md#choose-one-lane-or-two) with two lanes, in the mode 'Split' | The control hands the run to the branch that it chose. It never gets the run back. When nothing matches, that path ends. |
| Container | [Try / Catch](../../blocks/02-controls/06-try-catch.md), the [loops](../../blocks/02-controls/05-loops.md), [Switch](../../blocks/02-controls/03-switch.md) | The control runs the Blocks in its lanes, and the run comes back to it. Then the run goes on through the lane `then`. |

So after a container, the flow always goes on from one known place.

[Parallel](../../blocks/02-controls/07-parallel.md), [Wait Until](../../blocks/02-controls/08-wait-until.md) and [Remote Execution](../../blocks/04-remote/04-remote-execution.md) run Blocks in their lanes too, so they are also containers.

::: design
**REQ-3.5.0.8, REQ-3.5.0.9**

Two distinct shapes consume it. **Diverging** controls (Assert split mode, If/Else) hand the chosen branch to the main flow and never regain control; when nothing matches, that path simply ends. **Container** controls (Try/Catch, the loops, Switch/Case) execute their branch sub-flows as scoped paths that return, then continue through a dedicated `then` egress, so the flow always resumes at a single known point.
:::

## How a connection knows its lane

::: basics
A connection from a control with branches keeps the name of the lane that it starts from. WAVE compares this name with the result of the control.

::: details
Each connection can hold the name of the lane that it starts from:

- A connection from a Block with one way out has no lane name.
- A connection from a control with branches has one. An Assert with two lanes uses `pass` and `fail`.

A control declares its lanes, and its result names the lane to follow.

::: design
**REQ-3.5.0.8, REQ-3.5.0.9**

Every edge has an optional `sourceHandle` attribute identifying which output port it originates from. Controls with a single output use edges with no `sourceHandle`. Branching controls use named handles (e.g., Assert split mode: `pass` and `fail`).

Controls declare branching structure via hints: `{"type": "sequential"}` for single output, `{"type": "branching", "branches": ["pass", "fail"]}` for split. The execution result carries a `__branch` value indicating which handle to follow.
:::

## How WAVE picks the next Block

::: basics
After each Block, WAVE looks at its result. With one way out, it follows every connection. With branches, it follows the connections of the chosen lane.

::: details
| The Block that ran | Connections that WAVE follows |
|---|---|
| A Block with one way out | All of them. |
| A control with branches | Those of the lane that the result names. |

WAVE always follows a connection that has no lane name, also when it starts from a control with branches.

::: design
**REQ-3.5.0.8, REQ-3.5.0.9**

After a node executes, the engine inspects the result:

- **Sequential** (or no hint): follow all outgoing edges unconditionally
- **Branching**: follow only edges whose `sourceHandle` matches `__branch`

Edges without `sourceHandle` are always followed regardless of branching.
:::

## Blocks that did not run

::: basics
A Try / Catch, a loop or a Switch can leave a lane out. One example is a catch path that did not run. The Blocks of that lane show as skipped on the canvas.

::: details
All Blocks of a lane show as skipped when a container leaves the lane out:

| Container or control | Lane that shows as skipped |
|---|---|
| If / Else, or an Assert with two lanes, in a lane of a container or in a Function | The branch that it did not take. |
| Switch | Each case that did not run, and the default if it did not run. |
| Try / Catch | A catch path or a finally path that did not run. |
| For Loop, For Each, While Loop | A body that ran zero times. |
| Wait Until | A retry lane that never ran, because the condition was true at the first check. |
| Remote Execution | A body that never started. |

A failure, a Break, a Continue or a Halt can also cut a lane short. Then the Blocks after that place show as skipped. When a skipped lane has a container in it, the Blocks in the lanes of that container show as skipped too.

These rules hold in a Test and in a Function, with two more points:

- **Branches that meet again**: The skipped part ends at the first Block that a lane that ran also reaches. That Block, and every Block of a lane that ran, keeps its real status.
- **The main flow of a Test**: When an If / Else or an Assert with two lanes is there, the branch that it did not take does not show as skipped. A Switch on the main flow does show its other cases and its default as skipped.

WAVE records this at the moment it is decided. So the canvas shows the same during the run, after a reload and in the run history.

::: design
**REQ-3.5.0.8, REQ-3.5.0.9**

**Lanes not run**: Whenever a container leaves a lane unrun - a branch an If/Else or a split Assert did not take inside a sub-flow (any slot of a container: a loop body, a Try/Catch path, a Parallel lane, a Switch/Case case, a Wait Until body, a Remote Execution body) or a Function body, a Switch/Case case or default it did not run, a catch or finally path that did not run, a loop body that ran zero times (For, For Each, While), a Wait Until retry lane that never ran because the condition held at the first check, a Remote Execution body that never started - and whenever a failure, a Break, a Continue or a Halt cuts off the rest of a lane, every block of that lane paints skipped on the canvas, the lanes of containers inside it included. One shared step decides this for every container kind, on the Test's own flow and in a Function body, and records it the moment it is decided, so the live canvas, a reload and the run history agree. Skipping stops where the lane reaches a block a lane that ran also reaches, so a rejoin block keeps the status of the path that ran, and a lane that ran keeps the real status of each block. On the Test's own flow an If/Else and a split Assert paint nothing on the branch they did not take; a Switch/Case there paints the cases and default it did not run skipped.
:::

## Lanes that the run took

::: basics
The canvas lights the connection of each lane that the run took. So you see which way the run went, also later in the run history.

::: details
WAVE records a lane on its Block at the moment the run enters it. These lanes count:

- The branch that an If / Else or an Assert with two lanes chose
- Each case or default that a Switch ran
- Each lane that a Parallel started
- A try, catch or finally path that ran
- The body of a loop, or the retry lane of a Wait Until, in a round that ran it
- The body of a Remote Execution
- The lane that the run takes through a disabled Block

The canvas, a reload and the run history show the same lit lanes.

A Block keeps only the lanes of its last pass. When it runs again or shows as skipped, the lanes of the pass before go away.

The light comes from this record and not from the Block that the lane leads to. Branches that meet again share that Block, so it cannot tell which branch the run took.

::: design
**REQ-3.5.0.8, REQ-3.5.0.9**

**Lanes taken**: Whenever the flow enters a lane of a Block - the branch an If/Else or a split Assert chose, each case or default a Switch/Case ran, each Parallel lane it started, a try, catch or finally path that ran, a loop body or a Wait Until retry lane on a round that ran it, a Remote Execution body, and the branch a disabled Block passes the flow through - the run records that lane on the Block the moment it enters it, in the same shared step, so the live canvas, a reload and the run history show the same lane wires. A Block keeps the lanes of its last pass: when it runs again, or paints skipped, the lanes of the pass before are dropped. The canvas lights a lane wire from this record, never from the Block the wire leads to, because branches that rejoin share that Block.
:::
