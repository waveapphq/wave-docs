# Undo and redo

::: basics
Undo takes back your last change to a Test, and redo makes it again. So you can try something on the canvas and go back when it does not work.

Undo covers only the changes since your last save.

::: details
Undo and redo work on the changes that you make between two saves. They cover the Blocks, their settings, the connections and the variables of a Test. They also work in a Function that you open from the library.

::: design
**REQ-5.2.1.24** Undo/redo support for critical operations

Undo and redo functionality enables users to reverse and restore editing actions within a session, providing confidence to experiment freely without fear of permanent mistakes. This capability operates entirely on the frontend, managing draft state changes between explicit save operations. The undo system transforms the editing experience from a series of committed decisions into a fluid exploration where users can safely try approaches and backtrack as needed.
:::

## Undo or redo a change

::: basics
Click the 'Undo' or 'Redo' button in the toolbar, or press `Ctrl+Z` to undo and `Ctrl+Shift+Z` to redo. A button is gray when there is nothing to undo or redo. A notice in the corner names the change.

::: details
Use the two buttons in the toolbar, or these keys:

| Action | Windows and Linux | macOS |
|---|---|---|
| Undo | `Ctrl+Z` | `Cmd+Z` |
| Redo | `Ctrl+Shift+Z` or `Ctrl+Y` | `Cmd+Shift+Z` |

The keys work wherever the focus is, except in a text field that has its own undo. There, `Ctrl+Z` takes back what you typed in the field.

The buttons and the keys are off in these cases:

- There is nothing to undo, or nothing to redo.
- WAVE is saving the Test.
- A run goes on or is paused.
- Your tab only watches a session that someone else holds.

After each undo or redo, a notice names the change, such as `Undone: Add block` or `Redone: Add block`. When you undo several changes with the same name, the notice counts them, such as `(×3)`. A screen reader reads the text out.

The canvas and everything that shows it change together. When an undo or a redo removes a Block, the open window of the Block closes, and its breakpoint and its selection go too. The focus stays where it is. If your system asks for less motion, the changes show with no animation.

::: design
**REQ-5.2.1.24**

**Keyboard Shortcuts**: Standard platform-specific keyboard shortcuts provide quick access to undo and redo functionality.

| Action | Windows/Linux | macOS |
|--------|---------------|-------|
| Undo | Ctrl+Z | Cmd+Z |
| Redo | Ctrl+Shift+Z or Ctrl+Y | Cmd+Shift+Z |

These shortcuts function globally within the editing context, regardless of which element has focus. The shortcuts are disabled when focus is within a text input field that has its own undo behavior, preventing conflicts with native input undo functionality. Availability is enforced at the state layer, so keyboard shortcuts, toolbar buttons, and any programmatic trigger always agree: while an execution is running or paused, and in a tab that watches another holder's session, undo and redo are unavailable on every input path, so the undo shortcuts do nothing there. A read-only drilled scope (viewing a published Function body) does not block undo/redo, because the timeline is canvas-global; scope reconciliation keeps the view coherent.

**Toolbar Integration**: The editor toolbar displays undo and redo buttons providing mouse-accessible alternatives to keyboard shortcuts. Button states reflect the availability of undo and redo actions.

| Element | Property | Token |
|---------|----------|-------|
| Button container | Layout | Horizontal button group |
| Button | Variant | Ghost |
| Button | Size | Small (32px height) |
| Icon | Size | `icon-sm` (16px) |
| Icon (enabled) | Color | `--color-text-secondary` |
| Icon (disabled) | Color | `--color-text-disabled` |
| Button (disabled) | Opacity | 0.5 |
| Button (disabled) | Cursor | not-allowed |
| Tooltip | Content | "Undo (Ctrl+Z)" / "Redo (Ctrl+Shift+Z)" |
| Tooltip | Position | Below button |

**Button States**: The undo and redo buttons reflect stack availability through visual states.

| Condition | Undo Button | Redo Button |
|-----------|-------------|-------------|
| Pointer at baseline (nothing to undo) | Disabled | - |
| Entries behind the pointer | Enabled | - |
| No entries ahead of the pointer | - | Disabled |
| Entries ahead of the pointer | - | Enabled |
| During save operation | Disabled | Disabled |
| Execution running or paused | Disabled | Disabled |

