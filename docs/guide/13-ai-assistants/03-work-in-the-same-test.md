# Work in the same Test

::: basics
You and an AI assistant can work in the same Workbench. So can two people, or two tabs of one browser. One of them edits, and the others watch live.

::: details
Several people, browser tabs and [AI assistants](index.md) can have the Workbench open at the same time. WAVE treats them all alike: one of them holds the session and edits, and the others watch.

This page tells what you see while you watch, how to take over, and what happens when an assistant needs the session.

::: design
The workbench session model is defined for viewers and holders in general - browser tabs, additional users, and the MCP assistant are all the same kind of participant. The MCP introduces no special session mechanics; it exercises the general model.
:::

## Who can edit

::: basics
Only one at a time can change the Test: the one who holds the session. When you work alone, you hold it without doing anything.

::: details
The Workbench has one active session at a time, and one tab or assistant holds it. That is the holder. Only the holder can change the Test, so two people never change it at the same time.

When you open the Workbench and nobody else is there, you hold the session and see no extra sign of it. While others watch, a small sign such as '2 watching' tells you how many.

::: design
**REQ-5.2.7.15** Single-active-session ownership

The workbench allows a single active session at a time. The session is held by exactly one participant - the holder - and only the holder mutates it. Holding is automatic and invisible in the normal case: a user editing alone simply holds the session, with no additional interface presence.
:::

## Watch another session

::: basics
While someone else edits, you see each change live. A banner at the top says who holds the session. Your canvas is read-only, and secrets stay masked.

::: details
You see the canvas and the Variable Manager of the holder change live: new Blocks, new connections and new values. The name of the open Test is the holder's too, or 'Draft Workflow' for a new Test. While an assistant works live, the banner tells you whether it builds a Test or changes a saved one.

