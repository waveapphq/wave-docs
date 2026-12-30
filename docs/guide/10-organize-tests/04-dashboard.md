# Dashboard

::: basics
The Dashboard shows how much is in WAVE, what changed lately and what ran lately. It keeps itself up to date, and it has buttons for common tasks.

::: details
The Dashboard has these parts, from top to bottom:

| Part | What it shows |
|---|---|
| Sign at the top right | Whether the page [updates itself](#live-updates) |
| Four cards | The number of Tests, Suites, Regressions and recent runs |
| 'Recent Activity' | The items that changed last |
| 'Recent Executions' | The latest runs with their status |
| 'Quick Actions' | Buttons for common tasks |

The page fits the window of your browser, so it does not scroll. The two lists in the middle have the same height, and each one scrolls on its own. Each list has room for about five rows, and for more in a taller window.

::: design
> DASH-1 through DASH-23

| Element | Component | Customization |
|---------|-----------|---------------|
| Page | `div` | `h-full overflow-hidden`, `px-6 pt-6 pb-4` |
| Middle row | CSS Grid | `flex-1 min-h-[263px] auto-rows-fr` |
| Scrollbar | CSS | 8px, `--color-bg-muted` thumb |
:::

![The Dashboard with its four numbers, the recent activity, the recent executions and the quick actions](../pictures/dashboard.webp)

## Cards with numbers

::: basics
Four cards at the top show how many Tests, Suites, Regressions and recent runs there are.

::: details
Each card has a name and a number. Click a card to open the list that it counts.

The card 'Executions (24h)' counts the runs of the last 24 hours. Beside the number, it tells how many of them are running, passed and failed. In a new WAVE, all cards show zero.

::: design
| Element | Component | Customization |
|---------|-----------|---------------|
| Metrics grid | CSS Grid | 4 cols |
| Metric card | `card` | Label, count (text-5xl), subtitle |

The fourth card has the name 'Executions (24h)' and counts the runs of the last 24 hours. Its subtitle tells how many of them are running, passed and failed. A click on a card opens the list that it counts.
:::

## Recent activity

::: basics
This list shows which Tests, Suites and Regressions changed lately, and when.

::: details
The list holds the 50 Tests, Suites and Regressions that changed last, with the newest at the top. Each row shows an icon, the name of the item and a line of text.

The line starts with the type of the item and ends with the time of the last edit, such as `Edited 5m ago`. For a Test, it also tells how many Suites the Test is in, or `Unassigned` when it is in none. For a Suite, it tells how many Tests the Suite holds.

The icon has the same color as the icon of that page in the sidebar:

| Type | Color of the icon |
|---|---|
| Test | Green |
| Suite | Amber |
| Regression | Purple |

::: design
| Element | Component | Customization |
|---------|-----------|---------------|
| Activity section | `section` + `card` | `h-0 flex-grow`, `divide-y overflow-y-auto` |
| Activity icons | Lucide | TestTube2 #4ADE80, FolderKanban #F59E0B, GitBranch #A78BFA, Play #60A5FA |
| Activity name | `span` | `text-card-title` (theme-aware) |

The list holds the 50 Tests, Suites and Regressions that changed last, with the newest at the top. The line of a Test tells how many Suites the Test is in, or `Unassigned` when it is in none. The line of a Suite tells how many Tests it holds.
:::

## Recent runs

::: basics
This list shows the latest runs. A colored dot tells you the status: blue for a run that goes on, green for passed and red for failed. Click a run to open it.

::: details
'Recent Executions' lists the runs of the last 24 hours. Click a run to open its page.

The name of a run has three parts: what ran, its name and the environment. An example is `Suite > TLS Validation > Staging`.

The line below the name depends on the status:

| Status | Color | What the line shows |
|---|---|---|
| Running | Blue, with a dot that pulses | How much is done in percent, and how long the run has taken so far |
| Passed | Green | How long ago the run started |
| Failed | Red | How long ago the run started |
| Stopped, Skipped | Gray | How long ago the run started |

For a Suite or a Regression, the line also shows how many Tests are done, such as `5/10 tests done`. A run that goes on also has a progress bar.

To see all runs, open [Past runs](../11-results/01-past-runs.md).

::: design
| Element | Component | Customization |
|---------|-----------|---------------|
| Execution item | `article` | `py-3 flex flex-col gap-1`, not card |
| Status dot | `span` | `w-2 h-2 rounded-full`, `animate-pulse` for running |
| Status colors | CSS | info #22d3ee, success #4ade80, error #f87171, warning #fbbf24 |
| Progress bar | `progress` | Running/paused only, `h-1 pl-4` |

'Recent Executions' lists the runs of the last 24 hours, and a click on a run opens its page. The time of a run that has ended is how long ago it started. A stopped or skipped run is gray. Only a run of a Suite or a Regression shows how many Tests are done.
:::

## Quick actions

::: basics
Use the buttons at the bottom to create a Test, run a Regression or read reports.

::: details
| Button | What it opens |
|---|---|
| 'New Test' | The [Workbench](../05-workbench/index.md) with an empty canvas for a new Test |
| 'Run Regression' | The list of [Regressions](03-regressions.md), where you pick the one to run |
| 'View Reports' | The list of [reports](../11-results/02-reports.md) |

The buttons stay at the bottom of the page, whatever the height of the window. You reach them without scrolling.

::: design
| Element | Component | Customization |
|---------|-----------|---------------|
| Quick Actions | `section` | `flex-shrink-0` |

The buttons are 'New Test', 'Run Regression' and 'View Reports'. 'New Test' opens the Workbench with an empty canvas. 'Run Regression' opens the list of Regressions, where you pick the one to run, and 'View Reports' opens the list of reports.
:::

## Live updates

::: basics
The Dashboard updates itself every 5 seconds while you look at it. You see runs start and end, and you never need to reload the page.

::: details
The cards, 'Recent Activity' and 'Recent Executions' update together every 5 seconds. They also show runs from another tab or from another user. There is no refresh button, and you do not need one.

A sign at the top right tells you how the updates go:

| Sign | What it means |
|---|---|
| 'Live', with a dot that pulses | The page is visible, and the last update worked. |
| 'Paused', with a muted dot | The tab is hidden, so the updates wait. |
| 'Connection issue - retrying', with an amber dot | An update failed, or got no answer within 5 seconds. WAVE tries again. |

These rules hold for the updates:

- When an update fails, the page keeps the last good data. The next update that works brings the sign back to 'Live'.
- When you come back to a hidden tab, the page updates at once.
- The whole page shows an error only when its first load fails. Click 'Retry' to load it again.

To follow one run live from Block to Block, use the Workbench, as [Watch a run](../09-run-and-debug/04-watch-a-run.md) tells.

::: design
**REQ-3.2.2.17** Real-time dashboard with metrics

The Dashboard's summary metrics, Recent Activity, and Recent Executions surfaces keep themselves current while a user is looking at the page. State transitions in the backend - an execution starting, progressing, or reaching a terminal status - become visible on the Dashboard without any explicit user action.

**Refresh Mechanism**: The Dashboard uses interval polling of its aggregated summary endpoint. WebSocket push is intentionally not used here: the Dashboard is a glance surface that aggregates system-wide state, not a per-session live view, and binding it to engine-emitted events would couple the execution engine's step latency to the number of active Dashboard viewers. Polling keeps the read path fully decoupled from the execution path, is naturally resilient to network blips (the next tick recovers), and matches the coarse granularity users actually need on a summary page.

**Refresh Cadence**: The polling interval is aligned with the summary endpoint's server-side cache window, so each tick either returns fresh data or is served from cache without triggering recomputation. This keeps backend load independent of how many Dashboard clients are connected. The interval is deliberately coarser than the Workbench canvas refresh rate (which paints per-block transitions); a summary card flipping from "running" to "passed" within a few seconds of the underlying state change is indistinguishable to users from an instantaneous update.

**Request Serialization**: Ticks are strictly serial. The Dashboard never issues a second request while the previous one is still in flight, so a stalled or slow backend cannot cause a pile-up of concurrent in-flight requests on the client or at the server. The cadence is measured between request *starts*, not between response and next request: if a response takes 2 seconds, the next request is issued 3 seconds later; if it takes 5 seconds or more, the next request is issued immediately after the previous one completes. This keeps the effective tick-to-tick cadence stable at the poll-interval regardless of response latency, avoiding both starvation (slow responses stretching time between refreshes) and overload (fast responses firing too often).

**Request Timeout**: Each tick is bounded by the same poll interval: if a response has not been received by the next scheduled tick start, the in-flight request is aborted. This guarantees that a single stalled request cannot hold up refresh indefinitely - the cycle always progresses. Because requests are serial, the abort is also what unblocks the next tick.

**Refresh Scope**: All three Dashboard data surfaces - summary metric cards, Recent Activity, and Recent Executions - refresh together on every tick. They share a single aggregated response from the summary endpoint, so there is no cost to refreshing them as one unit, and keeping them coherent (all cards reflect the same point in time) is a requirement for the page to read correctly.

**Visibility-Based Pausing**: Polling pauses while the Dashboard tab is hidden and resumes immediately when the tab becomes visible again. A hidden tab that continues to poll wastes client bandwidth and server request budget for a view nobody is looking at. On becoming visible, an immediate refresh runs so the user sees a current snapshot rather than a snapshot from when they last looked at the tab.

**Gating**: Polling is not gated on whether any executions are currently running. A run started from another tab or by another user on a shared deployment must appear on the Dashboard without the current viewer having done anything; gating on locally-observed running state would miss these cases.

**Live-Refresh Indicator**: The Dashboard page header displays a small state-only status pill in place of a manual Refresh control. The pill conveys one of three qualitative states through a short fixed label and a status dot; it does not tick, count up, or otherwise animate its label, and it does not expose a relative-time readout on hover. On a healthy 5-second poll a running "Updated N ago" counter would produce a uninformative looping countdown that adds visual noise without telling the user anything they cannot already see from the live dot, and it would pull attention away from the actual Dashboard content. Users therefore learn at a glance whether the page is live, paused, or struggling, and nothing more - which is exactly what a summary surface needs. Users do not need a manual Refresh button because the data is always moving on its own, and the pill makes the auto-refresh behavior self-evident without paying any attention cost on the healthy path.

| Indicator State | Dot | Label | Meaning |
|-----------------|-----|-------|---------|
| Live | Pulsing | "Live" | Tab visible, last tick succeeded |
| Paused | Static, muted | "Paused" | Tab hidden, polling suspended |
| Reconnecting | Static, amber | "Connection issue - retrying" | Tab visible but recent ticks are failing; last good data is preserved |

**Error Semantics**: A failed tick does not degrade the Dashboard into a full error state. The previously-rendered data is retained and only the header pill transitions to the Reconnecting state, so the user keeps the last good view of the system. The pill flips to Reconnecting in two situations: (a) immediately when a tick fails (network error, HTTP error, or the request's own timeout), and (b) pre-emptively, mid-tick, via a watchdog that fires at the poll-interval mark while a request is still in flight - this is what makes a hung backend visible to the user without waiting for the underlying abort to surface as an error. A subsequent successful tick returns the pill to Live. The page only enters the hard error state when the very first page-load fetch fails outright, matching user expectations that a transient network blip should not wipe a screen full of data.

The error of a failed first load has the button 'Retry', which loads the page again.

**Session Recovery**: A full navigation away from and back to the Dashboard performs the standard initial fetch, then resumes the normal polling cadence. There is no separate "session recovery" path because the Dashboard is stateless across visits; every mount is a fresh read of aggregate state.
:::

::: design
## Design decisions

| ID | Decision |
|----|----------|
| DASH-1 | Four summary cards: Tests, Suites, Regressions, Recent Executions |
| DASH-2 | Empty state: zero counts |
| DASH-3 | Quick Actions section with common workflows |
| DASH-4 | Page fills viewport (`h-full`), no page-level scroll |
| DASH-5 | Quick Actions anchored at bottom (`flex-shrink-0`) |
| DASH-6 | Middle row uses `flex-1` to grow/shrink with viewport |
| DASH-7 | Middle sections min-height 263px (~5 rows visible) |
| DASH-8 | Cards use `h-0 flex-grow` for internal scrolling |
| DASH-9 | Both middle cards equal height via `auto-rows-fr` |
| DASH-10 | Page padding: `px-6 pt-6 pb-4` |
| DASH-11 | Activity icons match nav colors: Test=#4ADE80, Suite=#F59E0B, Regression=#A78BFA, Execution=#60A5FA |
| DASH-12 | Activity context: "Type · Parent · Edited timestamp" |
| DASH-13 | Section header outside card, content inside scrollable card |
| DASH-14 | Execution items in single-column list with `divide-y`, not cards |
| DASH-15 | Execution name: "Type > Name > Environment" |
| DASH-16 | Status info colored: Running=blue, Passed=green, Failed=red |
| DASH-17 | Custom scrollbar with theme variable `--color-bg-muted` |
| DASH-18 | Scrollbar: 8px width, 4px radius thumb |
| DASH-19 | Status format: Running="Running · X% · duration · N/M tests", Passed="Passed · time · N/N", Failed="Failed (X) · time · N/M" |
| DASH-20 | Progress bar only for running/paused, uses shadcn Progress |
| DASH-21 | Status dot pulses (`animate-pulse`) for running |
| DASH-22 | Status dot colors: `bg-info` #22d3ee, `bg-success` #4ade80, `bg-error` #f87171, `bg-warning` #fbbf24 |
| DASH-23 | Card title uses `text-card-title` (theme-aware) |
:::
