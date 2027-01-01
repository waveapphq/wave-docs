# Save a Test

::: basics
Click 'Save' or press `Ctrl+S` to keep your Test. A save stores the canvas and the variables together. WAVE also keeps your unsaved work in the browser, so a refresh does not lose it.

::: details
The 'Save' button in the toolbar stores the open Test. `Ctrl+S` does the same, or `Cmd+S` on macOS. The first save of a Test with no name asks for one, and other saves happen at once. After a save, the button is off until you change something.

Between two saves, the browser keeps your unsaved changes as a draft.

::: design
**REQ-5.2.1.35** Save workflow as test

Test persistence enables users to save constructed workflows as named test entities. The save operation transforms the visual canvas representation into the backend Test model and persists it through the Tests API.

**Save Dialog Trigger**: The save action initiates from the toolbar Save button. When the canvas has unsaved changes (dirty state), clicking Save opens the New Test dialog. For existing tests, Save performs an update operation without showing the dialog.

`Ctrl+S`, or `Cmd+S` on macOS, does the same as the Save button.
:::

## Save a new Test

::: basics
When you began on an empty Workbench, and not with 'New Test' in the Tests list, the Test has no name yet. The window 'New Test' then opens at the first save. Type a name, and add a description and tags if you want them. Then click 'Create Test'.

::: details
A Test that you made with 'New Test' in the Tests list has a name already, so this window does not open for it. A Test that you began on an empty Workbench, or with 'New Test' on the Dashboard, has no name yet. Click 'Save' there, and the window 'New Test' opens:

| Field | Required | What you can enter |
|---|---|---|
| Test Name | Yes | Up to 255 characters of any kind. WAVE removes the spaces at the start and the end. |
| Description | No | Any text. |
| Tags | No | Type a tag and press `Enter` to add it, or pick a tag that other Tests use. Click the cross on a tag to remove it. |

'Create Test' saves the Test. While WAVE saves, the button shows a spinner and you cannot click it again. 'Cancel' closes the window without a save, and your canvas stays as it is.

When WAVE cannot save, the window stays open and shows why:

