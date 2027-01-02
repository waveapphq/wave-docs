# Blocked pages

::: basics
A page in WAVE often needs several requests to load its data. When one of them fails, the page can look complete, but you cannot trust it. WAVE then blocks the page and offers to load the missing data again.

::: details
A read is one request for data. A page reads the records that it exists to show, and most pages read a second, smaller set of data too:

- The environments that a profile can hold values for.
- The tags that filter a list.
- The Suites that a Test can go into.

When one of these smaller reads fails, the page can still look complete and ready to use, but you cannot trust it. WAVE then blocks the page. The page blurs and stops responding. A card says what did not load and offers to load it again.

::: design
Loading a page is rarely one request. Alongside the records a page exists to show, most pages read a second, smaller set of data before the user can act on what they see: the environments a profile can hold values for, the tags a list can be filtered by, the suites a test can be filed under. When one of those supporting reads fails while the page itself renders perfectly, the page is not degraded, it is wrong. It presents a complete, operable interface built on data it never received.
:::

## Which failures block a page

::: basics
A page is blocked when it has its main records but lacks other data, such as the tags of a filter. When the main records do not load, most pages show an error with their own 'Try Again' instead.

::: details
There are two kinds of read. What the page does with the data decides the kind:

- **Primary**: the records that the page exists to show. When this read fails, an error with its own 'Try Again' replaces the content of the page.
- **Supporting**: every other read. When one fails, WAVE blocks the page.

The Workbench is an exception. When the Test itself does not load, WAVE blocks the page too.

No read is optional. A read that only fills a filter menu blocks the page, like a read that fills an editor. So does a read that the page starts on its own, such as one that restores your work in the background.

When reads of both kinds fail in the same load, only the full-page error shows. A card that was already there goes away, so the two never show together.

A page reads only the data for what it shows. A page with sections, such as [Settings](../../guide/14-settings/index.md), reads the data of a section when you open that section. A section that you have not opened cannot block the page.

::: design
**Load Step Classification**: Every read a surface performs while loading is one of two kinds, and the kind decides what its failure looks like. A surface declares the kind for each of its own reads; the kind is a property of what the surface does with the data, not of the endpoint.

