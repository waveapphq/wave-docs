# Open a Test

::: basics
When you open a Test, the Workbench loads it and shows its Blocks on the canvas. A cover hides the canvas until everything is in its place.

::: details
Opening a Test puts its flow on the canvas of the [Workbench](index.md), ready to change or to run. While WAVE gets the canvas ready, a cover with a message lies over it. You never see a Test that is only partly loaded.

::: design
**REQ-3.1.1.12** Workbench loading experience with centered canvas initialization

The canvas loading experience ensures that users see a polished, professional transition when opening the workbench - whether loading an existing test, restoring a draft, or starting a blank canvas. The experience eliminates visual flicker from intermediate states and provides clear feedback during asynchronous preparation.
:::

## Ways to open a Test

::: basics
Click a Test in the list of Tests or in a Suite to open it. You can also go back to work that you did not save, or watch a Test that runs now.

::: details
| What you open | How | What WAVE loads |
|---|---|---|
| A saved Test | [Click it in a list](../03-create-a-test.md#find-and-open-a-test), or use its address: `/workbench?editTest=` with the ID of the Test after it | The Test as it was saved, or your [draft](09-save-a-test.md#get-unsaved-work-back) of it |
| A new Test that you did not save | Open the Workbench while your browser holds a draft | The draft |
| A Test that runs now | Click 'View Running' or 'Re-run' for a run, open the Workbench from the sidebar, or load the page again | The Test of that run |
| An empty canvas | Open the Workbench with no open Test and no draft | Only Start and the dashed box for your first Block |

The Workbench holds one Test at a time. When the open Test has unsaved changes, WAVE asks before it opens another one:

| Button | What it does |
|---|---|
| 'View Pending Workflow' | Takes you back to the open Test, with your changes. |
| 'Discard & Open New' | Drops your changes and opens the other Test. |
| 'Save & Open New' | Saves your changes and opens the other Test. For a Test that was never saved, the window 'New Test' first asks for a name. |

On the 'Tests' page, 'Save & Open New' does not save a Test that was never saved. Click 'View Pending Workflow' there, and save the Test in the Workbench first.

WAVE also asks when the results of a run are on the canvas, because they go when another Test opens. Click 'Reset & Open New' to go on. When you click 'New Test' in the list of Tests, the buttons say 'Create Test' in place of 'Open New'. While a Test runs, you must stop it before you open another one.

::: design
**REQ-3.1.1.12**

**Loading Scenarios**: Four distinct scenarios require coordinated loading behavior:

| Scenario | Trigger | Data Source | Centering Strategy |
|----------|---------|-------------|-------------------|
| Existing test | Navigate to `/workbench?editTest={testId}` | API fetch | Fit view on all workflow blocks on the first open after the test was closed; otherwise the view the person left |
| Draft restoration | Navigate to `/workbench` with saved draft, or open a saved test that has a draft | localStorage | Restore saved viewport position |
| Running test | View Running, Re-run, the sidebar link to a live run, or a reload during a live run | Session recovery, then API fetch of the running test | As for an existing test |
| Blank canvas | Navigate to `/workbench` with no draft | None | Center on Start node and onboarding area |

Before another test opens over unsaved changes, a dialog offers View Pending Workflow, Discard & Open New and Save & Open New. After a run with nothing unsaved, the choices are View Pending Workflow and Reset & Open New. For New Test on the Tests list, the labels end with Create Test in place of Open New. While a test runs, the dialog only says to stop it first.

For a test that was never saved, Save & Open New in the Workbench first opens the New Test dialog.
:::

## While the Test loads

::: basics
A message on the canvas tells you to wait, such as `Loading test…`. When the Test is ready, the message goes and the Blocks appear.

::: details
The cover lies over the canvas only. The palette, the Variable Manager and the Console keep their place, and you can use them while the canvas loads. The message says what WAVE does:

| Message | What WAVE does |
|---|---|
| `Loading test…` | Loads a saved Test. |
| `Preparing workbench…` | Brings back a draft, or gets an empty canvas ready. |

The cover fades out when all Blocks and connections are in their place, so nothing jumps after that. When your system asks for less motion, the cover goes at once, without the fade.

The breadcrumb bar shows only the Test that loads, never the one that was open before. A gray bar holds the place of the name until the Test is loaded. The status is 'Idle', or the status of the run when the Test runs now.

::: design
**REQ-3.1.1.12.1** Loading overlay during test fetch and canvas preparation

A loading overlay covers the canvas area during the preparation phase, providing visual feedback while hiding unready content underneath. The overlay communicates what is happening and prevents interaction with partially loaded state.

**Overlay Structure**: The overlay sits above the canvas content within the canvas panel boundaries. It does not cover the toolbar, breadcrumb bar, palette, or variable manager - only the workflow canvas area where blocks and edges render. The overlay consists of a semi-transparent backdrop with a centered loading indicator and contextual message.

**Loading Indicator**: The overlay uses the large spinner variant (40px diameter, 3px stroke) from the [feedback patterns design](../../ui-design/04-feedback/02-loading-and-empty-states.md). The spinner provides clear activity indication at a size appropriate for the canvas area. Below the spinner, a text message describes the current activity.

**Contextual Messages**: The message adapts to the loading scenario to set accurate expectations:

| Scenario | Message |
|----------|---------|
| Fetching existing test | "Loading test…" |
| Restoring draft | "Preparing workbench…" |
| Initializing blank canvas | "Preparing workbench…" |

**Overlay Visual Treatment**: The overlay uses design system tokens for consistent theming:

| Element | Property | Token/Value |
|---------|----------|-------------|
| Backdrop | Background | `--color-bg-card` at high opacity |
| Backdrop | Position | Absolute, fills canvas panel |
| Spinner | Size | Large (40px) |
| Spinner | Color | `--color-primary` |
| Message text | Font size | `text-sm` (14px) |
| Message text | Color | `--color-text-muted` |
| Message text | Spacing above spinner | `space-3` (12px) |

**Overlay Timing**: The overlay appears immediately when the canvas page mounts, before any asynchronous work begins. It remains visible throughout the entire preparation phase - data fetching, block creation, layout calculation, and viewport adjustment. The overlay only dismisses after the canvas is fully ready for interaction.

**REQ-5.2.1.25** While a Test Opens

While a test loads into the Workbench, the bar shows only that test, never the name or the status of the test or draft that was open before it. The test segment keeps its Test icon and shows a skeleton bar where the name goes; the name replaces the bar once the test has loaded.

| Element | While the test loads |
|---------|----------------------|
| Test segment | Test icon, then a skeleton bar 16 pixels high and 128 pixels wide, rounded, `--color-bg-muted` with the shared skeleton shimmer (static under reduced motion), hidden from screen readers |
| Status indicator | The loading test's own status: "Idle" for a plain open, or the status of its run when session recovery finds a live run of that test |
| Right cluster | Test Data, Artifacts and Reset as for the loaded test |

Because the chip already reads the status the test will show once loaded, nothing in the bar flashes when the loading cover lifts.
:::

## Which part of the canvas you see first

::: basics
When you open a saved Test, WAVE zooms out to show all its Blocks, or as many as fit. When you go to another page of WAVE and come back, you see the part of the canvas that you left.

::: details
| What you open | What the canvas shows |
|---|---|
| A draft | The position and the zoom that you left. When the draft holds no view, WAVE fits the Blocks into the canvas. |
| A saved Test, for the first time after you closed it | All Blocks, or as many as fit at a zoom of 25%. |
| A saved Test that you come back to from another page or from inside a Function | The view that you left. |
| An empty canvas | Start, with the dashed box for your first Block under it. |

A reload of the page forgets the view of a saved Test that has no draft. WAVE then fits the Blocks into the canvas again.

::: design
**REQ-3.1.1.12.2** Canvas centered on Start node for blank/draft workflows

When the canvas opens with no existing test data, the viewport centers on the Start node and onboarding area to provide immediate visual orientation. Users should see the workflow entry point and instructional content without needing to pan or zoom.

**Blank Canvas Centering**: For a fresh workbench with no draft, the viewport positions to show the Start node prominently with the onboarding placeholder visible below it. The view should encompass the Start node, ghost connector, and placeholder block within the visible canvas area with comfortable padding around the group.

**Start Node Geometry**: The Start node is 100 pixels wide, with its label centered, and its center is x 0, the line the flow descends on (CANVAS-248). The onboarding placeholder is centered under it on the same line, so the ghost connector runs straight down. Every Test shares this geometry: a Test built from a recipe lays its main line on x 0, so the link from Start to its first block is straight, and Quick Insert's Enter under Start centers the new block on x 0 (CANVAS-249).

**Draft Canvas Viewport**: For draft restoration, the saved viewport position (pan offset and zoom level) is restored exactly as the user left it. No automatic centering or fit-view adjustment occurs, preserving the user's spatial context. This holds for the draft of an unsaved test and for the draft of a saved test alike; only a draft that stored no view is fitted.

**Existing Test Centering**: When a test opens for the first time after it was closed, a fit-view operation adjusts the viewport to show all workflow blocks with the one Fit View padding (REQ-3.1.1.1 Canvas Navigation). This ensures the user sees the complete workflow structure upon opening, regardless of how many blocks exist or their spread. Coming back to the same test while the page stays loaded, from another WAVE page or from a Function's body, shows the view the person left, with no fit; a reload of the page fits again ([When the View Changes by Itself](03-place-and-connect-blocks.md#when-the-view-moves-by-itself)).

A fit stops at a zoom of 25%, so a very large test shows only in part.

**Centering Priorities**: The centering strategy follows a clear priority order:

| Priority | Condition | Action |
|----------|-----------|--------|
| 1 | Draft exists with saved viewport | Restore exact viewport |
| 2 | Test loaded from API | Fit view on all blocks on the first open after the test was closed; otherwise restore the view the person left |
| 3 | Blank canvas (no draft, no test) | Center on Start node area |
:::

## Open a Test that runs now

::: basics
You can open a Test while it runs, and also load the page again during a run. The canvas appears when WAVE has found the run and loaded its Test.

::: details
Every [way to open a Test that runs](#ways-to-open-a-test) works the same. The cover stays until WAVE has found the run and the canvas shows its Test. Until then, you see neither an empty canvas nor the Test that was open before. [Watch a run](../09-run-and-debug/04-watch-a-run.md) tells what the canvas shows then.

::: design
**REQ-3.1.1.12.4** No visual flicker of intermediate canvas states

**Opening a Running Test**: View Running, Re-run, the sidebar link to a live run and a reload during a live run all reveal the canvas the same way. The loading cover stays up until session recovery has found the run and the running test has loaded and been positioned, so the blank "Draft Workflow" canvas, or the test that was open before, never shows under or after the cover. Every reveal path, a blank-canvas fit and a draft restore included, waits for session recovery and for the load of the test it recovers. Only the latest load can reveal the canvas: a fit asked for before a newer load started never ends the loading state.
:::

## When Suite variables do not load

::: basics
A Test can use variables of its Suites. When WAVE cannot load them, it shows a card with the button 'Try Again'.

::: details
WAVE reads the Suites of the open Test again each time you come back to the Workbench. It also reads the variables of these Suites and of their Regressions, as it does when you open the Test. The same happens in a tab that [watches another session](../13-ai-assistants/03-work-in-the-same-test.md), when you come back to it or when that session moves to another Test.

When this fails, a card says `Could not load suite variables`. Click 'Try Again', and WAVE uses the Suites when they load. When the Test itself is gone, you see the window 'No Longer Available' instead. A tab that watches another session drops the Suites and variables of that Test instead, and goes on showing the session.

::: design
**REQ-3.1.1.12**

**Suites of the Open Test**: When a person returns to the Workbench with a saved test open, in a tab that holds the session or in one that only watches, and when a frame switches a watching tab to another test, the Workbench reads that test's suites and its suite and regression variables again, as opening the test does. A failed read shows the shared retry card over that data, "Could not load suite variables", never a toast ([Blocked pages](../../ui-design/04-feedback/04-blocked-pages.md)), and Try Again applies the suites once they load. A read that finds the test gone leads to the deleted-test handling, as every read or write of the open test does ([When the Test was deleted](#when-the-test-was-deleted)): the No Longer Available dialog, or, in a watching tab, dropping that test's suites and variables while it goes on mirroring (REQ-5.2.7.15).
:::

## When the Test was deleted

::: basics
Someone can delete a Test while you have it open. WAVE then shows the window 'No Longer Available'. When you have unsaved changes, you can save them as a new Test.

::: details
A Test can be deleted in the list of Tests in another tab, or by an [AI assistant](../13-ai-assistants/index.md) through MCP. The window 'No Longer Available' says `Test "x" was deleted.`, with the name of your Test. It opens the next time WAVE reads or saves the Test:

- You open or reload the Test.
- You click 'Save', 'Run', 'Debug' or 'Discard and Stay'.
- You reveal a credential in the window of a Block, or values in the Variable Manager.
- You open the files under 'Test Data'.

A run can also fail to start because its environment was deleted. Then [a window for the environment](../09-run-and-debug/03-run-suites-and-regressions.md#when-something-that-you-picked-was-deleted) opens, not this one. A tab that watches another session never shows the window.

With unsaved changes, the window has three buttons:

| Button | What it does |
|---|---|
| 'Discard changes' | Clears the canvas and starts a new draft. |
| 'Keep on canvas' | Keeps your work on the canvas as an unsaved draft, `Draft Workflow`. The draft has no link to the deleted Test. The `Esc` key or a click outside the window does the same. |
| 'Save as new test' | Opens the window 'New Test' with the name of the deleted Test filled in. Click 'Create Test' to create the Test from the canvas and open it. When you click 'Cancel', your work stays on the canvas as an unsaved draft. |

When the name of the new Test is taken, an error shows under the name. Secret values do not come along, because WAVE cannot read them from a deleted Test. Type them again before you create the new Test.

With no unsaved changes, the window has only the button 'Close'. It clears the canvas and starts a new draft. The `Esc` key and a click outside do nothing here. You cannot save the Test as a new one, because its content is gone.

::: design
**REQ-5.2.1.22** The Open Test Was Deleted

The open test can be deleted elsewhere while it is on the canvas: from the Tests list in another tab or through MCP. Every read or write of the open test that the server answers with "not found" raises the No Longer Available dialog, never a retry card that can only fail again: opening or reloading the test, Save, Run and Debug, Discard and Stay, revealing a credential in a block's configuration, revealing values in the Variable Manager, and listing the Test Data sheet. All of these share one not-found handling.

A run start answered with "not found" can also mean a missing environment, so the two are told apart: this dialog shows only when the test itself is gone. A missing environment opens the warning window for deleted picks, with Cancel and Select New (LISTRUN-18 in [Run Suites and Regressions](../09-run-and-debug/03-run-suites-and-regressions.md#when-something-that-you-picked-was-deleted)). A tab that watches another holder's session never shows the dialog (REQ-5.2.7.15).

**Dialog with unsaved changes**:

| Element | Value |
|---------|-------|
| Icon | AlertTriangle, `--color-destructive` |
| Title | `No Longer Available`, the title of every window that says something was deleted |
| Body | `Test "x" was deleted. Save your changes as a new Test, keep them on the canvas as a draft, or discard them.` |
| Buttons, left to right | "Discard changes" (destructive), "Keep on canvas" (secondary), "Save as new test" (primary) |
| Focus order | Discard changes, Keep on canvas, Save as new test; initial focus on Save as new test |
| Escape and backdrop click | Same as Keep on canvas |

| Button | Result |
|--------|--------|
| Discard changes | Clears the canvas and starts a new draft |
| Keep on canvas | The work stays on the canvas as an unsaved draft ("Draft Workflow"), no longer tied to the deleted test |
| Save as new test | Opens the New Test dialog with Test Name prefilled with the deleted test's name. Create Test creates the test from the canvas and opens it. Cancel leaves the work on the canvas as the same unsaved draft Keep on canvas gives. A name that is taken shows the server's duplicate-name error below the name field |

Secret values of the deleted test are not carried into the new test: they cannot be read back from a test that is gone, so they are typed again before the new test is created.

**Dialog with no unsaved changes**:

| Element | Value |
|---------|-------|
| Title | `No Longer Available` |
| Body | `Test "x" was deleted. Close clears the canvas and starts a new draft.` |
| Button | "Close" (primary) |
| Escape and backdrop click | The dialog stays open |

There is no Save as new test here: with nothing unsaved, the saved content is gone with the test.

When the name of the test is not known, such as after opening a link to a deleted test, the first sentence of either body is `This Test was deleted.`
:::

::: design
## How the canvas is revealed

**REQ-3.1.1.12.3** Smooth transition from loading to ready state

The transition from loading overlay to revealed canvas uses a coordinated animation that feels natural and polished. The overlay fades out while the canvas content becomes visible, as the crossfade of the [feedback patterns design](../../ui-design/04-feedback/02-loading-and-empty-states.md) does.

**Transition Timing**: The crossfade uses a 200 millisecond duration with ease-out timing. The overlay opacity decreases from full to zero while the canvas content opacity increases from zero to full simultaneously. The skeleton-to-content transition of the [loading indicators pattern](../../ui-design/04-feedback/02-loading-and-empty-states.md) takes 150 milliseconds.

**Transition Trigger**: The transition initiates only after all preparation steps complete:

1. Data fetching complete (API response received or draft loaded)
2. Nodes and edges created in the canvas store
3. Viewport positioned (fit-view calculated or saved viewport restored)
4. React Flow has painted the nodes (layout stable)

Only when all four conditions are satisfied does the overlay begin its fade-out transition. This prevents any partial or intermediate state from becoming visible.

**Reduced Motion Support**: When the user has indicated a preference for reduced motion, the crossfade transition is replaced with an instant swap - overlay disappears and canvas appears without animation. Functional behavior remains identical; only the visual transition changes.

**REQ-3.1.1.12.4** No visual flicker of intermediate canvas states

The canvas content remains completely hidden during the preparation phase to prevent any flicker of unpositioned blocks, blank canvas, or mid-layout states. Users should never see:

- An empty canvas flash before blocks appear
- Blocks at default positions before fit-view repositions them
- A brief frame of the wrong zoom level
- Partially loaded workflow structures

**Visibility Control**: The canvas content (React Flow container with nodes, edges, and background) starts in a hidden state when the page mounts. The loading overlay provides the only visual content during preparation. The canvas becomes visible only as part of the coordinated transition.

**Layout Stability**: The canvas area maintains consistent dimensions throughout the loading-to-ready transition. The overlay occupies the exact same space as the canvas content, preventing any layout shift (CLS) during the reveal. Panel boundaries (palette on left, variable manager on right, console below) remain stable and interactive during canvas loading.

**Preparation Completeness**: The readiness determination accounts for the asynchronous nature of React Flow's internal layout. After nodes are added to the store, the rendering engine requires time to measure and position DOM elements. The readiness signal fires only after the rendering engine has completed its layout pass, ensuring that fit-view calculations operate on accurate node dimensions and positions.
:::
