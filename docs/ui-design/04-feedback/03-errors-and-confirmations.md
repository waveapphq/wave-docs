# Errors and confirmations

::: basics
WAVE tells you when something goes wrong and what you can do. It also asks before an action that is hard to undo.

::: details
What you see depends on what went wrong:

| What went wrong | What you see | What you can do |
|---|---|---|
| A value in a field is not valid | An error at the field | Correct the value, and the error goes away. |
| An action failed | A [notice](01-notices.md) in the corner of the page, or a line in the window where you started the action | Read the reason, and do the action again. |
| A page cannot load its data | An error in the place of the page | Read the explanation and click 'Try Again'. |
| A part of WAVE broke | A card in the place of that part | Load the part again. |

Before an action that is hard to undo, WAVE can open a [confirmation window](#the-confirmation-window). Nothing happens until you answer.

::: design
Every error in WAVE follows this pattern:

```mermaid
flowchart TD
    A[Error occurs] --> B{Error type?}

    B -->|Validation| C[Inline error on field]
    C --> D[User fixes input]
    D --> E[Error clears on valid input]

    B -->|Failed action| F[Toast notification]
    F --> G[Retry button available]
    G --> H{Retry succeeds?}
    H -->|Yes| I[Continue normally]
    H -->|No| J[Escalate: Contact support link]

    B -->|System| Q[Error page]
    Q --> R[Clear explanation]
    R --> S[Recovery action button]
```
:::

## When a part of WAVE breaks

::: basics
An error in one page does not stop the rest of WAVE. A card in the place of the page says 'Something went wrong'. Click 'Retry' to load the page again.

When the whole app stops, the card has the buttons 'Try Again' and 'Reload Page'.

::: details
WAVE keeps an error inside the part where it happened. How far the error goes decides which card you see:

- **One page breaks**: The card takes the place of the page and says 'Something went wrong', with the message of the error. Click 'Retry' to load the page again, or 'Go to Dashboard' to leave it. The rest of WAVE goes on.
- **The whole app breaks**: A card in the middle of the window says `This section encountered an error.`, also when the error comes back. Click 'Try Again' to show the app again, or 'Reload Page' to reload the page in the browser.

On the card for the whole app, 'Details' is closed at first. Open it to read the text of the error. The copy button in its corner copies that text, so you can report the problem.

::: design
**REQ-5.2.1.22** Error boundaries with recovery options

Error boundaries provide graceful degradation when JavaScript errors occur within the component tree, preventing a single component failure from crashing the entire application. These boundaries catch errors during rendering, in lifecycle methods, and in constructors of child components, displaying a fallback interface that communicates the problem and offers recovery paths. Error boundaries transform potentially catastrophic failures into recoverable situations, maintaining user trust and application stability.

**Component Architecture**: The error boundary system comprises two complementary components working together. The boundary component wraps sections of the application and catches errors that propagate from descendants. The fallback component renders when an error occurs, providing visual feedback and recovery actions.

**Boundary Placement Strategy**: Error boundaries should wrap logical application sections rather than individual components. Placing boundaries around major features, routes, and independent widgets prevents error propagation while avoiding excessive granularity that would fragment the user experience. A root-level boundary catches what nothing below it caught, and a route-level boundary isolates the failure of one page.

**Nested Boundary Behavior**: When error boundaries nest within each other, only the nearest ancestor boundary catches a given error, so an error inside one page does not take the whole application. If a nested boundary itself fails, the error propagates to the parent boundary, providing layered protection against cascading failures.

The card of one page has the title 'Something went wrong', the text `Failed to load this page. Try refreshing the page.` and the message of the error. It has the button 'Retry' and the link 'Go to Dashboard'.

**Error Card Anatomy**: An error that reaches the top of the application shows the error card, in the look of the blocked page card ([Blocked pages](04-blocked-pages.md#what-a-blocked-page-looks-like)). It carries a warning icon in the error color, one message, a folded Details disclosure and two buttons. The message is the same every time, whether the error is new or comes back: `This section encountered an error.` The card depends on no other part of the application, page navigation included, because any of them may be what failed.

| Element | Property | Value |
|---------|----------|-------|
| Card | Position | Centered in the window |
| Card | Width | 420px |
| Card | Padding | `space-6` (24px) |
| Card | Surface | `--color-bg-card`, 1px `--color-border-default`, `shadow-lg` |
| Icon | Color | `--color-error-text`, left of the message |
| Message | Font | `text-base` (16px), `font-semibold` (600), `--color-text-primary` |
| Disclosure | Label | "Details", folded by default |
| Secondary action | Label | "Try Again" |
| Primary action | Label | "Reload Page", rightmost |

**Recovery Actions**: The card offers both ways to recover at once and no link to another page.

| Action | Label | Behavior |
|--------|-------|----------|
| Retry | "Try Again" | Draws the application again |
| Reload | "Reload Page" | Reloads the page in the browser |

**Error Details**: Details opens to the error's own text, in the panel the blocked page card uses, with the same copy control in its corner. A long line wraps and stays clear of the copy control.
:::

## When data does not load

::: basics
When a page cannot get its data, an error takes the place of the page. Click 'Try Again' to load the data again.

::: details
A request that fails is not a broken part of WAVE, so neither of these cards shows. You see one of these instead:

- The page cannot show its records. An error fills the whole page and has the button 'Try Again'.
- The page shows, but other data that it needs did not load. WAVE [blocks the page](04-blocked-pages.md), because you could not trust it.

::: design
**REQ-5.2.1.22**

**Thrown Errors Versus Failed Reads**: An error boundary answers code that threw while rendering. A request that comes back as a failure is not that: the component is healthy, it simply has no data. Boundaries therefore never see failed reads, and a failed read never produces the boundary fallback. A page that cannot show its records falls to the full-page error state, and a page that renders but cannot be trusted because a supporting read failed is blocked as described in [Blocked pages](04-blocked-pages.md).

The full-page error state has the button 'Try Again', which reads the records again.
:::

## Save conflicts

::: details
Two programs can change the same item at the same time. To notice it, the [REST API](../../architecture/07-rest-api/index.md) gives a version mark, an ETag, with an item. A program can send the mark back when it saves the item. When the item changed on the WAVE host in between, the marks differ, and the save fails with a conflict error.

::: design
**Detection**: ETags (optimistic concurrency)
- Fetch entity → receive ETag
- Save → send ETag
- Mismatch → the save fails with a conflict error
:::

## What an error message says

::: basics
A good error message says in plain words what happened and what you can do. When WAVE knows the reason, the message says that too.

::: details
Every error message in WAVE must answer three questions:

1. What happened? The answer is clear and has no technical words.
2. Why did it happen? The message gives a reason only when WAVE knows it, and it does not guess.
3. What can you do? The answer is a next step that you can take.

A good message is `Couldn't save your test. Our servers are having trouble.`, with a way to try again. A bad message is `Error 500: Internal Server Error`.

::: design
Every error message must answer:
1. **What happened?** (Clear, non-technical description)
2. **Why?** (If we know - don't guess)
3. **What can you do?** (Actionable next step)

**Bad**: "Error 500: Internal Server Error"
**Good**: "Couldn't save your test. Our servers are having trouble. [Retry]"
:::

## The confirmation window

::: basics
Before WAVE deletes or overwrites something, a window can ask you first. Click 'Cancel' to go back, or the button with the name of the action to go on.

::: details
The window opens in the middle of the page. The page behind it goes dark, and you cannot use it until you answer. From top to bottom, the window shows an icon for the kind of action, a question, a text and two buttons:

| Button | Where it is | What it does |
|---|---|---|
| 'Cancel' | On the left | Closes the window and changes nothing. |
| The name of the action, such as 'Delete' | On the right | Does the action and closes the window. |

In most of these windows, a click beside the window does not close it, so you never answer by accident.

Every window in WAVE opens at once, at its final place and size. Only the page behind it fades: it takes 200 milliseconds to go dark. After you answer, the window goes away and the page is bright again, both at once. When your system is set to [reduce motion](../03-design-system/02-type-spacing-and-motion.md#turn-motion-off), it goes dark at once too.

::: design
**REQ-5.2.1.23** Confirmation dialogs for destructive actions

Confirmation dialogs protect users from unintended consequences of destructive actions by requiring explicit acknowledgment before proceeding. These modal interruptions appear when users initiate operations that cannot be easily undone, such as deletions, overwrites, or data resets. By introducing a deliberate pause and requiring conscious confirmation, the dialog pattern prevents accidental data loss while respecting user intent when actions are deliberate.

**Component Architecture**: The confirmation dialog system consists of a modal overlay component that presents a focused decision point. The dialog captures user attention by dimming the background content and centering the confirmation prompt. This modal pattern blocks interaction with the underlying interface until the user makes an explicit choice, ensuring the destructive action receives appropriate consideration.

**Component Anatomy**: A confirmation dialog comprises five coordinated elements that together communicate risk and facilitate informed decision-making. The icon provides immediate visual recognition of the action's severity through shape and color. The title states the action requiring confirmation in clear, direct language. The description elaborates on the consequences and permanence of the action, helping users understand what will happen. The confirmation button executes the destructive action when clicked. The cancel button dismisses the dialog without taking action, returning the user to their previous state.

**Visual Hierarchy**: The confirmation dialog centers both vertically and horizontally over the dimmed background, demanding attention without disorienting the user. The icon appears topmost as an immediate severity indicator, followed by the title, description, and action buttons in descending order. The destructive action button appears on the right following the platform convention for primary actions, while the cancel button appears on the left as the safe default escape path.

**Visual Integration**: Confirmation dialog components derive their appearance from the design system, using the small modal size to maintain focus on the decision at hand.

| Element | Property | Token |
|---------|----------|-------|
| Backdrop | Background | `--color-bg-overlay` |
| Container | Background | `--color-bg-elevated` |
| Container | Width | 400px (`sm` modal size) |
| Container | Max height | 90vh |
| Container | Padding | `space-6` (24px) |
| Container | Border radius | `rounded-xl` (12px) |
| Container | Shadow | `shadow-lg` |
| Icon | Size | `icon-xl` (24px) |
| Icon | Color | `--color-error-text` |
| Icon | Margin bottom | `space-4` (16px) |
| Title | Font size | `text-lg` (18px) |
| Title | Font weight | `font-semibold` (600) |
| Title | Color | `--color-text-primary` |
| Title | Margin bottom | `space-2` (8px) |
| Description | Font size | `text-sm` (14px) |
| Description | Font weight | `font-normal` (400) |
| Description | Color | `--color-text-secondary` |
| Description | Line height | 1.5 |
| Description | Margin bottom | `space-6` (24px) |
| Action group | Layout | Flex, justify end |
| Action group | Gap | `space-3` (12px) |
| Cancel button | Variant | Secondary |
| Cancel button | Size | Medium (40px height) |
| Confirm button | Variant | Danger |
| Confirm button | Size | Medium (40px height) |

**Interaction Behavior**: The confirmation dialog supports deliberate dismissal paths. Clicking the cancel button dismisses the dialog without action. Clicking the confirm button executes the destructive action and closes the dialog. Pressing the Escape key does not dismiss the dialog. The backdrop does not dismiss the dialog when clicked, ensuring users make an explicit choice through the provided buttons rather than accidentally dismissing by misclick.

**Animation Behavior**: Every window, a confirmation dialog included, appears at once at its final place and size, with no movement, no growing and no fading of the window itself. The page behind a window that blocks it darkens over 200 milliseconds, which signals the interruption. On dismissal, the window and the darkening go at once. Focus transfers to the dialog on open and returns to the triggering element on close.

**Reduced Motion Support**: When users prefer reduced motion, the page behind a confirmation dialog darkens at once too, without a fade. The window itself appears at once for everyone. Focus management and interaction behavior remain unchanged, ensuring full functionality without motion that may cause discomfort.
:::

## When WAVE asks first

::: basics
WAVE asks when you could lose work, such as a whole Test or changes that you did not save. It does not ask before you delete a Block, because you can undo that.

::: details
Two things decide whether WAVE asks: how much you could lose, and whether [Undo](../../guide/05-workbench/08-undo-and-redo.md) brings it back.

| What you do | Does WAVE ask? |
|---|---|
| Delete a Block, or an item of a list in its settings | No. Undo brings it back. |
| Delete a variable | Yes, although Undo can bring it back. |
| Delete another small item that Undo does not bring back, such as one artifact | Yes |
| Delete Tests, Suites or Regressions, one or several | Yes. Undo does not bring them back. |
| Delete a run with its artifacts and reports | Yes. Undo does not bring it back. |
| Delete all artifacts of a run, or of several runs | Yes, and you [type a phrase](#type-a-phrase-to-confirm). |
| Delete an environment that a connection profile uses | Yes, and you [type its name](#type-a-phrase-to-confirm). |
| Delete several environments, when a profile uses at least one of them | Yes, and you [type a word](#type-a-phrase-to-confirm). |
| Delete several items of another list | Yes |
| Overwrite data | Yes |
| Reset, start a new run, or close a Test or a Function | Yes, when you could lose something. [Clear a run and its files](#clear-a-run-and-its-files) tells when. |
| Discard changes that you did not save | Yes. In most cases, the window also offers to save them, such as when you [close a Test](../../guide/05-workbench/09-save-a-test.md#close-a-test). |

::: design
**REQ-5.2.1.23**

**Confirmation Policy**: Not all destructive actions require confirmation dialogs. The decision depends on whether the operation supports undo functionality and the significance of the data being affected.

| Action Type | Undo Support | Confirmation Required | Rationale |
|-------------|--------------|----------------------|-----------|
| Simple/leaf deletion (plugin, list item) | Yes | No | Undo provides recovery path; confirmation adds friction without safety benefit |
| Simple/leaf deletion | No | Yes | No recovery path; confirmation prevents accidental loss |
| Variable deletion | Yes | Yes | Scope of impact warrants explicit acknowledgment despite undo |
| Container deletion (test, suite, regression), one or several | No | Yes | No recovery path; confirmation prevents accidental loss |
| High-value data deletion (artifacts, reports) | N/A | Yes, with type-to-confirm | Industry-standard protection for significant stored data |
| Reset/Clear form settings | Yes | No | Undo restores previous state |
| Reset/Clear form settings | No | Yes | Standard confirmation sufficient for restorable settings |
| Overwrite existing data | Yes | Yes | User should acknowledge replacement even with undo |
| Discard unsaved changes | N/A | Yes | Work in progress cannot be recovered |

Undo functionality must be supported for all operations where technically feasible. The undo system should maintain a history stack allowing users to reverse recent actions.

| Action | Confirmation |
|--------|--------------|
| Delete a run with its artifacts and reports | Standard confirmation |
| Delete an environment that a connection profile uses | The user types the name of the environment |
| Discard unsaved changes | In most cases, the window also offers to save them |

:::

### Clear a run and its files

::: basics
A reset, a new run, and closing a Test can delete the files of the last run. WAVE asks first and says how many go. 'Reset' always asks, and you pick what it clears.

::: details
A run leaves its results on the canvas, lines in the Console, and [files](../../guide/11-results/03-artifacts.md). WAVE asks before you lose them. The windows are the same for a Test and for a Function that you opened on its own.

WAVE does not warn about a run that it keeps as an [execution](../../guide/11-results/01-past-runs.md), because the files stay with that run.

**Reset**: The 'Reset' button, and 'Reset' in the menu of the canvas, always open the window `Reset Session?`. In a tab that only watches, the window has only 'Run State' and 'Console Logs', and the reset clears that tab alone. With the option 'Reset State on Run' on, a Run or a Debug from the toolbar opens it too. A run from the right-click menu or from the window of a Block does not. You pick what to clear:

| Choice | What it clears | At first |
|---|---|---|
| 'Run State' | The results, the statuses and the runtime values of the Blocks. | On, and you cannot turn it off |
| 'Console Logs' | All lines in the Console. | On |
| 'Variable Values' | The values that were set in the Variable Manager. They go back to Initial. | On |
| 'Input Values' | The values that you typed for the inputs of a Function. You see this choice only for a Function that you opened on its own. | Off |
| 'Files' | The files in `artifact://`, for good. The files in `testdata://` stay. You see this choice only when there are files. | On |

What you do not tick stays, and it is there for the next run. 'Cancel' clears nothing and starts nothing. To go on, click 'Reset'. Before a run, the button is 'Reset and Run' or 'Reset and Debug'.

Before a run, the window also has the box `Don't ask again until this Test is closed`. Tick it, and the next runs use the same choices without a question. The 'Reset' button still asks every time. When there is nothing to reset, such as before the first run, the run starts at once.

**A new run**: The window `Delete the Last Run's Files?` opens before a run that would delete the files of the last run. You see it in two cases:

- You click Run or Debug in the Workbench, and 'Reset State on Run' is off.
- You start a run outside the Workbench, from a list, from the page of an item or with 'Re-run'. The option does not matter then. The files are those of the Test or the Function that is open in the Workbench.

The window has its own box `Don't ask again until this Test is closed`, which does not change the box of the reset. With no files, the run starts at once. A run that an AI assistant starts does not ask.

**Close**: With nothing changed and no finished run, a Test or a Function closes at once. Otherwise, the window depends on what you could lose:

| What you have | Title | Buttons |
|---|---|---|
| Changes that you did not save | 'Unsaved Changes' | 'Cancel', 'Discard and Stay', 'Discard and Close', 'Save and Close' |
| Such changes, and a finished run | 'Unsaved Changes & Execution State' | The same four |
| A finished run only | 'Active Execution State' | 'Cancel', 'Reset and Close' |

For a Function, the titles say 'Unpublished Changes', and the last button is 'Publish and Close'. It opens the publish window first. 'Cancel' there takes you back to the Function, with your changes. Changes in an open settings window count too. When files go, the window says how many.

After the close, the Console, the results and the files are gone, and the next Test or Function starts empty.

**Open something else**: WAVE asks in the same way when you open another Test or Function, or click 'New Test'. For a Test with changes, the window offers 'Save & Open New' or 'Save & Create Test'. For a Function, it offers 'Publish & Open New' or 'Publish & Create Test'.

::: design
**Clearing a run and its files** (ARTIF-17): Resetting, starting a new run, closing and switching can all remove what the last run left, its files included. None of them deletes a file without a word. The windows below serve a Test and a Function opened on its own alike; where they name one of the two, the text names what is open. A run that is stored as an execution never warns, because its files stay in the permanent artifact zone. A count of one reads `1 file`.

**Reset window** (RESET-1 to RESET-4): The Reset button and Reset in the canvas menu always open it. A Run or Debug from the toolbar, its Scope and All choices included, opens it too while Reset State on Run is on, after validation passed. A run from the right-click menu or a Block's editor never does.

| Element | Text or behavior |
|---------|------------------|
| Title | `Reset Session?` |
| `Run State` | `Block results, statuses and runtime values.` Ticked and locked |
| `Console Logs` | `All lines in the console.` Ticked at first |
| `Variable Values` | `Values set in the Variable Manager go back to Initial.` Ticked at first |
| `Input Values` | `Values typed for this Function's inputs.` Not ticked at first; only for a Function opened on its own |
| `Files` | `<N> files in artifact:// will be permanently deleted. testdata:// remains intact.` Ticked at first; only when there are files |
| Box, before a run only | `Don't ask again until this Test is closed`, for a Function `Don't ask again until this Function is closed` |
| Buttons | `Cancel`, then `Reset`, before a run `Reset and Run` or `Reset and Debug` |

In a tab that only watches another holder's session, the window has the rows Run State and Console Logs only, and no box. Reset then clears that tab alone, with nothing sent to the server (RESET-8).

What is not ticked stays: kept lines stay in the console, kept values go into the next run and kept files are there for it. Cancel clears nothing and starts nothing. A run that is refused clears nothing either. With the box ticked, the choices made hold for the next runs until the Test or Function is closed; the Reset button asks every time. With nothing to reset, on the first run and on a run after a reset, while the Reset button is disabled, the run starts at once with no window.

**File window** (RESET-5 to RESET-7): A run that would delete the last run's files asks first. It shows for a Run or Debug in the Workbench with Reset State on Run off. It also shows for a run a person starts outside the Workbench, from a list or detail page or with Re-run, whatever that option says, after Run is pressed in the Run window; "this Test" is then the Test open in the Workbench. With no files the run starts at once, and a run an assistant starts goes on without asking.

| Element | Text or behavior |
|---------|------------------|
| Title | `Delete the Last Run's Files?` |
| `artifact://` row, trash icon | `<N> files will be permanently deleted` |
| `testdata://` row, check icon | `Remains intact` |
| Box | The same as in the Reset window. It is kept apart from that one: ticking one never silences the other |
| Buttons | `Cancel`, then `Run` or `Debug` |

**Close window** (CLOSE-1 to CLOSE-4): Closing a Test and closing a Function opened on its own use the same window and rules. With nothing changed and no finished run the canvas closes at once, for a Function in edit mode too. Changes in an open settings window count as unsaved, or unpublished, changes.

| State | Title | Text | Buttons |
|-------|-------|------|---------|
| Test, changes | `Unsaved Changes` | `"<name>" has unsaved changes.` | `Cancel`, `Discard and Stay`, `Discard and Close`, `Save and Close` |
| Test, changes and a finished run | `Unsaved Changes & Execution State` | `"<name>" has unsaved changes. Closing also clears the results of its last run.` | The same |
| Function, changes | `Unpublished Changes` | `"<name>" has unpublished changes.` | `Cancel`, `Discard and Stay`, `Discard and Close`, `Publish and Close` |
| Function, changes and a finished run | `Unpublished Changes & Execution State` | `"<name>" has unpublished changes. Closing also clears the results of its last run.` | The same |
| Either, a finished run only | `Active Execution State` | `Closing clears the results of the last run of "<name>".` | `Cancel`, `Reset and Close` |

A Test never saved reads `This Test` in place of the quoted name. When files go with the run, the window shows the two rows of the file window, `artifact://` and `testdata://`. Publish and Close opens the publish window first; Cancel there returns to the Function with its changes. Escape is Cancel, and a click outside does nothing.

**Switch window** (CLOSE-5): Opening another Test or Function, or New Test, while the open one has changes or a finished run asks the same way, with the two file rows when files go. For a Function with unpublished changes the titles are `Unpublished Changes in Workbench` and `Unpublished Changes & Execution State`, the first sentence says "unpublished changes", and the second reads `To open a different workflow, publish or discard the pending changes.` or, for New Test, `To create a new test, publish or discard the pending changes.`; for a Test both read `save or discard` in place of `publish or discard`, and after a run ` The execution results will be reset.` follows. Where a Test offers `Save & Open New` or `Save & Create Test`, a Function offers `Publish & Open New` or `Publish & Create Test`, which opens the publish window first.

**After closing**: Whichever way the canvas closes, the console, the run status and results and the files of what was open are gone, so the next one starts empty (REQ-3.4.2.7).

**Wording**: These windows name the Test or Function and never address the reader.
:::

## What the question says

::: basics
The question names the item, so you can check that you picked the right one. The text below it says what you lose.

::: details
Each kind of action has its own question and its own button:

| Action | Question | What the text tells you | Button |
|---|---|---|---|
| Delete one item | `Delete {item}?` | What you lose, and that it is for good. | 'Delete' |
| Delete several items | `Delete {count} items?` | How much goes, and whether you can get it back. | 'Delete All' |
| Reset | `Reset {scope}?` | What is reset. | 'Reset' |
| Overwrite | `Overwrite {item}?` | Which data is replaced. | 'Overwrite' |
| End a session | `Disconnect {target}?` | What stops for the other side. | 'Disconnect' |

An action that fits none of these can have its own words. An example is `Remove Secret Protection?` with the button 'Remove & Delete Value'.

For one item, the question has its name in quotation marks. The text can add what belongs to the item, such as its type or its path. It states the facts, such as `This action cannot be undone.`

For several items, the question has their number. It counts every item that you selected, also those on other pages of the list or hidden by a search. The window can also list names. [Delete several items](../../guide/10-organize-tests/01-lists.md#delete-several-items) tells which names each list shows.

::: design
**REQ-5.2.1.23**

**Dialog Variants**: Different destructive actions require appropriately tailored confirmation messaging to communicate specific consequences.

| Action Type | Icon | Title Pattern | Description Focus | Confirm Label |
|-------------|------|---------------|-------------------|---------------|
| Delete item | Trash | "Delete {item}?" | Permanence, what will be lost | "Delete" |
| Delete multiple | Trash | "Delete {count} items?" | Scope of deletion, recovery options | "Delete All" |
| Reset/Clear | RefreshCw | "Reset {scope}?" | What will be reset, default state | "Reset" |
| Overwrite | AlertTriangle | "Overwrite {item}?" | What will be replaced, existing data | "Overwrite" |
| Discard changes | X | "Discard changes?" | Unsaved work that will be lost | "Discard" |
| Remove connection | Unlink | "Disconnect {target}?" | Impact on dependent features | "Disconnect" |

**Content Guidelines**: Confirmation dialog copy should be clear, specific, and honest about consequences. Titles use a question format ending with a question mark, naming the specific item or items affected. Descriptions provide concrete information about what will happen, avoiding vague warnings. The tone remains neutral and informative rather than alarming or apologetic. Technical identifiers like test names or file paths should appear in the description when they help users confirm they selected the correct item.

| Element | Pattern | Example |
|---------|---------|---------|
| Title | Action + specific target | "Delete 'Authentication Test'?" |
| Description | Consequence + permanence | "This test and its 12 blocks will be permanently removed. This action cannot be undone." |
| Cancel button | Neutral escape | "Cancel" |
| Confirm button | Active verb matching action | "Delete" |

An action that fits none of these types has its own words, such as "Remove Secret Protection?" with the button "Remove & Delete Value".

**Item Identification**: When confirming deletion of a specific item, the dialog should display identifying information that helps users verify they selected the correct target. For named items, the title includes the item name in quotes. For items with additional context like parent containers or types, the description may include this information. Visual indicators like icons matching the item type reinforce recognition. This specificity prevents the common error of confirming deletion of the wrong item in a list.

**Bulk Action Handling**: When confirming destructive actions on multiple items, the dialog communicates the scope clearly. The title includes the count of affected items. Every selected item counts, those on other pages of the list or hidden by a search included. What each list asks, and which selected items it names, is given in REQ-5.2.1.35 Question Before a Mass Delete ([Delete several items](../../guide/10-organize-tests/01-lists.md#delete-several-items)). The confirm button label reflects the plural nature of the action.
:::

## Type a phrase to confirm

::: basics
For some deletes, you must type a phrase before the button works. This protects important data that you cannot get back, such as the artifacts of a run.

::: details
WAVE asks for a phrase in these cases:

| What you delete | What you type |
|---|---|
| All artifacts of a run, or of several runs at once | `delete` |
| One [environment](../../guide/14-settings/index.md#environments) that a connection profile uses | The name of the environment |
| Several environments, when a connection profile uses at least one of them | `delete` |

The window has a field, and a line above it says what to type. The button stays off until your text is exactly the same, with the same capital and small letters. When you leave the field with a wrong text in it, its border turns red.

::: design
**REQ-5.2.1.23**

**Type-to-Confirm Protection**: Type-to-confirm is reserved for operations with significant, permanent impact that align with industry-standard dangerous actions. This additional protection layer applies to deletion of high-value data entities that represent substantial user investment or cannot be recreated.

| Requires Type-to-Confirm | Standard Confirmation Only |
|--------------------------|---------------------------|
| Delete artifact (test execution results) | Clear form settings |
| Delete report | Reset profile preferences |
| Bulk delete of artifacts | Clear filters |
| | Remove single list item |
| Bulk delete of environments when a profile uses at least one of them | Discard unsaved changes |
| | Any other bulk delete on a list; delete one test, suite or regression |

The dialog includes a text input field where users must type a specific confirmation phrase before the confirm button becomes enabled. This friction ensures users consciously acknowledge the permanence of their action for significant data deletions.

| Element | Property | Token |
|---------|----------|-------|
| Input field | Height | 40px (medium) |
| Input field | Margin top | `space-4` (16px) |
| Input field | Border | 1px solid `--color-border-default` |
| Input field | Border (invalid) | 1px solid `--color-error-border` |
| Input field | Border radius | `rounded` (4px) |
| Instruction text | Font size | `text-sm` (14px) |
| Instruction text | Color | `--color-text-secondary` |
| Instruction text | Margin bottom | `space-2` (8px) |
| Confirm phrase | Font weight | `font-semibold` (600) |
| Confirm phrase | Font family | Monospace ([Type, spacing and motion](../03-design-system/02-type-spacing-and-motion.md)) |
| Confirm button | State | Disabled until input matches |

The confirmation phrase is the word `delete` for a deletion of artifacts or a bulk delete of environments in use, and the item name for a single item, such as one environment that is in use (SETTINGS-12). The instruction text clearly states what the user must type, displaying the required phrase in monospace font for clarity. The confirm button remains disabled with reduced opacity until the input exactly matches the required phrase, case-sensitive.

The border turns to the invalid color when the user leaves the field with a wrong text in it.
:::

## Answer with the keyboard

::: basics
You can answer with the keyboard alone. 'Cancel' has the focus first, so when you press `Enter` by accident, nothing is deleted. In a window that asks for a phrase, the field for the phrase has the focus first.

::: details
When the window opens, the focus is on 'Cancel'. When you must type a phrase, it is in the field.

| Key | What it does |
|---|---|
| `Tab` | Goes to the next field or button. After the last one, it goes back to the first. |
| `Shift+Tab` | Goes to the one before. From the first one, it goes to the last. |
| `Enter` | Presses the button that has the focus. In the field, it confirms when the phrase is right. |
| `Esc` | Does nothing in most of these windows, so the window stays open. In a window that asks before you close a Test or a Function, or open another one, it works as 'Cancel'. |

The focus stays inside the window while it is open. When the window closes, the focus goes back to where you were on the page.

::: design
**REQ-5.2.1.23**

**Keyboard Navigation**: The confirmation dialog supports full keyboard operation for accessibility. When the dialog opens, focus moves to the cancel button as the safe default, ensuring accidental Enter presses do not trigger the destructive action. For type-to-confirm dialogs, focus moves to the confirmation input field instead, allowing immediate typing. Tab cycles focus between interactive elements within the dialog, trapping focus until the dialog closes. Pressing Escape leaves the dialog open. Pressing Enter activates the currently focused button, or submits the form if focus is on the input field and the confirm button is enabled. This focus management ensures keyboard users can navigate the dialog efficiently and safely.

**Focus Trap Behavior**: While the confirmation dialog is open, focus remains trapped within the dialog boundaries. Tabbing from the last focusable element cycles back to the first, and shift-tabbing from the first element cycles to the last. This focus containment prevents users from interacting with the obscured background content and maintains the modal nature of the interruption. When the dialog closes, focus returns to the element that triggered the dialog, maintaining orientation within the page.
:::
