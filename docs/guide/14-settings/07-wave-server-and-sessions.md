# WAVE Server and browser sessions

::: basics
'Settings > WAVE Server' shows the two servers behind WAVE and the browser sessions of the Workbench. Open it to see who works there, to end a session, or to look up an address of WAVE.

::: details
'WAVE Server' is a section of Settings, with its own entry in the menu. It holds two things:

- Two cards with facts about the servers of WAVE. You can read these facts, but not change them.
- 'Workbench Sessions', the live list of the connected browser sessions.

AI assistants that connect to WAVE are not in this list. You find them in 'Settings > MCP Server', next to the controls of their endpoint. See [AI assistants](../13-ai-assistants/index.md#see-who-is-connected).

To see what changed and what ran in WAVE, open the [Dashboard](../10-organize-tests/04-dashboard.md).

::: design
This decision sets what the page holds:

| ID | Decision |
|----|----------|
| WSRV-1 | Browser sessions are first-class connections, tracked the way MCP clients are. System Config has a dedicated "WAVE Server" section - its own entry in the Settings navigation, parallel to MCP Server - that lists every connected browser session. It is not merged into the MCP client list, which stays coupled to the MCP endpoint controls (you see who is talking to the endpoint where you turn it on). |

**REQ-5.2.7.15** Single-active-session ownership

Browser sessions are first-class connections in the same way as [AI assistants](../13-ai-assistants/index.md#see-who-is-connected). Every browser connected to WAVE is tracked as a named connection carrying its own identity - the browser and operating system it runs in - along with the address it connects from and its connection and last-active times, where "last active" is its last real interaction rather than connection keepalive. A dedicated WAVE Server section of System Config makes these connections visible and manageable. It presents the two servers behind WAVE - the one that serves the interface and the one that carries the API and the live sessions - as read-only facts: each server's running state, the numeric addresses it is reachable on, its listening port, and its bind scope. These facts are settled when WAVE starts and are shown for transparency rather than as controls, since the server that serves the operator cannot be reconfigured from within itself; anything on the section that is not manipulable as WAVE configuration is presented read-only.

| ID | Decision |
|----|----------|
| WSRV-8 | The WAVE Server section carries no recent-activity feed; operational "who did what" already lives on the Dashboard. This section stays a pure connection roster plus the read-only server facts. |
:::

## Read the server facts

::: basics
Each server has a card with its status, its address and its port. Click the copy icon beside an address to copy it. You can read these facts here, but not change them.

::: details
| Card | What the server does |
|---|---|
| Frontend Server | Serves the interface of WAVE to your browser. |
| Backend Server | Handles the API and the live sessions. |

Both cards show these facts:

| Fact | What it shows |
|---|---|
| Status | 'Running' or 'Stopped'. The card 'Backend Server' also gives the number of connected sessions. |
| Addresses | On 'Backend Server', each numeric address where you can reach it. On 'Frontend Server', the address that your browser uses. You can copy each one. |
| Port | The port that the server listens on. |
| Bind scope | From where the server can be reached: 'Local' for the WAVE host alone, or 'Network' for other machines too. |

The card 'Frontend Server' takes its facts from the address in your browser. So its 'Bind scope' says 'Local' whenever you open WAVE at an address such as `localhost`.

The card 'Backend Server' has two more facts:

- **Data folder**: The full path of the data folder that WAVE uses. You can copy it.
- **Config file**: The full path of the config file that WAVE uses. You can copy it.

A lock marks the port, the bind scope and the two paths. The command and the environment that start WAVE set the port, the addresses and the bind scope. They stay the same until WAVE starts again.

The config file sets the data folder at installation. It is fixed too when WAVE starts. See [Config file and data folder](01-config-file-and-data-folder.md).

::: design
| ID | Decision |
|----|----------|
| WSRV-2 | The section presents both WAVE servers as read-only fact cards - Frontend Server (serves the interface) and Backend Server (handles the API and live sessions) - each with a running status, the numeric addresses it is reachable on (copyable), and its port and bind scope shown lock-marked and non-editable. These are fixed when WAVE starts, by the launch command and environment, and cannot be changed from within the server that serves them; there is no enable/disable and no staged apply. The governing rule for the section: anything not manipulable as WAVE configuration is shown read-only. |

The Frontend Server card takes its address, port and bind scope from the address in the reader's browser. Bind scope reads Local for a loopback address such as localhost, and Network for any other.

| ID | Decision |
|----|----------|
| WSRV-10 | The Backend Server card carries a Data folder row: the absolute path of the data folder in use, lock-marked, read-only and copyable like the card's other facts. The data folder is set in the config file at installation and fixed when WAVE starts, so under WSRV-2 it is shown, never edited. |
| WSRV-11 | The Backend Server card carries a Config file row under Data folder: the absolute path of the config file in use, lock-marked, read-only and copyable. |
:::

## See who is connected

::: basics
Under 'Workbench Sessions', each line is one browser tab that opened the Workbench. 'Active' marks the session that edits, and 'Watching' marks one that follows it. 'You' marks your own sessions.

::: details
Each browser tab is a session of its own, so one person can have several. A tab comes into the list when you open the Workbench in it.

Each line shows one session:

| Part of a line | What it shows |
|---|---|
| Browser | The browser and the operating system, such as `Firefox (Linux)`. |
| 'You' | The session is in your own browser. |
| Role | 'Active' for the session that [holds the Workbench and edits](../13-ai-assistants/03-work-in-the-same-test.md). 'Watching' for a session that follows it and can only read. |
| Address | The address that the session connects from. |
| Times | When the session connected, and how long ago it was last active. |
| 'Disconnect' | The button that ends the session. |

A line has no role when its tab shows another page of WAVE and does not hold the Workbench.

The last active time tells when someone last used the Workbench in that tab. An open tab that nobody uses does not change it.

Your own sessions also have a light color and a bar on the left, so you know them before you end a session. When you have several tabs open in one browser, each of them has the mark 'You'.

While you watch a person's session in the Workbench, 'See Connection' in the banner [opens this list at that session](../13-ai-assistants/03-work-in-the-same-test.md#see-who-holds-the-session).

::: design
**REQ-5.2.7.15**

Below the server facts, a live roster lists every connected browser session and the role it currently plays: the session holding the editing lock reads as Active, and any session mirroring it read-only reads as Watching. An administrator can end any one of them behind a confirmation, or end all sessions or all but their own in a single guarded sweep. The administrator's own sessions are marked distinctly, and because one person may hold several tabs at once, every tab of their own browser carries that marking, so their own connections are never mistaken for another's. Ending a session disconnects that browser and returns it to a clearly disconnected state, from which a deliberate reconnect starts a fresh session. The identity a session carries is its connection - browser, operating system, and origin address - so that a session is always answerable to a real, reachable origin.

A browser tab comes into the roster when it opens the Workbench. It has no role while it shows another page and does not hold the editing lock.

| ID | Decision |
|----|----------|
| WSRV-3 | The Backend Server card carries the connected-session count; the live Workbench Sessions roster below lists each browser session as identity, address, connection time, last-active time, its live role, and a Disconnect. Identity resolves to the browser and operating system plus the connecting address - a permanent connection identity. The role marks the session currently holding the editing lock as Active and any session mirroring it read-only as Watching, so the roster shows not only who is connected but who is driving. |
| WSRV-4 | "Last active" reflects a session's last real interaction with the server, not socket keepalive traffic, so the timestamp is meaningful rather than always "just now". |
| WSRV-5 | The administrator's own sessions appear in the roster, marked distinctly - a "You" tag plus a subtle accent tint and left bar - so they are unmistakable at a glance before acting on them. The marker is browser-scoped: because one person may hold several tabs, every tab open in the administrator's own browser is tagged "You". |
| WSRV-9 | A person-holder mirror banner names the holder with its connection identity - "another session on <browser> (<os>)" - and carries the same See connection affordance the assistant banner already has, in the person's indigo tone. It opens Settings > WAVE Server > Sessions, scrolled to and highlighting that exact session (accent ring + scroll-into-view, the holder's row marked Active) with Disconnect beside it, so a person holder is always traceable to a real, terminable connection instead of a generic "another session". The highlight-and-scroll landing behavior is shared with the assistant's MCP landing (SESS-4), where the "From your workbench" chip still labels the destination row. |
:::

## Disconnect a session

::: basics
Click 'Disconnect' on a line to end that session, then confirm. That person goes back to the Dashboard. To work again, they open WAVE in a new browser tab.

::: details
| Button | Which sessions it ends |
|---|---|
| 'Disconnect', on a line | That session. It can be your own. |
| 'Disconnect Others', above the list | Every session but the one of the tab where you click. Your other tabs are disconnected too. |
| 'Disconnect All', above the list | Every session, and your own too. |

WAVE asks you to confirm each of the three. When you end your own session, you are disconnected too.

A tab that you disconnect goes back to the Dashboard and shows 'Session disconnected'. 'Reconnect' there reloads the page, but the tab stays disconnected. To work again, open WAVE in a new browser tab. You come back as a new session, because 'Disconnect' does not lock anyone out.

::: design
| ID | Decision |
|----|----------|
| WSRV-6 | Disconnect terminates a session. The disconnected tab returns to the dashboard with a clear "session disconnected" prompt offering a deliberate reconnect. Per-session Disconnect asks for confirmation before ending the row, one's own included (ending your own session drops you too). Someone who deliberately reconnects returns as a fresh session; hard lockout is a job for sign-in. |
| WSRV-7 | Two bulk actions sit at the top of the roster - Disconnect Others (every session except one's own) and Disconnect All (every session, one's own included) - each behind a confirmation, since sweeping everyone out (and Disconnect All logging oneself out on top of it) is the click to guard. Per-row Disconnect is confirmed as well. |

Disconnect Others keeps only the session of the tab where the person clicks it. The other tabs of the same browser are disconnected too.
:::