| Message | Where it shows | What to do |
|---|---|---|
| `Test name is required` | Under the name | Type a name. |
| `Test with name '<name>' already exists` | Under the name | Type another name. |
| `Test has 2 validation error(s)`, with the number of errors | At the bottom of the window | Click 'Cancel', and fix the Blocks with a [red triangle](10-check-a-test.md#the-red-triangle-on-a-block). |
| `Failed to save test. Please try again.`, or another reason | At the bottom of the window | Click 'Create Test' again. |

After the save, the [breadcrumb bar](index.md#see-where-you-are-and-go-back) shows the name of the Test instead of 'Draft Workflow'. When you open a Test from its Suite, the breadcrumb bar shows the name of the Suite first.

To put the Test in a [Suite](../10-organize-tests/02-suites.md), select it in the Tests list and use 'Add to Suite'.

::: design
**REQ-5.2.1.35**

**Save Operation Flow**:

1. User clicks Save button (toolbar)
2. For new tests: Save dialog opens for metadata entry
3. For existing tests: Skip dialog, proceed to step 5
4. User enters name, optional description, tags
5. Frontend validates required fields
6. Canvas state converts to Test model payload
7. API call: POST /api/v1/tests (new) or PUT /api/v1/tests/{id} (update)
8. On success: Dialog closes, breadcrumb updates, dirty state clears
9. On error: Validation errors display inline in dialog

A test that New Test on the Tests list made has its name already, so its first Save opens no dialog. The dialog opens for a test that began on an empty Workbench or with New Test on the Dashboard.

**New Test Dialog**: The dialog, titled "New Test", collects metadata required for test creation:

| Field | Type | Required | Validation |
|-------|------|----------|------------|
| Test name | Text input | Yes | Required after trimming spaces, at most 255 characters; any characters allowed |
| Description | Textarea | No | Free-form text, optional |
| Tags | Free-form chip input | No | User types tags, displayed as removable chips |

**Tags Input**: The tags field uses a free-form chip input pattern:

- User types tag text and presses Enter to add
- Each tag displays as a removable chip
- Clicking chip × removes the tag
- Tags are accepted as typed: no server-side validation; the field also suggests the tags that other tests use

**Suite Assignment**: The dialog has no suite field:

- A saved test joins a suite from the Tests list, with the Add to Suite action

**Dialog Actions**: Two action buttons control the dialog:

| Button | Position | Behavior |
|--------|----------|----------|
| Cancel | Left | Closes dialog without saving, preserves canvas state |
| Create Test | Right (primary) | Validates inputs, initiates save operation |

**Loading States**: The dialog provides visual feedback during asynchronous operations following WAVE design patterns (see [Loading and empty states](../../ui-design/04-feedback/02-loading-and-empty-states.md)):

| Operation | Loading Indicator | Behavior |
|-----------|-------------------|----------|
| Opening dialog | None | The fields can be filled at once; the tags of other tests are suggested once they are read |
| Saving test | Create Test button spinner | The word stays and a small spinner comes before it, button disabled, maintains width |
| Save error | Button returns to normal | Error message appears in dialog footer |

The Create Test button follows the rule of every busy button (REQ-5.2.1.20 Busy Buttons): its word stays, the spinner comes before it, and the button keeps its width to prevent layout shift.

**Error Handling**: The dialog displays validation errors inline:

| Error Source | Display Location | Example |
|--------------|------------------|---------|
| Name empty | Below name field | "Test name is required" |
| Name duplicate | Below name field | "Test with name '&lt;name&gt;' already exists" |
| API error | Dialog footer | "Failed to save test. Please try again." |
:::

## Save your changes

::: basics
When the Test has a name, 'Save' stores your changes at once and asks nothing.

::: details
Every way to save stores the canvas and the variables together. This is true for 'Save' in the toolbar and for 'Save and Close'. It is also true for a save from the question that WAVE asks before it opens another Test. When you open the Test again, its variables are as you saved them.

After a save, nothing is marked as unsaved, and 'Save' is off until your next change.

A Block that is not complete can stop a save. [Checks before a run](10-check-a-test.md) tells what WAVE checks and how to fix it. When a save fails for another reason, a notice with the title 'Save Failed' shows the reason. Your work stays on the canvas, so you can save again.

To change the name, the description or the tags of a saved Test, click 'Edit' in the toolbar. 'Save' in the window 'Edit Test Info' saves only these, and not the canvas.

::: design
**REQ-5.2.1.35**

**State Synchronization**: After successful save:

- Canvas dirty state clears (Save button becomes disabled)
- Breadcrumb path updates from "Draft Workflow" to "{Test Name}"
- If the test was opened from a suite, breadcrumb shows "{Suite Name} / {Test Name}"
- Test ID stored in canvas context for subsequent updates

**REQ-5.2.1.22** Saving the Open Test

Every save of the open test writes its canvas and its variables together. Toolbar Save, Save and Close, the Save of the Workbench's switch question and the Save of the Tests page's switch question all go through the one save of the open test, so no way of saving leaves an added or edited variable behind, and reopening the test shows the variables as they were saved.

When a save of a saved test fails for a reason other than the checks, a notice titled 'Save Failed' shows the reason, and the work stays on the canvas.

The 'Edit' button of the toolbar opens the window 'Edit Test Info' for the name, the description and the tags of a saved test. Its 'Save' saves only these, not the canvas.
:::

## What a save keeps

::: basics
A save keeps your Blocks, their settings, their places on the canvas, the connections between them, and the variables.

::: details
| On the canvas | What the saved Test keeps |
|---|---|
| Blocks | The type and all settings of each Block, with the variables that it uses. |
| Places | The position of each Block, so the canvas looks the same when you open the Test again. |
| Connections | The order in which the Blocks run, with each branch and each point where branches meet. |
| Variables | The variables of the Test. |

::: design
**REQ-5.2.1.35**

**Model Transformation**: The save operation converts the React Flow canvas state to the backend Test model:

| Canvas Concept | Test Model Field | Transformation |
|----------------|------------------|----------------|
| Nodes array | workflow nodes | Each node keeps its type, parameters and position |
| Edges array | block connections | Edge graph preserves control flow structure (branching and convergence) |
| Node data | block configuration | Plugin type, parameters, variable bindings preserved |
| Node positions | layout metadata | X/Y coordinates stored for canvas restoration on load |

**Execution Ordering**: The transformation traverses the edge graph starting from the Start node. For control elements, child branches are captured within the control block's structure. Convergence edges (multiple sources to single target) indicate where branches rejoin the main flow.
:::

## Close a Test

::: basics
Click the cross in the toolbar to close the Test. If you have unsaved changes, WAVE asks if you want to save them or discard them.

::: details
With nothing unsaved and no results of a run on the canvas, the cross closes the Test at once. With unsaved changes, WAVE asks first:

| Button | What it does |
|---|---|
| 'Cancel' | You go on editing. |
| 'Discard and Stay' | Puts back the Test as you last saved it, with its variables, and keeps it open. 'Save' is then off. A Test that was never saved has no such state, so the button only closes the window, and your changes stay. |
| 'Discard and Close' | Drops your changes and closes the Test. |
| 'Save and Close' | Saves the Test and closes it. For a Test that was never saved, the window 'New Test' opens first. |

With unsaved changes and the results of a run on the canvas, the window 'Unsaved Changes & Execution State' has the same four buttons. The results go too when the Test closes.

After a run, WAVE also asks when nothing is unsaved, because a close clears the results from the canvas. The window 'Active Execution State' then has only 'Cancel' and 'Reset and Close'.

After the Test closes, the Workbench is empty and ready for new work.

::: design
**REQ-5.2.1.35**

**Close Button Behavior**: The toolbar Close button (×) behavior depends on canvas state:

| Canvas State | Close Action | Dialog |
|--------------|--------------|--------|
| No changes (clean) | Immediate close | None - the Workbench shows an empty draft |
| Unsaved changes (dirty) | Shows confirmation dialog | "Cancel" / "Discard and Stay" / "Discard and Close" / "Save and Close" |

**Close Confirmation Dialog**: When unsaved changes exist, the Close button presents four actions:

| Button | Behavior |
|--------|----------|
| Cancel | Keeps editing |
| Discard and Stay | Reverts the canvas to the last-saved state and keeps the workflow open |
| Discard and Close | Clears localStorage draft, the Workbench shows an empty draft |
| Save and Close | Saves the open test, or opens the New Test dialog when it was never saved, then closes on success |

**Closing Result**: After closing (by either method), the Workbench returns to a clean/draft state ready for new work. The previous draft is cleared from localStorage.

For a test that was never saved, Discard and Stay only closes the window, and every change stays.

**REQ-5.2.1.22**

Discard and Stay restores the saved variables together with the saved canvas, so the test is never marked saved while its variables still hold edits. It reloads the saved test the same way opening it does: a block height found in the saved test is dropped as on open ([Blocks on the canvas](04-blocks-on-the-canvas.md)), and Save stays disabled afterwards.

While the results of a run are on the canvas, Close also asks when nothing is unsaved. The window 'Active Execution State' has the buttons 'Cancel' and 'Reset and Close', and the second one clears the results and closes the test.

While both unsaved changes and the results of a run are there, the window has the title 'Unsaved Changes & Execution State' and the same four buttons. The results go too when the test closes.
:::

## Leave with unsaved changes

::: basics
You can go to another page of WAVE and come back: your work stays. With unsaved changes, WAVE asks before another Test takes the place of yours, and the browser asks before you close or refresh the tab.

::: details
With unsaved changes, it depends on what you do:

| What you do | What happens |
|---|---|
| Open another page of WAVE | WAVE asks nothing. The Test stays open in the Workbench, with your unsaved work. |
| Go back or forward in the browser, or open an address, to another Test or Function | WAVE asks the same question as when you [open another Test](01-open-a-test.md#ways-to-open-a-test) yourself. |
| Close or refresh the browser tab | The browser shows its own warning. |

The warning of the browser can come on every page of WAVE, because the Test stays open while you look at other pages. With nothing unsaved, there is no such warning.

::: design
**REQ-5.2.1.22**

**Navigation Protection**: What asks depends on whether the canvas would lose its place:

- Browser Back or Forward, or an address, that would replace the open Test or Function asks the same question as switching by hand
- Opening another page of WAVE asks nothing; the canvas keeps its unsaved work
- Closing or refreshing the browser tab shows the browser's own warning

The browser's own leave warning fires only while unsaved changes exist, on every page. With nothing unsaved, closing the tab or refreshing shows no warning; with unsaved changes on a saved test, the draft brings them back after a refresh as [Get unsaved work back](#get-unsaved-work-back) says.
:::

## Get unsaved work back

::: basics
The browser saves each change as a draft. After a refresh or a closed tab, open the Test again and your unsaved changes are there.

::: details
WAVE writes a draft in the browser on every change. The draft lasts through a refresh, a closed tab and a visit to another page.

| Draft | How many | When it goes away |
|---|---|---|
| Of a Test that was never saved | One | When you save the Test, or close it and discard your changes. 'New Test' on the Dashboard also deletes it, with no question, when the draft is not open in the Workbench at that moment. |
| Of a saved Test with unsaved changes | One for each Test | When you save the Test, discard your changes, click 'Keep saved version' or delete the Test. |

A draft holds the Blocks, their settings, the connections, the variables and your view of the canvas. Secret values come back too.

After a refresh or in a new tab, open the Workbench before you click 'New Test' on the Dashboard. The draft is then on the canvas again, and WAVE asks before it goes.

WAVE looks for the draft each time you open the Test: after a refresh, from its web address, from the Tests list, or when you switch from another Test. If nobody saved the Test after your last change, your changes come back with no question. The canvas shows the same part as before, and 'Save' is on.

Only one tab at a time can edit in the Workbench. [Work in the same Test](../13-ai-assistants/03-work-in-the-same-test.md) tells which one, also after a refresh or a closed tab.

::: design
**REQ-5.2.1.22** Drafts Across a Refresh

**Draft Persistence**: The Workbench keeps the unsaved work of the open canvas in the browser's localStorage, written on every change, so it survives a browser refresh, a tab close and navigation away:

| Draft | When it exists | What it holds |
|-------|----------------|---------------|
| Unsaved-test draft | A test that has never been saved is on the canvas | Workflow structure, element configurations, variables and their bindings, watched variables list, canvas view (pan and zoom); localStorage key `wave-workbench-draft`, one at a time |
| Saved-test draft | A saved test has unsaved edits | The same content, plus the test's id and the saved version the edits started from (the version the server reported when the test was loaded); one draft per saved test, kept beside the unsaved-test draft |

Secret values in a saved-test draft are stored the same way the unsaved-test draft stores them, so a restored secret never comes back empty. A saved-test draft is cleared when that test is saved, on Discard, on Keep saved version, and when the test is deleted.

**Restoring a Saved Test's Draft**: The draft is checked every time its test opens: a page refresh, the test's URL, the Tests list, or a switch from another test.

| Saved version on the server | Result |
|-----------------------------|--------|
| The version the edits started from | The edits come back silently, at the view the person left (Draft Canvas Viewport in [Open a Test](01-open-a-test.md)), with Save enabled |
| Newer (the test was saved again after the last edit) | The saved version shows on the canvas and the Workbench asks once with the Saved version is newer dialog |

New Test on the Dashboard asks nothing when the unsaved-test draft is not on the canvas, such as after a page reload on another page. It deletes that draft.
:::

## When the saved version is newer

::: basics
Sometimes a Test was saved again after your last changes, for example in another tab. WAVE then asks which one you want: the saved version or your changes.

::: details
The canvas shows the saved version, and the window 'Saved version is newer' asks once:

| Button | What it does |
|---|---|
| 'Keep saved version' | Deletes your draft. The saved version stays on the canvas, with nothing unsaved. The `Esc` key does the same. |
| 'Restore my edits' | Puts your changes back on the canvas, with 'Save' on. Your next save replaces the newer version. |

::: design
**REQ-5.2.1.22**

**Saved Version Is Newer Dialog**:

| Element | Value |
|---------|-------|
| Icon | AlertTriangle, `--color-warning-text`, on a warning-tinted round backdrop |
| Title | "Saved version is newer" |
| Body | "&lt;name&gt;" was saved again after your last edits. Restore your edits on the canvas, or keep the saved version and drop your edits. |
| Buttons, left to right | "Keep saved version" (secondary), "Restore my edits" (primary) |
| Focus order | Keep saved version, Restore my edits; initial focus on Restore my edits |
| Escape | Same as Keep saved version |

Keep saved version deletes the draft and leaves the saved version on the canvas with nothing unsaved. Restore my edits puts the edits on the canvas, at their stored view, with Save enabled; the next save writes them over the newer version.
:::

## Delete Tests while one is open

::: details
When you delete several Tests in the Tests list, the open Test can be one of them:

- When WAVE deletes the open Test, the Workbench becomes empty.
- When you did not select the open Test, it stays open with all unsaved changes.
- WAVE does not delete a Test that is running or paused. It stays open with all unsaved changes, and an error notice in the Tests list tells you.

::: design
**REQ-5.2.1.35** Deleting Tests While One Is Open

A bulk delete on the Tests list resets the Workbench's open test only when that test is among the tests actually deleted. A test that is running or paused is refused and stays ([Lists](../10-organize-tests/01-lists.md)); when the open test is the refused one, or was not selected, it stays open in the Workbench with every unsaved edit. The Tests list reports the refusal in an error toast (REQ-5.2.1.35 Refused Items of a Bulk Action in [Lists](../10-organize-tests/01-lists.md)).
:::