| Kind | Definition | Failure Behavior |
|------|------------|------------------|
| Primary | The records the surface exists to show | The error state the surface already owns replaces its content; for a page that is the full-page error state (LIST-5), because there is nothing left to render. The Workbench is the exception: a Test that does not load blocks the page |
| Supporting | Every other read the surface performs | The surface is blocked, as [What a blocked page looks like](#what-a-blocked-page-looks-like) describes |

**Primary Failure Wins**: When the read a surface exists to show fails, that surface shows the error state it already owns and nothing is blocked (except the Workbench, which is blocked when its Test does not load), whatever else failed in the same load. The two states never appear together, and a block already raised for a supporting read is cleared as soon as the primary read is known to have failed. The reason is recovery: the full-page error state carries its own Try Again, and a card sitting over it would leave that control inert underneath, so the user would have to get past the block before reaching the one thing that reloads the page, and a one-click recovery would cost two. There is also nothing left to guard, because the records the supporting data was going to serve never arrived either.

**There Is No Third Kind**: No read is optional and no failure is absorbed. A read whose result merely decorates something already on screen is still a read the surface goes on to make claims about: it says these are the tags the user has, these are the types the server offers. If the request never arrived, every one of those claims is unfounded, and a surface that presents them anyway is stating something it does not know. So a failed supporting read blocks whatever asked for it, whether that data was going to fill an editor or paint a filter menu.

**Who Asked Does Not Matter**: A read the surface started on its own, such as restoring work in the background, blocks on failure exactly like one the user triggered. Being interrupted by something you did not ask for is only a trap when there is no way out, and there is no way out to hunt for here: the block has nothing to dismiss and the sidebar is live, so leaving costs one click.

**A Surface Reads Only for What It Is Showing**: A surface performs the reads its visible content needs and no others. A page divided into sections reads a section's data when the user opens that section, so a section nobody is looking at can never block the page over data that is not on screen. Reading everything a page might eventually need on arrival is not done: it makes the whole page hostage to the least relevant thing in it, and someone reading the About section of Settings would be stopped by a tag list that section never uses.
:::

## Where a failure shows

::: basics
Only a failed load blocks a page. When an action fails, such as a delete, a notice or the open window tells you. When a refresh on a timer fails, the last good data stays, and the page says so.

::: details
WAVE reports every failed request in a place where you already look. What you were doing decides the place:

| What failed | Where you see the failure |
|---|---|
| A load that the page needs before you can use it | A card [blocks the page](#what-a-blocked-page-looks-like). |
| An action that you started, such as an export, a delete or a backup | In a [notice](01-notices.md), in place of the one that confirms the action, or in the error line of the window where you started it. |
| A refresh on a timer | Beside the data that it refreshes. The last good data stays on the page. |

A failed action does not block the page, so you can go on with your work.

Two places show how a failed refresh looks:

- The [Dashboard](../../guide/10-organize-tests/04-dashboard.md) reports it in the small sign for its connection at the top.
- The window 'Session Artifacts' of the Workbench keeps its list of [files](../../guide/11-results/03-artifacts.md#see-the-files-of-a-run-in-the-workbench). A line above the list says that this is the last known state.

Only the reads on a timer work this way. The window 'Session Artifacts' also reads its files when you open it, when you refresh it, when the session starts, and when a run starts or ends. When one of those reads fails, it blocks the page like any other load.

A window that covers the page and reads its own data reports a failure inside the window. The page behind it does not blur:

- When the window has nothing to show without the data, it shows an error with one 'Try Again'. The error names every read that failed.
- When the read only adds to what the window shows, such as the next page of a list, the content stays. The retry is beside it.

::: design
**Which Surface Answers Which Failure**: A failed request is reported where the user is already looking, and what they were doing decides where that is.

| The request | Where its failure is reported |
|-------------|-------------------------------|
| A read a surface performs in order to become usable | The surface is blocked, as [What a blocked page looks like](#what-a-blocked-page-looks-like) describes |
| An action the user just triggered, such as an export, a delete or a backup | Where the gesture was made: the toast that would have confirmed it, or the error line of the dialog it was started from |
| A read repeating on a timer to keep already-rendered data current | In place, beside the data it refreshes, which stays on screen as the last good copy |

An action reports back to the gesture that started it, because that is where the user's attention already is, and blocking a page somebody is still working on answers a question they did not ask. The three differ only in where the report appears. None of them permits silence and none of them permits a default: every failed request is reported somewhere the user can see it, and no failure is ever answered with a value.

**A Refresh Is Not a Load Step**: This is about becoming usable, not about staying current. A surface that repeats a read on a timer to keep already-rendered data fresh reports a failed tick in place, keeps the last good data and says so, as the Dashboard does with its connection pill and the workbench's session artifacts sheet does with the line above its file list, which keeps the files last read and states beside them that this is the last known state. That is a failure reported, not a failure absorbed, and it is the only shape in which a failed read leaves a surface usable. The same surface's other reads are load steps and behave like load steps: the sheet's own refresh, and the reads that follow the session starting, a run starting or ending and the sheet being opened, block on failure like any other read a surface performs to become usable.

**What the Surface Is**: The blocked region is whatever the failed read serves. For a page it is the route content. For a modal that performs its own reads, it is the modal, and a read the modal needs before it can show anything lands in the error state that modal already owns, behind the single Try Again that state carries. A read that only adds to what the modal is already showing, such as the next page of a list the user is scrolling, is not one of those: it has content behind it that the error state would discard, so what is on screen stays and the retry sits beside it. The page behind an open modal is never blurred: the user is inside the modal, and putting a second competing recovery gesture on a surface they did not leave answers the wrong question.
:::

## Empty lists and features that are off

::: basics
WAVE never shows a failed request as an empty list. An empty list means that the server answered and has nothing to show.

::: details
WAVE never puts an empty list, a zero or another value that looks like an answer in the place of a failed read. An empty list always means that the server answered and has nothing to show.

One answer brings no data and is still not a failure: the server says that a feature is not enabled. WAVE then uses the default for a feature that is off. It blocks nothing and reports nothing. Only an answer that clearly says so counts. All of these are failures:

- The server refuses the request for another reason.
- The request times out or never arrives.
- WAVE cannot read the answer.

Some defaults are there for safety. For example, secrets stay masked until the server says that they may be shown. They stay masked when the feature is off and also when the read fails, so a failed read never shows a secret.

WAVE reads the switches for [masking](../../guide/07-secrets/01-masking-and-reveal.md) when the app starts, for all pages together. If that read fails, no page is blocked. A notice names what did not load and gives the server's reason. WAVE reads the switches again each time the connection comes back, until a read succeeds.

The page 'Secret Masking' under Settings > General has these switches and reads them again when you open it. If they are unavailable, the page shows the reason in place of the switches, with the button 'Try Again'.

::: design
**Empty Is Not Failed**: A read that fails is reported as a failure. It is never substituted with an empty collection, a zero, or any other default a caller could mistake for an answer. The two facts are not interchangeable: emptiness is something the server said, and failure is the absence of anything said at all. A page that conflates them tells the user they have no environments when they have several, opens an editor with every field blank, and offers a Save assembled from data it never received.

**A Configuration Is Not a Failure**: One reply leaves a caller without data and is still not a failure, because it is an answer. A capability can be legitimately switched off in a working install, and asking for one that is off gets a supported reply naming that condition: the capability is not enabled here. That is information, not a lost request, so the caller takes the documented default for that capability being off, nothing is blocked and nothing is reported, because nothing went wrong. The line is drawn at what came back and never at how badly the caller wanted the data: a request refused for any other reason, timed out, never delivered, or answered with something unreadable is a failure, and it is reported like every other failure on this page. The distinction is never inferred. Only an explicit answer naming the condition counts, so no failure may be read as "probably switched off". Where the default that stands in the absence of data exists for safety rather than convenience, such as keeping secrets masked until the server says they may be shown, that default holds in both cases: it is what the capability being off means, and it is also what is held while a genuine failure is reported, so a failed read can never expose what a working install would have kept hidden. What the user is told is the only difference between the two. The supported answer passes in silence, because the safe default is what that answer means and nothing went wrong. A genuine failure is reported once, for the attempt that failed, where the user can see it: flags read for the whole application as it starts, and again after a failed read each time the connection to WAVE comes back, are reported in a toast naming what did not load and carrying the server's own reason, since no one surface asked for them. The settings section that edits those flags reads them again when it is opened and, whatever came back, puts in place of its controls the reason they are unavailable and an offer to load them again; that is the state of the capability the section exists to edit, not a second report of a failure. This is the only case in the product where a caller takes a default and reports nothing, and it is deliberately narrow: it covers a supported answer that names its own condition, and nothing else.
:::

## What a blocked page looks like

::: basics
The page is blurred and does not react to the mouse or the keyboard. A card in the middle says what did not load. You cannot close it, but you can go to another page in the sidebar.

::: details
The page is blocked at the moment when WAVE knows of the failure. A window that floats on the page, such as the one of a Block, is blocked with it.

A card sits over the center of the blurred page:

| Part of the card | What it shows |
|---|---|
| Icon | A warning sign. |
| Title | 'Could not load', then the name of every read that failed. |
| Text | `This page cannot be used until it loads.` For more than one failed read, it says `until they load`. |
| 'Details' | The failed requests and the reasons. This part is closed until you open it. |
| 'Try Again' | The button that repeats what failed. |

The card has no 'Cancel' and no close button, because the page behind it cannot be trusted. To leave the page, use the navigation sidebar. It stays sharp and works, with its theme and collapse controls.

Each failed read has a short name in the title. The names are always in the same order, whichever read failed first. When two reads have the same name, the title shows it once. These are some of the titles:

| Page | What did not load | Title |
|---|---|---|
| Workbench | A Test and its Blocks | `Could not load test and its Blocks` |
| Workbench | Only one of the two | `Could not load test` |
| Workbench, while it follows a run | The next Test of the run, or the session | `Could not load the next Test of this run` |
| Page of a Function | The versions, after you deleted one | `Could not load versions` |
| Page of a Suite or a Regression | The tags | `Could not load tags` |

Nothing on the blocked page reacts to a click, a tap, a key or `Tab`, and a screen reader cannot reach it. The card takes the focus when it appears, and a screen reader announces it as an alert. The blur and the card appear at once, with no animation.

Only the part of WAVE that raised a failure clears it. Another load that succeeds does not remove it, and a later failure does not replace one that you have not answered. When you leave the page, its card goes too.

While the Workbench follows a run, a blocked page does not stop the run:

- The card shows when the next Test does not load, or when every read of the session fails for 3 seconds. One failed read among good ones shows nothing.
- The last Test stays on the canvas behind the card.
- 'Try Again' reads the data again, and the Workbench goes on with the run.
- When the run has ended or was stopped, WAVE opens the page of the run.

::: design
**What the User Sees**: This section and the next three describe the page case, which is the one that needs a treatment of its own; a blocked modal shows the error state it already has. The route content, including any floating sheet open on the page, blurs and stops responding the moment the failure is known. There is no intermediate state, no interstitial and no second step. A card sits over the blurred content carrying a warning icon, a title naming everything that did not load, one line stating that the page cannot be used until what failed has loaded, a folded Details disclosure, and a single Try Again.

| Element | Property | Value |
|---------|----------|-------|
| Blocked region | Treatment | Blurred, under a translucent wash, and inert |
| Card | Position | Centered over the blocked region, outside it |
| Icon | Semantic | Warning |
| Title | Pattern | "Could not load `<what failed>`", naming every read that failed rather than the first |
| Description | Pattern | Agrees with the title: "This page cannot be used until it loads." when one read failed, "This page cannot be used until they load." when more than one did |
| Disclosure | Label | "Details", folded by default |
| Primary action | Label | "Try Again" |
| Dismissal | Behavior | None; the card has no Cancel and no close control |

**Every Failure Is Named**: Each read carries the name it is known by in the title, a short name with no leading article, so that several of them join into one sentence and a name two failed reads share is said once. When more than one of a surface's reads fails in the same load, the surface names all of them rather than only the first. Naming one and dropping the rest is not done: it hides a failure that is about to be reported as fixed, and it leaves the user with no way to tell why the surface is still stopped after a retry they watched succeed. On a blocked page the details then carry each failed read's own request and reason under the name of the read it belongs to, and Try Again re-runs exactly the set that failed, narrowing the card to whichever of them failed again.

**Blocked Means Inert, Not Covered**: Nothing inside the blocked region accepts a click, a tap, a keystroke or the Tab key, and it stays that way if the covering layer is removed. A transparent layer that swallows pointer events is not sufficient and is not used: focus, the keyboard and assistive technology all reach straight through it, so the page would remain fully operable for anyone not driving it with a mouse. The blur and the wash laid over the region are presentation only and take no input of their own; the region is genuinely unreachable underneath them. The card is not part of the blocked region, so it stays usable.

**The Boundary Is the Route Content**: Blocking stops where the page ends and the application begins. The navigation sidebar, its theme and collapse controls and everything else belonging to the application shell stay sharp and fully usable, so the user is never stranded and leaving is always one click away. A failed read on one page is no reason to take the whole product away.

**No Cancel**: The card offers no way to dismiss itself, because there is nothing for dismissal to mean. Behind it is a page that cannot be trusted, so handing it back would only restore the problem the block exists to prevent. Navigating away is the way out, and the sidebar is what makes that available at all times.

**A Block Belongs to Whoever Raised It**: Each block is owned by the surface that raised it, and only that surface clears it. A surface finishing a clean load never removes a block another surface put up, and a failure raised later never takes the place of one the user has not answered yet. A surface that goes away clears its own block, so a block never outlives the surface it describes and none is left waiting on the next page.

**Accessibility**: The card takes focus when it appears and is announced as an alert. Because the blocked region is genuinely inert, it is absent from the tab order and from the accessibility tree, so no keyboard or screen-reader path leads into it from the card or from the sidebar. Nothing about the arrival is animated: the card is drawn at full strength and the region behind it blurs at the same moment, the moment the failure is known. There is no fade, no entrance transition and therefore no separate reduced-motion path, because there is no motion to suppress.

**REQ-5.2.1.22** Blocked Page Titles

A blocked page names every read that failed, in one fixed order: the order in which the page declares its reads, whichever of them failed first (LIST-22). Two failures of the same page therefore always read the same.

| Page | What failed | Title |
|------|-------------|-------|
| Workbench | A Test's details and its Blocks | `Could not load test and its Blocks` |
| Workbench | Only one of the two | `Could not load test` |
| Workbench following a run | The next Test, or the session, of the run | `Could not load the next Test of this run` |
| Function page | The versions, after a version was deleted | `Could not load versions` |
| Suite page and Regression page | The tags | `Could not load tags` |

**Following a Run**: The run goes on whatever the page could not read; the page never ends it and does not leave while it runs. The card shows when the read of the next Test fails, or when every read of the session failed over the 3 seconds the page waits. One failed read among good ones shows nothing, and with good reads and no next Test yet the page keeps waiting. The last Test stays on the canvas behind the card. Try Again reads again and follows on. Once the run itself has ended or was stopped, the page goes to the run's page, from the card and from its Try Again too.

**After a Version Delete**: The list of versions on screen is wrong until it loads again, so a failed reload blocks the Function page. The page leaves for the Functions list only when the Function itself is gone.
:::

## Read and copy the details

::: basics
Open 'Details' on the card to see the failed request and the reason. Copy the text to report the problem.

::: details
Open 'Details' when you have to report the problem. The details hold what you need to find the request in a server log:

::: design
**Failure Detail**: The Details disclosure is folded by default, because the normal reading of the card is "this did not load, try again" and the rest is for the person who has to report it. Opened, it holds everything needed to identify one request in a server log.

::: details design
| Field | Content |
|-------|---------|
| Request | Method and path |
| Outcome | Status code and reason; omitted when the request never got a response, and the message then names the transport failure |
| Duration | Elapsed time until the failure |
| Correlation | Request ID |
| Time | Local timestamp |
| Message | The server's own message, including any trace it returned |

::: details
When several reads failed, the details show the request and the reason of each one under its name.

A copy button, an icon with a tooltip, is in the top-right corner while the details are open, and it stays there when you scroll. It copies the whole text, not only the part that you see. It also works when you open WAVE over plain HTTP on a local network.

The details have a maximum height and scroll. A long line wraps and never goes under the copy button. A long trace never makes the card larger than the browser window, and 'Try Again' stays in its place.

::: design
The panel is height-capped and scrolls; a long line wraps and stays clear of the copy control. A one-line reason and a hundred-line trace therefore occupy the same space: Try Again never moves, and the card never grows past the window whatever the server sends back.

**Copying the Detail**: A copy control sits in the top-right corner of the details panel, icon only, with a tooltip naming what it does. It appears only while the details are open, and it holds its corner while the panel scrolls. It copies the whole payload rather than the part currently in view, because the reason to copy a trace is to paste all of it somewhere else. Copying works over plain HTTP on a local network, where the browser's clipboard interface is unavailable.
:::

## Try again

::: basics
Click 'Try Again' to load only what failed. The card then goes away, and the page works as normal. If the load fails again, the card stays and shows the new reason.

::: details
'Try Again' on the card repeats each read that failed, and no other. The records on the page do not change, and you lose nothing that you did there.

| Result | What you see |
|---|---|
| Every read succeeds | The card goes away, and the page works as normal. |
| Some reads fail again | The card stays and names only those reads, with their new reasons. |
| Every read fails again | The card stays, with the new reasons in place of the old ones. |

The 'Try Again' of a full-page error or of a window also repeats every read that failed there, the supporting ones too. So one click is enough to recover, and each reason that you see comes from the latest attempt.

::: design
**Recovery**: Try Again re-runs only the reads that failed. Nothing else is re-fetched, no state is discarded, and the records already on the page are untouched. On success the card disappears and the page is completely normal. On failure the card stays and carries the new failure in its place, so repeated attempts do not accumulate and the user always sees the most recent reason.

**A Retry Re-Reads, It Never Replays**: Every retry a surface offers, the card's Try Again and the surface's own alike, re-runs each of that surface's reads that failed in the load and reports only what those fresh attempts come back with. A reason is never replayed from memory, so everything on screen describes an attempt that has just been made and recovery is one gesture. Re-running part of the set and remembering the rest is wrong twice over: a surface whose own retry re-read only its records put the card straight back up quoting a supporting read this attempt had never touched, one that may already have recovered, and getting out of a single failed load then cost two separate retries.
:::

## Protect saved data

::: basics
WAVE does not let you save a change that is based on data that did not load. Otherwise, a form with empty fields could erase your values.

::: details
While a page is blocked, you cannot open an editor or a window, or start an action, that only this page offers. Otherwise, you could open a form with empty fields, save it, and erase values that never loaded.

WAVE also refuses a change that is based on a failed read, wherever you try to make it. It always tells you about the refusal:

- An editor that stays open shows it in its own error line. The line names what did not load and says to load it again before you save.
- A [confirmation window](03-errors-and-confirmations.md#the-confirmation-window) closes when you confirm, so a notice shows the refusal. The notice names the action that did not happen and the data that did not arrive.

::: design
**No Write Is Built From a Failed Read**: While a page is blocked, no editor, dialog or action reachable only from that page can be opened, so nothing can construct a write from data that never arrived. This is the point of blocking rather than warning: a page that merely announced the failure would still let the user open a form whose fields are empty because the values were never loaded, and saving it would erase them. Blocking is not the only guard. A write assembled from a read known to have failed is refused wherever it is attempted, and the refusal is always reported: a refusal is never a gesture that appears to do nothing. Where the surface the user is looking at survives the refusal, such as an editor that stays open, the refusal appears in that surface's own error line, naming what did not load and saying to load it again before saving. Where the surface does not survive, the refusal is reported at the gesture in a toast naming the action that did not happen and the read that did not arrive; confirmation dialogs are the case that matters, since confirming always dismisses them and an error line inside one could never be read. The guarantee therefore does not rest on the block having reached every surface first.
:::

::: design
## Design decisions

### Blocked page after a failed load step

> Extends LIST-4 through LIST-6 with a fourth page state.

| ID | Decision |
|----|----------|
| LIST-10 | Loading a surface is more than one read, and each read is one of two kinds, classified by what the surface does with it. The records the surface exists to show are primary; every other read is supporting. Primary failure keeps the existing full-page error state (LIST-5) because there is nothing left to render, and supporting failure blocks the surface, because it renders perfectly and every claim it then makes about the user's data is unfounded. A third kind for reads that only enrich something already usable is rejected: the enrichment is still presented as fact, so a filter menu built from a tag list that never arrived tells the user these are their tags when nobody knows. There is no optional read and no failure quietly absorbed. |
| LIST-11 | A read that fails is never reported as an empty result. Emptiness is something the server said; failure is the absence of anything said at all, and substituting one for the other turns a dropped request into a false statement about the user's data. On the environments page, one failed request read as empty would tell the user they have no environments when they have several, open the editor with every value blank, and leave Save enabled over data that was never loaded. |
| LIST-12 | The blocked page is one state, entered the moment the failure is known. The route content blurs and a card sits over it with a warning icon, a title naming what did not load, a second line that agrees with that title ("This page cannot be used until it loads." for one failed read, "This page cannot be used until they load." for more than one), a folded Details disclosure and a single Try Again. No modal, no interstitial, no two-step. |
| LIST-13 | Blocked means inert, not covered. Nothing in the blocked region takes a click, a tap, a keystroke or the Tab key, and removing the covering layer does not bring it back. A transparent layer that swallows pointer events is rejected: focus, the keyboard and assistive technology reach straight through it, so the page would stay fully operable for anyone not driving it with a mouse. The card sits outside the blocked region, otherwise it dies with the page. |
| LIST-14 | Blocking stops where the page ends and the application begins. The navigation sidebar and its controls stay sharp and fully usable, so leaving is always one click away. A failed read on one page is no reason to take the whole product away. |
| LIST-15 | The card has no Cancel and no close control. Dismissal would hand the user back a page that cannot be trusted, which is the exact state the block exists to prevent, so there is nothing for it to mean. Navigating away is the way out, and the live sidebar is what makes that available at all times. |
| LIST-16 | Try Again re-runs only the reads that failed. Nothing else is re-fetched, no state is discarded and the records already on the page are untouched. On success the card goes and the page is completely normal; on failure the card stays and carries the newest failure in place of the previous one, so attempts do not accumulate. |
| LIST-17 | Details are folded by default and carry method and path, status, duration, request id, timestamp and the server's own message. The panel is height-capped and scrolls, and a long line wraps clear of the copy control, so a one-line reason and a hundred-line trace occupy the same space: Try Again never moves and the card never grows past the window. A copy control sits in the panel's top-right corner, icon only, with a tooltip, visible only while the details are open; it holds its corner while the panel scrolls and copies the whole payload rather than the visible part, because the reason to copy a trace is to paste all of it somewhere else. |

### Blocked surfaces beyond the page

| ID | Decision |
|----|----------|
| LIST-18 | The blocked surface is whatever the failed read serves. For a page that is the route content; for a modal that performs its own reads it is the modal, and the failure lands in the error state that modal already owns rather than blurring the page behind it. Blurring the page behind an open modal is rejected: the user is inside the modal and has not left it, so a card on the surface they cannot see puts a second Try Again on screen competing with the one already in front of them. One failure model and one retry gesture per surface. |
| LIST-19 | A read the surface started for itself, such as restoring earlier work in the background, blocks on failure exactly like one the user asked for. Treating unrequested reads as exempt is rejected: their results are used the same way and the surface makes the same claims from them, so exempting them buys nothing but a quieter wrong answer. Interrupting someone who asked for nothing is only a trap when there is no way out, and here there is nothing to dismiss and the sidebar stays live, so leaving is one click. |

### Blocking precedence, ownership and scope

> Refines LIST-10 through LIST-19.

| ID | Decision |
|----|----------|
| LIST-20 | When the read a surface exists to show fails, that surface shows the error state it already owns and nothing is blocked (except the Workbench, which is blocked when its Test does not load), whatever else failed in the same load; a block the surface had already raised is cleared. Primary failure wins outright because the block has nothing left to guard - the records never arrived, so neither did the editors and filter menus the supporting data was going to serve. Letting both states stand is rejected: the full-page error state carries its own Try Again, and blocking renders that control inert underneath the card, so the user has to get past the block before reaching the one thing that reloads the page and a one-click recovery costs two. |
| LIST-21 | A block belongs to the surface that raised it, and only that surface clears it. A surface finishing a clean load never erases a card another surface put up, and a failure raised later never takes the place of one the user has not answered yet. One slot shared by the whole application is rejected: any load finishing anywhere silently removes the failure the user is reading, leaving a page that is still unusable with nothing left on screen to say why. A surface that goes away clears its own block, so no block outlives the surface it describes. |
| LIST-22 | A stopped surface names every read that failed in that load, not just the first, in the order the surface declares its reads, whichever failed first; on a blocked page the details then carry each failed read's request and reason under its own name. Try Again re-runs exactly that set, and the card narrows to whichever of them failed again. Naming one and dropping the rest is rejected: the surface then reports as fixed a failure the user was never told about, and after a retry they watched succeed it stays stopped with nothing on screen to say why. |
| LIST-23 | A surface reads only what its visible content needs. A page divided into sections reads a section's data when the user opens that section, so a section nobody is looking at cannot block the page over data that is not on screen. Loading everything a page might eventually need on arrival is rejected: it makes the whole page hostage to the least relevant thing in it, and someone reading the About section of Settings would be stopped by a tag list that section never uses. |

### Retry, the one reply that is not a failure, and where a failure is reported

> Refines LIST-10 through LIST-23.

| ID | Decision |
|----|----------|
| LIST-24 | Every retry a surface offers, the card's and the surface's own alike, re-runs each of that surface's reads that failed in the load and shows only what those fresh attempts come back with. No reason is ever replayed from memory, so recovery is one gesture and every reason on screen describes an attempt just made. Re-running part of the set and remembering the rest is rejected because it fails twice over: a surface whose own retry re-reads only its records puts the card straight back up quoting a supporting read that attempt never touched and that may already have recovered, and one failed load then costs two separate retries. |
| LIST-25 | A supported answer saying a capability is not enabled on this install is an answer, not a failure: the caller takes the documented default for that capability being off, nothing is blocked and nothing is reported. Some capabilities are legitimately switched off in a working product, and blocking on one of them would stop every page of an install that is behaving exactly as configured. The line is drawn at what came back and never at how much the caller wanted the data, so anything refused for another reason, timed out, undelivered or unreadable is a failure and is reported, and the distinction is never inferred, so no failure may be read as "probably switched off". Where the default exists for safety rather than convenience, such as keeping secrets masked until the server says they may be shown, the safe default holds while the failure is reported, so a failed read can never reveal what a working install would have kept hidden. Calling such a read merely optional is rejected: optional is the caller's opinion of the data rather than something the server said, and it would readmit every swallow this family exists to remove. |
| LIST-26 | Where a failure is reported follows what the user was doing. A read a surface performs in order to become usable blocks that surface; an action the user just triggered reports at the gesture that started it, in the toast that would have confirmed it or the error line of the dialog it was started from; a read repeating on a timer reports in place and keeps the last good data on screen. One treatment for all three is rejected in both directions: blocking on a failed export takes away a page that still works over something the user can simply try again, and reporting a failed load in a toast leaves an unusable page looking normal once the toast is closed. What none of the three allows is silence, or a default the user would read as an answer. |
:::
