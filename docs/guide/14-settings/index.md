# Settings

::: basics
In Settings, you set up this WAVE and choose how your own browser shows times. Click a section in the list on the left to open its page.

::: details
Settings holds these kinds of choices:

- How this WAVE works, such as its log levels, its proxy and its MCP server.
- Work that all Tests share, such as environments and system variables.
- Your own choice for this browser, the time zone.

::: design
**REQ-5.2.1.42** Settings and preferences screen

The Settings screen provides centralized access to user preferences and system configuration through a two-column layout with tabbed navigation. The left column presents section navigation while the right column displays the content for the selected section. This design pattern supports extensibility as new configuration categories are added over time.
:::

## Find a setting

::: basics
Open 'General' for the log levels, the defaults of the Workbench, the time zone and secret masking. The other sections cover environments, variables, the network, the MCP server, the WAVE servers and backups. 'About' shows the version.

::: details
The list on the left has eight sections. Click one to open it. Each page has its own address, so you can bookmark it and use the browser's back button.

| Section | What you find there | Address |
|---|---|---|
| General > Logging | [The log levels](#log-levels) of WAVE and of your runs | `/settings/general/logging` |
| General > Workbench | [What each Test starts with](#workbench-defaults) in the Workbench | `/settings/general/workbench` |
| General > Time Zone | [The time zone](#time-zone) of the times that you see | `/settings/general/time-zone` |
| General > Secret Masking | [The switches that show secrets](../07-secrets/01-masking-and-reveal.md) | `/settings/general/secret-masking` |
| Environments | [The environments](#environments) that profiles use | `/settings/environments` |
| Variables | [System variables](#system-variables), for all Tests | `/settings/variables` |
| Network > SSH Hosts | [Trusted SSH hosts](02-trusted-ssh-hosts.md) and the host key policy | `/settings/network/ssh-hosts` |
| Network > Certificates | [Certificates](03-certificates.md) that WAVE trusts | `/settings/network/certificates` |
| Network > Proxy > Setup | The [proxy](04-proxy.md) for web requests | `/settings/network/proxy/setup` |
| Network > Proxy > Blocks | Which Blocks use the proxy | `/settings/network/proxy/blocks` |
| MCP Server | The server for [AI assistants](../13-ai-assistants/index.md): status, setup, sessions and recent activity | `/settings/mcp` |
| WAVE Server | [The running servers and their browser sessions](07-wave-server-and-sessions.md) | `/settings/server` |
| Backup | [Backup and restore](06-backup-and-restore.md) of your work, and the periodic backup | `/settings/backup` |
| About | [Version, build and support links](#about) | `/settings/about` |

These shorter addresses work too:

- `/settings` and `/settings/general` open 'Logging'.
- `/settings/network` opens 'SSH Hosts'.
- `/settings/network/proxy` opens the 'Setup' page of the proxy.

Any other address under `/settings` shows 'Page Not Found'.

'General' and 'Network' are groups that open and close, and 'Proxy' is a group inside 'Network'. A group opens when you go to one of its pages. After that it stays as you leave it, open or closed, until the browser session ends. That holds when you leave Settings or load the page again.

In a low browser window, the list scrolls on its own.

A section reads its data when you open it. When that fails, the section shows an error with the button 'Try Again'. The other sections still work.

::: design
**REQ-5.2.1.42**

**Section Organization**: Eight sections organize related settings logically, in this order in the navigation; General and Network are collapsible groups: General holds Logging, Workbench, Time Zone and Secret Masking, and Network holds SSH Hosts, Certificates and Proxy, which is itself a group of two pages (SETTINGS-2, NET-10):

| Section | Purpose | Content |
|---------|---------|---------|
| General | System preferences | Logging: WAVE Log Level and Run Log Level; Workbench: the defaults of the runtime and console options; Time Zone, a preference of this browser; Secret Masking. Each page has its own Cancel and Save |
| Environments | Environment definitions | Environment management table with CRUD operations |
| Variables | System-wide variables | Variables table with inline authoring, export and import |
| Network | How WAVE trusts and reaches other systems | SSH Hosts: Host Key Policy and the Trusted SSH Hosts table; Certificates: the Public Certificate Authorities source, the Built-in Authorities table or the WAVE Host's Store summary, and the Additional Certificates table; Proxy Setup: Use a proxy, its source, the custom proxy and its address list; Proxy Blocks: which blocks use the proxy |
| MCP Server | The assistant endpoint | Status, enablement, endpoint configuration with a password strength score, sessions, recent activity; Cancel and Save on the MCP Server heading line (MCP-1 to MCP-9) |
| WAVE Server | The running servers and their browser sessions | Read-only Frontend and Backend Server cards, the Backend Server card carrying the Data folder and Config file rows; the sessions roster (WSRV-1 to WSRV-11) |
| Backup | Backup and restore of a whole WAVE | One page with three parts. Create Backup: the parts to include, format, compression and secrets handling; Restore from Backup: upload, the preview, and restore; Periodic Backup: the periodic schedule, whose Cancel and Save sit on its heading line (SETTINGS-21) |
| About | System information | Application version, build information, support links |

**Route Configuration**: The Settings page is accessible at `/settings` with Logging, the first page of General, as the default. Direct links to specific sections use path parameters: `/settings/general`, `/settings/environments`, `/settings/variables`, `/settings/network/ssh-hosts`, `/settings/network/certificates`, `/settings/network/proxy/setup`, `/settings/network/proxy/blocks`, `/settings/mcp`, `/settings/server`, `/settings/backup`, `/settings/about`; each General page has a path of its own under `/settings/general`, which alone opens Logging; `/settings/network` alone opens SSH Hosts, and `/settings/network/proxy` alone opens Proxy Setup. Any other address under `/settings` shows the Page Not Found page (REQ-5.2.1.5 View State in the Page Address in 15.1.3).

**Layout Architecture**: The page divides into a fixed-width navigation column approximately 240 pixels wide and a flexible content area consuming remaining horizontal space. A subtle vertical divider separates the two regions. The "Settings" title appears above the navigation list, establishing the page context. Section items display as vertical navigation links with the active section highlighted using the primary accent color background with contrasting text.

> SETTINGS-1 through SETTINGS-27, NET-1 through NET-11, BACKUP-1 through BACKUP-9

| Element | Component | Customization |
|---------|-----------|---------------|
| Layout | Custom CSS | Nav + content columns |
| Nav | `navigation-menu` | Vertical links (General as a collapsible group of Logging / Workbench / Time Zone / Secret Masking, Environments, Variables, Network as a collapsible group of SSH Hosts / Certificates / Proxy, MCP Server, WAVE Server, Backup, About) |
| Fields | `form`, `input`, `select`, `switch` | Various settings |
| Environments | `table` + `button` + `dialog` | CRUD operations; the built-in Local cannot be deleted or renamed (SETTINGS-23, SETTINGS-24) |

Each section reads its own data when the user opens it, and nothing a section needs is read while another section is showing. A failed read can therefore only block Settings over data the user is actually looking at ([Blocked pages](../../ui-design/04-feedback/04-blocked-pages.md)).

**Visual Integration**: The Settings page follows design system tokens for consistent styling:

| Element | Property | Token |
|---------|----------|-------|
| Navigation column | Width | 240px fixed |
| Navigation item | Height | Standard nav item |
| Active item | Background | `--color-primary` |
| Active item | Text color | `--color-white` |
| Divider | Color | `--color-border-default` |
| Table | Styling | Standard table component |
| Pagination | Styling | Standard pagination component |

**Interaction Patterns**: Section navigation updates URL path for bookmarkability and browser history support. Tab changes are instantaneous; a section shows a loading indicator until its first read has loaded. Form submissions in dialogs provide immediate feedback through toast notifications. Delete confirmations protect against accidental data loss.
:::

## Save your changes

::: basics
A change waits on the page until you click 'Save'. 'Cancel' brings back the saved values. When you leave a page with unsaved changes, WAVE asks what to do with them.

::: details
These pages hold every change until you save it: the four pages of 'General', 'SSH Hosts', 'Certificates', the 'Setup' page of the proxy, 'MCP Server', and the periodic backup in 'Backup'. 'Cancel' and 'Save' are at the right end of the first heading. In 'Backup', they are on the heading 'Periodic Backup'.

- Both buttons appear when the page has read its data. They are off until you change something.
- After a successful 'Save', no notice shows. Both buttons go off again.
- When a 'Save' fails, a notice gives the reason. The page keeps your changes.

### Leave a page with unsaved changes

The window 'Unsaved changes' opens when you go to another section, to another part of WAVE, or back in the browser.

| Button | What it does |
|---|---|
| Cancel | You stay on the page. |
| Discard | WAVE drops your changes, and you leave. |
| Save | WAVE saves, and you leave. When the save fails, you stay. |

A save that needs a confirmation of its own asks for it here too. An example is a save on 'MCP Server' that restarts the MCP server.

### What a save keeps

A save keeps only the settings that the page shows. A setting that the page hides goes back to its default, and WAVE removes a password that was stored for it:

- **Proxy**: The custom address, port, login, address list and the switch for local addresses. They go when the proxy is off, or when it follows the settings of the WAVE host.
- **Periodic backup**: The fields of the schedule. They go when the periodic backup is off. The result of the last scheduled backup stays.

So when you turn the feature on again, it starts from its defaults. WAVE does not check a value in a hidden field, so such a value never stops a save. A faded field still counts as shown, and keeps its value.

### When a part of a save fails

On 'SSH Hosts' and 'Certificates', one save writes your settings and also the hosts or certificates that you share. When WAVE cannot write the shared part, it puts the settings back. So the save works as a whole or changes nothing.

If WAVE cannot put the settings back either, the page shows the first failure. WAVE's log then records that the config file kept the new values.

::: design
**REQ-5.2.1.42**

**Saving settings**: The General pages, the Network pages, MCP Server and the periodic backup schedule follow one rule (REQ-4.7.16, NET-1): every change waits for the page's Save, Cancel and Save are disabled until something changed, a successful Save shows no toast and leaves both disabled, and a failed Save shows the save-failure toast with the reason while the page keeps its changes. Leaving such a page with unsaved changes shows the Unsaved changes dialog: Cancel stays, Discard drops the changes and leaves, Save saves and leaves once the save succeeds; on MCP Server that Save first asks the page's restart or exposure confirmation. What a page saves goes to this WAVE's config file, or to the data folder when it is shared work (REQ-4.7.17).

**REQ-4.7.16** Settings saved into the config file

Every Settings page that holds settings - the four General pages (Logging, Workbench, Time Zone, Secret Masking), SSH Hosts, Certificates, Proxy, MCP Server and the periodic backup schedule - has Cancel and Save. A change on the page changes only the page: Save and Cancel are disabled and faded until something changed, Save writes the page's changes in one step, Cancel restores the saved values, and both are disabled again afterwards. Leaving a page that holds unsaved changes - through the Settings section list, the app's navigation or the browser's back - asks first: stay, discard the changes and leave, or save and leave once the save succeeds, staying when it fails; a save that needs the page's own confirmation, such as restarting the MCP endpoint, asks that confirmation too. Shared work edited on the same page, such as the trusted hosts or the Additional Certificates, is written to the data folder by the same Save; when that write fails, the settings already written to the config file are put back, so a Save is all or nothing. If putting them back is refused as well, the page still shows the first failure and the server log records that the config file kept the new values.

**What a Save keeps**: A Save keeps only the settings the page shows for the choices being saved. A setting the page hides goes back to its default on Save, and a password stored for it is removed: the Custom proxy's address, port, login, address list and local-addresses switch while the proxy is off or follows the WAVE host's settings, and the schedule's fields while periodic backup is off. Turning the feature on again therefore starts from its defaults. A value typed into a field that is then hidden is neither checked nor kept, so it never blocks Save. What the config file itself holds for a hidden setting, typed into the file by hand, is not read either, and the next Save of that page replaces it with the default. A record WAVE writes itself, such as the result of the last scheduled backup, is not a setting and stays. A field that is shown faded or disabled is still shown, and its value is kept.
:::

## General

::: basics
'General' has four pages:

- **Logging**: How much WAVE and your runs write to their logs.
- **Workbench**: What each Test starts with, such as the text size of the Console.
- **Time Zone**: Times in your browser's zone or in UTC.
- **Secret Masking**: Where WAVE shows secrets.

::: details
'General' has four pages: 'Logging', 'Workbench', 'Time Zone' and 'Secret Masking'. Each one has its own 'Cancel' and 'Save'. The four switches of 'Secret Masking' are in [Masking and reveal](../07-secrets/01-masking-and-reveal.md).

### Log levels

The page 'Logging' sets two levels. For each one, pick `DEBUG`, `INFO`, `WARN`, `ERROR` or `FATAL`. Both are `INFO` by default.

- **WAVE Log Level**: What the WAVE server writes to [its own log](01-config-file-and-data-folder.md#where-the-config-file-is).
- **Run Log Level**: What Tests, Suites, Regressions and Functions write when they run. WAVE does not write a line below this level anywhere. A line of a run goes to WAVE's own log too, but only when 'WAVE Log Level' lets it through.

'Save' writes both levels to the [config file](01-config-file-and-data-folder.md) in one step:

- 'WAVE Log Level' works at once.
- 'Run Log Level' works for the runs that start from then on. A run outside the Workbench that already goes on keeps the level that it started with.

In the Workbench, each Test or Function starts at 'Run Log Level'. You can [set another level](../09-run-and-debug/07-console.md) for it there, which holds until you close it.

An [environment variable](01-config-file-and-data-folder.md#which-value-wave-uses) can set another 'WAVE Log Level' when WAVE starts. When that variable is set, it wins again at the next start. 'Run Log Level' has no such variable. The page shows the levels in force, not where they came from.

WAVE does not start with a level that it does not know, in the file or in the variable. The message names the levels that you can use.

### Workbench defaults

The page 'Workbench' sets what each Test or Function starts with in the Workbench. These defaults hold for everyone who uses this WAVE.

| Setting | What it does | Default |
|---|---|---|
| Reset State on Run | Clears what the last run left before each 'Run' or 'Debug' from the toolbar. | Off |
| Pause on Errors | Stops at the failed Block until you continue the run. | Off |
| Pause on First Block | Stops before the first Block runs. It works for 'Debug' only. | Off |
| Timestamps | Shows the time of each line in the [Console](../09-run-and-debug/07-console.md). | On |
| Level | Shows the log level of each line. | On |
| Source | Shows which Block wrote each line. | On |
| System Logs | Shows the lines that WAVE writes itself, such as the start and end of a run. | On |
| Text Size | Sets the size of the text in the Console, from 10 to 18 pixels. | 12 |

The first three are under 'Runtime Options', and the others are under 'Console'. 'Log Level' under 'Runtime Options' shows 'Run Log Level'. Click 'Change in Logging' to change it.

To open this page from the Workbench, click 'Manage Defaults' in the menu 'Runtime Options' or in the 'Display Options' of the Console.

You can change the same options in the Workbench. Such a change never changes the defaults:

- For the open Test or Function, it holds until you close it.
- In the history of the Workbench or on the page of a run, it holds until you leave the page.

### Save defaults while a Test is open

A window opens before WAVE saves when a Test or a Function is open in the Workbench. It opens when you save the page 'Workbench', or save a changed 'Run Log Level'. Its title is 'Apply to the Open Test?' or 'Apply to the Open Function?'.

| Button | What it does |
|---|---|
| Cancel | WAVE saves nothing, and the page keeps your changes. The `Esc` key does the same. |
| Save Only | WAVE saves the defaults. The open Test or Function keeps its options. |
| Save and Apply | WAVE saves the defaults. The open Test or Function gets all of them, the log level too. |

With an empty canvas, WAVE saves at once.

### Time zone

The page 'Time Zone' sets how this browser shows times:

- **Browser local** (the default): Times show in the time zone of your browser.
- **UTC**: Times show in UTC. Pick it when people in different time zones work together.

When you click 'Save', the times on the screen change at once. You do not have to load the page again. The choice stays in this browser, and other browsers do not change.

Each time and date ends with its zone:

| Where | An example, with 'Browser local' |
|---|---|
| Lines of the Console | `14:32:14.027 PDT` |
| Details of a run, and other small fields | `Apr 23, 14:32 PDT` |
| Dates | `Apr 23, 2026 PDT` |

With 'UTC', they end with `UTC`. The same moment can then fall on another day: `Apr 23, 2026 PDT` can be `Apr 24, 2026 UTC`.

Lists show how long ago something was, such as `3 min ago` or `yesterday`. After 7 days, they show the date.

The choice changes only what you see in WAVE. These always use UTC:

- WAVE's own log, the log files of a run, stored times and answers of the API
- The names of backup and artifact files, and the times in reports
- The schedule of the periodic backup
- The times in 'From' and 'To' of the [OpenSearch](../../blocks/05-databases/02-opensearch.md) Block

::: design
**REQ-5.2.1.42**

**General Section** (SETTINGS-14, SETTINGS-25): A collapsible parent in the section navigation, with four pages: Logging, Workbench, Time Zone and Secret Masking. The group opens when one of its pages is shown and then stays as the user leaves it, open or closed, across sections, across leaving Settings and across a page load, for the browser session (SHELL-9). Like every settings page, each has its own Cancel and Save on its heading line: every change waits for Save, both buttons are disabled until something changed, and leaving a page with unsaved changes asks first (REQ-4.7.16). `/settings` opens Logging.

**Logging Page** (SETTINGS-19): Two levels with names that say what each one rules (REQ-4.7.18). The page has no subtitle.

| Row | Help line | Control |
|-----|-----------|---------|
| `WAVE Log Level` | `What the WAVE server writes to its own log.` | A select of DEBUG, INFO, WARN, ERROR, FATAL |
| `Run Log Level` | `What Tests, Suites, Regressions and Functions write when they run.` | A select of the same levels |

Both values are read from the backend when the page opens. Save writes both in one step, and each applies at once; a running Suite keeps the level it started with.

The page shows a loading skeleton during the first read; a failed first read replaces the page with the shared section error and its Try Again. A failed Save shows the save-failure toast with the reason, and the page keeps its changes. The Workbench page follows the same rules.

**Workbench Page** (SETTINGS-26): The defaults every Test or Function starts with, shared by everyone who uses this WAVE (REQ-4.7.17). Its subtitle is `What each Test or Function starts with. Changes made in the Workbench last until it is closed.`

| Group | Row | Help line | Control |
|-------|-----|-----------|---------|
| `Runtime Options` | `Log Level` | `Follows Run Log Level, which all runs share.` | The level as text and the link `Change in Logging`, which opens the Logging page |
| `Runtime Options` | `Reset State on Run` | `Clears what the last run left before each Run or Debug from the toolbar.` | Switch, off by default |
| `Runtime Options` | `Pause on Errors` | `Stops at the failed Block until the run is continued.` | Switch, off by default |
| `Runtime Options` | `Pause on First Block` | `Stops before the first Block runs. Applies to Debug only.` | Switch, off by default |
| `Console` | `Timestamps` | `Column with the time of each line.` | Switch, on by default |
| `Console` | `Level` | `Column with the log level of each line.` | Switch, on by default |
| `Console` | `Source` | `Column with the Block that wrote each line.` | Switch, on by default |
| `Console` | `System Logs` | `Lines WAVE writes itself, such as the start and end of a run.` | Switch, on by default |
| `Console` | `Text Size` | `Size of the console text in pixels, 10 to 18.` | One joined control: minus, the size, plus; 12 by default |

`Manage Defaults` in the Runtime Options menu and in the console's Display Options opens this page.

**Applying Saved Defaults** (SETTINGS-27): With a Test or Function open in the Workbench, Save on the Workbench page, and Save on the Logging page when Run Log Level changed, first opens a window, before anything is saved. An empty canvas is no open Test, and with nothing open the page simply saves.

| Element | Text or behavior |
|---------|------------------|
| Title | `Apply to the Open Test?`, for a Function opened on its own `Apply to the Open Function?` |
| Text | `"<name>" is open in the Workbench. Applying replaces its current runtime and console options with the new defaults.` A Test never saved reads `This Test is open in the Workbench.` and the same second sentence |
| `Cancel` | Saves nothing and keeps the page's changes; Escape does the same |
| `Save Only` | Saves the defaults; the open Test or Function keeps its options |
| `Save and Apply` | Saves the defaults and puts all runtime and console options of the open Test or Function on them, Log Level included |

**REQ-4.7.18** Log level from the config file

An environment variable overrides WAVE Log Level when WAVE starts, for a deployment that wants another level without editing the file; Run Log Level has no such variable. A value WAVE does not recognize in any of these places stops startup with a message naming the accepted levels. Settings > General > Logging shows the levels in force. Save writes both to the config file in one step and applies each at once: WAVE Log Level to every backend logger, Run Log Level to the runs that start from then on. A Suite, Regression or Test already running outside the Workbench keeps the level it started with. When the environment variable is set, it still wins at the next start.

A run line below the run's level is written nowhere. A line that is written goes to WAVE's own log too only when WAVE Log Level lets it through. The Workbench starts each Test or Function at Run Log Level and can set another level for it until it is closed (REQ-3.7.2.6).

**REQ-5.2.1.42**

**Time Zone Preference**: The Time Zone page selects how this browser renders timestamps (REQ-4.7.19). It is a preference of the browser with no backend interaction - the backend stores and returns UTC ISO-8601 exclusively and the frontend formats on read. The page carries one subtitle saying how timestamps are shown in this browser, and its row is a label and a select with no help line. The page reads nothing from the backend, so it shows no loading state.

| Element | Description |
|---------|-------------|
| Page Header | "Time Zone" with subtitle "How timestamps are shown in this browser." |
| Dropdown Label | "Time Zone" |
| Options | Browser local (default), UTC |
| Persistence | localStorage key `wave.timezone`; per-browser, survives reload and navigation |
| Behavior | A selection is held until the page is saved; Save re-renders every visible timestamp immediately, with no page reload. No success toast: Cancel and Save going back to disabled shows the save |

The dropdown uses the standard Select component. The current selection affects every timestamp the UI renders, which includes but is not limited to:

- Console panels (Workbench live, Execution Detail live, Historical Test Canvas)
- Relative-time cells on the Executions, Tests, Suites, Regressions, and Profiles lists
- Execution Detail Info panel (Started, Completed, Duration)
- Dashboard metric cards and Recent Executions entries
- Entity detail metadata ("Last run", "Created", "Updated")
- About > Build Date and other About-tab timestamp metadata
- Any timestamp rendered inside a modal, toast, or tooltip

**Uniform display via a central formatter**: A single `<Timestamp>` component reads the preference and renders accordingly. Every surface that displays a timestamp uses this component - direct `new Date().toLocale*()` calls in feature code are discouraged. This guarantees that toggling the setting flips every timestamp in one frame and prevents the inconsistency where the console formerly forced UTC while everything else ran in browser local.

**Display styles**: The formatter supports a small, closed set of display styles that match existing uses. Every style emits a trailing time-zone token in both modes - the browser's IANA short name in Browser local mode (e.g. `PDT`, `PST`, `CET`) and the literal `UTC` in UTC mode. The suffix removes the "same digits, different instant" ambiguity that an unsuffixed render would leave behind, and applies even to date-only displays where the calendar day depends on the selected zone.

| Style | Format (example, Browser local / UTC) | Used By |
|-------|----------------------------------------|---------|
| `time` | `14:32:14.027 PDT` / `18:32:14.027 UTC` | Console log entries |
| `datetime` | `Apr 23, 14:32 PDT` / `Apr 23, 18:32 UTC` | Info panels, compact timestamp cells |
| `date` | `Apr 23, 2026 PDT` / `Apr 24, 2026 UTC` | Audit fields, About > Build Date, relative-time fallback |
| `relative` | `3 min ago`, `yesterday`, ... ; `Apr 23, 2026 PDT` / `Apr 24, 2026 UTC` past 7 days | List columns (Last run, Started) |

The relative style is timezone-agnostic (all arithmetic is in absolute time), so only the fallback absolute date it emits after 7 days is affected by the preference; that fallback inherits the `date` style's zone suffix.

**Scope**: The preference does NOT affect backend log files, backend stdout, execution storage files, CLI output, or any API request/response payload - those remain UTC ISO-8601 everywhere. It is purely a UI display preference. Filename builders that incorporate a timestamp (for example, downloaded backup filenames) are out of scope because they are not rendered to the screen.

**Default**: Browser local, because most users want timestamps to read naturally in their own day/time. UTC is the operator/cross-team-coordination choice and must be picked explicitly.

**REQ-4.7.19** Time Zone is a browser preference

The Time Zone in Settings > General is a preference of the browser it is chosen in: it changes how that browser shows every timestamp and nothing else. Its page says so in one subtitle, how timestamps are shown in this browser. The WAVE server is not affected and records and sends all its times in UTC: log lines, stored timestamps, API payloads, backup and artifact file names and report times are UTC on every WAVE host, and the periodic backup schedule runs on UTC. Like every setting, a new choice applies when the page is saved; it is kept in the browser's own storage and never reaches the server.

The times in the From and To rows of the OpenSearch block stay in UTC too.
:::

## Environments

::: basics
An environment is a name for a place that you test, such as `staging` or `production`. Connection profiles keep their own values for each environment. Click 'New Environment' to add one.

::: details
Here you manage the environment names that your [connection profiles](../12-connection-profiles.md) use. The table shows, for each environment:

| Column | What it shows |
|---|---|
| Name | The name of the environment. |
| Description | Your text about it. |
| Tags | Words to group and filter environments, such as `production`, `staging` or `development`. This column is hidden at first. Click 'Columns' to show it. |
| Usage | How many profiles use it. |
| Actions | The pencil icon to edit it, and the `⋮` menu with 'Export', 'Duplicate' and 'Delete'. |

- **Add one**: Click 'New Environment', then fill in the name, the description and the tags.
- **Bring some in**: Click 'Import', next to 'New Environment'.
- **Work on several**: Use 'Mass Action' to export, duplicate or delete them together.
- **Find one**: Search the table, or filter it by tags. When nothing fits, you see `No environments match your filters`.

'Delete' in the `⋮` menu asks you to confirm it. When profiles use the environment, the window says how many. Their values for this environment go with it, so WAVE asks you to type its name.

'Delete' under 'Mass Action' asks you to confirm it too. When a profile uses at least one of the selected environments, you type `delete`. The window then says that the values that profiles store for them go too.

Every WAVE has the built-in environment `Local`, so the table is never empty. You can export it, duplicate it, and change its description and tags. You cannot rename or delete it: 'Delete' is off, with the tooltip `Local is built in and cannot be deleted`. For the same reason, you cannot select it for a 'Mass Action'.

[Environments](../09-run-and-debug/02-environments.md) tells how you pick one for a run, and how to choose good tags.

::: design
**REQ-5.2.1.42**

**Environments Section**: This section enables management of named environments that categorize connection profiles for different deployment targets. The environment list displays as a paginated table with columns for Name, Description, Tags, Usage (profile count), and Actions.

The "New Environment" button in the section header opens a creation dialog. Each environment row provides edit and delete actions through an actions column. The edit action opens a modal form for modifying name, description, and tags. Tags enable categorization and filtering of environments (e.g., "production", "staging", "development"). The delete action asks for confirmation. When profiles use the environment, the confirmation says how many, warns that their per-environment values are removed with it, and asks the user to type the environment's name. The built-in environment Local is always listed: its name is read-only in the edit form and its Delete is dimmed with the tooltip `Local is built in and cannot be deleted` (SETTINGS-23, SETTINGS-24; REQ-4.7.10 Built-in Local Environment).

Usage calculation reflects the count of profiles referencing each environment, enabling informed decisions about environment consolidation or cleanup. The subtitle "Manage environment names used across profiles" clarifies the purpose of this section for users.

**REQ-4.7.10** Built-in Local Environment

**In Settings**: The Environments page lists Local as a row like any other (SETTINGS-23): Description `-`, Usage `0 profiles` on a fresh WAVE. Its row menu offers Export and Duplicate as usual and shows Delete dimmed; hovering Delete shows the tooltip `Local is built in and cannot be deleted`. Local cannot be picked for a Mass Action delete: its select control is disabled with the same tooltip. Edit Environment for Local shows the name as a read-only field, while Description and Tags stay editable and Save Changes works (SETTINGS-24). Because Local always exists, the Environments page has no empty state; a search or tag filter that matches nothing still says `No environments match your filters`.

The Tags column is hidden at first, and the Columns button shows it.
:::

## System variables

::: basics
A system variable has one value that every Test can read. Use it for a value that many Tests need. You can also export these variables to a file and import them from one.

::: details
Every Test can read a system variable in an [expression](../06-variables/07-expressions.md) with `system.` before its name, such as `system.base_url`.

The page shows the variables, but you do not change them there. Click 'Edit Variables' to open the window 'Edit System Variables'. When there are none yet, click 'Add Variable'. In the window, each variable has a row:

- **Add**: 'Add' puts a new row at the end of the table.
- **Name, type and secret**: You set them in the row.
- **Value**: You type an integer, a float or a boolean in the row. For a string, an array, a map or a table, the 'Edit value' window opens.
- **Secret value**: It shows masked. To change it, you clear it and type a new one.
- **Delete**: Click the trash icon of the row.
- **Save**: 'Save' writes all changes together.

### Export and import them

**Export** writes the variables to a JSON or YAML file. In the window, check at least one variable, and the button 'Export' shows. The file always holds every saved variable, whichever you checked. The buttons 'Duplicate' and 'Delete' beside it act only on the checked ones.

By default, `********` stands in place of each [secret value](../07-secrets/02-secret-key.md#secrets-in-an-export). Share only such a masked file. For a backup of your own, choose 'Keep encrypted'. Choose 'Decrypt', which writes the real values, only for a move to another WAVE.

**Import** is a button on the page. It reads a JSON or YAML file and first shows a check of what is in it. The variables join the ones that you have. When a name is already there, you choose 'Overwrite' or 'Skip' for that variable. WAVE leaves out a variable that has no type. It saves the others together: all of them, or none.

[Import and export](../10-organize-tests/05-import-and-export.md) tells more about these files.

::: design
The System Variables tab provides CRUD management, export, and import for system-wide variables accessible to all tests via `system.var_name` namespace expressions. Variables are displayed in an editable table whose name / type / secret / delete columns are authored inline; the Value column uses the shared type-aware value editing surface (see [Add and edit a variable](../06-variables/02-add-and-edit-a-variable.md)) - integer / float / boolean inline, string and array / map / table via the "Edit value" sheet, and a masked clear-and-edit affordance for secrets.

| Element | Component | Customization |
|---------|-----------|---------------|
| Variable table | Custom table rows | Inline name / type / secret authoring; the Value column uses the shared value editing surface |
| Add variable | `button` | "+" adds empty row at bottom |
| Row actions | `button` (icons) | Delete individual variable |
| Save | `button` | Bulk save all changes |
| Export | `button` + `dropdown-menu` | JSON or YAML format, a choice for secret values: masked (the default), kept encrypted or decrypted |
| Import | `button` + `dialog` | File upload with validation preview |

The page itself shows the variables in a read-only table. Edit Variables, or Add Variable when there are none, opens the window Edit System Variables, which holds the editable table and its Save.

**Export**: JSON or YAML format, with a choice for secret values: kept encrypted, decrypted or, by default, masked (`********`). Masked exports are safe for sharing; files with encrypted values are for backup.

Export shows in that window when at least one variable is checked. The file holds every saved variable, whichever are checked. Duplicate and Delete show beside it and act on the checked variables.

**Import**: Accepts JSON or YAML file with validation preview. Merges with existing variables (for a name that exists, the user chooses overwrite or skip). Atomic operation.

An import leaves out a variable that has no type.
:::

## Network

::: basics
The Network pages set how WAVE trusts and reaches other systems. You choose which SSH hosts and certificates WAVE trusts, and whether web requests go through a proxy.

::: details
| Page | What you set there |
|---|---|
| [SSH Hosts](02-trusted-ssh-hosts.md) | Which SSH hosts WAVE trusts, whether Blocks can add to that list, and what a new SSH session does with an unknown host. |
| [Certificates](03-certificates.md) | Which public authorities WAVE trusts, and the certificates that you add yourself. |
| [Proxy > Setup](04-proxy.md) | Whether web requests from the WAVE host go through a proxy, and which one. |
| [Proxy > Blocks](04-proxy.md#what-uses-the-proxy) | Nothing. It lists which Blocks use the proxy. |

The pages with a table that you can edit, 'SSH Hosts' and 'Certificates', work the same way:

- An added or removed row also waits for 'Save'. So WAVE asks for no confirmation when you remove a row, and 'Cancel' brings it back.
- When you add rows, they appear in the table, and no notice shows.
- 'Save' sends only your changes. Entries that were added somewhere else in the meantime stay.
- Something can change while you have the page open. For example, a Block trusts another key for the same host. 'Save' then fails, and a notice names the host. The page keeps your changes.

You can search and sort each table, and move through its pages. To remove several rows, use 'Delete' under 'Mass Action'.

An AI assistant cannot manage these settings, because the MCP tools do not offer them.

::: design
**REQ-5.2.1.42**

**Network Section**: Network is a collapsible parent in the section navigation, between Variables and MCP Server, with three children: SSH Hosts, Certificates and Proxy, and Proxy is itself a parent with two pages, Setup and Blocks (NET-1, NET-10). The group opens when a Network page is shown and then stays as the user leaves it, open or closed, across sections, across leaving Settings and across a page load, for the browser session (SHELL-9). Each page that holds settings carries Cancel and Save in its header; Proxy Blocks holds none. Every change on a page is held on the page - a switch, a choice, rows added from a dialog, a row's trash icon, Mass Action Delete: Save and Cancel are disabled until something changed, Save writes everything in one step, and Cancel restores the saved state. Leaving a page with unsaved changes asks first: Cancel stays, Discard drops the changes and leaves, Save saves and leaves once the save succeeds. A staged removal therefore asks for no confirmation, since Cancel is the undo, and an addition shows no toast: the new rows appear in the table and Save enables. Save sends only the changes, so entries added elsewhere while the page is open are kept, and a conflict found at Save is shown with the usual save-failure toast while the page keeps its changes. Every table is the shared data table with search, sortable headers and pagination; editable tables carry Mass Action with Delete. Section headers are Title Case, with no subtitle that repeats the title. A row with a help line centers its control against the label and the help line; this is a rule of the shared settings row, so the rows of the General pages and the MCP Server rows follow it too (NET-11). The network settings are managed only here; the MCP tools do not expose them.

- **SSH Hosts** (NET-2 to NET-4): Host Key Policy holds Lock trusted hosts and Default block action (REQ-4.5.14), then the Trusted SSH Hosts table lists Host, Port, Key type, Fingerprint and Added. Add hosts opens a dialog that either detects a host's keys or reads pasted lines in an editor with line numbers, previews what it found with a checkbox per row, marks keys already trusted or changed, and lists each bad line by its number.
- **Certificates** (NET-5 to NET-9): Public Certificate Authorities offers two option cards, WAVE's built-in list and this WAVE host's store (REQ-4.5.16). Under the built-in list, the Built-in Authorities table lists the bundled authorities read-only; under the host store, a read-only summary describes the WAVE Host's Store. The Additional Certificates table (Name, Type, Expires) always follows. Add certificate takes pasted PEM text or a dropped file and previews every certificate found. An eye icon on any certificate row opens the certificate's details.
- **Proxy Setup** (NET-10): One line under the title says what the proxy is for: "For web requests (HTTP and HTTPS) made from the WAVE host. Your browser and blocks on a remote host do not use it." The card holds Use a proxy, then Source - the WAVE host's settings, shown read-only with passwords masked, or Custom with IP or Hostname, Port, Username, a Password in the masked field every protected value uses, Use the proxy for with its two modes ("All addresses except the list" and "Only the addresses in the list"), the address list of Exact and Regex rows, and Use the proxy for local addresses too (REQ-4.7.14); the page validates while the user types and disables Save until everything is valid. With the proxy off the card holds only Use a proxy.
- **Proxy Blocks** (NET-10): Three sections that open and close, "Blocks that use this proxy", "Blocks that do not use this proxy" and "Not applicable", the last one closed at first, each listing its blocks in their palette groups and colors (REQ-3.4.2.10). The page holds nothing to save, so it carries its title alone, with no Cancel and no Save.

The Network pages share one set of parts; on SSH Hosts, Certificates and Proxy Setup every edit is staged until the page's Save (NET-1), and Proxy Blocks holds nothing to save (NET-10).

| Element | Component | Customization |
|---------|-----------|---------------|
| Page header | Section header + `button` | Title Case title, Cancel and Save; Save disabled until a change (NET-1) |
| Settings rows | Shared settings row group | Label, help line, control centered vertically (NET-11) |
| Tables | Shared data table | Search, sortable headers, pagination; Mass Action with Delete only on editable tables (NET-3, NET-7) |
| Public authorities | Option cards | WAVE's built-in list / This WAVE host's store (NET-5) |
| Read-only facts | Lock-marked read-only fact | WAVE Host's Store summary, the WAVE host's proxy values (NET-6, NET-10) |
| Add Hosts | Edit dialog + segmented control + plain-text editor | Detect from host / Paste lines, preview table with checkboxes (NET-4) |
| Add Certificate | Edit dialog + compact file drop zone | PEM text area, preview table with checkboxes (NET-8) |
| Certificate details | `dialog` + copy buttons | Read-only certificate fields and PEM (NET-9) |
| Proxy source | Segmented control | WAVE host's settings / Custom; the Custom password is the Settings password field shared with MCP Server: a saved password shows in the masked field every protected value uses, a click asks "Edit Protected Value?", "Delete & Edit" empties it, and a new password is typed hidden with a show / hide toggle (NET-10, MCP-7) |
:::

## About

::: basics
'About' shows which version of WAVE you use, and links to get help.

::: details
You can read these facts here, but not change them. Have them ready when you look for the cause of a problem or ask for support.

- **Version**: The version of WAVE, its build, and the date when it was released. The copy button beside them copies all three.
- **Runtime**: The version of Python and the operating system that WAVE runs on.
- **Resources**: The links 'Documentation', 'Report an Issue' and 'Contact Support'.

::: design
**REQ-5.2.1.42**

**About Section**: Displays read-only system information including application version number, build identifier or timestamp, and support contact information or documentation links. This section provides operators and users with the information needed for troubleshooting and support requests.

The page shows the build date as Released, with a button that copies the version, the build and that date. Runtime shows the Python version and the operating system. Resources holds the links Documentation, Report an Issue and Contact Support.
:::

## Where WAVE keeps your settings

::: basics
Work that you share, such as environments, goes to the data folder. The settings of this WAVE go to its config file. Your time zone stays in your browser.

::: details
| Place | What is there | Who it is for |
|---|---|---|
| Data folder | Tests, Suites, Regressions, Functions, profiles, environments, system variables, test data, trusted SSH hosts, Additional Certificates, and past runs with their artifacts | Several WAVEs can share it. |
| Config file | The two log levels, the defaults of the Workbench and secret masking. SSH lock, default host key action and choice of public certificate authorities. Proxy, MCP server, and the periodic backup with its last result. | This WAVE only |
| Your browser | Time zone, theme, sidebar, page sizes, columns, and the width of the source column in the Console | This browser only |

The [config file](01-config-file-and-data-folder.md) also holds the settings that WAVE needs to start.

### How a save changes the config file

A save changes only the settings that you saved on the page. WAVE reads the file again right before it writes, so an edit that you made by hand stays. The comments, the order, the layout and the permissions of the file stay too.

WAVE replaces the file in one step, so a crash never leaves half a file. When the config file is a link, WAVE writes to the file that the link points at.

One edit by hand does not stay: a value for a setting that the page hides. WAVE does not read such a value, and the next save of that page puts the default there.

### When WAVE refuses a save

WAVE refuses the save, leaves the file as it was, and changes nothing in the running WAVE when:

- The file is read-only for WAVE.
- The folder of the file cannot take the new file.
- An edit by hand made the file unreadable.

A notice names the file and the reason.

WAVE also checks each value against the rules of its next start. When a value breaks a rule, the notice tells the rule, and WAVE writes nothing.

::: design
**REQ-4.7.17** Shared work and this WAVE's own settings

The data folder holds shared work: tests, suites, regressions, Functions, profiles, environments, system variables, test data, the trusted SSH hosts list and the Additional Certificates. It is laid out so that several WAVE instances can share it as a repository, so nothing in it depends on one WAVE's preferences or on one WAVE host's network.

The config file holds this WAVE's own settings: the two log levels (REQ-4.7.18), the Workbench defaults, the four secret masking controls (REQ-3.1.3.17), the SSH lock and default host key action (REQ-4.5.14), the choice of public certificate authorities (REQ-4.5.16), the proxy (REQ-4.7.14), the MCP server (REQ-5.2.7.1) and the periodic backup schedule with the result of its last run (REQ-4.7.20), beside the installation settings (REQ-4.7.8). Every new stored setting follows the same rule: shared work goes to the data folder; a preference of this WAVE, or anything that depends on the WAVE host's network, goes to the config file.

**Workbench defaults**: The config file also holds what each Test or Function starts with in the Workbench, for everyone who uses this WAVE:

| Setting | Default | Accepted values |
|---------|---------|-----------------|
| Reset State on Run, Pause on Errors, Pause on First Block | Off | On or off |
| Timestamps, Level, Source and System Logs of the console | On | On or off |
| Text Size of the console | 12 | A whole number of pixels, 10 to 18 |

A config file without them starts with these values, and a wrong value stops the start with the rule's own message. Settings > General > Workbench changes them in one write. A change a person makes in the Workbench itself holds for the open Test or Function, and one made in the Workbench history or on the Execution page until the page is left; neither ever changes the settings.

Browser preferences - the time zone (REQ-4.7.19), the theme, the sidebar, page sizes, columns and the width of the console's source column - stay in each browser and never reach the server.

The config file holds two log levels, each one of DEBUG, INFO, WARN, ERROR and FATAL:

| Setting | What it rules | Default |
|---------|---------------|---------|
| WAVE Log Level | What the WAVE server writes to its own log | INFO |
| Run Log Level | What Tests, Suites, Regressions and Functions write when they run | INFO |

The data folder also holds the run history and the artifacts of runs.

**REQ-4.7.16**

Save changes only the settings the page saved. WAVE reads the file again immediately before writing, so an edit made by hand since WAVE started is kept, and the file keeps its comments, the order of its settings, its layout and its line ends. The new file replaces the old one in one step and keeps the old file's permissions, so a crash never leaves half a file; a config file that is a link is written through to the file it points at.

When the config file cannot be written - it is read-only for WAVE, its folder cannot take the new file, or a hand edit has left it unreadable - Save is refused with a message that names the file and the reason, the file is left as it was, and nothing changes in the running WAVE. The running WAVE holds exactly what the file holds for these settings and takes a saved value only after the file has it.

A Save never writes a setting the next start would refuse. Every saved value is checked against the same rules the start applies, together with the settings already in force; a value that fails is refused with the rule's own words, and nothing is written.
:::

::: design
## Design decisions

### Settings pages

| ID | Decision |
|----|----------|
| SETTINGS-1 | Two-column: section nav (240px) + content; the section nav scrolls on its own when the window is shorter than its rows |
| SETTINGS-2 | Sections, in navigation order: General (a collapsible group of Logging, Workbench, Time Zone and Secret Masking, SETTINGS-25), Environments, Variables, Network (a collapsible group of SSH Hosts, Certificates and Proxy, NET-1), MCP Server, WAVE Server, Backup, About |
| SETTINGS-3 | Selected: `--color-primary` bg, white text |
| SETTINGS-4 | "Settings" above section nav |
| SETTINGS-5 | Vertical divider: one 1px line between the section list and the page, in the theme's border color, the same as the line under the page title |
| SETTINGS-6 | Environments = name, description and tags |
| SETTINGS-7 | Subtitle: "Manage environment names used across profiles" |
| SETTINGS-8 | "+ New Environment" button |
| SETTINGS-9 | Columns: Name, Description, Tags, Usage, Actions |
| SETTINGS-10 | Usage: "N profiles" |
| SETTINGS-11 | Actions: Edit (✎) + kebab (Export, Duplicate, Delete) + Mass Action dropdown: Export, Duplicate, separator, Delete (red) |
| SETTINGS-12 | Deleting an environment that is in use asks the user to type its name. A mass delete of environments asks for the word `delete` when a Profile uses at least one of them, and says that the values profiles store for them are removed too; with none in use a plain yes is enough (BULK-6) |
| SETTINGS-13 | Full pagination |
| SETTINGS-14 | General has four pages: Logging (WAVE Log Level, Run Log Level), Workbench (the defaults of the runtime and console options), Time Zone (a preference of this browser) and Secret Masking. Each page has its own title, Cancel and Save (SETTINGS-18) |
| SETTINGS-15 | Settings has no Integrations section |
| SETTINGS-16 | About: version, build, support links |
| SETTINGS-17 | Import button in environments header, next to + New Environment button |
| SETTINGS-18 | Every settings page - Logging, Workbench, Time Zone, Secret Masking, SSH Hosts, Certificates, Proxy, MCP Server, the periodic backup schedule - holds every change until Save. Cancel and Save sit at the right end of the page's first heading line (on Backup, the Periodic Backup heading line), drawn by the shared settings header: Cancel, then Save with the disk icon. Both are disabled and faded until something changed and again after Save or Cancel; a successful Save shows no toast; a failed Save shows the save-failure toast with the reason and keeps the page's changes; leaving with unsaved changes shows the Unsaved changes dialog of NET-1 (Cancel, Discard, Save), and on MCP Server its Save goes through MCP-5 / MCP-6 first; Cancel and Save appear once the page's first read has loaded - while it loads, and when it failed, the heading line carries the title alone |
| SETTINGS-19 | The Logging page has no subtitle and two rows, each a label, a help line and a select: `WAVE Log Level`, "What the WAVE server writes to its own log.", and `Run Log Level`, "What Tests, Suites, Regressions and Functions write when they run." The page shows the levels in force and not where they came from |
| SETTINGS-20 | The Time Zone page carries one subtitle, "How timestamps are shown in this browser.", and its Time Zone row is a label and a select with no help line |
| SETTINGS-21 | Periodic Backup: Cancel and Save sit on its heading line and are the only way to save the schedule; there is no save button under the fields; the enable switch is staged; Save Directory shows `~/wave-backups` on a fresh install and carries no help line. |
| SETTINGS-22 | Settings text is minimal. A page or section carries at most one short subtitle that says what the setting is; a row has a help line where its label alone does not say what the control does. A page adds no other note or warning |
| SETTINGS-23 | Every WAVE has the built-in environment `Local`, listed like any row. Its row menu shows Export and Duplicate as usual and Delete dimmed, with the tooltip `Local is built in and cannot be deleted`; its Mass Action select control is disabled with the same tooltip. The Environments page has no empty state |
| SETTINGS-24 | Edit Environment for Local: Name is read-only; Description and Tags stay editable |
| SETTINGS-25 | General is a group like Network: it opens when one of its pages is shown and then stays as the person leaves it. Each page asks before it is left with unsaved changes. `/settings` opens Logging |
| SETTINGS-26 | The Workbench page has two groups, `Runtime Options` and `Console`, each row with a help line and a switch, Text Size with one joined minus, size and plus control. Its Log Level row shows Run Log Level as text with the link `Change in Logging`. `Manage Defaults` in both menus opens this page |
| SETTINGS-27 | Save on the Workbench page, or on Logging with a changed Run Log Level, with a Test or Function open asks before anything is saved: `Apply to the Open Test?` or `Apply to the Open Function?`, with `Cancel`, `Save Only` and `Save and Apply`. Apply puts all runtime and console options of the open canvas on the defaults, Log Level included |

### Network group

| ID | Decision |
|----|----------|
| NET-1 | Settings has a Network group: a collapsible parent in the section navigation, between Variables and MCP Server, with the Network icon and three children, SSH Hosts, Certificates and Proxy: SSH Hosts and Certificates are pages with their own address under Settings > Network, and Proxy is a group of two pages (NET-10). The group opens when a Network page is shown and then stays as the user leaves it, open or closed, across sections, across leaving Settings and across a page load, for the browser session (SHELL-9). Each page that holds settings carries Cancel and Save in its header: both are disabled until something changed, and Cancel discards unsaved changes. Leaving a page with unsaved changes, through the Settings section list, the app navigation or browser history, first asks in an "Unsaved changes" dialog: Cancel stays on the page, Discard drops the changes and leaves, Save saves and leaves once the save succeeds, staying on the page when it fails. Every edit on a page is staged, table edits included: adding rows from a dialog, a row's trash icon and Mass Action Delete change only the page's state; Save writes the policy or source change, the additions and the removals in one step, and Cancel restores the saved state. A staged removal asks for no confirmation, since Cancel is the undo, and an addition shows no toast: the new rows appear in the table and Save enables. Save sends only the changes, never the whole list, so entries that blocks add while the page is open are kept; a conflict found at Save, such as a block having trusted a different key for the same host, is shown with the save-failure toast naming the host, port and key type, and the page keeps its staged state. Every table is the shared data table with search on the left, actions on the right, sortable headers and pagination. Section headers are Title Case, with no subtitle that repeats the title. |
:::