Secret values stay masked, also a secret that the holder typed and has not saved yet. You see a secret only while a [switch in Settings](../07-secrets/01-masking-and-reveal.md#show-secrets-in-all-of-wave) shows secrets of its kind.

The banner below the breadcrumbs names the holder:

| Holder | Color | Name in the banner |
|---|---|---|
| A person | Indigo | The browser and the operating system, such as `another session on Firefox (Linux)`. |
| An assistant | Violet | The name of the assistant and `(MCP)`, such as `Claude Code (MCP)`. |

The banner always has a button to [take over](#take-over). Its button 'See Connection' leads to [the connection of the holder](#see-who-holds-the-session).

You cannot edit the canvas while you watch, and the undo keys do nothing.

The files of the Test follow the same rule: you can read them, but only the holder can add, rename or remove one. Everyone sees the same uploads live, whoever started them. An upload goes on when someone takes over. [Test Data](../11-results/04-test-data.md#follow-an-upload) tells how to follow, stop or repeat one.

::: design
**REQ-5.2.7.15**

Every other participant viewing the workbench sees the same session live - the graph and its variables changing as the holder changes them, blocks appearing, connections forming, values updating. This is single-writer mirroring, not co-editing: because only the holder ever changes anything, there is nothing to reconcile between participants, and there are deliberately no per-viewer cursors or presence marks, which would only add noise across differing screens. The mirrored stream carries the identity of the surface along with its content - which test is open, or that the surface is an unsaved draft, whether it holds unsaved work, and, while the assistant authors through it, whether it is building a test or changing a saved one - so every viewer, including one that joins late, names what it is looking at truthfully, and a mirrored surface can never masquerade as a test the viewer merely had open before. The stream never carries a secret value: a variable reaches a mirroring view in the same form the browser receives it when it opens the saved test.

That rule holds for a person's draft and an assistant's alike, for secrets typed and not yet saved, at any depth of Functions, and for a tab that joins late. A secret variable, a secret Function local and a secret default of a Function output arrive as the placeholder. A credential field, a secret Function input and a secret Variable Setter row arrive sealed: they show as a masked field, and only the server can open them. While a reveal control in Settings is on (REQ-3.1.3.17), its kind of secret arrives as opening the saved test would show it. WAVE masks a draft before it keeps or sends it. The real values behind the placeholders stay on the server, in memory only, kept for whoever continues that draft (REQ-5.2.7.17).

A mirroring view is read-only and clearly marked. The canvas is visibly non-editable, a prominent banner names the current holder, and a take-over control is always available. Undo history belongs to the surface a tab holds, so a mirroring view keeps no undo of its own and the undo shortcuts do nothing there (REQ-5.2.1.24). The banner distinguishes a person from the assistant: an assistant holder is shown as such, under the client's display name (its title when it sends one, else its short name; REQ-5.2.7.14), so it is always clear who - or what - is driving, including across successive hand-offs. When the holder is an assistant, the banner also offers a direct path to that client's entry in the MCP section of System Config, where the connection can be inspected or ended.

The same rule governs a test's own files. Only the holder changes them; a mirroring view reads them and is offered no way to add, rename or remove one. What is on its way in belongs to the test rather than to the tab that started it, so every viewer sees the same uploads live, including ones it did not start, and a file that did not land leaves a notice that outlives the tab. Taking over does not stop an upload already under way, because the bytes exist only in the tab that started it; the session that loses the test simply starts no more. An upload is stopped by the session holding the test or by the one that started it.
:::

## Open another Test while you watch

::: basics
You can open another Test while someone else holds the session. It is read-only. Click 'Watch Session' in the banner to go back to the live view.

::: details
When you open or close a Test yourself, your tab stops following the holder. While you look around on your own:

- The canvas stays read-only, because someone else still holds the session.
- The banner turns amber. It says who holds the session, and whether a run goes on.
- Nothing that the holder does moves your canvas.

Click 'Watch Session' to follow the holder again. You then see what the holder has open now: the draft, or the run that goes on.

::: design
**REQ-5.2.7.15**

The mirror follows the holder only while the viewer stays on the holder's surface. A viewer who opens or closes a workflow of their own choosing browses freely instead: the canvas stays read-only - the session is still held - and the banner states exactly that, naming the holder that has the workbench and, when a run is in flight, that a run is underway. Nothing the holder does moves a browsing viewer's canvas, and following ends implicitly the moment the viewer navigates. The banner carries one control that returns the viewer to watching the live session, converging on the holder's current surface - the draft, or the run in flight.

While a viewer browses on their own, the banner is amber, whoever holds the session.
:::

## Watch a run

::: basics
When the holder runs a Test, you see the run live too, to its end. Only the holder can start or stop it.

::: details
While the holder runs a Test, you see the states of the Blocks, the variables and the Console live. Only the holder can start or stop the run, as [Watch a run](../09-run-and-debug/04-watch-a-run.md#watch-from-another-tab) tells.

You see the run to its real end, also when the session goes to somebody else in the middle. Every tab that shows the run keeps the result. When your connection breaks and comes back, your tab reads the run again and shows its true state.

A tab shows the states of a run only on the Test that ran:

- **You watch, and you have a saved Test of your own open**: When an assistant runs another Test, your tab shows the Test of the run. It stays on it after the end.
- **You hold the session, and a run of another Test goes on elsewhere**: Your tab shows nothing of that run and stays 'Idle'.
- **You open another Test after the run**: You see a clean canvas and an empty Console.

### When someone deletes the Test

You go on watching when the Test that you watch is deleted. Its Suites and its Suite and Regression variables go from your view. The window 'No Longer Available' comes up only for a [Test that you opened yourself](../05-workbench/01-open-a-test.md#when-the-test-was-deleted). When you close that window, the holder keeps the session and the run goes on.

::: design
**REQ-5.2.7.15**

The mirror carries the holder's execution surface as well as their draft. While the holder has a run in flight, every watcher sees the run the holder sees: blocks painting their execution states as they run, variable values updating as the run writes them, and the Console panel streaming the run's output line by line as it is produced. A watcher who joins mid-run receives what the run has already produced - the painted states, the variable values and the console lines so far - and then the live remainder, which stays readable after the run ends. The run's environment is reflected read-only to every watcher, in the place the environment control normally occupies, so a mirror always shows which environment the run actually carries rather than the watcher's own last local selection. For the duration of a run the banner's trailing phrase reads "read-only, running live", whoever holds the session.

**A run is shown to its real end**: A change of holder never changes what is shown of a run. Every tab that shows the run in the Workbench, a new or reloaded one included, shows its true state until it really ends, whoever started it and whoever holds the session. A take-over, a hand-back and the closing of the holder's tab leave the picture as it is. A tab stops following a run only when the run ends, and then keeps the result, or when its user opens or closes a Test or browses away.

**How a tab follows a run**: The tab subscribes to the run first and waits for the confirmation, then reads the run and its variables, shows them, and applies in order what arrived in between, so no result is lost in the gap. It does the same when it opens during a run, when it starts to watch, at each next Test of a Suite, after every reconnect while the run it shows is not over, and when the announcement of the run ends before the tab saw the end. A failed read of a run that is already on screen changes nothing there and is tried again every 1.5 seconds. When the first read of a run fails in a tab that opens during it or starts to watch it, or when the next Test of a Suite cannot be read, the page shows the 'Could not load' card with 'Try Again' ([Blocked pages](../../ui-design/04-feedback/04-blocked-pages.md#what-a-blocked-page-looks-like)).

**Run state belongs to one Test**: Block states, the status and the Console lines of a run show only on the Test that ran. Opening another Test clears them in every tab, a watching one included. In a tab that does not hold the session, this clears only what that tab shows, and nothing of the holder's files, SSH sessions or options. A tab with its own saved Test open that gives way to an assistant's run shows the run's Test under its own name and stays on it afterwards; its address is plain while it watches and names that Test once the tab holds the session again. A tab that holds the session with one Test open while a run of another Test goes elsewhere shows nothing of that run and stays Idle.

A mirroring view holds no run control: starting, stopping, and stepping a run belong to the holder alone, and the one live control a watcher keeps during a run is Focus Current, which only moves the viewport. Mirroring is strictly broadcast - watchers are silent recipients of the same streams the holder consumes - so a run watched by any number of mirrors leaves exactly the record, logs, statuses, report, and history that the same run leaves unwatched. A watching tab never takes control on its own either. If the test it watches is deleted, it drops that test's suites and its suite and regression variables and goes on mirroring, with no dialog. The No Longer Available dialog of a deleted test (REQ-5.2.1.22) never comes up in a tab that follows the holder's surface. A tab browsing on its own still meets it for a test it opened, and the dialog's Close clears the session on the server only in the tab that holds the session, so a tab that does not hold it never ends the holder's session or stops its run.

An unattended run the assistant starts is mirrored the same way. For a test run the assistant holds the session - the banner names it as the holder of a run - and releases it when the run reaches its terminal state, or earlier, when a person takes the session over. The run then stays on screen in every tab to its end. When such a run starts playing in a viewer's tab, the viewport first fits the whole test, the same fit the canvas's own Fit View makes, so the run plays where the viewer can see it rather than on whatever part of the canvas happened to be in view. When the run ends, every tab it played in keeps the environment the run used in its environment control - whether the control was empty or held another environment before the run - so the screen matches the run the person just watched and their next run uses the same environment; if that environment no longer exists, the control stays as it was. Suite and regression runs do not occupy the workbench surface and are not mirrored. When the session cannot be borrowed, the run still starts; it simply goes unmirrored. A run the assistant starts during its own watched change goes unmirrored too, so the change stays on screen and goes on; the assistant is told that the run is not mirrored.
:::

## Take over

::: basics
Click 'Take Over' in the banner to edit the Test yourself. WAVE asks a person first. An assistant hands over by itself. When nobody answers, click 'Force Take Over'. You go on with the same Test, and nothing is lost. A run that goes on is not stopped: you see it to its end, and you can stop it.

::: details
'Take Over' sends a request, and you wait until the holder hands over. What happens next depends on the holder:

| Who holds the session | What happens |
|---|---|
| A person | A window asks that person. They click 'Hand over' or 'Deny'. |
| An assistant that builds or changes a Test | It finishes the step that it is in, then hands over by itself. |
| An assistant that runs a Test | You get the session at once. The run goes on, and you see it to its end. |
| Nobody | You get the session at once. |

While you wait, a window shows two buttons:

- **Cancel**: Takes your request back. The holder goes on.
- **Force Take Over**: Gives you the session without an answer. Use it when the holder does not answer, when you must overrule a 'Deny', or when you cannot wait. A person who held the session then sees the window 'Session taken over'.

When the holder hands over or denies, a window tells you: 'You now hold the session' or 'Take-over denied'. When the holder's tab was closed while you waited, the window says so. After a denial, you go on watching.

After a take-over:

- You go on with the same draft, as your canvas shows it. WAVE saves nothing and discards nothing.
- Secrets that are not saved yet come with the draft. They show masked, but a save or a run uses their real values, so nobody types them again. See [Secrets in the draft](04-watch-it-build.md#secrets-in-the-draft).
- When you take over from an assistant in the middle of its work, that work stays on the canvas as unsaved changes.
- The former holder watches, read-only, and can ask for the session back with 'Take Over'.
- [Undo](../05-workbench/08-undo-and-redo.md) starts new. It brings back nothing from before the take-over.
- When the draft is a Function that is not published yet, you get all of it.

If you do not want the changes, discard them yourself. A take-over never does that.

When you take over during a run, of a person or of an assistant, the run goes on:

- You have 'Stop' now, and the step buttons in a debug run. 'Stop' asks you to confirm, as always.
- You cannot edit, save, start a run, close the Test or pick an environment until the run ends.
- At the end, your tab keeps the result. Its environment is the one of the run.
- The former holder and everyone else watch the run to its end and keep the result too. A tab that [follows a run from a list](../09-run-and-debug/04-watch-a-run.md#when-a-run-ends) opens the page of the run instead.

::: design
**REQ-5.2.7.16** Take-over semantics

Taking over never seizes the session; it requests it, and the requester waits while the current holder hands off. A person holding the session is asked to approve on their own screen and can hand over or decline. The assistant hands off on its own: asked to yield, it finishes the atomic step it is in - so a test is never left half-written - and releases the session. An idle or abandoned session, with no live holder, hands over immediately. In every case a force option is available to the requester, for a holder that is unresponsive, a decline that must be overridden, or a wait that cannot be afforded.

While the requester waits, Cancel takes the request back. When the holder hands over or denies, a window tells the requester. The window `You now hold the session` has one of three texts:

| How the session came | Text |
|---|---|
| A person who held it handed over | `You are now editing this draft; the previous holder is watching.` |
| The holder's tab was closed while the request waited | `You are now editing this draft; the previous holder's tab was closed.` |
| An assistant let the session go, or the tab got it after a holder was lost | `You are now editing this draft.` |

Whoever takes the session continues the live draft exactly as displayed, and the former holder becomes a read-only mirror of it. A tab that takes over or inherits the session starts a fresh undo history at that surface, so undo never brings back content from before the switch. Nothing is saved or discarded by the act of taking over - the new holder simply continues editing the same draft. The draft's unsaved secrets come with it: they show masked, and Save and Run use their real values without anyone typing them again (REQ-5.2.7.17). Discarding changes is always a separate, explicit act; it is never a side effect of taking over, opening, or switching. Work that cannot be preserved by saving - notably an unpublished function draft, which can only be published or discarded - is carried over intact and never silently discarded.

**Take-over during a run**: A take-over never stops a run, whether a person or an assistant started it. The new holder has Stop with its usual question and, in a debug run, the step buttons; the former holder watches read-only. Stopping an assistant's run ends its execution, which then reads Stopped in Executions too. While the run goes, the new holder cannot edit, save, run, close or pick an Environment, exactly as during a run of their own. The run's Environment becomes the chosen one at the take-over. The Environment control is not shown while the run goes, and shows that Environment after the end. The new holder's tab shows no banner and keeps the result, with Run and Reset on.

**The Test shown is the current one**: A tab that becomes the holder in any way, that showed no live draft and that has a saved, unchanged test open reads that test again, so its next save never writes an old version. The last mirrored draft is dropped when the holder changes and when the tab itself holds, and Watch Session during a run loads the run's test from the server. A draft or a last test that is still being restored gives way when a mirrored draft arrives. An answer about who holds the session that is older than the last change of holder is dropped and asked for again.

The take-over control is also how control returns: a participant regains a session that was handed off by taking it over again through the same request. When the assistant is interrupted mid-build, a graceful hand-off lets it finish the step it is in and a forced one does not wait for it. Either way the work done so far is an ordinary unsaved draft that the new holder continues, saves or discards. The assistant does not go on with the rest of it by itself.
:::

## When an assistant needs the session

::: basics
An assistant gets the session at once when you have no unsaved changes and no run. Otherwise, you keep it. When the assistant is done, you get the session back.

::: details
WAVE does not ask you when an assistant wants the session:

- **You have no unsaved changes, and no run goes on**: Your tab changes to watching at once.
- **You have unsaved changes, or a run goes on**: WAVE refuses the assistant, so your work is safe. It tells the assistant which of the two it is, and what to do. To let the assistant in, save or discard your changes first, or wait for the run to end.

WAVE also refuses an assistant while another assistant holds the session.

Your unsaved changes are also safe after somebody took the session from you with 'Force Take Over'. WAVE refuses an assistant until your tab holds the session again or is closed. It also stops refusing for them once another person's tab goes on with the draft.

While you have unsaved changes, you keep the session, but the assistant can still [run a Test](../09-run-and-debug/04-watch-a-run.md#when-an-ai-assistant-runs-a-test).

When the assistant is done, the session goes back to the tab that gave it up. If someone waits to take over, that person gets it instead. If your tab is gone, a tab that watches gets it. A tab that you closed gets nothing back. A tab that you only loaded again does.

What your tab shows then depends on what the assistant did:

| What the assistant did | What you get back |
|---|---|
| It finished a [live build or change](04-watch-it-build.md). | The saved Test, with nothing left to save. |
| It left a live build or change unfinished. | The unfinished work, as unsaved changes. Save or discard it. |
| It ran a Test. | The result of the run on the canvas. The run marks nothing as unsaved. |
| It created or changed a Test in one step, not live. | The Test that you had open, loaded again. |

If you had another Test open meanwhile, WAVE loads that Test again too. So you never save an old version over the assistant's change. Undo starts new, as after a take-over. While the work that you got is unsaved, WAVE refuses an assistant again.

When the assistant loses its connection in the middle, the session does not go back to you by itself. Someone who waits to take over gets it. Otherwise, the next tab that takes the session gets the unfinished work as unsaved changes, and WAVE says so.

::: design
**REQ-5.2.7.16**

A claim arriving from the assistant follows the same principle from the other side. A person holding a clean draft with no run in flight yields immediately - their tab flips to watching with no approval step - while any unsaved change refuses the claim, so nothing a person typed is ever put at risk by an arriving assistant. A session the assistant holds for a run hands over immediately on request: a run needs nothing finished before the surface changes hands, and the run goes on, shown in every tab to its end. When the assistant releases the session gracefully - its build or change complete, a test created or amended, or its run finished - a take-over request waiting at that moment still goes to its requester; with none waiting, the session goes back to the person tab that gave way to the assistant, when that tab is still connected, and otherwise the slot is free and any tab may claim it. A tab that announced its leaving gets nothing back, unless a new page of the same tab came back, since a reload announces a leaving too. A streamed build or change releases it this way whether it finishes, is ended gracefully, ends in a refused save or is taken over. The tab that inherits the slot does so silently; inheritance after an unexpected holder loss is announced. A stream that ends because the assistant dropped is such a loss: a waiting take-over request still goes to its requester, but the session is not handed back, and the tab that takes the slot next inherits the half-done work as unsaved and is told so.

The claim of an assistant is also refused while another assistant holds the session.

**Unsaved work of a tab that was pushed out**: When a forced take-over takes the session from a person with unsaved changes, that work goes on refusing an assistant's claim, also while the session is free. This ends when that tab holds the session again or is gone, or when a tab that took over reports the state of its own draft.

**What the refused assistant is told**: The four authoring tools that create, amend, build or change a test answer with the finding `SESSION_HELD`. Its text says what blocks the assistant:

| What blocks | Problem | Fix |
|---|---|---|
| A run in the Workbench that is running or paused | `Another run is in progress` | `Wait for it to end or ask the person to stop it, then retry.` |
| Unsaved work, or another assistant | `The workbench session is already held` | `Another editor currently holds the workbench session. Ask them to release it or hand it over, then retry.` |
| The assistant's own session, which it holds for a run or for another watched build or change | `This session already holds the workbench session for a run or another watched build or change` | `Wait until it ends, then retry` |

The third text shows only when the assistant starts a watched build or change, and it comes before the other two. When another participant blocks the claim, the first text shows only while the Workbench's own session has a run. In every other such case the second one shows, also while a run of a Suite or a Regression goes on.

**A claim by the one who holds**: A claim by an assistant that already holds the session starts no new holding, and ends none when it is done. So a run or a fast change that an assistant makes during its own watched change never ends that change, and a fast change during its own run leaves the run on screen.

What the inheriting tab holds depends on what it received while yielded. A streamed build or change the assistant finished is inherited as the test it saved, clean, with nothing left to save; one it left unfinished is inherited as unsaved work, ready to save or discard. The tab that gets the session back takes on the saved state of the draft it inherits, so unsaved work it inherits goes on refusing an assistant's claim. A watched run keeps its painted result with nothing marked unsaved - watching changed no draft. And after a pure storage write - a test created or amended while the slot was borrowed - the tab re-reads the workflow it has open, so the surface it shows is the one the write left behind and a stale save can never resurrect the version from before it. The same holds when the write came during a run of the assistant. A tab that was browsing on its own when the session is handed back to it re-reads the test it has open the same way, so it never holds a version from before the change.
:::

## How long you hold the session

::: basics
You hold the session while your tab is open, even on another page of WAVE or after a reload. To give it up, close the tab, or click 'Hand over' when somebody asks for the session.

::: details
The session belongs to your browser tab. These things do not end it, however long they last:

- You open another page of WAVE in the same tab, for example to read a report or change settings.
- You work in a second tab.
- You reload the page. The tab goes on with what it held, and never turns read-only.

Each tab counts on its own. When you duplicate the tab that holds the session, only the first one keeps it.

The session becomes free in these cases:

- You close the tab. WAVE first keeps the session for a short moment, in case the tab comes back.
- The tab loses its connection, unless the same tab is already connected again.
- Someone [disconnects your session](../14-settings/07-wave-server-and-sessions.md#disconnect-a-session) in Settings.

No tab gets a free session by itself then, so a tab that watched stays read-only. Its banner says that nobody holds the Workbench. Click 'Take Session' in the banner to get the session at once.

When someone still holds the session, do not wait for it to end. [Take over](#take-over) instead.

::: design
**REQ-5.2.7.15**

A participant's identity lasts as long as the browser tab it belongs to, across reloads of the page. Reloading is a continuation, not a departure: the tab comes back as the same participant and resumes whatever it held, without asking and without passing through a read-only state. Two tabs are always two participants, including when one is duplicated from the other - a tab that finds its identity already in use elsewhere in the same browser takes a fresh one, so the single-active-session guarantee cannot be broken by copying a tab.

Holding outlives the Workbench screen. A holder who navigates to another part of WAVE keeps the session, because their draft is still theirs and they are expected back. Both of the signals that keep a session honest therefore belong to the tab rather than to the screen: for as long as the tab is open it goes on showing that it is there, from whatever page it happens to be on, and when it leaves it announces its departure from wherever it is. Neither is inferred from a connection going quiet - a connection can stop being noticed long after the person has gone, and a session that outlives its owner by that margin is indistinguishable, to everyone else, from one still being used. A departing tab's claim is kept for a short, bounded moment so a reload lands back in it; after that the session is free. No tab is moved into it on its own: a tab that was watching stays a watcher, even when it is the only tab left, and takes the session only when it takes over to edit, which a session with no holder grants at once.

While nobody holds the session, the banner of a tab that watched says so, and its button is Take Session.

A session therefore ends for exactly two reasons: the tab holding it is gone, or its holder handed it over. Reading a report, changing settings, working in a second tab, and reloading are all continuations, not departures - none of them ends a session, however long they last. Someone who needs a session that is still held takes it over, which asks the holder first; waiting for it to lapse is not part of the design.

A session is never held by a participant with nothing behind it. Losing a connection releases whatever it held, unless that same participant is already present on another connection - which is precisely the case a reload creates, and the reason a late-noticed dead connection can never evict a tab that has already returned. Ending a session administratively releases what it held by the same rule. So the roster and the lock always agree: a holder named in the interface is a holder someone can actually reach.
:::

## See who holds the session

::: basics
Click 'See Connection' in the banner to find out who holds the session. The page that opens also lets you end the connection.

::: details
'See Connection' opens the list that has the holder, scrolls to the holder's line and highlights it:

- **An assistant**: 'Settings > MCP Server', under 'Sessions'. The line also has the mark 'From your workbench', so you find the right one when several are connected.
- **A person**: 'Settings > WAVE Server', under 'Workbench Sessions'. [WAVE Server and browser sessions](../14-settings/07-wave-server-and-sessions.md) tells what the list shows.

Click 'Disconnect' on the line to end the connection.

::: design
**REQ-5.2.7.15**

Because a browser session is a real connection, a person holding the workbench is as traceable as an assistant. A person-held mirror banner names the holder by its connection identity rather than a generic "another session", and carries the same See connection path an assistant-held banner does - opening the WAVE Server section scrolled to and highlighting that exact session, with the means to end it beside it. Whoever, or whatever, is driving a shared session is always one step from the connection behind it.
:::

::: design
## Design decisions

### Session and take-over

| ID | Decision |
|----|----------|
| SESS-1 | The workbench holds a single active session at a time: one holder mutates it, and every other viewer (a second tab, another user, or the assistant) sees a live read-only mirror of the canvas AND the Variable Manager. Editing alone shows no extra chrome. This is single-writer mirroring, not co-editing - there are deliberately no per-viewer cursors or presence marks (a burden across differing screens). |
| SESS-2 | A mirroring view is read-only and marked by a prominent full-width banner directly below the breadcrumb bar (reusing the indigo read-only palette). The canvas edit controls are disabled and a Take Over control is always present. The tab keeps no undo history of its own, so the undo shortcuts do nothing there. |
| SESS-3 | The banner names the current holder and distinguishes kind by color: a person in indigo ("You're watching <name>"), an assistant in violet, named "<client> (MCP)" with the client's display name (MCP-8), such as "Claude Code (MCP)". The name always identifies the current holder, so successive hand-offs stay unambiguous. |
| SESS-4 | An assistant-held banner also carries a "See connection" button that opens Settings > MCP Server > Sessions, scrolled to and highlighting that exact client (violet ring + "From your workbench" chip) with Disconnect beside it, so the right client is ended even with several connected. |
| SESS-5 | Take Over never seizes the session - it requests it. The requester sees a waiting modal while the holder hands off, with a Force Take Over override for a holder that is unresponsive, a decline to override, or a wait that cannot be afforded. |
| SESS-6 | A person holding the session gets an approval modal ("<name> wants to take over" -> Hand over / Deny), whose body states the truth plainly: "<name> takes over editing this draft. You switch to watching, read-only." The assistant needs no modal - it finishes its current atomic step and releases itself (never a half-written test). An idle or abandoned session hands over immediately. |
| SESS-7 | Take-over continues the visible draft exactly as shown - nothing is saved or discarded, and the former holder becomes a read-only mirror. The tab that takes over or inherits starts a fresh undo history at that surface, so undo never brings back content from before the switch. Discarding is always a separate, explicit act, never a side effect of taking over; an unpublished function draft is carried over intact and never silently discarded. A run in flight goes on and is shown to its end in every tab; its controls go to the new holder (RUNM-8). A tab that becomes the holder with a saved, unchanged test open reads that test again |
| SESS-8 | The holder sees a subtle "N watching" indicator only while others mirror (nothing when editing alone); a forced take-over shows the former holder the window `Session taken over`, `Another session forced a take-over. You are now watching, read-only.`, so the read-only flip is not a surprise. |
| SESS-13 | The window `You now hold the session` says when nobody is watching: after the holder's tab closed while a request waited, its text is `You are now editing this draft; the previous holder's tab was closed.` |
| SESS-14 | An assistant that a run in the Workbench blocks is told so, with no name of the Test: `Another run is in progress`, and what to do: `Wait for it to end or ask the person to stop it, then retry.` |

### Session continuity

| ID | Decision |
|----|----------|
| SESS-9 | A participant's identity lasts as long as its browser tab, across reloads. A reload is a continuation, not a departure: the tab returns as the same participant and resumes what it held, with no read-only interval in between. Minting a new identity on every page load would make a tab a stranger to the session it owned a second earlier. |
| SESS-10 | Two tabs are always two participants, including when one is duplicated from the other. A tab that finds its identity already live elsewhere in the same browser takes a fresh one, so the single-active-session guarantee cannot be broken by copying a tab. |
| SESS-11 | Departure is announced by the tab from wherever it is in WAVE, not inferred from a connection going quiet. A holder who browses to another page keeps the session and keeps reporting; a connection can stop being noticed long after the person has gone, and a session that outlives its owner by that margin is indistinguishable to everyone else from one still in use. A departing tab's claim is kept for a short, bounded moment so a reload lands back in it, then the session is free. A tab that left gets no session back from an assistant either, unless a new page of it came back. A watching tab stays a watcher then, even when it is the only tab left, and takes over only to edit; with no holder left, the take-over is granted at once (SESS-6). |
| SESS-12 | A session is never held by a participant with nothing behind it. Losing a connection releases what it held unless that same participant is already present on another connection - the case a reload creates, and the reason a late-noticed dead connection can never evict a tab that has already returned. Ending a session administratively releases what it held by the same rule, so the roster and the lock always agree. |
:::
