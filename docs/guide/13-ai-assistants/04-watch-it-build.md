# Watch an assistant build

::: basics
An AI assistant can build a Test on your canvas while you watch. Each Block appears in its turn, and you can take over at any moment.

::: details
An assistant writes a Test as a [recipe](02-recipes.md). WAVE can turn the recipe into a saved Test in one step, or build it live on your canvas. Live, you see the Test take shape and can step in at any moment.

The same holds when the assistant changes a Test that you already have. This page tells what you see, how to step in, and what WAVE saves.

::: design
**REQ-5.2.7.17** Watch-mode authoring

Recipe authoring offers two modes, and the assistant lets the person choose between them. In the fast mode the assistant simply hands over a finished recipe and the test is compiled and saved in one step, with no live building. In the live mode - watch-mode - the assistant holds the session and builds the test through it, so the person can watch it take shape and step in at any moment.
:::

## Fast or live

::: basics
Tell the assistant which way you want. Fast saves the finished Test in one step. Live shows you the work as it goes on. The saved Test is the same.

::: details
Tell the assistant which mode you want, for a new Test or for a change to a saved one. WAVE has no setting for it.

| Mode | What happens |
|---|---|
| Fast | The assistant hands over the finished recipe. WAVE saves the Test in one step, and you see no building. |
| Live | The assistant holds the session and does the work in it, like a person who edits in another tab. Every tab that watches sees it. |

Both modes take the same recipe and save the same Test.

