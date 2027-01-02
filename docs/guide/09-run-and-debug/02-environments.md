# Environments

::: basics
An environment is a named place that you test, such as a lab or a cluster. Every run uses one environment. It decides which values your connection profiles give to the run, so one Test can check many places.

::: details
An environment has a name, such as `Dev-West-App2`, and it can have tags, such as `dev`, `west` and `app2`. The environments are one flat list. Use tags to sort them your own way.

Every run needs an environment. A [connection profile](../12-connection-profiles.md) has its own values for each environment, so the environment of a run decides which values the run gets. The same Test can then run against different labs, clusters or namespaces.

::: basics details
```mermaid
flowchart LR
  accTitle: The environment of a run picks the values of a profile
  T[One Test] --> P[Connection profile db]
  P -->|run with Dev| A[(Database of Dev)]
  P -->|run with Staging| B[(Database of Staging)]
```

::: design
**Ashley** (primary - environment setup), **Will** (selecting environment for runs)

"Configure environments so I can run tests against different labs/clusters/namespaces"

**Environment**: A named target configuration (e.g., "Dev-West-App2")
- Flat list (not hierarchical)
- Tags for flexible categorization (e.g., `dev`, `west`, `app2`)
:::

![The window Select Environment with Staging picked at the top, then Recent and Others](../pictures/environments.webp)

## Pick an environment

::: basics
In the Workbench, click the button 'Select Environment' in the toolbar and pick one. The button then shows its name, and your runs in the Workbench use it. When you run a Test, a Suite or a Regression from its list, WAVE asks you for the environment first.

::: details
The same window opens wherever you start a run, with the same environments in the same places. The button in the Workbench toolbar shows the environment that you picked, or 'Select Environment' when you picked none. While an environment is picked, 'Run' and 'Debug' use it and do not open this window.

What a click does depends on where you open the window:

::: design
**REQ-5.2.1.28** One Environment list in every picker

One Environment window with one list serves the Workbench, the script editors, the Run dialogs of Tests, Suites and Regressions, and Re-run. A person learns it once, and finds the same Environment in the same place wherever a run starts.

**With and without a footer**: The window has a footer only where it starts something (RUN-4, RUN-14, RUN-15, LISTRUN-11, LISTRUN-12):

| Opened from | Title | Footer | A click on a row |
|-------------|-------|--------|------------------|
| The Environment button in the Workbench toolbar | `Select Environment` | None | Picks the Environment and closes the window; nothing starts |
| Run or Debug in the Workbench with no Environment chosen | `Run Test` or `Debug Test` | Cancel, and Run or Debug | Picks only; the starting button sets the Environment and starts |
| Run in a Python, SQL or OpenSearch query editor | `Run Test` | Cancel and Run | Picks only; Run sets the Environment and starts |
| Run on a Test, a Suite or a Regression, and Re-run | `Run Test`, `Run Suite`, `Run Regression` | Cancel and Run | Picks only; Run starts |

::: details
| Where you open it | Title of the window | What a click on a row does |
|---|---|---|
| The environment button in the Workbench toolbar | 'Select Environment' | Picks the environment and closes the window. Nothing starts. |
| 'Run' or 'Debug' in the Workbench, with no environment picked | 'Run Test' or 'Debug Test' | Only picks. Click 'Run' or 'Debug' in the window to use the environment and start. |
| 'Run' in a Python, SQL or OpenSearch query editor | 'Run Test' | Only picks. Click 'Run' in the window to use the environment and start. |
| 'Run' on a Test, a Suite or a Regression, and 'Re-run' | 'Run Test', 'Run Suite' or 'Run Regression' | Only picks. Click 'Run' in the window to start. |

