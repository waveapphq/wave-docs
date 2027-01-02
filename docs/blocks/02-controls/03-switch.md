# Switch

::: basics
Switch runs the Blocks of the case whose [conditions](01-conditions.md) are true, and then the Test goes on from one place. It can have many cases, and a default for when no case is true.

Use it when one value decides what to do. For example, one case handles the status 'new' and another case handles 'done'.

::: details
Switch is a control with several cases. Each case has its own [conditions](01-conditions.md) and its own Blocks. When the Blocks of a case are done, the flow comes back to the Switch and leaves it through the exit lane, `then`.

A Switch and an [If / Else](02-if-else.md) use the same conditions, but they lead the flow in different ways:

| | Switch | If / Else |
|---|---|---|
| After the Blocks of a case or a branch | The flow comes back and goes on at `then`. | The flow does not come back. The branch is now the main flow. |
| When nothing is true | The default runs, if there is one. Then the flow goes on at `then`. | The 'ELSE' branch runs. With no 'ELSE' branch, the flow stops. |
| How many can run | More than one case, when you turn ['Break'](#which-cases-run) off | One branch |

Switch has no outputs. The canvas and the run log show which cases ran. To pass a result on, set a variable in the case.

::: design
**REQ-3.5.1.20** Switch/Case multi-branch decisions

Switch/Case is the container form of multi-way branching: several condition-guarded cases, an optional catch-all, and a guaranteed continuation.
:::

## Set up the cases

::: basics
The window shows one card for each case. Give the case a name and add its conditions. Click 'Case' to add a case, or 'Default' to add the default.

::: details
Each case is a card with the badge 'CASE'. A new Switch has one case. An arrow opens and closes the card. The card has these parts:

| Part of a card | What it does |
|---|---|
| Name | Names the lane of the case. It is plain text and takes no expression. A lane with no name shows `case 1`, `case 2` and so on. |
| 'Break' | Decides what happens [after the case](#which-cases-run). It is on for a new case. |
| Up and down arrows | Change the order of the cases. |
| Trash icon | Deletes the case. You cannot delete the only case. |
| Conditions | Decide if the case runs. Each case needs at least one [condition](01-conditions.md). |

All cases are equal. You can rename and move each one, also the first.

The default is a card with the badge 'DEFAULT', and it is always last. You can name it and delete it. It has no conditions and no 'Break'. The card reads `Runs when no case matched, or when a case above falls through`. A case falls through when its 'Break' is off.

The buttons under the cards add a case or the default. You cannot click 'Default' when the Switch already has one. A Switch needs at least one case. WAVE refuses to save a Switch that breaks these rules.

'Break' is in the top line of the card, so you see it on a closed card too.

::: design
**REQ-3.5.1.20** Switch/Case multi-branch decisions

**Switch/Case Configuration**: The configuration window renders the same stacked collapsible branch-card editor as If/Else, sharing its card shell. Each case card carries a CASE badge, expand/collapse toggle, branch name input, a Break switch, up/down reorder arrows, and delete - every case is equal, so none of these are withheld from the first card. The branch name is a plain text box with no {x} (FIELD-14). The card body holds condition rows ([Conditions](01-conditions.md)). The Break switch sits in the card header so a collapsed card still reveals whether that case falls through; no further annotation marks fall-through. An optional DEFAULT card sits last with a neutral badge, no conditions, no Break switch, and a body line stating it runs when no case matched or when a case above falls through. Buttons below the list add a case or the default, with the default button disabled when one already exists. A Switch holds at least one case, every case carries at least one condition, and the default sits last; the window and the save check refuse anything else.

A new Switch starts with one case, and the delete button of the only case is disabled. The lane of a case with no name shows `case` and its number.

The default has a name field and a delete button too, and its lane shows `default` when it has no name.
:::

## Which cases run

::: basics
WAVE checks the cases from top to bottom. When a case is true, its Blocks run. When no case is true, the default runs.

Each card has the switch 'Break', which is on at first. With it on, the Switch ends after that case. With it off, WAVE checks the next cases too, so more than one can run.

::: details
WAVE checks the cases from top to bottom, each with its own conditions. When a case is true, its Blocks run. Then the switch 'Break' on its card decides what comes next:

- **'Break' on**: The Switch ends, and the flow goes on at `then`. This is how a new case is set.
- **'Break' off**: WAVE goes on to the next case and checks it. The next case runs only when its own conditions are true.

WAVE checks a case only when it gets there. So a case sees what the Blocks of an earlier case changed.

The default has no conditions. It runs when no case was true. It also runs when WAVE reaches it after a case with 'Break' off. After the default, the Switch ends.

When a Block in a case or in the default fails, the Switch fails. The cases after it do not run, and the flow does not go on at `then`.

The flow goes on at `then` also when nothing ran at all. The Blocks of a case can include other controls.

A case can check for null with 'is null' and 'not null'. When a variable is null, the default runs, unless a case above it is [true for null](../../guide/06-variables/09-null.md#conditions-and-loops).

::: details design
```mermaid
flowchart TD
  accTitle: Which cases of a Switch run
  A([The run reaches the Switch]) --> B{Is there a next case?}
  B -->|yes| C{Are its conditions true?}
  C -->|no| B
  C -->|yes| D[Its Blocks run]
  D --> E{Is Break on?}
  E -->|no| B
  E -->|yes| G([The flow goes on at then])
  B -->|no| F[The default runs, if there is one]
  F --> G
```

::: design
**REQ-3.5.1.20**

- **Case branches** carry conditions evaluated by the same assertion evaluator If/Else uses, in author order, with stable per-case handle IDs. No case is structurally privileged - all are renameable, reorderable and removable, and reordering never re-points a wired edge because identity is the handle ID, not the position.
- **Null values** follow the check rule of REQ-3.1.3.25: each case's condition rows offer is null and not null like any condition, and a null goes to Default unless a case above catches it first, as a case using is null, not equals, does not contain, does not have key, is empty or length equals 0 does.
- **Break semantics** govern what happens after a matching case's sub-flow returns. Break set ends the Switch. Break cleared resumes evaluation at the next branch, which decides on its own condition, so several cases can run in one pass but none runs on another's condition.
- **Default** is optional, sits last and is the final stop of the branch walk: it runs when no case matched, and equally when a case above it falls through, because it carries no condition to refuse with. Having run, it ends the Switch - there is nothing after it to fall into.
- **`then` egress** is always present. Whether one case ran, several ran, the default ran, or nothing matched, execution continues through `then`. A Switch therefore never produces a controlled halt, which is what distinguishes it from If/Else.
- **Sub-flow execution** reuses the scoped-path machinery the container controls already share: each case's chain is traced and executed as a dead-end path that returns to the control, with arbitrary nesting of further controls inside it.
- **No outputs.** Which cases ran is observable through canvas paint and the run log; the control writes no value.

The conditions of a case are checked when the run reaches it, so they see what the Blocks of an earlier case changed.

When a Block of a case or of the default fails, the Switch fails, no later case runs, and `then` does not run.
:::

## Lanes on the canvas

::: basics
The Block has one lane for each case, one for the default, and the exit lane `then`. Connect the rest of the Test to `then`.

::: details
The lanes are in this order:

| Lane | Color | What to connect |
|---|---|---|
| One for each case | Orange | The first Block of the case |
| One for the default, when you added it. With no name, it shows `default`. | Light gray | The first Block of the default |
| `then`, always there | Gray, as the exit lane of other controls | The Block that comes after the Switch |

Point at a lane to see its name in a tooltip. The Block gets wider with each lane. A lane keeps its connection when you rename its case or change the order.

After a run, the connection of each lane that ran is highlighted, and the others are dimmed. More than one case can be highlighted. The Blocks of a case or a default that did not run show as skipped. A Block where several paths meet keeps the status of the path that ran.

::: design
**REQ-3.5.1.20**

**Switch/Case Block Rendering**: The Switch block renders one output handle per case, an optional `default` handle, and an always-present `then` handle, in that order. Block width expands by one handle slot per lane, reusing the branching-block width rule. Handle IDs are stable identifiers that survive reordering and renaming. Lane color encodes role: case lanes take the conditional category color, `default` a muted neutral, and `then` the same neutral the other container controls use for their egress, so branch, fallback and exit are distinguishable at rest. Handles carry no rendered text; the branch name is the handle's accessible name and surfaces in a hover tooltip, matching If/Else and Try/Catch. After execution, every lane that ran is highlighted and the untaken lanes are dimmed - unlike If/Else, more than one case lane can be highlighted in a single run.
:::

## Disable or skip a Switch

::: basics
When you disable a Switch, none of its cases run, and the Test goes on at `then`.

::: details
When you disable a Switch, WAVE skips every case and the default, and the flow goes on at `then`. The same happens when you [skip a Switch](../../guide/09-run-and-debug/05-debug-a-test.md#skip-a-block) while the run is paused at it.

While the run is paused at an If / Else, 'Skip Block' is off. The page If / Else tells [what a disabled or skipped one does](02-if-else.md#disable-or-skip-an-if--else).

::: design
**REQ-3.5.1.20**

Disabled or skipped Switch nodes follow the container rule: every case and the default cascade to `skipped` and the flow resumes at `then`. Because that single fall-through path exists, a Switch paused at a breakpoint supports Skip, unlike the diverging controls, which must be stepped into.
:::

::: design
## Design decisions

| ID | Decision |
|----|----------|
| SWITCH-1 | Switch is a container control, not a diverging one: N case lanes, an optional `default` lane, and an always-present `then` lane. A case's sub-flow runs and returns to the Switch; execution leaves only through `then`, so a Switch never dead-ends the flow. This is the difference from If/Else (CANVAS branch model), whose branches become the main flow and which halts when nothing matches. |
| SWITCH-2 | Cases carry conditions built with the same condition rows (FIELD-15) If/Else uses, evaluated top to bottom. There is no first-branch special case: every case is equal, so all of them can be renamed, reordered and deleted. |
| SWITCH-3 | Each case carries a Break switch. Break on ends the Switch after that case runs. Break off continues to the next branch, which decides on its own condition, so a case never runs on another case's condition. A newly added case defaults to Break on, making an untouched Switch behave like If/Else. |
| SWITCH-4 | `default` is optional and sits last. It runs when no case matched, and equally when a case above it falls through - carrying no condition, it has nothing to refuse with. Nothing follows it, so it ends the Switch and needs no Break switch. |
| SWITCH-5 | Lane colors encode role: case lanes take the conditional category orange, `default` takes a muted neutral, `then` takes the same neutral the other container controls use for their exit (Try/Catch, For Loop). The reader can tell branch from fallback from exit without hovering. |
| SWITCH-6 | Lanes render no text labels; the branch name is the handle's accessible name and appears in a hover tooltip. Lane tooltips use a shorter delay than the rest of the app, because wiring is a rapid scan across several lanes. This matches If/Else and Try/Catch rather than introducing a labeling idiom on one control. |
| SWITCH-7 | Block width grows by one handle slot per case, plus one for `default` when present and one for `then`, reusing the existing branching-block width rule. |
| SWITCH-8 | The config sheet renders stacked case cards: chevron, CASE badge, branch name field, Break switch, reorder arrows, delete. The Break switch sits in the header so a collapsed card still shows whether that case falls through. The DEFAULT card uses the neutral badge and reads "Runs when no case matched, or when a case above falls through". |
| SWITCH-9 | Fall-through has no extra annotation in the card. The Break switch state is the single signal, keeping the editor visually identical to If/Else apart from that one control. |
| SWITCH-10 | Add buttons below the list are "+ Case" and "+ Default", with "+ Default" disabled once a default exists - the same affordance and disabled rule If/Else uses for "+ Else". |
| SWITCH-11 | A disabled Switch skips every case and continues through `then`, identical to a disabled Try/Catch or For Loop. Because a single fall-through path past the sub-graph exists, Skip-while-paused works on a Switch. |
| SWITCH-12 | Switch produces no output value. Which case ran is visible on the canvas paint and in the run log, and a case's own steps set whatever a later step needs - the same contract as If/Else. |
| SWITCH-13 | Inside any sub-flow (a container slot or a Function body), the cases and default a Switch did not run paint skipped, the same as the branches an If/Else or a split Assert did not take there; a rejoin block keeps the status of the path that ran |
:::