In both modes, the assistant needs the session of the Workbench. When you have unsaved changes, WAVE refuses the assistant, and shows and saves nothing. [Work in the same Test](03-work-in-the-same-test.md#when-an-assistant-needs-the-session) tells how the assistant gets the session, and how you get it back.

WAVE also refuses live work from an assistant that already holds the session for a run, or for another live build or change.

::: design
**REQ-5.2.7.18** Watched change

Changing a saved test offers the same two modes as creating one, and the assistant lets the person choose between them. In the fast mode the revised recipe replaces the stored test in one step. In the watched mode the assistant holds the session and makes the change through it, the way a person editing in another tab would, so the tab that gave way and every tab watching see the change play out on the test. Both modes take the same recipe and save the same test. The claim follows [the general rule](03-work-in-the-same-test.md#when-an-assistant-needs-the-session): a person holding unsaved work refuses it, and nothing is streamed or written. A watched build or change from an assistant session that already holds the session, for a run or another stream, is refused as held before anything streams.
:::

## Watch a new Test grow

::: basics
The variables come first. Then the Blocks appear one at a time, each in its final place. To let the view follow each new Block, click 'Follow Changes' in the banner.

::: details
The assistant works out the whole Test first. Then WAVE shows it piece by piece, slowly enough to follow:

1. The variables appear in the Variable Manager.
2. The Blocks appear in the order in which a person would explain the Test. Each one comes with the connection that leads to it, at its final place, so nothing moves later.

Meanwhile, the banner says 'read-only, building live'.

These marks show what changes:

| Mark | Meaning |
|---|---|
| A ring around a Block that shows once | The Block is new, or it changed. |
| A steady violet border | The assistant places this Block now. |
| A violet bar at a variable, for a moment | The variable got its value, or a new one. |

A variable that you inspect keeps its own bar all the time.

### What the view does

When the build starts, your view fits the finished Test, as 'Fit View' does. Then it stays still while the Blocks fill it. The same happens when you come in the middle of a build. If you move the canvas, WAVE does not pull you back.

A Test can be too big to show whole, even at the smallest zoom. Then the view starts at its top, at the smallest zoom. It moves only when a new Block would be out of sight, and only as far as needed.

### Follow each change

Click 'Follow Changes' in the banner to keep the view on the Block that changed last. When that Block is inside a Function, the view opens the Function. You can use it to follow a person who edits too.

'Follow Changes' only moves your view and never takes over. It stays on when you move the canvas. Click 'Stop Following' to turn it off. While it is on, the view follows the Blocks and does not fit the finished Test.

::: design
**REQ-5.2.7.17**

In watch-mode the assistant works out the whole test up front and then reveals it into the live draft one piece at a time, at a pace a person can follow. Every mirroring viewer sees the test grow: variables seed first, then blocks appear in the order an engineer would narrate them, each with its incoming connection and each landing at its final position so nothing reshuffles. Every viewer learns that the assistant holds the session before the first block reaches it, so a tab that yields to the build shows it from its first block. As each block lands it pulses once to draw the eye, and the block the assistant is currently placing also carries a steady holder-colored border. Because every block lands at its final position, where the finished test will sit is known before the first block appears, and the stream carries that footprint to every viewer. When a build starts in a viewer's tab - the holder that yielded to the assistant and every tab watching it, including one that joins mid-build - the viewport first frames the finished test, the same fit the canvas's own Fit View makes once the test is complete, and then holds still while the blocks fill in place. A finished test too big to show whole even at the canvas's smallest zoom is shown at that smallest zoom on its top, where the build begins, and the view then moves only when a new block would land off screen, just far enough to bring that block into view. A viewer can instead turn on Follow Changes to keep the viewport tracking whatever just moved: it re-centers on the block that changed - re-firing on each change, including a repeated change to the same block - and drills into a function's interior when the changed block is nested there. While Follow Changes is on it takes the place of the framing. Variables carry a live cue too, but only where something happened: a row stays in its resting state until its value is seeded or changed, at which point it briefly shows a holder-colored bar that pulses and settles. A row a viewer is inspecting keeps its inspect bar throughout.

During a build, the banner ends with "read-only, building live".
:::

## Watch a change to a saved Test

::: basics
First, WAVE makes room: Blocks move to their new places, and removed Blocks go. Then each new or changed Block takes its turn.

::: details
The assistant works out the finished Test first. You then see the change in two parts.

**First, WAVE makes room**, all in one step:

- Every Block that must move glides to its new place, in about a third of a second. If your system is set to reduced motion, the Blocks move without the glide.
- The removed Blocks go, and so do the connections that the finished Test does not keep.
- The variables take their final values.

**Then the Blocks take their turns**, one at a time, in the order of the flow:

- A new Block appears in the space made for it.
- A changed Block takes its new name, settings or other content.
- A Block that moves to another branch goes in the first part, and comes back at its turn.
- A new connection appears when the Blocks at both its ends are final. A connection that the change keeps stays all the time.

The Block of each turn has the same ring and violet border as in a build. The view also works as in a build, and fits the finished Test. 'Follow Changes' starts to follow at the first turn. The banner says 'read-only, changing live'.

::: design
**REQ-5.2.7.18**

The assistant works out the finished test up front and then plays the change in turns. Making room is the first step, and the person can follow it: every block that moves glides to its new place, still in its stored form, all at once, in about a third of a second; every removed block goes, and the variables take their final values. With reduced motion set, the blocks move without the glide. Only then does each added block and each changed block take its turn, one at a time, in the flow order of the finished test and at the pace of a build: an added block appears in the space made, and a changed block - one whose name, settings or anything else in it differs from the stored one - takes its final form. A block moved into another branch leaves in the first step and comes back at its turn. Lines go with their blocks: a line the stored test had and the finished test keeps - the same two blocks joined at the same points - stays throughout; any other line of the finished test appears once both its ends have their final form; every other line of the stored test goes in the first step. The block of each turn pulses once and carries the steady holder-colored border, and it is the block Follow Changes re-centers on; the first step marks no block, so Follow Changes has nothing to follow until the first turn.
:::

## Step in before the end

::: basics
Click 'Take Over' in the banner to go on with the work yourself. You get the unfinished Test as unsaved changes. Nothing is lost.

::: details
The work on your canvas is a normal draft with unsaved changes. When you [take over](03-work-in-the-same-test.md#take-over), you go on with exactly what your canvas shows. The draft also stays when the assistant loses its connection. In both cases, WAVE saves nothing and discards nothing.

- **A new Test**: The unfinished Test is a draft. Save it or discard it.
- **A change to a saved Test**: The unfinished change is unsaved work in that Test. The saved version stays as it was until someone saves.

### Secrets in the draft

The draft shows secrets masked, and WAVE keeps their real values for the one who goes on with it. When you save or run the Test:

- A secret that you did not touch gets its kept value. This holds for every kind of run, also one inside a Function.
- A secret that you typed or cleared stays as you left it.
- When WAVE has no value for a masked secret, it refuses to save. The message names the variable, the credential field or the Variable Setter row, so you can enter the value again.

WAVE never uses the mask itself as a value. The kept values work only in the tab that holds the session and goes on with that draft.

In an unfinished change, the variables already have their final values. A Block that had its turn has the secrets from the recipe. A changed Block that still waits for its turn keeps its saved secrets.

WAVE also keeps the secrets of a draft that a person typed. They work in a tab that takes over. After a reload, they still work in the tab that holds the session.

A kept value belongs to its variable:

- When you rename the variable, it keeps the value.
- When you delete the variable, the value goes too.
- When you type a new value, it replaces the kept one.

The kept values end when you save the Test, discard its changes or open another Test.

::: design
**REQ-5.2.7.17**

An interruption during a live build is nothing special. The half-built test lives as an ordinary unsaved draft that every watcher already mirrors, so taking over - or the assistant simply dropping - leaves the draft intact for whoever continues it, exactly as a person's own workbench survives a browser crash and reopen. Nothing is saved or discarded by the act, and nothing is lost. The draft's secrets survive too: the stream shows them masked, and the server keeps their real values for whoever continues the draft, also after the assistant drops. When that person saves, a secret that arrives as the mask is filled from the kept value, while a value they typed or cleared is theirs; a save never stores the mask as a secret value, and one with no value to fill it from is refused and names the variable, credential field or Variable Setter row, so its value is entered again. Only the tab that holds the session and continues that draft uses the kept values; a save or a run from any other tab or page neither uses nor drops them. A take-over waits until the frame being sent has reached every tab, so the person continues exactly what their canvas shows. When the assistant finishes a build uninterrupted it saves the test once and releases the session; the mirrored surface then shows the test exactly as it was saved, any repairs the save made included, and reads as that saved test - named, bound, and clean - so the tab that inherits it holds the finished work with nothing left to save. If the assistant needs a human decision first, it releases and leaves the recoverable draft. A name conflict is reported before any building starts, with the option to amend the existing test instead. A recipe the save refuses is answered with the same findings the fast mode gives, and nothing is saved. The save's checks that can run without saving run before anything is streamed, so a recipe they refuse never reaches a viewer; a refusal only the save itself can make comes at the end, and the streamed test then stays in the tab as unsaved work.

The kept values work the same way for a draft a person typed. They serve whoever continues it: a tab that takes over, and the holding tab after a reload, whether it typed the secret or took it over. A save and every kind of run fill the masked secrets from them, a run inside a Function included, so a run executes the unsaved draft exactly as it stands and never uses the mask as a value. A kept value belongs to its variable, so it survives a rename, goes when the variable is deleted, and is replaced when a new value is typed. The kept values end when the test is saved, when its edits are discarded or when another test is opened; a reload never ends them.

**REQ-5.2.7.18**

An interruption during a watched change is no more special than one during a build. The half-done change stays as unsaved work of the test being changed, for whoever continues it to save or discard; nothing is saved or discarded by the interruption, and the stored test keeps its saved version until someone saves. Its secrets are kept as in a build: a block that already has its final form keeps the secrets the recipe gave it, the variables keep their final values, and a changed block still shown in its stored form keeps its saved secrets until its turn.
:::

## When the assistant finishes

::: basics
At the end, WAVE saves the Test once. The tab that gave up the session gets it back, with nothing left to save.

::: details
When nobody steps in, the assistant saves the Test once, at the end, and gives up the session. Your canvas then shows the Test as it was saved, with its name. It includes any repairs that WAVE made while it saved.

The session goes back to the tab that gave it up, and that tab has nothing left to save.

Some things stop the save, and the assistant gets the reason:

| What is wrong | What happens |
|---|---|
| Another Test already has the name of the new Test. | WAVE says so before the build starts. The assistant can change the existing Test instead. |
| WAVE finds a problem in the recipe before the work starts. | You see no building, and WAVE saves nothing. The assistant gets the same answer as in fast mode. |
| WAVE finds a problem only when it saves. | WAVE saves nothing. The work stays in your tab as unsaved changes. |
| Someone saved the Test during the change, even only a new name or a variable. | WAVE answers that the Test is out of date, and saves nothing. |
| Someone deleted the Test during the change. | WAVE answers that the Test was not found. |

::: design
**REQ-5.2.7.18**

Every frame of the change is bound to the test being changed and marked unsaved. Each viewer's view follows the rules of a build: it frames the finished test as the change starts and then holds still, or, for a test too big to show whole, starts on its top and moves only to bring an off-screen block of a turn into view; Follow Changes, when a viewer turns it on, takes their place. When the change finishes uninterrupted the assistant saves the test once and hands the session back to the tab that gave way (REQ-5.2.7.16); the last frame is the test exactly as saved, any repairs the save made included - named, bound, and clean. A recipe the save refuses is answered as in a build. When the test was saved in any way while the change streamed, a rename or an edit of only its variables included, the change answers that the test is out of date and saves nothing; when the test was deleted meanwhile, it answers that the test was not found.
:::

::: design
## Design decisions

| ID | Decision |
|----|----------|
| WATCH-1 | Recipe authoring has two modes and the assistant offers the person the choice, for changing a saved test as for creating one: a fast mode that compiles and saves a finished recipe in one step with no live building, and a live mode (watch-mode) where the assistant holds the session and builds the test, or makes the change (WATCH-9), through it so it can be watched. The presence or absence of watchers does not decide the mode - the person does. |
| WATCH-2 | A live build compiles the whole test up front, then reveals it into the live mirrored draft one piece at a time at a human-watchable pace: variables seed first, then blocks appear in narration order, each with its incoming connection and each at its final position so nothing reshuffles as later blocks arrive. |
| WATCH-3 | As each block lands it pulses once - a single ring in the holder's color (violet for the assistant), reusing the canvas box-shadow-ring motion family - and the block the assistant is currently placing also carries a steady violet border. One ring per change, never a burst: a single landing fires exactly one ring, and the ring re-fires only when that block changes again, so it stays calm regardless of how fast the build runs. |
| WATCH-4 | While a session is mirrored the Variable Manager stays in its resting state - rows are not decorated wholesale. When the assistant seeds or changes a variable, that row briefly shows a thin violet left bar that pulses and settles (the holder's identity, matching the banner); a row the viewer is inspecting keeps its inspect bar. The mirror pulse is the only changed-row cue: outside watch mode a changed row shows no highlight. The pulse reuses the inspected-row left-bar idiom, recolored violet for the mirror. |
| WATCH-5 | An interruption during a live build is not special-cased. The half-built test is an ordinary unsaved draft that every watcher already mirrors, so a take-over - or the assistant dropping - leaves the draft intact for whoever continues it, exactly as a person's own workbench survives a browser crash and reopen. Nothing is saved or discarded by the act, and there is no separate assistant suspend/resume. |
| WATCH-6 | An uninterrupted build saves the test once on completion and releases the session; if the assistant needs a human decision first it releases and leaves the recoverable draft. A name conflict is reported before any building starts, offering to amend the existing test instead. |
| WATCH-7 | A viewer watching another holder can turn on Follow Changes from the watch banner to keep the viewport tracking the live build, or any holder edit: it re-centers on the block that just changed - re-firing on each change, including a repeated change to the same block - and drills into a function's interior when the changed block is nested there. While on, it takes the place of the build framing (WATCH-8). Panning does not turn it off; only toggling it off does. It only moves the viewport and never takes control. |
| WATCH-8 | When a live build starts in a viewer's tab - the holder that yields to the assistant and every watching tab, including one that joins mid-build - the viewport first frames the finished test: every block lands at its final position (WATCH-2), so the finished test's footprint is known before the first block appears, and the frame is the one Fit View makes for the complete test, with the same padding. The viewport then does not move while the blocks fill in place; a viewer who pans mid-build is not pulled back. A finished test that does not fit even at the canvas's smallest zoom starts at that smallest zoom framed on its top, where the build begins, and the view moves only when a new block would appear off screen - just far enough to bring it into view, never jumping to every block. A watched change (WATCH-9) is framed the same way: the frame is the finished test's, the view holds still through the first step and the turns, and for a test too big to fit it moves only when a turn's block would sit off screen. With Follow Changes on, following wins and none of this happens. |
| WATCH-9 | A watched change of a saved test plays in every tab that has the session in two parts. First, making room is one step the person can follow: every block that moves glides to its new place in its stored form, all at once, in about a third of a second, and the removed blocks disappear with their lines; with reduced motion set, the blocks move without the glide. This step rings no block. Only then, one turn at a time in flow order at the build's pace, each added block appears with its lines in the space made and each changed block takes its final form with any line it gains; the block of each turn carries the steady violet border and the one-time violet ring (WATCH-3) and is the block Follow Changes re-centers on (WATCH-7). A block moved into another branch leaves in the first step and returns at its turn. The finished test is framed as for a build (WATCH-8), and the banner reads "read-only, changing live" throughout (RUNM-2). |
:::
