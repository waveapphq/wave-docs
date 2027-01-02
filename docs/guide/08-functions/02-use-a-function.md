# Use a Function in a Test

::: basics
A Function is a group of Blocks that you use as one Block. You place it in a Test, connect it and set its fields. You can also open it to see the Blocks inside.

::: details
A Function holds Blocks of its own and is one Block on the canvas. You place, connect, set up, copy, paste and delete it like a plugin or a control. You can also open it to see the Blocks inside.

The Block has a look of its own, so you can tell it from plugins and controls. A letter on the Block shows which kind of Function it is:

- **`L`, a Local Function**: It belongs to this Test, and you can change the Blocks inside it.
- **`S`, a Shared Function**: It comes from the library, and the Block uses one published version of it. You can look inside it, but the Blocks there are read-only.

::: design
Function instances participate in the visual workflow builder on equal footing with plugin and control instances. A Function instance is a Block on a canvas; it has the standard canvas affordances (placement, configuration, connection, deletion, copy and paste) and adds the Function-specific affordance of drill-down to inspect or edit the Function's inner canvas. The visual model treats Functions as composable units of intent the workflow author manipulates without leaving the parent canvas unless they choose to.

**REQ-3.1.1.4** Nested Function composition (drill-down navigation)

**Visual distinction of Function instances.** Function instances are styled to be clearly distinguishable from plugin and control instances. The styling does not depend on the Local or Published state; from a layout perspective both look the same on the canvas, because the workflow author's mental model is "this is a Function I composed or imported." The state distinction surfaces in the authoring affordances (mutable inner canvas versus read-only inspect) rather than in the Block's silhouette.
:::

## Add a Function to a Test

::: basics
Drag 'New Function' from the bottom of the Tools Palette to make an empty Function. To use one that is already published, click 'Function Lib' and drag its card onto the canvas.

::: details
Both buttons are at the bottom of the [Tools Palette](../05-workbench/02-tools-palette.md), open or closed:

- **'New Function'**: Drag it onto the canvas to add an empty Local Function. A click adds nothing. The hint of the button tells you to drag it.
- **'Function Lib'**: Click it to open the library in a window over the canvas. Drag a card from there, and the Function lands where you drop it. The canvas stays ready for work behind the window. [Function library](05-function-library.md) tells how to search it.