**State Consistency**: When undo or redo executes, the system ensures visual state updates atomically. The workflow canvas, breadcrumb, chrome, property panels, selection, and any dependent views update simultaneously to prevent inconsistent intermediate states; references to elements absent from the restored state (selection, open configuration dialogs, breakpoints) are released as part of the same update. Grouped text edits that are still pending their grouping window are finalized before any undo, redo, save, or lifecycle collapse executes, so no late grouping commit can alter the timeline afterwards. If an undo operation fails due to state conflict, an error toast notifies the user and the history resets to prevent corruption.

**Accessibility Considerations**: The undo/redo system supports full keyboard operation and screen reader compatibility.

| Requirement | Implementation |
|-------------|----------------|
| Keyboard access | Standard shortcuts plus toolbar buttons |
| Screen reader | Announce "Undone: [operation]" / "Redone: [operation]" |
| Focus management | Focus remains stable during undo/redo |
| Visual feedback | Button states clearly indicate availability |

**Reduced Motion Support**: Undo and redo operations execute state changes immediately without animation when users prefer reduced motion. Visual updates apply instantly rather than transitioning, while maintaining all functional behavior.

After each undo and redo, a notice in the corner shows the same text, such as `Undone: Add block`. When the same text comes again, the notice counts it, such as `(×3)`.
:::

## What you can undo

::: basics
You can undo what you change in the Test: Blocks, their settings, connections and variables. You cannot undo a save, a publish or a delete of a whole Test.

::: details
| Change | Can you undo it? |
|---|---|
| Add, delete, reorder or duplicate a Block | Yes |
| Change the settings, the name or the conditions of a Block | Yes |
| Add, remove or move a connection | Yes |
| Add, change or delete a variable, in the Test or in a Function | Yes |
| Add, change or delete an input or an output of a Function | Yes |
| Disable a Block, or enable all Blocks | Yes |
| Move a Block, or resize a Block or a Note | Yes, one step for each drag |
| Expand or collapse a long description on a Block | Yes, one step each time |
| Start edit mode on a Function, or make it Local | Yes, one step each |
| Set a Function to another version | Yes |
| Publish a Function, or drop its changes | No |
| Skip a Block, or unskip all Blocks | No |
| Change the name, description or tags of a Test or a Suite | No |
| Delete a saved Test or an artifact | No. WAVE asks before it deletes. |
| Open another tab or Test, or go into or out of a Function | No |
| Zoom, collapse a section or resize a panel | No |

WAVE puts small changes that belong together into one step:

- **Typing**: What you type with pauses shorter than half a second is one step.
- **Dragging**: A drag is one step, from the start to the drop.
- **Several Blocks**: One action on several selected Blocks is one step.
- **A window**: 'Save' in [the window of a Block](05-block-window.md) is one step, with all its changes.

::: design
**REQ-5.2.1.24**

**Tracked Operations**: The undo system tracks editing operations that modify entity state within the current editing context. Operations are categorized by their scope and reversibility.

