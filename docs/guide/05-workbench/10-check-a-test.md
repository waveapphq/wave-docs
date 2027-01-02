# Checks before a run

::: basics
WAVE checks a Test when you open, save, run or debug it. A red triangle marks each Block that is not ready. If a problem stops you, a window lists what to fix.

::: details
WAVE looks for problems in a Test before it saves, runs or debugs it, and also when you open it. It checks a Function before you publish it, and before you run or debug it on its own. You see the results in two places:

- A red triangle on the canvas marks each Block that you must complete.
- A window lists the problems when they stop what you want to do.

WAVE never shows the problems that it found as a notice in the corner.

::: design
The validation surface presents structural and configuration issues consistently across every interaction that triggers validation. It has two parts: a persistent per-element alert cue on the canvas, and a single unified validation modal shown when an action is blocked by validation. Toasts are reserved for transient errors and never used for validation findings.
:::

## What WAVE checks

::: basics
WAVE looks for settings that you did not fill, and for values that do not fit. It also looks for damage in the Test that you cannot see on the canvas.

::: details
There are three kinds of problems:

| Problem | Examples | What you see on the canvas | Who fixes it |
|---|---|---|---|
| WAVE cannot open the Test | The flow is missing, or it goes in a circle. | Nothing, because the Test does not open. | WAVE cannot repair it. |
| Hidden damage | A connection that leads nowhere, or a Block with no position. | No sign. The canvas looks normal. | WAVE, when you save or click 'Fix All'. |
| A Block that is not complete | A required setting is empty. | A red triangle on the Block. | You. |

WAVE counts a Block as not complete in these cases:

- A required setting is missing or empty.
- A branch, a case or a lane breaks a rule of its Block. Examples are an If branch with no condition and a Parallel with one branch.
- An output goes into a variable of the wrong type.