You can also add a published Function with [Quick Insert](../05-workbench/02-tools-palette.md#quick-insert).

A new Local Function gets the name `Function`. A Shared Function starts with its name from the library. When another Block on the canvas already has the name, WAVE adds a number, such as `Function_1`.

::: design
**REQ-3.1.1.4**

**Palette affordances for Function authoring.** The workbench palette exposes two Function-specific affordances at its bottom action area, reachable from both expanded and collapsed palette modes. The first is a drag handle for creating a new local Function: dragging it onto the canvas inserts an empty local Function instance; clicking it without dragging surfaces a brief tooltip describing the drag affordance. The second is a button that opens the shared Function library. Function discovery is intentionally not rendered as an inline palette section because a flat list does not scale to a populated library and would crowd the existing palette regions reserved for plugins and control flow.

**Function library access in the workbench.** The shared library is presented as a non-blocking, draggable floating panel that the workflow author opens over the canvas while continuing to interact with the canvas behind it. The panel exposes free-text search across Function names, descriptions, and tags, plus a tag filter with multi-select any-tag semantics, where an entry matches if it carries any selected tag; both are applied by the server over the whole library, and the tag filter offers every tag the library holds. The panel reads the library in pages of 25 Functions, reading the next page as the author scrolls near the end of the grid, so a library of any size is fully reachable; a footer strip shows while a page loads and, while more Functions remain, gives the total as a cue to refine the search. While the first read runs the panel shows placeholder cards, and it says the library is empty only after that read found no Functions. Each library entry renders as a card carrying its name, a brief description, and its tag chips; the card is itself the drag source, and dropping it on the canvas inserts a published Function reference at the drop position. The panel closes via its dismissal control or the standard cancel key. A separate management surface in the dedicated Functions library page handles deeper concerns such as publishing new versions, inspecting dependents, and bulk operations; the in-workbench panel is intentionally a lightweight browser optimized for the "find a Function and drop it in" path.

**Local Function naming.** Newly-created local Functions receive an auto-generated name of the form `Function_N`, scoped to the owning Test's workflow. The counter advances past names already taken by other Function instances inside the same Test so the user does not encounter naming collisions immediately on creation.
:::

## Set up the Function Block

::: basics
Double-click the Function Block to open its window. You can give the Block a name of its own. For a Function from the library, you can also pick the version.

::: details
A double-click or the gear icon opens the same [window](../05-workbench/05-block-window.md) that every Block has. It asks before you lose unsaved changes, as it does for any Block. The window has these parts:

| Part | Local Function | Shared Function |
|---|---|---|
| 'Name' | You can change it. | You can change it. The name in the library stays the same. |
| 'From library' link | - | Shows the name in the library. Click it to open the library with a search for that name. |
| 'Version' | - | The list at the top right picks the published version that the Block uses. |
| 'Description' | You can change it. | You can change it. The description in the library stays the same. |
| 'Input Parameters' | One row for each input. | One row for each input. |
| 'Output Variables' | One row for each output. | One row for each output. |
| 'Changelog' and 'Details' | - | Show what is written about the versions. |
| 'Profiles' | Shows the [connection profiles](../12-connection-profiles.md) of this Block. The button shows how many there are. | Does the same. |

While the Block has a [draft](04-publish-and-versions.md#edit-a-published-function), you cannot pick a version, and 'Changelog' and 'Details' do not show.

In the rows of a Shared Function, you can change only the value of an input and the variable of an output. The names and the types belong to the library.

The name, the description and the profiles belong to this one Block. The library does not know them.

A Function without inputs shows `This Function declares no inputs.` in that part. A Function without outputs shows `This Function declares no outputs.`

When the library no longer has the Function, the window shows `Function '<library name>' is no longer available in the library`. When only the version of the Block is gone, the window tells you that too. See [Fix a missing version](04-publish-and-versions.md#fix-a-missing-version).

::: design
**REQ-3.1.1.5** Function instance parameter configuration

Each Function Block on a canvas opens the same Block configuration window as a plugin or control Block: the same dialog shell, the same field rows for its inputs and output variables, the same one value field with expand and {x} (FIELD-1), the same save and cancel affordances, the same unsaved-changes confirmation flow. A workflow author who has used a plugin's window can use a Function Block's window without learning a new mental model; the only parts a Function Block adds are its lifecycle parts: the From library link, the version list, the library footer actions and the missing-version banner.

The window opens the way it does for any Block (double-click on the body or the gear glyph in the action cluster). It is one window for every Block: a Function Block's field list is the declared inputs of the definition it runs - the embedded definition of a Local Function, the edit-mode draft, or the pinned version of a Published Function - and its lifecycle parts are added to that window rather than drawn by a separate body.

**Local versus Published presentation.** The entity icon in the window title identifies the Block as a Function; the lifecycle badge - `L` for Local, `S` for Shared (Published) - is not repeated inside the window, since it lives on the canvas Block where the lifecycle matters (CANVAS-208, CANVAS-209). The name field is editable on both states: a per-instance label seeded on drop from the Function's name (auto-suffixed with `_N` when the base name already exists on the canvas) and renamable thereafter; renaming an instance never mutates the library entry, and on a Published instance a From-library link beneath the name preserves the link to the source library entry after the instance label diverges from it. Every path that makes a Published instance stores the library Function's name on the Block: a drop from the library, Quick Insert, publishing a Local Function from the canvas, the server's copy of a saved Test included, and a Test a recipe creates or amends. The From library link (`From library: <library name>`), the library actions and the banner shown when the Function is gone from the library (`Function '<library name>' is no longer available in the library`) read that stored name, so they name the library Function after a save and reload exactly as on a Block just dropped from the library. The two states differ in two places: the version selector is hidden on Local and present on Published (Local Functions have no version concept); the footer adds a Changelog control and a Details control on Published (both pivot off the version history that Local Functions lack). Both variants carry the Profiles button, which opens the same profile binding sheet a plugin Block uses (CANVAS-214, FN-LC-9).

While a Published instance has an edit-mode draft, the version list is off, and the footer does not show Changelog and Details.

**Per-instance description.** Both Local and Published variants render the description field as a per-instance editable text area at the top of the body. Editing the description on a Published Function Block updates only this Function Block; it never mutates the library entry's description, which lives on the Published Function definition itself. The semantics match the description field's behavior on plugin instances.

**Empty section presentation.** A Function may declare zero inputs (or zero outputs). When a section's contract is empty, the section header is still rendered so the modal's shape remains predictable, and the body of the empty section contains a single italic muted line ("This Function declares no inputs." or "This Function declares no outputs.") between top and bottom dividers. This communicates to the reader that the absence of rows is intentional rather than a rendering bug.

**Read-only schema in Published instances.** Inside a Published instance's modal, the input and output rows display the name and type as read-only labels; only the value cell (for inputs) and the "Assign to" cell (for outputs) are editable. The schema is locked by publication; adjusting it requires editing the library entry, not the Function Block's field.

A Function instance on a canvas - Local or Published - may carry profile bindings the same way a plugin instance does. The Profile binding modal (the existing `ProfileBindingModal` used by plugin and control config) is reachable from a Profiles button in the Function config modal's footer-left group. The library entry itself does not carry profile bindings: the same Published Function dropped into two Tests can carry different profiles without the library being aware. Profile bindings propagate to nested plugin invocations inside the Function body using the same propagation rules in force for plugin-on-canvas bindings.
:::

## Set the inputs

::: basics
The inputs are the values that the Function needs. Each one is a field in the window, for a value, a variable or an expression. A required field must have a value.

::: details
Each input is a row with its name, its type and a field for the value. An asterisk marks a required input. You fill it in like a field of any other Block, with a value, an expression or a template in a text. See [Values in a Block](../05-workbench/06-values-in-a-block.md). An expression can use the names of the flow that the Block is in. Inside another Function, these are the inputs, outputs and variables of that Function.

What you see in a field that you did not set depends on the input:

| Input | What the field shows | What the run uses |
|---|---|---|
| With a choice list, or of the type Boolean | The default, from the moment you add the Block | The value in the field |
| Any other, not required, with a default | The default, in gray | The default |
| Any other, not required, without a default | `null`, in gray | Null |
| Any other, required | Nothing, even when the input has a default | Nothing. You must set a value. |

For a Shared Function, the defaults are those of the version that the Block uses. WAVE does not save a default that a field shows in gray.

A secret input is masked and has a lock icon. You can type a new value, but you cannot read the one that is there.

When a required field is empty, the Block shows a red triangle, and the Test does not save or run.

**When the inputs change**: You can change the inputs of a Local Function, or pick another version of a Shared Function. Each Function Block then keeps the expressions and the values that still fit, and WAVE empties the other fields. [Change or delete an input or an output](01-inputs-and-outputs.md#change-or-delete-an-input-or-an-output) has the rules.

::: design
**REQ-3.1.1.5**

**Input fields.** A Function Block's fields are the Function's declared inputs, read from the definition it runs (the embedded definition for a Local Function, the pinned version for a Published one), and they are stored, edited, checked and run by the same Block code as a plugin's settings. Each declared input renders as one row with name, type label, required marker and the one value field (FIELD-1), which opens in literal mode as the widget of the input's type, as a plugin field does; a value holding an expression opens in {x} mode with its text unchanged, completing the names in scope where the Block sits. Templates on text inputs, per-entry expressions in list and map inputs, and typed list and map items work as on any Block. The default rule is the shared one (FIELD-2): a free-entry input that is not Required and has a default shows that default in gray in either mode; a Required input's default is never shown, since the Function Block must set the value (VMGR-113); switching modes copies nothing in (FIELD-7), Save stores only what the author set, and the run fills a field not set from the input's default - the pinned version's default for a Published Function, and never a Required input's default. A Required input with no default shows an empty field; an optional input with no default can be null and shows the gray `null` with the null icon (FIELD-5). A row marked required that holds nothing produces a validation error. An enum input is a choice list of its allowed values, like a block setting with fixed choices, with {x} beside it; like a true / false input, it holds the Function's default from the moment the Block is created, Required included (FIELD-8, FNCFG-6, VMGR-112, REQ-3.1.2.11). A secret input renders as a block's secret field - masked and write-only, with the lock icon and {x} (FNCFG-7, REQ-3.1.2.9). When a Local Function's inputs change so that a Block's stored value breaks - the input is retyped, or its allowed values no longer hold the picked value - the value is dropped from every Function Block of that Function and the field is left empty; a literal that still fits stays, and an expression is kept and judged only when the run starts. A new choice-list or true / false input starts on its default on every Function Block, written at that moment, and a new free-entry input starts not set; a dropped value leaves the field empty with the required error, never switching it to another value. Any Required field left empty shows the Block's alert icon, and a rename carries the value to the new name. Switching a Block to another Published version applies the same rule (FNCFG-9).
:::

## Use the outputs

::: basics
The outputs are the results of the Function. For each one that you need, pick a variable that keeps it for later Blocks.

::: details
Each output is a row with its name, its type and the field 'Assign to'. Pick a variable there. When the Function is done, the variable gets the value.

- The list offers the variables that fit the type of the output.
- Type a new name to create a variable. It has the type of the output, and it is null until the Function is done.
- You can leave an output empty. WAVE then drops its value, and this is not an error.

An output that the Function marks as secret has its 'Secret' box ticked. The variable that you pick then becomes secret too. Untick the box to keep the value plain. See [Keep a value secret](01-inputs-and-outputs.md#keep-a-value-secret).

::: design
**REQ-3.1.1.5**

**Outputs.** The output variables table is sourced from the Function's declared outputs, the same output table a plugin Block has. Each declared output renders as one row with name, type label, and an "Assign to" cell that picks (or creates) a variable in scope where the Block sits to receive the value at return. The picker is filtered by type compatibility and offers a "create new variable" affordance when the author types a name that does not yet exist in scope; a variable created this way takes the output's type and holds null until the Function returns. Outputs are not required to be bound; an unbound output is discarded on return and produces no validation error. An output declared secret seeds its row's Secret box ticked, and the author may untick it; a new variable typed into a ticked row is created secret, and an existing plain variable becomes secret on Save after a warning that names it (FNCFG-7, REQ-3.1.2.9, REQ-4.5.20).
:::

## Open a Function

::: basics
Click the small arrow on a Function Block to see the Blocks inside it. The path above the canvas shows where you are. Click the back arrow to return.

::: details
There are three ways to open a Function, and all do the same:

- Click the arrow on its Block.
- Click 'Open' in the menu of the Block.
- Select the Block and press `Ctrl+Enter`.

The canvas then shows the Blocks inside the Function. The palette, the toolbar, the Console and the Variable Manager stay where they are. The Variable Manager shows the inputs, outputs and variables of the Function.

A Function can hold other Functions, to any depth, and you open them in the same way. Each canvas keeps its zoom and position.

**The path** in the [breadcrumb bar](../05-workbench/index.md#see-where-you-are-and-go-back) above the canvas starts with the place that you opened the Test from, such as a Suite. The Test comes next, then each Function that you opened, with an icon of its own. Click an earlier part to go back to it. A click on the last part does nothing. The back arrow goes up one Function. In the Test itself, it leaves the Workbench and returns to the page that you came from.

**Your changes**: In a Local Function, you add, connect, set up and delete Blocks as in the Test. Your changes are a part of the Test. 'Save' saves them at every depth. When you leave the Function, they stay unsaved until you save or discard the Test.

When a Block inside a Function has a problem, [Checks before a run](../05-workbench/10-check-a-test.md) tells how to find it.

::: design
**REQ-3.1.1.4**

A Function instance on a canvas is openable: the workbench canvas swaps in place to display the Function's inner canvas as the active view. The workbench page, palette, action bar, console, and Variable Manager all remain mounted; only the canvas content (the set of Blocks and edges) changes. The same canvas instance hosts every level, so the workflow author moves between the parent Test and its nested Functions without a page reload and without losing the viewport's zoom and pan state at each level.

The drill-down affordance is exposed in three converging ways on every Function instance: a glyph on the Block body, a menu entry on the instance's kebab menu, and a keyboard shortcut on the selected Block (REQ-4.2.5). All three perform the same action.

The key that opens the selected Function Block is `Ctrl+Enter`.

The canvas breadcrumb above the workbench tracks the active navigation path. Function segments are appended to the breadcrumb after the Test leaf, in descent order. Each Function segment is visually distinguishable from entity-list segments (suite, regression, test) so the workflow author can read the path at a glance: the leftmost segments come from the workbench's navigation origin (e.g. the suite or regression the test was opened from), the next segment is the Test, and the trailing segments are Functions descended into. Clicking any parent segment swaps the canvas back to that level; the segments to the right of the click are removed from the path.

Drill-down is recursive: a Function instance inside a drilled-into Function may itself be drilled into, and so on. The breadcrumb extends with each descent and contracts with each pop. There is no artificial cap on nesting depth.

The back-arrow on the canvas breadcrumb is drill-aware. When the drill stack is non-empty, the back arrow pops one drill level (equivalent to clicking the segment immediately to the left of the leaf). When the drill stack is empty, the back arrow navigates to the workbench's originating page (e.g. the suite or test list the workbench was opened from). This gives the workflow author a single consistent affordance for "go back one step" whose meaning adapts to whether back means "up one Function" or "out of the workbench."

Edits made while drilled into a Local Function become part of the parent Test's dirty state. Saving the Test (the standard Save action) persists every nested edit at every depth in one operation. Popping back out of a Function is non-destructive: in-memory edits remain in the Test's dirty state until the Test is saved or discarded.
:::

## Look inside a Shared Function

::: basics
You can open and run a Function that comes from the library, but its Blocks are read-only. To change them, click 'Edit Function'.

::: details
Inside a Shared Function, the toolbar shows the sign 'Read-only' and the button 'Edit Function', next to the environment.

- **You can** select Blocks, set breakpoints, run and debug.
- **You cannot** add, move, connect, set up or delete Blocks, or change the inputs, outputs and variables.

In the Variable Manager, you can still change the Current value of a variable before a run, and while the run is paused or done.

Right-click a Block for a menu with 'Run Current', 'Run from Here', 'Debug Current', 'Debug from Here' and 'Toggle Breakpoint'.

Breakpoints belong to the open Test, not to the library. Two Tests that use the same Function can have different breakpoints. In one Test, a breakpoint works for every Function Block that runs this Function.

'Edit Function' starts the edit mode, where you prepare a new version. See [Edit a published Function](04-publish-and-versions.md#edit-a-published-function).

::: design
**REQ-3.1.1.4**

Drilling into a Local Function opens an editable inner canvas (the same affordances - drop Blocks, draw edges, configure, delete - work exactly as they do at the Test level). Drilling into a Published Function opens a read-only inspect view; the canvas renders the Published Function's inner workflow without authoring affordances - Blocks, edges, Block fields, and the declared input/output schema are all read-only, and the create-parameter and variable-creation surfaces are suppressed rather than merely disabled. The inspect view still runs: right-clicking a Block there opens a menu with only its run and debug items (Run Current, Run from Here, Debug Current, Debug from Here, Toggle Breakpoint).

Drilling into a Published Function instance opens its inner canvas in soft-read-only mode. The user can select blocks, toggle breakpoints, and Run / Debug, but cannot add, remove, move, configure, or delete any block inside the Function body. Breakpoints set inside a Published Function live in the open Test, for every Function Block that runs the Function, not on the library entry - two different Tests using the same Published Function can carry independent breakpoint sets, and the library record stores none of them.

The read-only state surfaces in the workbench top action bar (not the breadcrumb bar): immediately to the right of the Env selector, bracketed by vertical splitters, the bar renders a "Read-only" pill in the S-badge indigo palette and an Edit button. The Edit button opens edit mode.
:::

## Run a Function on its own

::: basics
Inside a Function, 'Run Scope' runs only this Function. 'Run All' always runs the whole Test.

::: details
Inside a Function, 'Run Scope' runs only this Function, and 'Run All' still runs the whole Test from the top. [Run only the Function](03-how-a-function-runs.md#run-only-the-function) tells the other ways to run a part of it, and the values that such a run starts with.

::: design
**REQ-3.1.1.4**

Run and Debug from the workbench action bar follow the active canvas. Run All - whether the active canvas is the Test or any drilled-in Function - always executes the parent Test from the top with a full reset of session state. Run Scope is canvas-sensitive: at the Test level it is equivalent to Run All (the Test is the current scope, so "run the scope" and "run all" coincide); while drilled into a Function it executes only that Function as an isolated invocation, wherever the Function's instance sits - on the Test canvas, inside a container, or inside another Function's body at any depth. The isolated invocation starts from the session's current state so the workflow author can iterate on a single Function's body without re-running upstream Blocks: the Function's inputs and outputs start as the Function Block's most recent run left them (or, when the Function Block has not run, its inputs take the values its fields give over the last state of the flow the Block sits in, a field not set taking its default), a local variable a block wrote keeps that value, and a local variable no block wrote follows its definition as it stands when the invocation starts, so an edit made after the last run is used. After a Reset with Variable Values ticked, or when nothing has run in the current session, the isolated invocation initializes the Function's inputs and local variables from their declared defaults, except a Current value the author set before the run, which is the value the run uses, and surfaces an advisory note that prior-run state is unavailable; a Required input with no value stops the run and names it (REQ-3.1.2.10). The right-click Run Current, Run from Here, Debug Current and Debug from Here on a block inside the drilled Function body follow the same rules: they run inside that Function instance, starting from its current state. None of these runs resets anything; Reset is the way to start clean. The drill state also re-scopes the Variable Manager to the drilled Function's parameters and local variables and filters the console to log lines emitted from within that Function's scope.

**REQ-3.1.2.10** Values for a Function run on its own

When a Function runs alone - Run Scope or a block run while drilled into it - each input takes the Current value the Variable Manager shows for it when the run starts. A Current value the author set before the run, in the variable's window with its value switch on Current (VMGR-108), is the value the run uses, also right after Reset, which otherwise brings the input back to its declared default. A Required input's default, when it has one, serves only such a run and never a Function Block; a Required input with neither a default nor a Current value stops the run before the first block, and the run names the input (FNCFG-8, VMGR-113).

Run / Debug operate against the session's runtime state per the rules in [Run a Function on its own](#run-a-function-on-its-own) (Run Scope while drilled into a Function, and Run Current or Run from Here on a block in its body, start from the instance's inputs and outputs as its most recent run left them and from its local variables as the session gave them values - a local variable no block wrote follows its definition as it stands - or from declared defaults after Reset or when nothing has run in the session). A Current value the author set before the run is the value the run uses, also right after Reset, and a Required input with no value stops the run and names it (REQ-3.1.2.10). Right-clicking a block in the inspect view opens a menu with only its run and debug items. In the read-only inspect, the Variable Manager edits only the Current value, in a paused state too.
:::

## Open a Function from the library

::: basics
You can look at a published Function without a Test. Open its page in the library and click 'View workflow'.

::: details
On the page of a Function in the [library](05-function-library.md), pick a version and click 'View workflow'. The canvas opens with the Blocks of that version, read-only, as when you open a Shared Function in a Test. The path above the canvas shows only the Function. The back arrow returns to its page in the library, where you can pick another version.

You can also [run the Function](03-how-a-function-runs.md#run-a-function-from-the-library) there, or edit it and [publish a new version](04-publish-and-versions.md#publish-a-new-version).

The bar above the canvas has 'Artifacts' and 'Reset', as for a Test. It has no 'Test Data', because a Function without a Test has no test data.

**Close the Function**: The rules and the windows are the same as when you [close a Test](../05-workbench/09-save-a-test.md#close-a-test) or open something else. When you have unpublished changes, WAVE asks first. Changes in an open window of a Block count too. The window has 'Cancel' and these buttons:

| Button | What it does |
|---|---|
| 'Discard and Stay' | Drops your changes and keeps the Function open. |
| 'Discard and Close' | Drops your changes and closes the Function. |
| 'Publish and Close' | Opens the publish window first. The Function closes after you publish. |

With nothing changed and no results of a run on the canvas, the Function closes at once, in edit mode too. After the close, the lines in the Console, the status of the run and the files of the Function are gone.

When you go to another page of WAVE, the Function stays open and keeps your draft.

**A deleted Function**: When the library no longer has the Function, this canvas is read-only as a whole. You cannot add or move anything there. The Tools Palette, 'Run', 'Debug' and the button for the [runtime options](../09-run-and-debug/01-run-a-test.md#set-the-runtime-options) are not there.

::: design
**REQ-3.1.1.4**

**Standalone library View.** A Published Function can also be opened directly from the shared library, with no parent Test. The library entry's detail surface offers a View affordance that opens the selected version's body in the workbench canvas as a read-only inspect view, reusing the same drill machinery the in-Test inspect view uses. Because there is no Test, the canvas breadcrumb shows only the Function, and the back affordance returns to the library detail surface rather than popping to a Test root - so the author can switch the viewed version on the detail surface and re-open the canvas. The open Function behaves as the workbench's open entity for lifecycle purposes: its clean-or-dirty state, the close affordance, and switching to another entity follow the same rules and use the same windows a Test does. Unpublished changes, those in an open settings window included, ask first, with Discard and Stay, Discard and Close, and Publish and Close, which opens the publish window; an edit mode with nothing changed closes at once; and after a close the console, the run status and the files of the Function are gone (REQ-5.2.1.23 in [Errors and confirmations](../../ui-design/04-feedback/03-errors-and-confirmations.md)). Leaving for another WAVE page keeps the draft. The View has no Test Data chip, since a Function without a Test has no test data. From this View the author can Run and Debug the Function in isolation and can enter edit mode to revise and publish it, exactly as when drilled into a Published instance inside a Test. The only differences follow from the absence of a Test around the Function: its inputs start from their declared defaults, or from a Current value the author set before the run; a secret input has no default and a Required input may have none, so the author then sets its Current value (REQ-3.1.2.10), and publishing has no Function Block to re-pin, so the publish confirmation is a single outcome and the View switches to the newly published version.
:::

::: design
## Design decisions

### Function Block window and read-only view

| ID | Decision |
|----|----------|
| CANVAS-207 | A Function Block opens the one Block window plugin and control Blocks use (mental-model consistency: any double-click on any block opens the same window). Its fields are the Function's declared inputs, and the Function parts - the From library link, the version list, the library footer actions and the missing-version banner - are lifecycle chrome on that window. |
| CANVAS-208 | Local variant: NameField inline editable input (border appears on hover/focus); no version selector (Local Functions have no versions). Lifecycle badge is NOT rendered inside the modal - it lives on the canvas action panel only, where lifecycle ambiguity matters; inside the modal the entity icon in the title already identifies the block as a Function and badge duplication is noise. |
| CANVAS-209 | Published variant: NameField inline editable input (the instance name is a per-canvas DISPLAY label - renaming an instance does NOT rename the library entry, which has its own name owned by the Library modal). New shared instances dropped from the library are named after the library Function, auto-suffixed `_N` when that name is taken (`Function_N` is for Local Functions, CANVAS-203); the library entry's name is surfaced as a small "From library: <name>" inline link directly under the Name field (click opens the Library modal pre-filtered to that function id). Version dropdown returns to the top-right. Lifecycle badge is NOT rendered inside the modal - same rule as CANVAS-208. |
| CANVAS-210 | Description field is per-instance editable on BOTH Local and Published variants. Saving the modal never mutates the published Function's library description - the library entry has its own, separate description. |
| CANVAS-211 | INPUT PARAMETERS table: the Function's declared inputs are the Function Block's fields, drawn by the same rows as a plugin's settings (same column layout, same row affordances): info icon, input name + required asterisk, type label, and the one value field with expand and {x} (FIELD-1). A field opens in the literal widget of the input's type, as a plugin field does; templates, per-entry expressions and typed list and map items work as on any Block. Expressions complete the names in scope where the Block sits: inside a Function flow, the enclosing Function's inputs, outputs and locals. |
| CANVAS-212 | OUTPUT VARIABLES table: same column layout as the plugin output table (Output, Type, Assign to). Each output row uses the shared output variable picker (variables in scope where the Block sits, filtered by type, "create new variable" affordance for non-existent names). Outputs are not required to be bound; unbound outputs are discarded at return. |
| CANVAS-213 | Empty-section pattern: when a Function declares zero inputs (or zero outputs), the corresponding section keeps its header and renders a single italic muted line ("This Function declares no inputs." / "This Function declares no outputs.") between top and bottom dividers. Section headers are always present so the reader sees the shape of the contract at a glance. |
| CANVAS-214 | Footer composition: Local variant - Profiles + Cancel + Save (no versions, so no Changelog and no per-instance Details beyond the body itself). Published variant - Changelog + Details + Profiles on the left, Cancel + Save on the right. The Profiles button is shown on both variants and opens the existing `ProfileBindingModal`. |
| FN-LC-9 | The Function instance config modal carries a Profiles button on BOTH Local and Published variants, reusing the existing plugin/control "Profiles" affordance (PROFILE-11) verbatim (same blue-outlined button, same count badge, same `ProfileBindingModal` target). |
| FN-LC-10 | Profile binding is per-instance, not on the library entry. The same published Function dropped into two different Tests can carry different profile bindings. The library record stores no default profile. |
| FN-LC-11 | Function config modal footer placement for Profiles: Profiles sits in the left button group. Local variant: `Profiles + Cancel + Save` (no Changelog or Details because Local Functions have no library-version history). Published variant: `Changelog + Details + Profiles + Cancel + Save` (Profiles slotted after Details so version-related buttons stay grouped). |
| FN-LC-12 | Read-only inspect chrome lives in the workbench top action bar, NOT in the canvas breadcrumb bar. The chrome appears only when the user is drilled into a Published Function (hidden on the test canvas and inside Local Functions). Layout, left-to-right within the action bar: Env selector \| vertical splitter \| "🔒 Read-only" pill \| Edit button \| vertical splitter \| existing env-icon \| Debug \| Run. |
| FN-LC-13 | The Read-only pill uses the indigo S-badge palette (`bg-indigo-500/15`, `text-indigo-600` / dark `text-indigo-300`) with a lock glyph and the literal copy "Read-only" in uppercase. The pill is decorative (no click action); the actual read-only enforcement happens in the canvas store. |
| FN-LC-14 | The Edit button uses the default outline-button style and a pencil glyph. It opens Edit mode. The button is never disabled. |

### Path above the canvas

| ID | Decision |
|----|----------|
| FN-BC-1 | A `function` BreadcrumbSegmentType is added. Function segments render in violet (`#a78bfa` muted, `#c4b5fd` leaf) with the `ƒ` icon (lucide `FunctionSquare`). The styling differentiates drill segments from entity-list segments (suite / regression / test). |
| FN-BC-2 | The breadcrumb path is `<nav-origin segments> / <Test name> / <Function 1 name> / ... / <Function N name>`. When drill state is empty the breadcrumb carries no Function segments. |
| FN-BC-3 | Clicking a parent Function segment pops the drill stack to that depth. Clicking the parent Test segment pops the entire drill stack (returns to the Test canvas). Clicking the leaf is a no-op. |
| FN-BC-4 | When drilled in, the back arrow pops one drill level (= equivalent to clicking the segment immediately to the left of the leaf). When not drilled, the back arrow keeps its usual behavior (navigates to the originating page). |

### View from the library

| ID | Decision |
|----|----------|
| VIEW-1 | Standalone read-only View = synthetic-root + auto-drill-into-Shared; reuses the in-Test Shared dig-in chrome (READ-ONLY pill + Edit Function), no Test parent |
| VIEW-2 | Breadcrumb shows ONLY the Function (`<- [f] <name>`); back arrow returns to the `/functions/{id}` detail page (not a Test root), so the user can switch version and re-open |
| VIEW-3 | Run standalone sources declared input defaults (Run-Scope semantics); ephemeral, no execution-history record |
| VIEW-4 | Edit Function from the View enters an in-memory draft with no parent Test; the draft Runs/Debugs via ephemeral staging |
| VIEW-5 | Read-only View suppresses (not just disables) create-parameter, variable-creation, and all structural edits; the in-Test read-only dig-in suppresses them the same way. The View of a Function deleted from the library is read-only as a whole: no drag, no palette, no Add, no Run and Debug and no options button beside them |
| VIEW-10 | The open Function in the View is the workbench's open entity: it closes and switches with the same windows as a Test (CLOSE-1 to CLOSE-5). Unpublished changes ask first; edit mode with nothing changed closes at once. After closing, its console lines, run status and files are gone. Leaving for another WAVE page keeps the View and its draft |
| VIEW-11 | The View has the Artifacts chip and Reset, and no Test Data chip, to read or to edit (TDATA-3) |
:::
