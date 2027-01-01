# Find your way around

::: basics
WAVE has one sidebar on the left, and each entry in it opens one part of WAVE. In most parts you first see a list, and a click on an item opens it.

::: details
The sidebar on the left opens each part of WAVE. Most entries open a list, and a click on an item in the list opens that item. The pages are of five kinds:

| Kind of page | What it shows | Example |
|---|---|---|
| Dashboard | Cards with numbers, recent items and the state of your work | Dashboard |
| List | A table that you can search and filter, with actions for each item | Tests, Suites, Functions, Reports |
| Detail page | One item, its data and what belongs to it | A Suite with its Tests |
| Canvas | The flow of a Test | Workbench |
| Form | Fields to fill in | Settings, a connection profile |

Notices show in the bottom right corner of the screen. When there are several, they lie in a pile. The pile opens when you point at it.

::: design
Each page follows one of these patterns:

| Type | Pattern | Examples |
|------|---------|----------|
| **Dashboard** | Summary cards, recent items, status overview | Dashboard |
| **List** | Table with search, filter, columns, actions | Suites, Tests, Functions, Reports |
| **Detail** | Header + metadata + related content | Suite Detail (with Tests table) |
| **Canvas** | Visual workflow builder | Test Canvas, Workbench |
| **Form** | Configuration inputs | Settings, Profile Edit |
:::

![The page Tests: the open sidebar on the left, and the list with seven Tests, six passed and one failed](pictures/tests-list.webp)

## The pages of WAVE

::: basics
'Dashboard' and 'Executions', the list of your runs, are at the top of the sidebar. You build Tests under BUILD, find parts to use again under LIBRARY, and read the reports and files of runs under RESULTS. 'Settings' is under ACCOUNT.

::: details
| Group | Page | What it is for |
|---|---|---|
| | [Dashboard](10-organize-tests/04-dashboard.md) | The first page. It shows how things are and what needs your attention. |
| | [Executions](11-results/01-past-runs.md) | Runs that go on now, and recent runs. |
| BUILD | [Regressions](10-organize-tests/03-regressions.md) | The Suites for each release. |
| BUILD | [Suites](10-organize-tests/02-suites.md) | Tests in groups, one for each feature. |
| BUILD | [Tests](10-organize-tests/01-lists.md) | All Tests of all Suites, with search and filters. |
| BUILD | [Workbench](05-workbench/index.md) | The canvas on which you build a Test. |
| LIBRARY | [Functions](08-functions/index.md) | Flows that you can use again. |
| LIBRARY | [Profiles](12-connection-profiles.md) | Connection profiles. |
| RESULTS | [Reports](11-results/02-reports.md) | The results of past runs. |
| RESULTS | [Artifacts](11-results/03-artifacts.md) | Files and logs that runs made, to download. |
| ACCOUNT | [Settings](14-settings/index.md) | The settings of WAVE. |
| ACCOUNT | User | A page that shows only the title 'User Profile'. |