| Operation Category | Examples | Tracked |
|--------------------|----------|---------|
| Block operations | Add block, delete block, reorder blocks, duplicate block | Yes |
| Block configuration | Update plugin parameters, change block name, modify conditions | Yes |
| Connection operations | Add edge, remove edge, change connection target | Yes |
| Variable operations | Add variable, delete variable, update variable value (root and Function-scoped) | Yes |
| Function contract | Add, edit, delete input/output parameters | Yes |
| Block enable/disable | Toggle disabled, enable all (persisted state) | Yes |
| Function lifecycle entry | Enter edit mode, Make Local | Yes (one entry each) |
| Version pin change | Re-pin a published Function instance to another version | Yes (with binding reconciliation) |
| Layout changes | Move block position, resize a block or a Note (one step per drag) | Yes |
| Description expand and collapse | The chevron of a block's long description, at any drill depth (persisted state, labeled "Expand description" and "Collapse description") | Yes (one entry each) |
| Publish / Drop changes | First publish, edit-mode publish, drop edit-mode changes | No (session collapse, see [Undo in a Function](#undo-in-a-function)) |
| Runtime skip marks | Skip block, unskip all (transient run-time state, never persisted) | No (not content changes) |
| Test/Suite metadata | Update name, description, tags | No (standard form editing, outside canvas history) |
| Permanent deletions | Delete artifact, delete saved test | No (uses confirmation dialog) |
| Navigation | Switch between tabs, open different entity, drill into or out of a Function body | No (not destructive) |
| View preferences | Zoom level, collapsed sections, panel sizes | No (not content changes) |

**Operation Grouping**: Related operations that occur in rapid succession may group into a single undo unit to prevent tedious reversal of granular changes. For example, typing multiple characters in a text field groups into a single undo operation rather than requiring one undo per keystroke.

| Grouping Rule | Behavior |
|---------------|----------|
| Text input | Characters typed within 500ms group together |
| Drag operations | Drag start to drop is single operation |
| Batch selections | Multi-select followed by action is single operation |
| Explicit group | Operations within programmatic transaction group together |
:::

## How far back you can go

::: basics
You can go back to the state that you opened or last saved, and not further. When you close or save the Test or refresh the page, the steps are gone.

::: details
The history starts when you open a Test or a Function. Its first state is the one that you opened, and you cannot go back further than that. WAVE keeps up to 50 states. After that, the oldest ones go, but the first one always stays.

| What you do | What happens to the history |
|---|---|
| Change something | WAVE adds a step. The steps that you could redo are gone. |
| Undo or redo | You go one step back or forward. |
| Save | The history starts again at the saved state. |
| Discard your changes | The last saved state comes back, and the history starts again there. |
| Close the Test or refresh the page | The history is gone. |
| Take over a session, or get one from another tab | The history starts again at what you received. |

Each open editor has its own history. A tab that only watches a session has none. When you take over a session, undo never brings back what your tab showed before. [Work in the same Test](../13-ai-assistants/03-work-in-the-same-test.md) tells how a session passes from one tab to another.

::: design
**REQ-5.2.1.24**

**Architectural Model**: The undo/redo system follows a session-scoped, save-bounded architecture. When a user opens an entity for editing, the history initializes with a single baseline entry representing the loaded state - the saved Test, or the loaded published body when a Function is opened standalone from the library. All editing operations within that session accumulate as entries after the baseline. When the user saves, the history floors to a fresh baseline and the saved state becomes the new starting point. This model treats save as a commit point, creating a clear mental model where undo operates only on uncommitted draft changes and can never reach further back than the loaded state. History belongs to the workbench surface a tab holds. A tab that watches another holder's session keeps no history of its own, so it has nothing to undo or redo. A tab that takes the session over or inherits it starts a fresh history at the surface it then holds, so undo never brings back content from before a surface switch; when that surface is unsaved work, its baseline stays unsaved.

| Concept | Behavior |
|---------|----------|
| Session start | History holds one baseline entry: the loaded saved/published state |
| Edit operation | Appends a post-change snapshot; any redoable future is discarded |
| Undo action | Moves the pointer one entry back and restores that state |
| Redo action | Moves the pointer one entry forward and restores that state |
| Save operation | Floors history to a single baseline (commit point) |
| Discard changes | Restores last saved state, floors history to the baseline |
| Close without save | Prompts for save/discard, history discarded on close |

**History Timeline Implementation**: The history is a single timeline of complete canvas snapshots (workflow tree, connections, variables) with a pointer; the canvas always equals the entry at the pointer. Full snapshots make restore trivially correct for arbitrarily nested workflow trees and keep equality checks structural rather than operation-dependent.

| Timeline Property | Value | Rationale |
|-------------------|-------|-----------|
| Maximum depth | 50 entries | Balance between utility and memory |
| Storage format | Full state snapshots | Restore correctness for nested trees |
| Baseline retention | The baseline entry is never evicted by the depth cap | The clean (saved) state must always stay reachable |
| Scope | Per editing session | Isolated between different open editors |
| Persistence | None (memory only) | Clears on save, close, page refresh, or a surface switch |

**Memory Management**: The history stack implements size limits to prevent unbounded memory growth during long editing sessions.

| Limit Type | Threshold | Behavior |
|------------|-----------|----------|
| Entry count | 50 entries | Oldest non-baseline entries discarded when exceeded; the baseline entry is always retained |
| Session duration | None | Timeline persists for entire session |
:::

## Undo in a Function

::: details
One history covers the whole Test, with the canvas of every [Function](../08-functions/index.md) in it. So an undo can change a part of the Test that you do not see at that moment.

- **Where you are**: Undo and redo leave you on the canvas that you look at. When the Function that you are in no longer exists after an undo, WAVE takes you out to the nearest canvas that still does.
- **View only**: You can undo and redo while you look into a published Function that you cannot change.
- **Edit mode and 'Make Local'**: Each is one step. Undo changes only the canvas, never the Function in the library.
- **Publish and 'Drop changes'**: You cannot undo them. The single steps that you made inside the Function are gone, and so is everything that you could redo. Steps in other parts of the Test stay. So do the moves, the new name and the variables that you set on the Block itself.
- **New version**: When you publish and the Block goes to the new version, that change of version is one step that you can undo. When the Block keeps the old version, WAVE adds no step.

When the version of a Function changes, also by undo or redo, WAVE checks the inputs and outputs that you set on the Block. It removes the ones that this version does not have.

::: design
**REQ-5.2.1.24**

**Scope and Navigation Reconciliation**: The history timeline is canvas-global: one timeline spans the root workflow and every drilled-into Function body, and entries snapshot the whole tree regardless of where the change was made. Undo and redo never move the user while their current drill location remains valid in the restored state. When a restored state invalidates the location - the drilled Function no longer exists there, or its body is no longer materialized - the drill location automatically pops to the nearest still-valid ancestor scope, and the breadcrumb, canvas chrome, palette scope, and variable panels all follow the reconciled location atomically. Resolution of the active subtree never fails: an invalid location degrades to the nearest valid one rather than producing an error state. Drill navigation itself is never an undoable step, and restoring a snapshot never re-enters a scope on the user's behalf.

**Function Lifecycle and History**: Lifecycle transitions of Function instances interact with history in two distinct ways.

Entering edit mode on a published Function instance and converting an instance with Make Local each record exactly one undoable entry covering their canvas-side effect. Undo reverts only the canvas: a library entry created or referenced by the operation is never altered by undo.

Publishing (the first publish of a local Function, an edit-mode publish that re-pins to the new version, and an edit-mode publish that keeps the old pin) and dropping edit-mode changes are not undoable actions. Each performs a session collapse on the timeline: every retained entry is normalized so that the affected Function (including changes nested anywhere inside its body) appears in its resulting pinned form, entries that become no-ops are removed, and unrelated changes - root workflow edits and edits to other Functions - remain individually undoable. Instance-level changes made in the parent scope during the session (moving the node, renaming the instance, editing bindings) also remain. A publish that re-pins to the new version appends exactly one undoable version-change entry at the tip of the timeline; a keep-old publish and a drop append nothing. A session collapse discards any redoable future, since the collapsed timeline is a new branch point.

Every pin transition - a version-change entry being undone or redone, a keep-old normalization, or a restored manual pin change - reconciles the instance's input and output bindings against the contract of the version being pinned; bindings that no longer match the contract are dropped.

**Session collapse boundaries**: Publishing a Function or dropping edit-mode changes collapses that Function's editing session out of the timeline (see Function Lifecycle and History) while preserving unrelated history; a later redo cannot restore a state the collapse removed because the collapse discards the redoable future. Drill locations always reconcile to the nearest valid scope when the structure they referenced is gone (see Scope and Navigation Reconciliation).
:::

## Unsaved changes

::: basics
A Test has unsaved changes when it differs from its last saved state. When you undo every change, nothing is left to save.

::: details
WAVE compares the canvas and the variables with the last saved state. The Test has unsaved changes when the two differ:

| What you did | Unsaved changes? |
|---|---|
| Opened the Test | No |
| Changed something that [you can undo](#what-you-can-undo) | Yes |
| Saved, or discarded your changes | No |
| Went back to the saved state with undo or redo | No |
| Skipped a Block, selected a Block or went into a Function | As before |
| Took over a session, or got one from another tab | As you received it. Unsaved work stays unsaved, also when you undo back to it. |

You can [run a Test with unsaved changes](../09-run-and-debug/01-run-a-test.md#run-with-unsaved-changes). An open window has its own unsaved changes until you save it, as [The Block window](05-block-window.md) tells.

::: design
**REQ-5.2.1.24**

**Dirty State Tracking**: The unsaved-changes state is derived, not imperatively set: the canvas is dirty exactly when its canonical form differs from the canonical form of the saved baseline. The canonical form is the persistence shape of the canvas - the same transform used to build save and run payloads - so transient view state (drill-materialized published bodies, selection and drag residue) never influences dirtiness. The comparison is re-evaluated at every mutation, undo, redo, and lifecycle-surgery boundary.

| Situation | Dirty State |
|-----------|-------------|
| Entity opened | Clean (canvas equals baseline) |
| Session taken over or inherited | As received: clean for the saved test, dirty for unsaved work, also after an undo back to it |
| Any tracked operation that changes canonical state | Dirty |
| Runtime-transient operations (skip marks, selection, drill) | Unchanged |
| Save completed | Clean (canvas becomes the new baseline) |
| Discard changes (canvas and variables back to the saved test) | Clean |
| Undo/redo to a state canonically equal to the baseline | Clean |
:::

## Discard your changes

::: basics
To go back to the last saved state at once, click the cross in the toolbar and pick 'Discard and Stay'.

::: details
A discard drops all changes since your last save, and you cannot undo it. When you close a Test with unsaved changes, WAVE asks first and offers it in two forms:

- **'Discard and Stay'** brings back the last saved state and keeps the Test open. A Test that was never saved has no such state, so the button only closes the window, and your changes stay.
- **'Discard and Close'** drops the changes and closes the Test.

A Function that you open from the library, and not in a Test, gets the same window when you close it. It has 'Publish and Close' in place of 'Save and Close', which [publishes a new version](../08-functions/04-publish-and-versions.md#publish-a-new-version).

[Save a Test](09-save-a-test.md#close-a-test) tells about the other buttons, and about what happens when you leave the page.

A Test can hold a Shared Function that is still in edit mode. When you close such a Test and discard nothing, a window reminds you to publish or drop the changes of the Function. Click 'OK', and the Test closes.

::: design
**REQ-5.2.1.24**

**Discard Changes Action**: An explicit discard action allows users to abandon all uncommitted changes and return to the last saved state. This action appears in the editor toolbar or menu and requires confirmation when changes exist.

| Trigger Condition | Behavior |
|-------------------|----------|
| No unsaved changes | Action disabled or hidden |
| Unsaved changes exist | Action enabled, shows confirmation |

**Discard Confirmation Dialog**: When discarding changes, a confirmation dialog prevents accidental loss of work.

| Element | Property | Token |
|---------|----------|-------|
| Icon | Icon | AlertTriangle (Lucide) |
| Icon | Color | `--color-warning-text` |
| Title | Text | "Discard Changes?" |
| Description | Text | "All changes since your last save will be lost. This cannot be undone." |
| Cancel button | Variant | Secondary |
| Cancel button | Label | "Keep Editing" |
| Confirm button | Variant | Danger |
| Confirm button | Label | "Discard Changes" |

**Close with Unsaved Changes**: When a user attempts to close a workflow while unsaved changes exist, a dialog prompts for how to proceed. It offers four actions: Cancel (keep editing), Discard and Stay (revert the canvas to the last-saved state but keep the workflow open), Discard and Close (revert and close), and Save and Close. A Function opened on its own gets the same window with Publish and Close in place of Save and Close; the full texts are in Close window under REQ-5.2.1.23 in [Errors and confirmations](../../ui-design/04-feedback/03-errors-and-confirmations.md). Discard and Stay is the path to running the last-saved version - it returns the canvas to the saved state without leaving the editor.

| Element | Property | Value |
|---------|----------|-------|
| Title | Text | "Unsaved Changes" |
| Cancel button | Label | "Cancel" |
| Discard-and-stay button | Label | "Discard and Stay" |
| Discard-and-close button | Label | "Discard and Close" |
| Save button | Label | "Save and Close" |

For a test that was never saved, Discard and Stay only closes the window, and every change stays.

**Edit-mode reminder on close**: When a workflow being closed still contains a Shared Function in edit mode, the platform shows an acknowledgement-only warning that the function carries an unpublished draft to publish or discard. The warning is non-blocking - acknowledging it proceeds with the close - so an author can always switch to another workflow; it exists to keep an unlinked edit-mode draft from being forgotten inside a saved Test.

**Browser Navigation Protection**: When unsaved changes exist, the browser's native confirmation dialog shows if the user attempts to close the tab, refresh the page, or leave WAVE. This provides a final safety net against accidental data loss.
:::
