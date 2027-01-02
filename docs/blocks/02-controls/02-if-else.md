# If / Else

::: basics
If / Else picks one of several paths. Each path is a branch with [conditions](01-conditions.md), and the Test goes on in the first branch whose conditions are true.

Use it when the next Blocks depend on a result. For example, one branch handles a request that worked, and another branch handles an error.

::: details
If / Else is a control that chooses one branch of the flow. The other branches do not run. You can have as many branches as you need, and [conditions](01-conditions.md) decide which one runs.

The branch is then the main flow, and it does not come back to the If / Else. To run some Blocks and then go on from one place, use a [Switch](03-switch.md).

::: design
- **REQ-3.5.1.1** Conditional execution block (if/else)
- **REQ-3.5.1.5** Custom condition evaluation (expression-based)
- **REQ-3.5.1.6** Visual conditional branching (if/elseif/else)
:::

## Set up the branches

::: basics
The window shows one card for each branch. A new Block has an 'IF' card and an 'ELSE' card, and the 'ELSE' branch is for all that is left. Add an 'ELSE IF' card for each other path.

::: details
Each branch is a card in the Block's window. A new If / Else has an 'IF' card and an 'ELSE' card. There are three kinds:

| Card | How many | Place | Conditions |
|---|---|---|---|
| 'IF' | One | First | At least one |
| 'ELSE IF' | None or more | After 'IF' and before 'ELSE'. Use the arrows to change the order. | At least one |
| 'ELSE' | None or one | Last | None |

The buttons under the cards add an 'Else If' or an 'Else' branch. You cannot click 'Else' when the Block already has one. To delete a branch, click the trash icon on its card. The 'IF' card has no trash icon. WAVE refuses to save a Block that breaks these rules.

- **Name**: The name of a branch is the name of its lane on the Block. It is plain text and takes no expression. A lane with no name uses the kind of its branch: `if`, `else if` or `else`.
- **Conditions**: Build them from [rows](01-conditions.md) that compare a variable with a value or hold an expression. Join the rows with AND and OR, or put them in groups.
- **Open and close**: Click the arrow of a card to hide or show its conditions.

A condition can check a variable that is null. The page Null tells [what each operator then answers](../../guide/06-variables/09-null.md#conditions-and-loops).

::: design
**REQ-3.5.1.1, REQ-3.5.1.5, REQ-3.5.1.6**

**If/Else Configuration**: The configuration window renders a stacked collapsible section editor. Each branch appears as a card with a type badge (IF/ELSE IF/ELSE), expand/collapse toggle, user-defined label input, and for else-if branches, up/down reorder arrows. The label names the branch's handle; it is a plain text box with no {x} (FIELD-14). Each if/else-if branch body holds condition rows ([Conditions](01-conditions.md)): literal comparisons, expression rows, AND/OR combinators and groups. The else branch has no conditions. Buttons below the branch list add new else-if or else branches, with the else button disabled when one already exists. The if branch comes first, the else branch last, and every if and else-if branch carries at least one condition; the window and the save check refuse anything else. A condition row on a null value follows the check rule of REQ-3.1.3.25.

A new Block starts with an if and an else branch. Every branch but the if branch has a delete button.
:::

## Which branch runs

::: basics
WAVE checks the branches from top to bottom. When no conditions are true, the 'ELSE' branch runs. With no 'ELSE' branch, the flow ends there.

::: details
WAVE checks one branch after another, from top to bottom:

1. The first branch whose conditions pass runs. WAVE does not look at the branches after it.
2. When no branch passes, the 'ELSE' branch runs.
3. When no branch passes and there is no 'ELSE' branch, the flow stops at the If / Else. This is not a failure. In the body of a [loop](05-loops.md), the loop goes on with its next iteration.

To bring branches back together, connect the last Block of each one to the same next Block. You need no special Block for this.

::: design
- **REQ-3.5.0.8** Structure metadata for visual rendering
- **REQ-3.5.0.9** Branch definitions for container controls

- N-branch conditional with stable per-branch handle IDs (e.g., `branch_0`, `branch_1`, `branch_2`)
- Declares `allows_dynamic_branches: true` in structure hints - branch count determined by node configuration, not static metadata
- Evaluates conditions top-to-bottom, returns `__branch` matching the first passing branch's ID
- No-match with no else: returns `__branch: "__no_match__"` (sentinel that matches no edge, producing controlled halt)
- Branches converge naturally via multiple input edges on downstream nodes - no explicit merge node needed

A flow that stops because no branch matched does not fail the run. In a loop body, the loop goes on with its next iteration.
:::

## Lanes on the canvas

::: basics
The Block has one lane for each branch. Connect each lane to the first Block of its branch. After a run, the connection of the branch that ran is highlighted.

::: details
Each branch has a lane on the Block. Connect the lane to the first Block of its branch. Point at a lane to see its name in a tooltip. The Block gets wider when you add a branch. A lane keeps its connection when you rename its branch or change the order.

Before a run, all lanes have the same color. After a run, the connection of the branch that ran is highlighted, and the others are dimmed. This is also so when several branches lead to one Block.

::: design
**REQ-3.5.1.1, REQ-3.5.1.5, REQ-3.5.1.6**

**If/Else Block Rendering**: The If/Else block supports N output handles (one per branch). The block width expands dynamically as branches are added, maintaining comfortable spacing between handles. Each handle is labeled with the user-defined branch label, or falls back to the branch type ("if", "else if", "else"). Handle IDs are stable monotonic identifiers (e.g., `branch_0`, `branch_1`) that survive reordering and label changes. At design time, all handles render in neutral color. After execution, the taken branch handle is highlighted and untaken branches are dimmed. A lane wire of any control is highlighted only when the run took that lane from its Block, so where several branches join one Block the wires of the untaken branches stay dimmed.

The name of a lane shows in a tooltip.
:::

## Disable or skip an If / Else

::: basics
When you disable an If / Else, WAVE does not check its conditions. The Test goes on in the 'IF' branch.

::: details
When you disable an If / Else, or mark it with 'Skip' in its menu, WAVE does not check the conditions. The flow goes on in the 'IF' branch, whatever its conditions say, and the other branches are skipped.

While the run is paused at an If / Else, [the button 'Skip Block'](../../guide/09-run-and-debug/05-debug-a-test.md#skip-a-block) is off.

::: design
A disabled or skipped If / Else checks no conditions. The flow goes on in its first branch, and the other branches are skipped.
:::