The button that starts the run stays disabled until you pick an environment, and a line at the bottom left [says why](03-run-suites-and-regressions.md#start-a-run). Under the title you see the name of what runs. A Test that you never saved has no name there.

WAVE reads the environments again each time you open this window, or any other list of environments. So a new one is there, and a deleted one is not. When the environment that you had picked was deleted, none is picked any more. The old list shows until the new one is there, and it stays when WAVE cannot read the new one. When somebody deletes the environment while the window is open, [WAVE tells you after you click 'Run'](03-run-suites-and-regressions.md#when-something-that-you-picked-was-deleted).

'Cancel', the close button, `Esc` and a click outside the window close it and start nothing. The environment of the Workbench stays as it was.

The Workbench keeps your environment for the session of the browser tab, also when you load the page again. A new session starts with none.

The window opens in the middle of the screen and keeps its size. It is never higher than 90% of the browser window. For a Suite or a Regression, it also lists the Tests, and you can [give either list more room](03-run-suites-and-regressions.md#start-a-run).

::: design
**Read at each opening**: Every Environment list, in the Workbench, the script editors, the Run dialogs, Re-run and the profile windows, is read again each time the window or menu that holds it opens. The list it has shows until the answer comes, and a failed read keeps it with no message. A picked Environment that is not in the new list is no longer picked; its ID never shows in place of a name.

The starting button is disabled until an Environment is picked, and the reason strip says so (LISTRUN-15). Cancel, the close button and Escape leave the Workbench's chosen Environment as it was, and so does a click outside the window the toolbar button opens. The subtitle is the name of what runs: the Test, the Function in Function view, the Suite or the Regression; in a Python, SQL or OpenSearch query editor it is the open Test. A Test never saved has no subtitle.

**The toolbar button**: The Environment button has no chevron, because it opens a window and not a menu (ENV-1). It shows the chosen Environment, or `Select Environment`.

**Opening**: The window stands in the middle of the screen at its final place and size at once, with no movement and no growing, and the page behind it darkens (ENV-2).

**Sizes** (ENV-3, LISTRUN-2, LISTRUN-16): The height of a one-column window follows the list at opening and does not change during a search. The window itself does not resize. No window is higher than 90% of the browser window, and on a small screen the window for a Suite or a Regression shrinks to 90% of it.

| Window | Width | Height |
|--------|-------|--------|
| From the toolbar button | 400px | 360px to 566px |
| One Test, with a footer | 400px | 360px to 624px |
| Suite or Regression | 960px | 680px |

**Two columns** (LISTRUN-16, LISTRUN-17): The window for a Suite or a Regression has the Environment list at the left and the Tests at the right, with a line between them that the person drags, or moves with the arrow keys, to give either side more room. The Environment column is 280px wide at first and never narrower than 200px; the Tests column is never narrower than 320px. The chosen width is kept for the browser session (REQ-5.2.1.50). Each list scrolls on its own, up and down and sideways, so a long name can be read whole.

At the greatest height, a one-column list with a chosen Environment and 5 recent ones still shows the `Others` label, one row and part of the next, so it is plain that the list goes on.

```mermaid
flowchart TD
    A[Run Regression/Suite/Test/Block] --> B{Environment chosen in the Workbench?}

    B -->|Yes| C[Environment shown on the toolbar button]
    C --> D{Change?}
    D -->|No| E[Proceed with the chosen environment]
    D -->|Yes, click the button| F[Window: chosen, recent and other environments]
    F --> G[A click picks the environment and closes the window]
    G --> E

    B -->|No, or started from a Run dialog| H[Window: chosen, recent and other environments]
    H --> J[A click picks the environment]
    J --> K[Run or Debug starts]

    E --> I[Execute]
    K --> I

    style I fill:#22c55e,color:#fff
```
:::

## Find an environment in the list

::: basics
The environment that you use now is at the top. Below it, 'Recent' shows the ones that you ran with last, and 'Others' shows the rest from A to Z. You can also type a part of the name in the search box.

::: details
The window shows each environment once, in this order:

::: design
**REQ-5.2.1.28**

**Order of the list**: One scrolling list shows each Environment exactly once. It is built when the window opens (ENV-5, ENV-7, ENV-10, ENV-11, ENV-13):

| Part | Content | When it is absent |
|------|---------|-------------------|
| First row | The chosen Environment, with a divider below it | Nothing is chosen |
| `Recent` | Up to 5 other Environments, the one of the newest run first, with a divider below them | No recent Environment to show: the rest follows with no labels at all |
| `Others` | All the rest, from A to Z | Nothing is left to show |

::: details
| Part of the list | What it holds | When you do not see it |
|---|---|---|
| First row | The environment that you picked, with a line below it | You picked none. |
| 'Recent' | Up to 5 other environments, the one of the newest run first, with a line below them | You have no recent environment. The other environments then show with no labels. |
| 'Others' | All the rest, from A to Z | No environment is left to show. |

The row of the environment that you picked is filled and has a checkmark. When you click another row, the rows stay where they are. The next time that you open the window, the new one is at the top.

Type a part of a name in the search box to see only the environments that match, in one list from A to Z. When none matches, you see 'No environments found'. Clear the box to get the whole list back.

::: design
The labels are plain text, uppercase, 10 pixels, in `--color-text-muted` (ENV-6). They do not open, close or stay pinned while the list scrolls.

**The filled row**: One row at most is filled with `--color-primary` and carries a checkmark: the chosen Environment at opening, then the one the person clicks (ENV-7, LISTRUN-7). Rows never move while the window is open; the next opening puts the new choice on top.

**Search**: The search box reads `Search…` and has the search icon and the clear button of every search box (ENV-4, LISTRUN-5, REQ-5.2.1.7 Search Boxes). While it holds text, the matches show as one list from A to Z with no labels, or `No environments found`. Clearing it brings the list back as it was, with the filled row in view.
:::

## Recent environments

::: basics
WAVE remembers the last five environments that you ran with. You find them under 'Recent' on every page where you can start a run.

::: details
All the places where you start a run share one 'Recent' list: the Workbench, the script editors, the lists, the detail pages and 'Re-run'.

- It shows up to 5 environments, with the one of the newest run first. The one that you picked now is not in it, because it is already at the top.
- An environment goes to the top of the list when a run or a debug run starts with it. A run that an [AI assistant](../13-ai-assistants/index.md) starts counts too, when it plays in your browser tab.
- A click on an environment does not count until a run starts. When you cancel the window, or WAVE refuses the run, the list stays as it was.
- The environment `Local` follows the same rules as any other.
- Your browser keeps the list when you change the page or load it again. Another browser has a list of its own.

::: design
**REQ-5.2.1.28** Recent Environments shared by every place that starts a run

One Recent list, kept in this browser, serves every place that starts a run: the Environment window of the Workbench and of the script editors, the Run dialogs of the Tests, Suites and Regressions pages, and Re-run. The Environment list in the window of a profile has no Recent, because it starts no run. An Environment goes to the top of the list only when a run or debug run starts with it, whether from the Workbench, a script editor, a Run dialog, a Re-run or an assistant's run played in the tab. Choosing an Environment in the Workbench does not count as use, and a window closed with Cancel or a refused start leaves the list as it was. The next picker opened, on any page, offers the newest first.

| Rule | Behavior |
|------|----------|
| Size | At most 5 Environments, newest run first, the chosen one left out (ENV-5, LISTRUN-6) |
| Where it shows | Under the label `Recent`, below the chosen Environment and above `Others`, in each of these places (ENV-18, LISTRUN-14) |
| No labels | With no recent Environment to show, and during a search, the list has no labels |
| Local | Listed under Recent only when a run used it, as any other Environment |
| Lifetime | Kept across page changes and reloads in this browser; another browser has its own list |

The list belongs to the browser, not to the WAVE: Recent says what this person used lately, and nothing about it is stored on the server.

**REQ-5.2.1.37** Recent Environments

The Environment window of the Workbench and every Run dialog (the Tests, Suites and Regressions lists, their detail pages and the Re-run dialog of the Executions pages) share one list of recent environments, kept in the browser (REQ-5.2.1.28 Recent Environments shared by every place that starts a run). It holds the last 5 Environments used, newest run first (LISTRUN-6). An Environment counts as used only once a run or debug run started with it; choosing one in the Workbench, a window closed with Cancel and a refused start leave the list as it was. Each Run dialog shows the same list as the Workbench: the chosen Environment on top, then Recent, then Others (REQ-5.2.1.28 One Environment list in every picker).
:::

## Use the keyboard

::: details
The window opens with the cursor in the search box. When it closes, the focus goes back to what opened it.

| Key | What it does |
|---|---|
| Arrow down in the search box | Goes to the first row. |
| Arrow keys in the list | Move over the rows, with 'Manage Environments' last. Arrow up on the first row goes back to the search box. |
| `Enter` or `Space` on a row | Picks the environment, as a click does. |
| `Enter` in the search box | Picks the environment when only one row is left. |
| `Esc` | Clears the search box when the cursor is in it and it holds text. Otherwise it closes the window. |

::: design
**REQ-5.2.1.28**

**Keyboard and focus**: The window opens with the cursor in the search box and gives focus back to what opened it when it closes.

| Key | Action |
|-----|--------|
| Arrow down in the search box | Goes to the first row |
| Arrow keys in the list | Move over the rows, with Manage Environments last; arrow up on the first row goes back to the search box |
| Enter or Space on a row | Picks it, as a click does |
| Enter in the search box | Picks the Environment when exactly one row is left |
| Escape | Clears the search box when the cursor is in it and it holds text, otherwise closes the window |
:::

## Add an environment

::: basics
Click 'Manage Environments' at the bottom of the window. It opens the page 'Environments' in Settings. Click 'New Environment' there, give it a name, and click 'Create'.

::: details
'Manage Environments' is always in view below the list, also when a search finds nothing. It closes the window and opens [Settings](../14-settings/index.md#environments) on the page 'Environments', in the same browser tab. When your Test in the Workbench has changes that you did not save, WAVE keeps them. They are on the canvas again when you go back to the Workbench.

You can make an environment in two ways:

- **From scratch**: Click 'New Environment'. Enter a name, a description and tags, and click 'Create'.
- **From one that exists**: Pick 'Duplicate' in the `⋮` menu of an environment. The copy has the same description and tags, and `(Copy)` at the end of its name. Click the pencil icon in its row to change them.

The new environment shows in the list at once, and you can pick it for a run. Two environments cannot have the same name. When the name is taken, WAVE tells you that it already exists, and you choose a different one.

::: design
**REQ-5.2.1.42** Manage Environments in every picker

Every Environment picker has a way to the Environments page of Settings, so a person who does not find the environment they need can create or edit it without hunting for Settings.

| Rule | Behavior |
|------|----------|
| Place | Below the list and a divider, above the footer where there is one, outside the scrolling, in the Environment window wherever it opens: the Workbench, the script editors, every Run dialog and Re-run (ENV-17, LISTRUN-13) |
| Look | A gear icon and `Manage Environments`, in the muted text color (`--muted-foreground`) |
| Always in view | However long the list is and wherever it is scrolled, also with a search that matches nothing |
| Action | Closes the window and opens Settings, Environments in the same tab, with no prompt. From the Workbench with an unsaved draft, the draft is kept and is back on the canvas, still unsaved, when the person returns to the Workbench |
| Keyboard | A button; the arrow keys reach it as the last item, after the last environment, and Enter opens it |

```mermaid
flowchart TD
    A[Settings → Environments] --> C{Create method?}

    C -->|From scratch| B[+ New Environment]
    B --> D[Enter name, description]
    C -->|Duplicate existing| E[Duplicate, in the row menu of the source environment]

    E --> F[Copy name, tags from source]
    F --> D

    D --> G[Edit tags]
    G --> I[Save environment]

    I --> K[Environment ready]

    style K fill:#22c55e,color:#fff
```

A duplicate keeps the description of its source too, and its name is the name of the source with `(Copy)` at the end.

| Decision | Trigger | Options |
|----------|---------|---------|
| **Create method** | Adding new environment | From scratch / Duplicate existing |
| **Populate method** | Profile needs values for new env | Duplicate from existing / Manual |
| **Source environment** | Duplicating values | Recommended (tag match) / Other |

| Outcome | Indicator |
|---------|-----------|
| **Environment created** | Appears in environment list |
| **Profile values added** | Env fully configured |

| Error | User Sees | Recovery Path |
|-------|-----------|---------------|
| **Duplicate name** | "Environment 'X' already exists" | Choose different name |
:::

## Give a profile its values

::: basics
A connection profile has values for each environment. After you add an environment, open the profiles that you need and enter the values for it. You can also copy them from another environment.

::: details
The values of a profile can be the same or different in each environment. A shared database can have one set of values for all your development environments. Access to a cluster can have its own credentials in each environment.

Open each profile that your Tests use, select the new environment, and enter the values or copy them from another environment. [Connection profiles](../12-connection-profiles.md#set-values-for-each-environment) tells each step.

When you copy, WAVE compares the tags of the environments. The ones that share the most tags with the new environment are under 'Recommended'. So give an environment the same tags as the ones that are like it.

For example, the new environment `Dev-West-App3` has the tags `dev`, `west` and `app3`:

| Environment to copy from | Its tags | Tags in common | Where you find it |
|---|---|---|---|
| `Dev-West-App1` | `dev`, `west`, `app1` | 2 | Recommended |
| `Dev-West-App2` | `dev`, `west`, `app2` | 2 | Recommended |
| `Dev-East-App1` | `dev`, `east`, `app1` | 1 | Other |
| `Staging-Central` | `staging`, `central` | 0 | Other |

::: design
**Profile + Environment**: Each Profile has values *per environment*
- Profile "Shared DB" might have same values across all Dev envs (shared resource)
- Profile "Cluster Access" has different values per environment (unique credentials)

```mermaid
flowchart TD
    B[Open profile detail] --> D[Select environment tab/dropdown]

    D --> E{Populate method?}

    E -->|Duplicate from existing| F[Show environment list]
    E -->|Manual entry| H[Empty form]

    subgraph Recommendations["Smart Recommendations"]
        F --> I[Recommended section:<br/>Envs with most tag overlap]
        I --> J[Other Envs section:<br/>Remaining envs]
    end

    J --> K[Select source environment]
    K --> L[Values copied]
    H --> L

    L --> M[Edit values as needed]
    M --> N[Save profile]

    style N fill:#22c55e,color:#fff
```

When Ashley duplicates profile values to a new environment, WAVE sorts source environments by **tag overlap**:

```
New environment: "Dev-West-App3"
Tags: [dev, west, app3]

┌─────── Recommended (2 tags match) ───────┐
│ Dev-West-App1      [dev, west, app1]     │
│ Dev-West-App2      [dev, west, app2]     │
├─────── Other (1 tag match) ──────────────┤
│ Dev-East-App1      [dev, east, app1]     │
├─────── Other (0 tags match) ─────────────┤
│ Staging-Central    [staging, central]    │
└──────────────────────────────────────────┘
```

**REQ-4.7.10** Environment-Specific Configuration ()

| Element | Component | Purpose |
|---------|-----------|---------|
| Copy popup | `popover` | Copy values from another environment |
| Env selector | `select` | Per-environment configuration values |
:::

::: design
## Design decisions

| ID | Decision |
|----|----------|
| ENV-1 | The toolbar button has no chevron, opens the window and gets the focus back when it closes |
| ENV-2 | Window in the middle of the screen over a dimmed Workbench |
| ENV-3 | 400px wide, 360px to 566px high after its list; the shared blocking window, with no resizing |
| ENV-4 | Search box: `Search…`, search icon, clear icon once there is text |
| ENV-5 | Recent: the last 5 used, newest run first, the chosen one left out; no label with none |
| ENV-6 | Labels `Recent` and `Others`: plain text, shown uppercase, `--color-text-muted`, 10px |
| ENV-7 | Selected: `--color-primary` bg + checkmark. The chosen Environment is the first row at every opening; each Environment shows once |
| ENV-8 | Names: #FFFFFF |
| ENV-9 | Divider `--color-border-default` |
| ENV-10 | Others: every Environment not shown above, same label style |
| ENV-11 | One scrolling list on the window's own background; Others from A to Z |
| ENV-12 | Scrollbar: track `--color-bg-subtle`, thumb `--color-bg-muted` |
| ENV-13 | A divider below the chosen row, one between Recent and Others, one above `Manage Environments` |
| ENV-14 | The chosen Environment is kept for the browser session; a new session starts with none |
| ENV-17 | Below the list and a divider, outside the scrolling list and always in view: gear icon + `Manage Environments`, muted text. Always shown, also with an empty list or a search with no match. Closes the window and opens Settings, Environments in the same tab with no prompt; an unsaved draft is kept and is back on the canvas on return. Arrow keys reach it after the last environment; Enter opens it |
| ENV-18 | Recent is one list kept in this browser and shared with every Run dialog (LISTRUN-14). Used means that a run or debug run started with the Environment; choosing one does not count. With none used yet the list has no labels |
:::