A variable that does not exist is a special case. A Block whose expression reads it shows a red triangle. A save of the Test never creates the variable. You add it, or you click 'Fix All'. The 'Save' of a [Block's window](05-block-window.md) is different: it creates a new variable that you name under 'Assign to'.

::: design
Three classes drive every routing decision:

| Class | Definition | Examples | User visibility on canvas | Auto-fix behavior |
|-------|-----------|----------|---------------------------|-------------------|
| Fatal | Test cannot be parsed or loaded. | Missing workflow, invalid node array, cycle detected | None - test cannot open | Not auto-fixable |
| Invisible (structural) | The workflow graph or its references are malformed in ways the user cannot detect by inspection. | Missing node IDs, missing positions, dangling edges, undeclared variable bindings, cross-scope edges, namespace-targeting setters | Hidden - the canvas would render normally despite the issue | Auto-fixed by the backend write-path pipeline and by the fix endpoint; an undeclared variable is only fixed by the fix endpoint or the user's Fix All |
| Visible (incomplete) | An element is on the canvas but a required parameter is unfilled, a control's branches, cases or lanes break its structure rules, or an output binding points at a wrong-type variable. | Required parameter missing, required parameter empty, an if branch with no condition, a Parallel with one branch, output binding type mismatch | Visible via the alert icon on the affected block | Not auto-fixable by the backend - the user must address them; an output binding type mismatch in a stored test is repaired on the canvas when the test opens ([Open a Test with problems](#open-a-test-with-problems)) |

A Block whose expression reads a variable that does not exist shows the alert badge too.

The Save of a Block's configuration modal does declare a new variable that the user names in an output row.
:::

## The red triangle on a Block

::: basics
A red triangle on a Block means that something in its settings is missing or wrong. Point at the triangle to read what it is.

::: details
The triangle is the first sign on the left in the status bar of the Block. Point at it, and a tooltip names the settings to fix. It shows as soon as you add a Block with required settings, and it goes away as soon as they are right. The sign for the state of a run can show next to it.

A ring around the triangle grows and fades when WAVE wants you to look there. You see it after you close the window that stopped a save, a run or a debug run. You also see it after you follow the link of a Block from a stopped publish. The ring stops when you change the Block and save its window, or when you save the Test. If you try again and the window opens again, the ring then marks the Blocks of the new list.

If your system asks for less motion, the ring stays still.

::: design
Every block whose configuration is currently incomplete (any visible-class issue) carries a small alert badge as the left-most entry in its persistent status bar ([Blocks on the canvas](04-blocks-on-the-canvas.md)). The badge is the canonical "warning triangle" from the icon set, sized to fit the 32-pixel bar, rendered in destructive (error) red. Hover surfaces a tooltip naming the offending parameter(s). The cue is reactive: it appears as soon as the user adds an element with mandatory parameters and clears as soon as those parameters become valid.

The alert badge has two states. In its static state, no animation is applied; the badge simply marks the block. In its pulse state, an outline ring around the badge expands and fades repeatedly, drawing attention. Pulse is transient: it activates only after the user attempts an action (Save, Run, or Debug) that the unified modal blocks and the user closes the modal, or after the user follows a row's Block link in a modal that blocked a publish. Pulse clears when the user begins editing the affected block, when the test saves successfully, or when a fresh attempt re-opens the modal.

The alert never sits outside the status bar, never replaces the run-state badge (the two coexist, alert first), and never animates the block's outer border.
:::

## When a save or a run is stopped

::: basics
If you click 'Save', 'Run' or 'Debug' while something is wrong, a window opens and lists each problem with its Block. Close the window, fix the Blocks and try again.

At the first save of a Test with no name, you see only how many problems there are. Click 'Cancel' and look for the red triangles.

::: details
The title of the window tells what WAVE stopped:

| You click | Title of the window | Buttons |
|---|---|---|
| 'Save' | 'Cannot Save Test' | 'Close', and 'Fix All' when a variable does not exist |
| 'Run' | 'Cannot Run Test' | 'Close', and 'Fix All' when a variable does not exist |
| 'Debug' | 'Cannot Debug Test' | 'Close', and 'Fix All' when a variable does not exist |
| 'Publish' | 'Cannot Publish Function' | 'Close' |

When you run or debug a [Function that you opened on its own](../08-functions/02-use-a-function.md#open-a-function-from-the-library), the title is 'Cannot Run Function' or 'Cannot Debug Function'.

Each row names the Block and tells what is wrong. For a Block inside a Function, the row shows the whole way to it, such as `Login / Check user / Get token - <message>`. The Functions on the way get no row of their own. A Function whose version is missing has a row like any other problem, and so does a variable that does not exist inside a Function.

- Click the name of the Block to go to it.
- Click the name of a Function on the way to open that Function on the canvas.

Both close the window. The `Esc` key and a click beside the window do not.

- **Save**: WAVE repairs hidden damage without a message. It refuses the save when a Block is not complete or a variable does not exist. The first save of a Test with no name shows no list. The window 'New Test' stays open and tells only how many problems there are, such as `Test has 2 validation error(s)`. Click 'Cancel' and look for the red triangles.
- **Run and Debug**: WAVE checks what is on the canvas now, with your unsaved changes.
- **Warnings**: A warning stops nothing and never shows in this window. It stays on its Block. For a Function with an input that it does not use, or an output that it does not write, the run log shows the warning too.

::: design
The Save flow runs through the backend's unified write-path pipeline. The backend repairs invisible-class issues silently, except an undeclared variable: it never re-creates one on its own and refuses the save, naming the inferred type in the fix action. It also rejects the request when visible-class or fatal issues remain. On rejection (422), the frontend opens the unified modal in save mode.

The first save of a new test shows no modal: the New Test dialog stays open and shows one line at its bottom with the number of errors, such as `Test has 2 validation error(s)`.

Run and Debug call the validate endpoint with `context=run` ahead of execution; when the canvas has unsaved edits they send the workflow and variables the run will execute, so the check sees the same body the run start checks. Any error that would block the run surfaces in the unified modal in run or debug mode.

When validation needs to surface findings to the user, a single non-dismissible modal appears (no ESC, no backdrop dismiss). The modal's body is the same regardless of trigger: an issue table listing each error that blocks the action with the affected element label, a short description, and (where applicable) a fix action description. A warning never appears in the modal; it stays on its block and, for a Function's unused input or unwritten output, in the run log. Only the title and the action buttons differ by trigger:

| Trigger | Title | Buttons |
|---------|-------|---------|
| Save attempt blocked | Cannot Save Test | Close, and Fix All when an issue is an undeclared variable |
| Run attempt blocked | Cannot Run Test | Close, and Fix All when an issue is an undeclared variable |
| Debug attempt blocked | Cannot Debug Test | Close, and Fix All when an issue is an undeclared variable |
| Run or Debug of a Function opened on its own blocked | Cannot Run Function, Cannot Debug Function | Close |
| Load with fatal error | Cannot Load Test | Close (navigates to the tests list), Delete Test |
| Load with invisible (auto-fixable) errors | Test Issues Found | Close (keeps the test open), Fix All |
| Publish attempt blocked | Cannot Publish Function | Close |

The unified modal uses the standard non-dismissible AlertDialog primitive. Maximum widths are 640 pixels for the load-non-fatal, save, run, debug, and publish variants, and 480 pixels for the load-fatal variant. The issue table shows the error code, message, block context, and (load-non-fatal only) the fix action description. Reduced-motion users see the alert icon in its static form even after Save, Run, or Debug close, or after a publish row's Block link - the pulse animation falls back to a steady ring under `prefers-reduced-motion: reduce`.
:::

## Fix the problems

::: basics
Click 'Close' to go back to the canvas, where the red triangles show which Blocks to fix. If you see 'Fix All', WAVE can add the missing variables for you.

::: details
'Close' takes you back to the canvas. The [ring](#the-red-triangle-on-a-block) shows on the triangle of each Block of the list.

'Fix All' adds each variable that does not exist. WAVE picks the type from the place that uses the variable, and the variable starts as [null](../06-variables/09-null.md). Your other unsaved changes stay. Then click 'Save', 'Run' or 'Debug' again.

When WAVE refuses to publish a Function, the window has one row for each error in a Block. It is the same for the first publish of a Local Function, for a draft that you edit, and in the library. The two ways out of the window differ:

- **The name of a Block**: Click it to go to the Block. The publish window closes too, and the ring shows on each Block of the list.
- **'Close'**: You go back to the publish window. All that you typed is still there, so you can try again at once.

Some messages are about a loop or about a Function:

| Message | Where it shows | What is wrong |
|---|---|---|
| `This Block is not inside a loop.` | In the window of the Block, under 'Target Loop' | A [Break or a Continue](../../blocks/02-controls/05-loops.md#break-and-continue) is in no loop. |
| `This Block is not inside the chosen loop.` | In the window of the Block, under 'Target Loop' | The loop that a Break or a Continue names is not around it. |
| `A Block inside this Function has issues.` | At the red triangle of the Function Block | A Block in the Function is not ready. |
| `This Function is no longer in the library.` | In the list of problems, beside the name of the Block | The Block uses a Function that was deleted. |

The view of a deleted Function is read-only: you cannot move, add or run anything in it.

Some publish errors belong to no Block, such as a name that is taken, a circular use, a version rule or an empty changelog. For a first publish, they show as one line in the publish window. For a new version, they show as one line in the window 'Publish a new version?'. See [Publish a Function](../08-functions/04-publish-and-versions.md).

::: design
Closing the modal after a Save, Run, or Debug attempt leaves the user on the canvas and activates the pulse state on every block referenced in the modal's issue list. Closing the modal after a fatal Load attempt navigates the user back to the tests list, because the test cannot be safely worked with while structural issues remain; closing it after a non-fatal Load keeps the test open. A Publish attempt is blocked when the server refuses the Function because Blocks inside it are set up wrong; the modal lists one row per error with the Block and its message, under the line "<n> validation error(s) must be resolved before publishing.", on all three publish paths: the first publish of a Local Function, the publish of an edit-mode draft, and the publish from the library View. The modal opens over the dialog whose Publish was refused (the first-publish dialog, the "Publish a new version?" confirmation over the edit-mode publish dialog, or the library View's publish dialog), and that dialog stays open behind it with everything typed into it. Close returns to that dialog and makes no Block pulse, so the user can retry at once. Each row names its Block as a link: following it closes the modal and every publish dialog, selects the Block on the canvas that shows it (the Test canvas, the edit-mode canvas, or the View's drilled canvas), and the listed Blocks pulse, as after a blocked Save. A refusal that carries one message and no Block (a name already taken, a circular use, a version rule, a blank Changelog) opens no modal and stays a one-line error in the publish dialog. Fix All on the Save, Run or Debug modal declares each undeclared variable on the canvas with the type the backend inferred, holding null, keeps every other unsaved edit and dismisses the modal; the user then repeats the action. Fix All on the Load modal calls the fix endpoint, replaces the canvas with the cleaned workflow, and dismisses the modal; if visible warnings remain after the fix, the alert icons render statically on those blocks (no pulse). While the list holds an edge identifier that two edges share, the Load modal offers no Fix All and names no fix on any row, because the fix endpoint refuses such a test and repairs nothing. If the fix endpoint refuses the test, the modal stays open and lists the findings the refusal names. If the test is no longer on the server, the modal closes and the No Longer Available dialog a Save raises takes its place, since retrying cannot help.

**REQ-5.2.1.22** Issue Texts for Loops and Functions

An issue names what is wrong in one short sentence that stands beside the Block's name. The loop texts stand in the Block's own window, under Target Loop. The text of a Function with a faulty body stands in the alert on the Function Block. The text of a deleted Function stands in the modal's rows, and it is the only one of the five that is also in the answers an assistant reads.

| Problem | Text |
|---------|------|
| A Break or Continue with no loop chosen | `Choose the loop this Block acts on.` |
| A Break or Continue placed in no loop | `This Block is not inside a loop.` |
| A Break or Continue whose chosen loop does not hold it | `This Block is not inside the chosen loop.` |
| A Function whose body holds a Block with an issue | `A Block inside this Function has issues.` |
| A Block that uses a Function deleted from the library | `This Function is no longer in the library.` |

The row of a deleted Function never shows an internal ID; the Block's name in the same row says which Function Block it is. The view of a Function that was deleted from the library is read-only as a whole (VIEW-5): nothing can be dragged, added or run in it.

For a new version, a publish error that names no Block shows as one line in the "Publish a new version?" confirmation.
:::

## Open a Test with problems

::: basics
WAVE checks a Test when you open it. If it finds damage that it can repair, it offers 'Fix All'. If the Test cannot open, you go back to the Tests list or delete the Test.

::: details
| What WAVE finds | What you see |
|---|---|
| Nothing | The Test opens with no signs. |
| Only Blocks that are not complete | The Test opens, with a red triangle on each of these Blocks. |
| Damage that WAVE can repair | The window 'Test Issues Found', with the problems and how WAVE fixes each one. |
| Damage that stops the Test from opening | The window 'Cannot Load Test', with the problems. |

In 'Test Issues Found', you choose:

- **Fix All**: WAVE repairs the Test and shows the repaired one. A Block that you must complete keeps its red triangle.
- **Close**: The Test stays open as it is.

'Fix All' does not show when two connections have the same ID, because WAVE cannot repair such a Test. No row names a repair then. If a repair is refused, the window stays open and lists the reasons. If the Test is no longer in WAVE, the window 'No Longer Available' opens. See [Open a Test](01-open-a-test.md).

In 'Cannot Load Test', 'Close' takes you to the Tests list, and 'Delete Test' deletes the Test.

WAVE also sets some variables right when a Test opens. A variable that takes the output of a Block gets the type that the Block gives now. If such a variable does not exist and the check does not list it, WAVE adds it, and it starts as null.

::: design
The frontend calls the validate endpoint with `context=load` in parallel with the data fetch and routes the response by class:

- Fatal: show the unified modal in fatal mode.
- Invisible errors present (with or without visible warnings): show the unified modal in load-non-fatal mode.
- Visible warnings only, no errors: do not show the modal. Render the test on the canvas with static alert icons on the affected blocks. The test is "valid but incomplete" - it persisted in this state because a prior fix run handled the structural cleanup but does not auto-resolve incomplete configuration.
- Clean: render the test with no validation cues.

Before routing, the load matches each output-bound variable's type to the type its block now declares, and declares a bound target the validation does not report, holding null; a variable the validation reports undeclared waits for Fix All.
:::

## Save an output in a variable that fits

::: basics
A Block can store its result in a variable. The variable must have the right type, and WAVE tells you at once when it does not.

::: details
When you pick a variable for an output, WAVE compares its type with the type of the output. If they do not match, an error shows under the row, and the 'Save' button of the Block's window is off. Pick a variable of the right type to go on. See [Block outputs](../06-variables/10-block-outputs.md).

::: design
Output binding type compatibility is enforced inline inside the configuration modal. As the user picks a variable in an output binding row, the row checks the variable type against the parameter's declared output type. A mismatch displays an inline error directly under the row and disables the configuration modal's Save button until the user picks a compatible variable. This prevents the test-level Save flow from ever seeing a binding-type mismatch produced by interactive authoring; the corresponding backend validation rule is therefore a safety net for legacy or imported data.
:::

::: design
## Design decisions

| ID | Decision |
|----|----------|
| CANVAS-215 | Save-validation error rows render the full element path from the root canvas to the broken element (regression/suite/test excluded) as `Func_1 / Func_2 / Leaf - <message>`. |
| CANVAS-216 | Each path segment is a button: clicking a segment drills into and focuses that Function; clicking the row focuses the leaf block; the dialog dismisses on navigation. |
| CANVAS-217 | A Function that only contains failing children carries no validation row of its own; only true leaves get rows. Shared (published) references in a path render the library Function name (italic), not the canvas-instance label. |
| CANVAS-218 | A missing-version Shared instance and a Function-scope unresolved reference surface as path rows like any other error, using the scope-aware "not defined in this Function's scope" wording for the latter. |
:::