To reach a Test, open its Suite or search the list 'Tests'. [Find and open a Test](03-create-a-test.md#find-and-open-a-test) tells when to use each way.

::: design
```
WAVE
├── Dashboard                          [dashboard]
├── Executions                         [list → detail]
│
├── BUILD
│   ├── Regressions                    [list → detail]
│   │   └── Regression Detail          (linked Suites, run controls)
│   ├── Suites                         [list → detail]
│   │   └── Suite Detail               (Tests table, metadata)
│   │       └── Test Canvas            (workflow builder)
│   ├── Tests                          [list → canvas]
│   │   └── Test Canvas                (workflow builder)
│   └── Workbench                      [canvas]
│       └── Standalone Canvas          (Test building)
│
├── LIBRARY
│   ├── Functions                      [list → detail]
│   │   └── Function Detail            (versions, metadata)
│   └── Profiles                       [list → detail/edit]
│       └── Profile Detail             (connection config)
│
├── RESULTS
│   ├── Reports                        [list → detail]
│   │   └── Report Detail              (execution summary, drill-down)
│   └── Artifacts                      [list → detail/download]
│       └── Artifact Detail            (download)
│
└── ACCOUNT
    ├── Settings                       [form]
    └── User                           [page]
```

```
┌──────────────────────────────────────┐
│                                      │
│  📊  Dashboard                       │
│  ▶️  Executions                      │
│                                      │
│  ─────────  BUILD  ──────────        │
│                                      │
│  📋  Regressions                     │
│  📁  Suites                          │
│  🧪  Tests                           │
│  ⚡  Workbench                       │
│                                      │
│  ─────────  LIBRARY  ────────        │
│                                      │
│  🧩  Functions                       │
│  📡  Profiles                        │
│                                      │
│  ─────────  RESULTS  ────────        │
│                                      │
│  📈  Reports                         │
│  📦  Artifacts                       │
│                                      │
│  ─────────  ACCOUNT  ────────        │
│                                      │
│  ⚙️  Settings                        │
│  👤  User                            │
│                                      │
└──────────────────────────────────────┘
```

| Item | Section | Why It Exists | Primary User |
|------|---------|---------------|--------------|
| **Dashboard** | Top | Landing page, quick pulse, "what needs attention" | Everyone |
| **Executions** | Top | Live/recent runs, operational monitoring | Will, Valerie, Edward |
| **Regressions** | BUILD | Browse/manage release mappings | Valerie |
| **Suites** | BUILD | Browse/manage feature groupings, primary entry for Tests | Will |
| **Tests** | BUILD | Cross-cutting view, search/filter across all Tests | Will, Ashley |
| **Workbench** | BUILD | Blank canvas for standalone creation | Ashley |
| **Functions** | LIBRARY | Browse/add reusable composed workflows | Ashley, Will |
| **Profiles** | LIBRARY | Browse/add connection configurations | Ashley |
| **Reports** | RESULTS | Historical analysis, the "Excel killer" | Valerie, Edward |
| **Artifacts** | RESULTS | Generated files, logs, downloads | Will, Valerie |
| **Settings** | ACCOUNT | System configuration | Everyone |

Tests can be accessed two ways, serving different use cases:

**1. Through Suite (hierarchical)**

```
Suites → Healthchecks → Tests table → API Health 200
```

- Context-aware: Shows only Tests in that Suite
- Natural browse path for working within a feature area

**2. Through Tests nav (flat)**

```
Tests → Filter/Search → API Health 200
```

- Cross-cutting: Shows ALL Tests across ALL Suites
- For queries like "all OpenSearch tests"
:::

## Use the sidebar

::: basics
Click an entry to open its page. To get more room, click the button at the bottom right of the sidebar, and only the icons stay. The button at the bottom left changes between the light and the dark theme.

::: details
Each entry has an icon with a color of its own. The entry of the page that you are on is highlighted.

Two buttons are at the bottom of the sidebar:

- **Theme**, on the left: Changes between the light and the dark theme.
- **Collapse**, on the right: Makes the sidebar narrow, or wide again, at once. The keys `Ctrl+B` do the same, or `Cmd+B` on macOS.

A narrow sidebar shows only the icons, and all of them still work. Hold the pointer over an icon to see its name. Your browser remembers whether you made the sidebar narrow, also after you close it.

The sidebar follows the width of the browser window:

- At 1200 pixels or less, the sidebar becomes narrow by itself. You can make it wide there. It then stays wide until you make it narrow again or load the page again.
- Above 1200 pixels, it follows your own choice. So it becomes wide again by itself, unless you made it narrow yourself.
- WAVE needs a window that is at least 1024 pixels wide. In a smaller window it still shows, but the layout does not fit well.

When a page cannot load, the sidebar still works, so you can always go to another page.

::: design
**REQ-5.2.1.29** Sidebar navigation with collapsible sections

The sidebar provides primary application navigation through a persistent vertical panel positioned along the left edge of the viewport. It organizes navigation items into logical sections, maintaining quick access to all application areas. The sidebar itself supports two display modes: an expanded state showing icons with labels, and a collapsed state displaying icons only for users who prefer maximum content area.

**Component Anatomy**: The sidebar comprises several distinct regions working together. The header area contains the application logo and branding, serving as a home navigation anchor. The navigation region occupies the main body, containing grouped navigation sections. Each section includes a header and a list of navigation items beneath it. The footer area houses persistent controls such as the theme switcher and sidebar collapse toggle. A resize handle along the right edge enables the collapse interaction.

**Section Structure**: Navigation sections group related destinations under descriptive headers. Section headers display in uppercase with reduced emphasis to distinguish them from actionable items.

**Navigation Items**: Each item within a section consists of an icon and label pair. Icons provide quick visual recognition while labels offer explicit identification. In expanded mode, items display horizontally with icon leading the label. In collapsed sidebar mode, only icons appear, with labels available via tooltip on hover. Active items receive visual distinction through background highlighting to indicate the current location within the application.

**Visual Integration**: The sidebar derives its visual properties from the design system to ensure consistency. The following table maps component elements to design system tokens:

| Element | Property | Token |
|---------|----------|-------|
| Container (expanded) | Width | 200px |
| Container (collapsed) | Width | 56px |
| Container | Background | `--color-bg-card` |
| Container | Border right | 1px `--color-border-default` |
| Section header | Font size | `text-xs` (12px) |
| Section header | Text transform | uppercase |
| Section header | Letter spacing | 0.08em |
| Section header | Color | `--color-text-muted` |
| Section header | Font weight | `font-semibold` (600) |
| Section header | Margin bottom | `space-3` (12px) |
| Navigation item | Height | 40px |
| Navigation item | Padding horizontal | `space-3` (12px) |
| Navigation item | Border radius | `rounded-md` (6px) |
| Navigation item | Font size | `text-sm` (14px) |
| Navigation item | Font weight | `font-medium` (500) |
| Navigation item | Color | `--color-text-secondary` |
| Item hover | Background | `--color-bg-subtle` |
| Item hover | Color | `--color-text-primary` |
| Item active | Background | `--sidebar-primary` |
| Item active | Color | `--sidebar-primary-foreground` |
| Icon | Size | 20px |
| Icon | Gap from label | `space-3` (12px) |
| Collapse and expand | Transition | None, the change is immediate |

**Interaction Behavior**: The sidebar responds to user actions with clear visual feedback. Navigation items transition background color on hover, indicating interactivity. Clicking an item navigates to the corresponding application area and updates the active state. The sidebar collapse toggle switches between expanded and collapsed modes at once, in both directions and at every window width (SHELL-11): the width, the rows, the labels and the footer controls change together with no animation, so no part of the menu grows faster than another.

The keys `Ctrl+B`, or `Cmd+B` on macOS, switch between the expanded and the collapsed mode too.

**Collapsed Mode Behavior**: When the sidebar collapses to icon-only mode, navigation remains fully functional. Icons provide visual recognition for frequent users familiar with the application structure. Hovering over an icon displays a tooltip containing the item label for users needing confirmation. Section groupings flatten in collapsed mode, with all items visible as individual icons. Active state indication remains visible through icon background highlighting.

**Desktop Viewport Adaptation**: The sidebar adapts to the full range of desktop browser viewports, from compact laptop displays to ultra-wide monitors. On smaller desktop screens where horizontal space is limited, users may prefer the collapsed sidebar mode to maximize content area. On larger displays, the expanded sidebar provides comfortable navigation without constraining the main content region. A minimum supported viewport width of 1024 pixels ensures the application remains usable on all modern desktop browsers. Below this threshold, the layout degrades gracefully but is not optimized. At a viewport width of 1200 pixels or less the sidebar auto-collapses. A user who expands it there keeps it open until they close it or reload the page; a reload in such a window starts collapsed. The automatic collapse is never saved as the user's choice, so above 1200 pixels the sidebar follows the choice the user made: it expands again unless they had collapsed it themselves.

**State Persistence**: User preferences for sidebar state persist across sessions. The collapse state the user chose saves to local storage, restoring on subsequent visits; a collapse WAVE made because the window is narrow does not. State restoration occurs during initial render to prevent visual jumps.

> SHELL-1 through SHELL-6, SHELL-11

| Element | Component | Customization |
|---------|-----------|---------------|
| Sidebar container | `sidebar` | 200px expanded, 56px collapsed; opens and closes with no animation (SHELL-11) |
| Nav links | `sidebar` built-in | Color-coded icons per SHELL-1 |
| Section headers | `sidebar` built-in | Uppercase 12px, 0.08em spacing |
| Collapse toggle | `sidebar` built-in | PanelLeftClose/PanelLeft icons |
| Theme toggle | `switch` | Sun/Moon icons, footer position |
| Breadcrumb | `breadcrumb` | Route-based |
| Toasts | Custom `toast` | WAVE's own toast, bottom-right: a pile at rest, a stack when open (REQ-5.2.1.19) |

The shell is never blocked by a page. When route content is made inert after a failed load step ([Blocked pages](../ui-design/04-feedback/04-blocked-pages.md)), the boundary falls between the shell and the page it hosts: the sidebar, its nav links and its theme and collapse controls stay live and focusable, so navigation out of a blocked page is always available.
:::

## Go back

::: basics
When you open a Test, a path at the top shows how you came to it. Click a part of the path to go there, or use the back button of your browser.

::: details
The path above an open Test shows the way that you took, so the same Test can have different paths. For example, a Test that you open from its Suite shows `Healthchecks / API Health 200`. From the list of Tests, it shows only `API Health 200`. Click any part before the last one to go there. The page [Workbench](05-workbench/index.md#see-where-you-are-and-go-back) lists every path, and tells where the back arrow leads.

The back button of your browser works as on any website. The `Esc` key closes most open windows.

::: design
Breadcrumbs are **contextual** - they show how you navigated, not a canonical path.

| Navigation Path | Breadcrumb |
|-----------------|------------|
| Suites → Healthchecks → API Health 200 | `Healthchecks / API Health 200` |
| Tests → API Health 200 | `API Health 200` |
| Executions → #12345 → API Health 200 | `Executions / Healthchecks / API Health 200` |

- Browser back button works naturally (history-based)
- Breadcrumb clicks navigate to that level
- Escape key in modals/panels closes them

**REQ-5.2.1.25** Breadcrumb navigation

Breadcrumbs provide hierarchical context showing the user's current location within the application structure. They enable quick navigation to ancestor pages without requiring the browser back button, giving users confidence about where they are and how to return to previous levels.

**Component Anatomy**: A breadcrumb trail consists of four distinct elements working together. The first item is where the path starts: a Regression, a Suite or the Test itself, or Executions for a tracked run. Path items are intermediate navigation levels rendered as clickable links. The current item shows the active page as non-interactive text, visually distinguished from clickable ancestors. Separators divide items with a `/` between them, from general to specific.

**Visual Integration**: The breadcrumb component derives its visual properties from the design system to ensure consistency across the application. Text uses the secondary size for information density without competing with page headings. Links appear in subdued colors that darken on hover, while the current page displays in muted tones to indicate its non-interactive nature. The following table maps component elements to design system tokens:

| Element | Property | Token |
|---------|----------|-------|
| Container | Vertical padding | `space-2` (8px) |
| Link text | Font size | `text-sm` (14px) |
| Link text | Font weight | `font-medium` (500) |
| Link text | Color | `--color-text-secondary` |
| Link hover | Color | `--color-text-primary` |
| Current text | Font weight | `font-normal` (400) |
| Current text | Color | `--color-text-muted` |
| Separator icon | Size | `icon-sm` (16px) |
| Separator icon | Color | `--color-text-muted` |
| Item gap | Spacing | `space-1` (4px) |
| Separator margins | Spacing | `space-2` (8px) each side |

**Interaction Behavior**: Path items respond to user interaction with clear visual feedback. On hover, link text transitions to primary color and gains an underline. Focus states display visible rings following accessibility guidelines for keyboard users. The current item remains visually static as it represents the active location rather than a navigation target.

**Hierarchy Representation**: The breadcrumb maps directly to WAVE's entity hierarchy. A typical path progresses from the Regression to the Suite and to the Test, and then to the Functions that the user opened inside it. For a tracked run, Executions comes first. This consistent mapping helps users build mental models of the application structure and navigate efficiently between related items.

**Overflow Handling**: Deep hierarchies may exceed available horizontal space. When this occurs, all items before the current item collapse into an ellipsis menu, and the current item stays. Clicking the ellipsis reveals a dropdown containing the hidden path segments, each functioning as a navigation link. This approach maintains usability without sacrificing the full navigation context.

**Canvas-specific application**: The workbench surface has its own breadcrumb bar with constraints that differ from list-page breadcrumbs (fixed height, must coexist with execution status indicators, must handle both navigation-origin and execution-context modes). The canvas-specific contract, including entity icons, the collapse-then-truncate overflow cascade, and the back-arrow target matrix, is documented in [Workbench](05-workbench/index.md).
:::

## What WAVE remembers

::: basics
WAVE keeps the layout that you choose, such as an open panel or the width of a window. It is the same when you come back to the page. A new browser tab starts with the default layout.

To show somebody what you see in a list, send them the address of the page. It holds your search and your filters.

::: details
A layout choice changes how a page looks. For example, you open a section, close a panel, move a window, switch a view, or pick the columns of a table. WAVE remembers the choice for as long as the browser tab is open, also when you load the page again. A new tab, or a browser that you open again, starts from the defaults.

Each choice belongs to one place:

| Your choice | Where it holds |
|---|---|
| Console, Variable Manager and Tools Palette: open or closed, and their size | In the Workbench. Past runs use your choice for the Console, and always show the palette closed. |
| The groups PARAMETERS and VARIABLES of the [Variable Manager](06-variables/01-variable-manager.md), which show while you are inside a [Function](08-functions/02-use-a-function.md#open-a-function): open or closed | In the Workbench |
| The window of a Block: its sections, its place and its size | For that Block |
| The card of a branch in the window of a Block | For that Block and that branch |
| Any other window that you can move: its place and size | For that window |
| 'Visual' or 'Code' in the window [Edit value](06-variables/02-add-and-edit-a-variable.md#use-the-larger-editor), which edits a long text, an array, a map or a table | For that window |
| The sections, tips and views of the [script editor](../blocks/06-system/02-python.md#the-script-editor) | For that editor |
| The sections and views of the editors for 'Cipher Suites' and 'Parts' in an [HTTP](../blocks/03-network/01-http.md) Block | For that editor |
| The 'View' of an [inspect window](06-variables/03-inspect-a-variable.md), which opens with the magnifying glass icon in the Variable Manager | For that variable |
| The sections, sidebars and views on the page of a Suite, a Regression, a run, an artifact, a report or a Function | For all pages of that kind |
| The Console on the page of a run | For the pages of all runs |
| The columns in the tables of a Suite, a Regression, and their runs | For all tables of that kind |
| The number of entries on a page of a table | For that table |
| The width of the column with the environments, in the window that starts a run | For that window, with every Suite, Regression and run |
| An open Suite in the run of a Regression | For that run and that Suite |
| A group of versions on the page of a Function | For that Function and that major version |
| An open folder with the files of a run | For that run |
| An open folder in Test Data, or in the artifacts of the Workbench | For that Test. The window that picks a file from Test Data shows the same folders open. |
| The groups in the menu of Settings: open or closed | In Settings |

Some rules help you to know what to expect:

- **Your choice wins**: WAVE opens some parts by itself, but not after you made a choice. For example, a group in the menu of Settings opens when you go to one of its pages. In the same way, a pause in a debug run leaves the palette, the Variable Manager and the Console as they are.
- **Small windows**: When a panel or a window does not fit, WAVE makes it smaller or moves it into view. It gets its own size back when there is room. For example, the Variable Manager is narrower while the palette is open.
- **Links to a table**: The address of the page holds the search, the filters, the page and the number of entries of a table, but not its sort order. So you see the same table when you load the page again, go back in the browser or share the link. Without a number of entries in the address, WAVE uses the number that you chose last, or the default. This does not hold for a table in a window.

Your browser keeps some choices longer, also after you close it:

- The sidebar, the theme and the time zone.
- The columns of the list pages.
- The open groups of the [Tools Palette](05-workbench/02-tools-palette.md), and its lists 'Recent' and 'Most Used'.
- The sort order of the Variable Manager.
- The place and size of the inspect windows, and of the windows to add and edit a variable.
- The width of the expression editor.
- The width of the source column in the Console.
- The last [environments](09-run-and-debug/02-environments.md#recent-environments) that you ran with.

The [Runtime Options](05-workbench/index.md#start-a-run) and the 'Display Options' of the [Console](09-run-and-debug/07-console.md) start from the defaults in [Settings](14-settings/index.md#workbench-defaults). What you change holds until you close the Test or the Function. In the Console of a past run, it holds until you leave the page.

WAVE does not remember which window is open, what you selected or typed, how far you scrolled, or how a table is sorted. It keeps the search and the filters of a table only in the address. A window that was open when you loaded the page again stays closed, but it keeps its place and size. In the window of a variable, the choice of 'Initial', 'Current' or 'Compare' starts over each time, and so does the format.

A form is different. When you save it, it keeps only the fields that it shows:

- When a choice hides another field, that field goes back to its default at the save, and WAVE removes a password in it. The old value does not come back when you change the choice again.
- A row that shows another text in place of its value counts as hidden. An example is the proxy row of an HTTP Block on a remote host.
- A gray field still shows, so it keeps its value.

This holds for every form, such as the pages in Settings and the window of a Block. For example, a save clears your own proxy settings while the proxy is off or follows the settings of the WAVE host. It also clears the backup schedule while the schedule is off.

::: design
**REQ-5.2.1.50** Layout choices remembered for the browser session

A layout choice is a choice about how a page is arranged or which part of it is shown: a section, a navigation group, a card or a tree node opened or closed, a panel shown, hidden or resized, a floating window moved or resized, a view switched, a table's columns and entries per page. WAVE remembers each such choice for the browser session (SHELL-9). The choice comes back the same when the user returns to the page, and after a page load in the same tab. A new tab, and a browser opened again, start from the defaults.

**What a choice belongs to**: A choice is remembered for the control it was made on. A control that exists once (a Settings navigation group, a page section) has one remembered choice. A control that exists once per item keeps a choice per item.

| The choice | Belongs to |
|------------|------------|
| Open state and size of the Console, the Variable Manager and the palette strip, and the PARAMETERS and VARIABLES groups | The Workbench. The Console choice also holds in the run history, which always shows the closed palette strip and leaves the palette choice alone |
| A section of the Block settings window | The Block |
| A branch card of the Block settings window | The Block and the branch |
| The place and size of the Block settings window | The Block |
| The place and size of any other floating sheet | The sheet |
| Visual or Code in the Edit value window, and the sections, tips and views of the script, cipher and Parts editors | The window or editor |
| The View of a variable watcher | The variable |
| Sections, sidebars and views of the Suite, Regression, Execution, Artifact, Report and Function pages, and the Console of the Execution page | The page, the same for every Suite, Regression, run and Function |
| The columns of the Suite, Regression, Suite run and Regression run tables | The table, the same for every Suite, Regression and run |
| Entries per page | The table |
| The width of the Environment column in the Run window | The window, the same for every Suite, Regression and run |
| An opened Suite of a Regression run | The run and the Suite |
| A group of versions on the Function page | The Function and the major version |
| A folder in a file tree | The run for Logs and Files; the Test for Test Data, where the sheet and the File picker share the choice, and for session artifacts |

**Defaults and automatic changes**: Until the user makes a choice, a control shows its default, and a rule that opens it on its own (a navigation group opens when one of its pages is shown) still applies. Once the user has chosen, their choice holds. A pause in a debug run, for example, leaves the palette, the Variable Manager and the Console as the user left them.

**A size that does not fit**: A remembered width, height or place is the one the user gave it. One height is remembered that the user did not set: a floating window that fits its content, once moved or widened, reopens at the height it was left at while its content loads, and then fits its content again. When the window or a neighboring panel leaves less room, the control is drawn smaller, or moved into view, and the remembered size stays. The Variable Manager narrows when the palette opens and goes back to its own width when the palette closes.

**A choice in the page address** (LIST-31): Every table outside a dialog keeps its search, filters, page and entries per page in the address, so a shared link, a reload and the browser's Back look the same for everyone (REQ-5.2.1.5 View State in the Page Address). An address that holds a number of entries per page wins. With none in the address, the remembered number applies, then the default. The sort is not kept in the address.

**Choices kept longer**: A choice WAVE already keeps in the browser beyond the session - the sidebar and its sections, the theme, the time zone, the columns of the list pages, the place and size of variable watchers and of the Add and Edit variable windows, the width of the expression editor, the width of the console's source column - stays kept that way. The columns of the Suite, Regression and run detail tables last for the browser session. The browser session is the least any layout choice is remembered for.

The browser also keeps the open groups of the Tools Palette and its lists Recent and Most Used, the sort order of the Variable Manager, and the last environments that the user ran with.

**Not a layout choice**: Which dialog is open, what a form field holds, what is selected, where a list is scrolled, how a table is sorted, and its search and filters are not remembered by this rule; the search and filters live in the page address instead. A floating sheet that was open at a page load is not opened again; it keeps its place and size for the next opening. The Mode (Initial, Current, Compare) and the Format of a variable window pick which value is shown and how it is read, so they start over at each opening.
:::

## Get help

::: basics
Help is next to the thing that it explains. Hold the pointer over a button to see what it does. In the window of a Block, click 'Details' to read how the Block works.

::: details
| Where | What you get |
|---|---|
| A button or another control | Hold the pointer over it, or move to it with the keyboard, to see a tooltip. It can also show the key for the same action. `Esc` closes it. |
| 'Details' in the [window of a Block](05-workbench/05-block-window.md) | The full help of the Block, for the version that your Test uses. When a version has no help, the window says so. |
| 'Changelog' in the window of a Block | What changed in each version of the Block. |
| The `(i)` icon beside a setting | What the setting is for. The row also shows the type of the value, and an asterisk marks a setting that you must fill in. |
| The `?` button at the bottom right of the canvas | The keys and mouse actions of the canvas in groups, with the names that the keys have on your computer. |

A published [Function](08-functions/04-publish-and-versions.md) has 'Details' and 'Changelog' too. The person who publishes the Function writes them. The `(i)` icon also explains the inputs and outputs of a Function.

For the keys, see [Keyboard and mouse](05-workbench/07-keyboard-and-mouse.md).

::: design
- **REQ-4.2.3** Intuitive drag-drop interface
- **REQ-4.2.4** Contextual help system

Help is contextual and version-aware: documentation surfaces next to the element it describes, scoped to the version in use, without leaving the configuration flow.

**Per-element documentation**: Every control and plugin ships with markdown documentation bundled into the application - a summary description, per-version detail pages, and a per-version changelog. The element configuration surface exposes this through two dialogs: **Details** renders the documentation for the currently selected version as rich text (with an explicit fallback line when a version carries no documentation), and **Changelog** renders the version history as a navigable list. Because documentation is versioned alongside the element's parameter schema, a user configuring an older version reads the help that matches that version's behavior. Published library Functions follow the same pattern: their per-version details and changelog, authored at publish time, render through the same Details and Changelog dialogs.

**In-context parameter help**: Parameter tables carry an info affordance per row - hovering the `(i)` icon shows the parameter's description, type expectations, and requirements where declared. This applies to plugin and control parameters as well as declared Function inputs and outputs.

**Shortcut discoverability**: The canvas help popover (see REQ-4.2.5) doubles as the contextual reference for keyboard interactions, grouped by category with platform-aware modifier labels.
:::

::: design
## Design decisions

### Application shell

| ID | Decision |
|----|----------|
| SHELL-1 | Nav icons color-coded: Dashboard=#F472B6, Executions=#60A5FA, Regressions=#A78BFA, Suites=#F59E0B, Tests=#4ADE80, Workbench=#FBBF24, Functions=#818CF8, Profiles=#22D3EE, Reports=#34D399, Artifacts=#FB923C, Settings=#71717A, User=#38BDF8 |
| SHELL-2 | Selected nav: `--sidebar-primary-foreground` icon on `--sidebar-primary` bg (40x32px, 6px radius) |
| SHELL-3 | Sidebar bottom: theme toggle (left), collapse button (right), divider above |
| SHELL-4 | ACCOUNT section (Settings, User) in nav list, not floating |
| SHELL-5 | Keyboard shortcuts show the modifier key of the user's platform |
| SHELL-6 | Collapsed sidebar: 56px width, icons only, tooltip on hover |
| SHELL-11 | The sidebar opens and closes at once, in both directions and at every window width, with no animation on its width, rows or footer; hover colors keep their transition |

### Tooltips, sidebar search, layout choices and forms

| ID | Decision |
|----|----------|
| SHELL-7d | The tooltip carries an arrow pointing at its trigger, filled and outlined like the surface. Tooltips routinely attach to controls a few pixels apart - a block's action cluster, a row of table controls - where a floating label alone does not say which control it describes. |
| SHELL-7 | Tooltips are styled from the menu and popover family rather than from the primary accent. Accent colors in WAVE mean selected or primary action; a hover hint claims neither, and a saturated chip would be the one loud element on an otherwise neutral canvas. The surface is outlined so it holds its shape over a panel of the same tone, and in the light theme is filled one step off the page so it separates by shade as well as by edge. A tooltip may carry a key badge naming the input that reaches the same action; badges carry their own faint outline so they stay legible on the tooltip surface. |
| SHELL-7a | Every hover hint in WAVE comes from one shared tooltip component. There is one implementation and one look: no hand-written tooltip, no wrapper over the library, no library parts assembled by hand at a call site, no separate portal tooltip for clipped names and no browser `title` popup, because separate mechanisms each bring their own look and their own speed. |
| SHELL-7b | The component fixes what a call site must not re-decide: appearance, stacking above other layers, dismissal on Escape, closing when the pointer leaves the trigger, and opening on focus only from the keyboard: focus that the product hands back to a control, such as a window closing, shows no tooltip, whether a key press or a mouse action closed the window, so the next Escape reaches the window behind it. A call site chooses only reveal delay, side and alignment, the wide wrapping variant, and whether there is any content at all - empty content renders the trigger untouched. |
| SHELL-7c | Opening a tooltip from code is not offered. A capability with no consumer is not a feature in reserve, it is untested code that constrains every future change to the component. Anything a task depends on belongs in the interface, not behind a hover. |
| SHELL-7e | One tooltip is excepted from SHELL-7b and SHELL-7c: that of Copy logs in the console. It opens on the click to say what was copied, and after a partial copy it holds the link `Download All`, stays while the pointer is on it, and is reached with Tab. Nothing depends on it, because Download logs stands beside it (CONS-4). |
| SHELL-8 | The navigation sidebar carries no search field. A search box that accepts text, advertises a shortcut, and does nothing teaches a reader that the product is unfinished. The collapsed rail loses its search icon with it; the expand control at the bottom of the rail is the way back. |
| SHELL-9 | A layout choice the user makes is remembered for the browser session (REQ-5.2.1.50): a section, group, card, panel, view or floating window they open, close, show, hide, resize, move or switch comes back the same when they return to the page and after a page load in the same tab; a new tab starts from the defaults. Until the user chooses, the default and any rule that opens a control on its own still apply. A choice WAVE already keeps longer in the browser (the sidebar, the theme, the columns of the list pages) stays kept that way; the columns of the Suite, Regression and run detail tables last for the browser session. |
| SHELL-10 | A Save keeps only what the form shows (REQ-4.7.16). A field, row or section hidden by another choice on the form holds nothing after Save: its value goes back to its default and a password stored in it is removed, so nothing comes back when the choice is reversed later. This holds for every form: the Settings pages (the proxy while it is off or follows the WAVE host's settings, the backup schedule while it is off) and the block configuration dialog, which stores nothing for a hidden parameter at save, so it shows its default again when it shows (FIELD-2, FIELD-8). A field shown faded or disabled is still shown and keeps its value. A row that reads another text in place of its value does not show the value and counts as hidden at Save: the HTTP block's Proxy row on a remote host (HTTP-13). |

**Run Console**

| ID | Decision |
|----|----------|
| CONS-1 | The live Workbench, the Workbench history and the Execution page share one console: Show, Copy logs, Download logs, Display Options and the right-click menu. Each holds its own lines. A report's Logs panel is separate and keeps its own controls (RVIEW-9) |
| CONS-2 | Scrolling back loads the lines of every run since the Test or Function was opened or its console was last emptied; the newest lines are always ready. No notice speaks about lines the browser let go |
| CONS-3 | Lines, status, results, files, changed options and both "Don't ask again" choices go when the Test or Function closes, whichever way |
| CONS-4 | Copy logs: a check for two seconds and a tooltip `Copied <N> lines`; after a partial copy `Copied the last <M> of <N> lines` with the link `Download All`. No toast |
| CONS-5 | Download logs, an icon right of Copy logs: with nothing filtered a click downloads; with Show raised, Errors only on or System Logs off, a menu offers `Download All` and `Download Visible`, each with its line count |
| CONS-6 | Downloads are `.log` text files named after the Test, Function or execution and the time, with the lines as Copy Rows gives them |
| CONS-7 | Ctrl+C copies exactly the selection. The right-click menu has WAVE's menu style with an icon at the left of every item: `Copy Selection`, `Copy Row` or `Copy Rows`, `Download Row` or `Download Rows`; Copy Selection is gray with its icon when nothing is selected. A right-click outside the selection acts on the clicked row |
| CONS-8 | Display Options has no title: `Columns` (Timestamps, Level, Source), `Lines` (System Logs), Text Size as one joined control, then `Manage Defaults` with `Restore Defaults` at its right end while an option differs. Dividers stand above Lines, Text Size and Manage Defaults; the switches are the small size |
| CONS-9 | Display options start from the defaults in Settings. A change holds until the Test or Function closes, in history and on the Execution page until the page is left |
| CONS-10 | Log Level decides what is written and Show what is displayed. Log Level is in the Workbench only |
| CONS-11 | Show lists only the levels that were written or are being written, and starts at the lowest of them |
| CONS-12 | The source column is 20 characters wide at first, so a short Block name such as Shell Script shows whole |

**Shared Blocking Window**

| ID | Decision |
|----|----------|
| WIN-1 | Every window that blocks the page is the shared one: it appears and leaves at once, only the backdrop fades in, it has no resize corner, and on a low screen it scrolls inside. Floating sheets keep their resize corner |
:::
