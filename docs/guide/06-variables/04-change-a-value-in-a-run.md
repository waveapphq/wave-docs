# Change a value during a run

::: basics
You can give a [variable](index.md) a new value while a run is paused. The run goes on with your value, and the saved Test does not change. Use it to try another value without a new run from the start.

::: details
While a run is paused or stopped, you can change the value that a [variable](index.md) has now. A paused run goes on with the new value when you click 'Continue' or step through it. A partial run after a stop uses it too. The saved definition of the variable stays as it is. This way you can try another value without a new run from the start.

WAVE calls this value 'Current'. The saved definition is the 'Initial' value, or the 'Default' of an input. To change that one, see [Add and edit a variable](02-add-and-edit-a-variable.md).

You can use it together with ['Repeat Step'](../09-run-and-debug/05-debug-a-test.md#repeat-the-paused-block), which runs the paused Block again with the values that the variables have now.

::: design
**REQ-3.2.1.6** Runtime variable override during pause

While a Workbench debug session is paused or stopped - any state other than actively running - the Variable Manager lets the engineer change a variable's current runtime value so the change takes effect on the continued or re-run execution. This is the debugging complement to Repeat Step (REQ-3.2.1.4): where Repeat Step re-runs a block against the live variable state, a runtime override edits that live state directly, after which Continue, Step, or a partial re-run proceeds with the new value.
:::

## Change the value

::: basics
Only [a debug run](../09-run-and-debug/05-debug-a-test.md) can pause, for example at a breakpoint. While it waits, go to the Variable Manager, click the pencil icon on the row of the variable, pick 'Current' and save the new value. Then let the run go on.

::: details
You can change a value before the first run, while a run is paused, and after it stopped. While Blocks run, the pencil is off and its tooltip tells why. Only a run that you start with 'Debug' can pause. A [breakpoint](../09-run-and-debug/05-debug-a-test.md#set-breakpoints) gives you a moment when it stands still.

1. Wait until the debug run pauses, or until the run ends.
2. In the [Variable Manager](01-variable-manager.md), click the pencil icon on the row of the variable.
3. Next to the label 'Value', set the switch to 'Current'.
4. Change the value and click 'Save'.
5. Click 'Continue', step through the run, or run part of the Test again.

The switch tells which value you change. 'Initial' is indigo, and so is the 'Default' of an input. 'Current' is amber. The mode menu of the [inspect window](03-inspect-a-variable.md) uses the same colors.

What you can change depends on the kind of the variable:

- **A plain value**: You give a new value of the same type.
- **An expression or a template**: You change the source, never the result. WAVE works out the new source when the run next uses the variable. Until then, the Variable Manager shows no result.

A value for an input, an output or a variable of a Function counts inside that Function.

::: design
**REQ-3.2.1.6**

**Where it applies**: The override acts on the session's live variable space - the same realized values the Variable Manager displays and the engine reads. It is reached from the variable's window, opened from the row pencil, with the value switch on Current (VMGR-108); a Current value of a Function's own input, output or local lands in that Function's scope. It is offered only while the engine is not actively executing (paused, stopped, or before the first run); while a run is actively in flight the affordance is disabled, because a value in motion has no stable point for an override to land. A breakpoint provides that stable point.

**What changes**: A literal variable takes a new typed value. An expression variable's source is changed and re-armed, so it re-evaluates the next time the run references it; the variable never stops being an expression. Until a run evaluates the new source, the Variable Manager shows no result for the variable: the result of the source it replaced is dropped. The current-value edit never alters the saved definition - editing the definition (the Initial value) is the separate, persisted change.
:::

## Set a value before a run

::: basics
You can also set a 'Current' value before the first run. The next run starts with it, so you can run one Block alone with a value of your choice. After a run, 'Reset' takes the value away, unless you clear 'Variable Values' in its window.

::: details
Before any run, a 'Current' value waits for the next run. That run starts from it, also when you [run one Block or part of the Test](../09-run-and-debug/06-run-one-block.md). The saved definition does not change.

The row in the Variable Manager shows the waiting value, or the source for an expression or a template. For a plain value, click the eye icon on the row to see the saved definition.

After a run, click 'Reset' and keep 'Variable Values' ticked to go back to the saved definition. An input keeps its waiting value after a 'Reset' while its Function is open on the canvas. When you [opened the Function on its own](../08-functions/02-use-a-function.md#open-a-function-from-the-library), tick 'Input Values' in the window to clear it.

::: design
**REQ-3.2.1.6**

**Pre-run staging**: Before any run exists, the same Current edit in the window stages a transient value that the next run - including a single-block or partial run - starts from, without modifying the saved definition, so an engineer can seed a value for an isolated block run. The variable's row in the Variable Manager shows the staged value - for an expression or a template, the staged source - because that is what the next run uses. For a staged value, the row's definition view still shows the saved definition. A value staged for a Function's own input, output or local is kept in that Function's scope.

A Reset keeps the staged value of an input while the Function of that input is open on the canvas. For a Function opened on its own, it drops that value when Input Values is ticked in the Reset window.
:::

## How long the value lasts

::: basics
A value that you set in a paused run stays when you stop the run, and when you run only a part of the Test after that. A run of the whole Test starts from the saved values again.

::: details
A 'Current' value that you set while a run is paused or stopped lasts as long as any other value of the run:

| What you do | What happens to the value |
|---|---|
| Stop the run | It stays. |
| [Run one Block, or run from a Block on](../09-run-and-debug/06-run-one-block.md#the-values-that-the-run-starts-with) | It stays, and the run uses it. |
| Run the whole Test | It is gone. Every variable starts from its definition. |
| Click 'Reset', with 'Variable Values' ticked in its [window](../09-run-and-debug/01-run-a-test.md#buttons-during-and-after-a-run) | It is gone. |
| Click 'Reset', with 'Variable Values' not ticked | It stays, and the next run starts with it. |

'Variable Values' is ticked when the window of 'Reset' opens.

A value that you set [before the first run](#set-a-value-before-a-run) is different, because it waits for a run.

The new source of an expression or a template lasts as long as a value does, also when no run has used it yet.

Expressions and templates can read the variable that you change:

- The next run of one Block or part of the Test works them out again.
- In a paused run, the results that the run already has stay the same until it ends.

::: design
**REQ-3.2.1.6**

**Lifetime**: An override behaves like any other runtime value. It persists across a Stop and across subsequent partial executions (run-from-here, single-block) that inherit the session's variable state. A full run discards it by re-seeding every variable from its definition. Reset clears it while Variable Values is ticked in its window (REQ-5.2.1.23). An expression or template source set by a current-value edit is carried the same way, whether or not a run has evaluated it yet: it stays the variable's source for the ad-hoc runs that follow, and its result is evaluated again when a variable it reads is edited. A current-value edit of a variable makes the next ad-hoc run evaluate again every computed variable that reads it; in a paused run, the results that run already holds stay as they are until it ends.

Variable Values is ticked when the Reset window opens. When it is not ticked, the next run starts with the values that the Reset kept.
:::

## Variables that are new to the run

::: details
A run keeps the variables that it started with. A 'Current' value waits for the next run in these cases:

- You added the variable after the run started.
- You changed the type or the kind of the variable after the run started.
- You renamed a variable, and another one now has its old name. WAVE treats that one as new.

When you undo or redo a change of a variable, its waiting value follows. It stays with a variable that gets another name. It goes when the variable is removed or gets another type or kind.

You can also set a value in a Function that the run has not started yet. WAVE holds the value, and the Function takes it when it starts in this run. A later run of one Block or part of the Test carries the value too, as long as the Function has not started.

An input is different, because it takes the value that its Function Block gives. A value that you set for the input counts only when [the Function runs on its own](../08-functions/01-inputs-and-outputs.md#make-an-input-required).

WAVE checks a waiting value against the name and the type of the variable, as it does for a change in a paused run.

::: design
**REQ-3.2.1.6**

**Values the live run does not hold yet**: A Current value of a variable added after the run started, or of another type or kind than the live run declared, is staged for the next run, as before a run, because the live run keeps its own declarations (VMGR-19); a variable that took the name of one renamed since the run started is such a new variable. An undo or redo of a definition carries its staged Current value along: a rename moves it, and a removal, a retype or another kind drops it. A Current value of a Function the live run has not started yet is held for that Function and taken when it starts in this run, also when an earlier run left a scope for it; an ad-hoc run started from the session carries it while the Function still has not started. An input keeps the value its Function Block gives (REQ-3.1.2.10), so a held input value counts for a run of that Function on its own. Both are checked against the variable's declaration, name and type, as a live edit is.
:::

## After a page reload

::: basics
When you load the page again, the values of the run and your changes come back. This works after the run has ended too.

::: details
WAVE keeps the values of the run and your 'Current' values on its side, not in your browser. A reload of the Workbench brings them back while the run goes on or is paused, and after it has ended. This includes the values inside Functions. Secret values stay masked, and your browser stores no copy of them.

With its eye on, a row shows this after a reload:

| Variable | What the row shows |
|---|---|
| A run, a Block or you gave it a value | That value |
| You changed the source of an expression, and no run has used it yet | `<not evaluated yet>` |
| You changed the source of a template, and no run has used it yet | The source of the template |
| An expression that has no result | `<not evaluated yet>` |
| Any other variable | Its definition |

The eye also works after the run has ended, for a variable that got a value. With its eye off, the row shows the definition. In the variable's window, 'Current' shows the value or the source that you set.

When there was no run, or after a 'Reset', a reload shows the definitions.

::: design
**REQ-3.2.1.6**

**After a page reload**: The live values and the Current edits belong to the session, so a reload of the Workbench page brings them back for every session the backend still holds: running, paused, passed, failed, stopped and skipped, within the hour a terminal session is kept. Session recovery reads each variable scope the session holds, the Test's and every Function instance's, with values masked as on any read, and the Variable Manager and the variable window show what they showed before the reload:

| Place | After a reload |
|-------|----------------|
| Row, eye on Current | A variable the session gave a value, by a run, a Block or a Current edit, shows the session's value, and its eye stays enabled after the run ended. A Current literal edit shows its value. A Current expression edit not yet evaluated shows `<not evaluated yet>`, and a Current template edit not yet evaluated shows its template source, as each does before a reload. An expression variable the session gave no value shows `<not evaluated yet>`, and any other variable the session gave no value shows its definition |
| Row, eye on Definition | The definition |
| Variable window, Current tab | The session's edit: Kind Literal with its value, or Kind Expression or Kind Template with its source |

A reload after the session expired, or with no session, shows the definitions. Nothing is kept in the browser and no event is replayed: the session's own values are the only source, so the view after a reload matches what the next run uses, and no copy of a secret value is stored in the browser.
:::

## Start a run with unsaved changes

::: basics
When you start or continue a run while the window of a variable has unsaved changes, WAVE asks you what to do with them first.

::: details
WAVE holds the run and asks when the window of a variable has changes that you did not save:

| Button | What it does |
|---|---|
| 'Cancel' | The run does not start or go on. |
| 'Drop Changes' | WAVE drops the changes, and the run goes on. |
| 'Save Changes' | WAVE saves the changes, and the run goes on with them. |

A window that adds a new variable never holds a run.

::: design
**REQ-3.2.1.6**

**In-flight resumption**: If a run is resumed or started while a variable's window holds unsaved changes, the engineer is prompted before the run proceeds, with the choice to cancel, drop the pending edit, or apply it first.
:::

::: design
## Design decisions

| ID | Decision |
|----|----------|
| VMGR-61 | Editing happens in the variable's window (VMGR-106), for BOTH the Initial value (the definition) and the Current value (the live value), whenever the test is NOT actively running - before a run, paused, or stopped. The pencil that opens the window is disabled only while the engine is actively executing (status `running`), visually disabled with a tooltip (VMGR-107). The watcher has no Edit. |
| VMGR-62 | The Mode control is a prominent, color-coded pill carrying its text label: indigo `Initial` (the saved definition; an input's `Default`), amber `Current` (the live, transient value), neutral `Compare`. In the watcher the pill carries a chevron and is the mode dropdown. In the variable's window the same pill, offering only Initial (inputs: Default) and Current, is the value switch on the Value label line (VMGR-108): it picks which value the window edits, and its color is the signal of which value Save changes. |
| VMGR-63 | A Current edit in the variable's window edits the same representation as an Initial edit: a literal variable takes a new typed value; an expression variable's source/formula is edited (the cyan ExpressionField), never its evaluated value, so the variable never changes nature. The override is transient: it survives Stop and partial re-runs, is discarded by a full run (which re-seeds from definitions), and is cleared on Reset while Variable Values is ticked in its window. With a live session (paused/stopped) the override mutates the runtime value (an expression is re-armed and re-evaluated on next reference); while idle it stages a pre-run override applied to the next run without touching the saved definition. A Current value of a Function's own input, output or local lands in that Function's scope (VMGR-108). |
| VMGR-64 | If a run or resume is triggered while a variable's Edit window has unsaved changes, a blocking warning modal offers Cancel / Drop Changes / Save Changes before the run proceeds (reusing the existing unsaved-changes three-way dialog). An Add window never holds a run. |
:::
