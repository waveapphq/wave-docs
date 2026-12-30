# 5 Interfaces

This page tells what WAVE must do. The [Guide](../guide/01-what-is-wave.md) and the [Blocks](../blocks/01-about-blocks.md) tell what it does today.

## Systems that WAVE works with

::: basics
A Test must be able to work with Kubernetes, OpenSearch, SQL databases, remote hosts over SSH, and services over HTTP.

::: details
WAVE connects to each system in this way:

| System | How WAVE talks to it | Blocks |
|---|---|---|
| Kubernetes | The Kubernetes API | [Kubernetes](../blocks/07-kubernetes/index.md) |
| OpenSearch | Its REST API | [OpenSearch](../blocks/05-databases/02-opensearch.md) |
| SQL databases | A driver for the database | [SQL](../blocks/05-databases/01-sql.md) |
| Remote hosts | SSH | [SSH sessions](../blocks/04-remote/01-ssh-sessions.md) |
| The API of a service | HTTP or HTTPS | [HTTP](../blocks/03-network/01-http.md) |

::: design
- REQ-5.1.1: Kubernetes API (via kubectl or client library)
- REQ-5.1.2: OpenSearch REST API
- REQ-5.1.3: LDAP protocol with StartTLS <!-- repo-only -->
- REQ-5.1.4: SQL databases via drivers
- REQ-5.1.5: SSH protocol for node access
- REQ-5.1.6: HTTP/HTTPS for service APIs
:::

## Web app

::: basics
You use WAVE in a browser. The web app must show live what happens.

::: details
To learn how to use the web app, see [Find your way around](../guide/04-find-your-way-around.md). To learn how it is built, see [Web app](../architecture/08-web-app/index.md).

::: details design
- REQ-5.2.1.1: React 19 application with Vite build system
- REQ-5.2.1.2: Client-side routing with navigation history
- REQ-5.2.1.3: REST API client layer with error handling
- REQ-5.2.1.4: WebSocket client for real-time updates
- REQ-5.2.1.5: Zustand state management stores
- REQ-5.2.1.6: Reusable UI component library
:::

### Look and feedback

::: basics
The web app must have a light and a dark theme. It must ask before it deletes something.

::: details
- To change the theme, see [Find your way around](../guide/04-find-your-way-around.md#use-the-sidebar). For its colors, see [Look and colors](../ui-design/03-design-system/01-look-and-colors.md).
- To learn how WAVE tells you what happened, see [notices in the corner of the screen](../ui-design/04-feedback/01-notices.md).
- For pages that load or are empty, see [Loading and empty states](../ui-design/04-feedback/02-loading-and-empty-states.md).
- For errors, and for the question before WAVE deletes something, see [Errors and confirmations](../ui-design/04-feedback/03-errors-and-confirmations.md).
- To take a step back, see [Undo and redo](../guide/05-workbench/08-undo-and-redo.md).

::: details design
- REQ-5.2.1.7: Modern design system with consistent styling
- REQ-5.2.1.8: Light and dark theme support with system preference detection
- REQ-5.2.1.9: Professional color palette with semantic colors
- REQ-5.2.1.10: Typography system with readable fonts
- REQ-5.2.1.11: Icon library integration
- REQ-5.2.1.12: Smooth animations and micro-interactions

- REQ-5.2.1.19: Toast notifications for user feedback
- REQ-5.2.1.20: Loading skeletons and spinners
- REQ-5.2.1.21: Empty state illustrations and guidance
- REQ-5.2.1.22: Error boundaries with recovery options
- REQ-5.2.1.23: Confirmation dialogs for destructive actions
- REQ-5.2.1.24: Undo/redo support for critical operations
:::

### Speed of the web app

::: basics
The web app must open in less than 2 seconds.

::: details
[Speed and layout](../architecture/08-web-app/02-speed-and-layout.md) tells how the web app reaches these times.

::: details design
- REQ-5.2.1.13: Initial load time < 2 seconds
- REQ-5.2.1.14: Route transitions < 100ms
- REQ-5.2.1.15: Optimistic UI updates for snappy feel
- REQ-5.2.1.16: Client-side caching for frequently accessed data
- REQ-5.2.1.17: Responsive layout (desktop, tablet breakpoints)
- REQ-5.2.1.18: Virtualized lists for large datasets
:::

### Find your way

::: basics
The layout that you choose must stay as long as the browser tab is open.

::: details
For the sidebar, the path at the top of a page and the layout that WAVE remembers, see [Find your way around](../guide/04-find-your-way-around.md).

::: details design
- REQ-5.2.1.25: Breadcrumb navigation
- REQ-5.2.1.26: Global search with fuzzy matching
- REQ-5.2.1.27: Command palette (Cmd+K) for power users
- REQ-5.2.1.28: Recent items and favorites
- REQ-5.2.1.29: Sidebar navigation with collapsible sections
- REQ-5.2.1.50: Layout choices remembered for the browser session (a section, group, folder or panel the user opens, closes, shows, hides or resizes, a view they switch, the columns and entries per page of a table, and the place and size of a floating window come back the same on return to the page and after a page load in the same tab; a new tab starts from the defaults)
:::

### Keyboard and screen readers

::: basics
You must be able to use WAVE with the keyboard alone, or with a screen reader.

::: details
For the keys on the canvas, see [Keyboard and mouse](../guide/05-workbench/07-keyboard-and-mouse.md).

::: details design
- REQ-5.2.1.30: WCAG 2.2 AA compliance
- REQ-5.2.1.31: Full keyboard navigation
- REQ-5.2.1.32: Screen reader compatibility (ARIA labels)
- REQ-5.2.1.33: Focus management and visible focus indicators
- REQ-5.2.1.34: Sufficient color contrast ratios
:::

### Pages of the web app

::: basics
There must be pages for Tests, Suites, Regressions, Functions, runs, artifacts and Settings. A Dashboard must show an overview.

::: details
| Page | Read |
|---|---|
| Tests, Suites and Regressions | [Lists](../guide/10-organize-tests/01-lists.md) |
| Functions | [Function library](../guide/08-functions/05-function-library.md) |
| Runs | [Past runs](../guide/11-results/01-past-runs.md) |
| Artifacts | [Artifacts](../guide/11-results/03-artifacts.md) |
| Settings | [Settings](../guide/14-settings/index.md) |
| Dashboard | [Dashboard](../guide/10-organize-tests/04-dashboard.md) |

::: details design
- REQ-5.2.1.35: Test management screen (list, create, edit, delete, duplicate tests)
- REQ-5.2.1.36: Suite management screen (list, create, edit, organize tests within suites)
- REQ-5.2.1.37: Regression management screen (list, create, edit, version control)
- REQ-5.2.1.38: Function library browser (search, filter, preview, import Functions)
- REQ-5.2.1.39: Plugin discovery screen (browse available plugins, filter by category, view documentation)
- REQ-5.2.1.40: Execution history screen (list executions, filter by status/date, compare runs, re-run)
- REQ-5.2.1.41: Artifact browser (list artifacts, preview content, download)
- REQ-5.2.1.42: Settings and preferences screen (user preferences, system configuration)
- REQ-5.2.1.43: Status Dashboard screen (system overview with entity counts, recent activity feed, running executions list, quick action shortcuts)
:::

### Plugins and controls

::: basics
The Tools Palette must show the plugins of WAVE and its fixed set of controls.

::: details
To find a Block and place it, see [Tools Palette and Quick Insert](../guide/05-workbench/02-tools-palette.md).

::: details design
- REQ-5.2.1.44: Frontend plugin store fetching catalog from backend API
- REQ-5.2.1.46: Centralized icon registry mapping iconName to React components
- REQ-5.2.1.47: Plugin palette renders from API data (no hardcoded lists)

- REQ-5.2.1.48: Control palette renders from hardcoded control definitions (controls are fixed, not extensible)
- REQ-5.2.1.49: Control categories for palette grouping: conditional, loop, flow, timing
:::

::: design
## Command line

- REQ-5.2.2.1: Command-line interface with structured commands
:::

## REST API

::: basics
Another program must be able to work with WAVE through the REST API.

::: details
[REST API](../architecture/07-rest-api/index.md) tells how to send a request and how to read an error.

::: details design
- REQ-5.2.3.1: FastAPI application instance with ASGI server support
- REQ-5.2.3.2: Application configuration management (settings, environment variables)
- REQ-5.2.3.3: CORS middleware for cross-origin requests
- REQ-5.2.3.4: Global error handling middleware with standardized error responses
- REQ-5.2.3.5: Request/response logging middleware for audit trail
- REQ-5.2.3.6: OpenAPI/Swagger documentation auto-generation
:::

### What the API offers

::: basics
A program must be able to manage Tests, start runs, get reports, and make or restore a backup of WAVE.

::: details
These pages tell what each group of requests works with:

| Group | Read |
|---|---|
| Tests, Suites and Regressions | [Tests, Suites and Regressions API](../architecture/07-rest-api/01-tests-suites-and-regressions.md) |
| Functions | [Functions](../guide/08-functions/index.md) |
| Variables and connection profiles | [Variables, profiles and environments API](../architecture/07-rest-api/02-variables-profiles-and-environments.md) |
| Runs | [Runs and live updates API](../architecture/07-rest-api/03-runs-and-live-updates.md) |
| Artifacts and reports | [Files and reports API](../architecture/07-rest-api/04-files-and-reports.md) |
| Health and status | [System and admin API](../architecture/07-rest-api/05-system-and-admin.md) |
| Import and export | [Import and export](../guide/10-organize-tests/05-import-and-export.md) |
| Backup and restore | [Backup and restore](../guide/14-settings/06-backup-and-restore.md) |

::: details design
- REQ-5.2.4.1: Plugin management and discovery endpoints
- REQ-5.2.4.2: Reusable block management endpoints
- REQ-5.2.4.3: Test workflow operations endpoints
- REQ-5.2.4.4: Test suite management endpoints
- REQ-5.2.4.5: Regression suite operations endpoints
- REQ-5.2.4.6: Execution control and monitoring endpoints
- REQ-5.2.4.7: Variable management endpoints
- REQ-5.2.4.8: Connection profiles endpoints
- REQ-5.2.4.9: Import and export operations endpoints
  - REQ-5.2.4.9.1: Every archive WAVE writes of its entities (a batch export of two or more entities, a test exported with its test data files, a backup) carries a details file with the WAVE version, the creation time, what it holds, its secrets handling and, when it holds locked values, the key ID of the key that locked them. A single-file export carries no details file; importing one tries the current key.
  - REQ-5.2.4.9.2: A backup holds what the admin selects, each a choice of its own: tests with their test data files, suites, regressions, Functions, environments, system variables, profiles, the trusted SSH hosts list, the Additional Certificates, run history, reports, artifacts and the config file. Restore applies the selected parts in dependency order; a report or artifact whose run is neither on this WAVE nor restored with it is skipped and named.
  - REQ-5.2.4.9.3: A backup can be password protected: the whole archive is encrypted with AES-256 and opens in WAVE or a zip tool such as 7-Zip with the password, while its file names stay visible. Settings shows the password's strength as it is typed, without ever blocking a password. A scheduled backup's password is stored in the config file, locked with the secret key. Restoring a protected backup asks for its password.
  - REQ-5.2.4.9.4: The config file is backed up and restored only as its own choices; restoring it is off by default. The backed-up config file never holds the secret key. Restoring it applies the preferences it holds (log levels, Workbench defaults, secret masking, SSH and certificate settings, the MCP login and the backup schedule) and keeps this WAVE's paths, addresses, ports, MCP on/off state, proxy and secret key.
  - REQ-5.2.4.9.5: A restored item comes back as itself: it keeps its ID, name, description, tags, version and version history, and a Function keeps every version, so every link between restored items holds. An item this WAVE already has, by ID or by name, is a conflict, and the admin makes one choice for all conflicts: skip keeps the item here, overwrite gives the item here the backup's content, rename brings the backup's item in beside it, under a new name when its own is taken. Every restored item points at what its target became.
  - REQ-5.2.4.9.6: A restore never stops at an item it cannot restore: the item is left out and named with the reason, and everything else is restored. Before anything is written, the preview names every conflict and every item that cannot be restored, with the reason, for the parts and the conflict choice the admin picked; the result names every skipped item and every item that could not be restored.
- REQ-5.2.4.10: Resource discovery and metadata endpoints
- REQ-5.2.4.11: System health and status endpoints
- REQ-5.2.4.12: Configuration and artifacts endpoints
- REQ-5.2.4.13: Reporting endpoints
:::

## Live updates

::: basics
WAVE must send each change to the browser as it happens. It does so over a WebSocket, a connection that stays open.

::: details
[Runs and live updates API](../architecture/07-rest-api/03-runs-and-live-updates.md) tells how a program gets these updates. To pause a run or go on step by step in WAVE, see [Debug a Test](../guide/09-run-and-debug/05-debug-a-test.md).

::: details design
- REQ-5.2.5.1: Real-time updates via WebSocket protocol
- REQ-5.2.5.2: Debug execution control endpoints
- REQ-5.2.5.3: Advanced API features (batch, clone, history, dependencies)
:::

## Admin API

::: basics
In admin mode, one request must be able to clear the data of WAVE, or to add, change or delete many items.

::: details
[System and admin API](../architecture/07-rest-api/05-system-and-admin.md) tells how to turn admin mode on and off, and what each request does.

::: details design
- REQ-5.2.6.1: Admin mode toggle (startup flag to allow, API endpoint to activate/deactivate)
- REQ-5.2.6.2: Admin mode status endpoint (enabled state, activation time, reason)
- REQ-5.2.6.3: State reset endpoint (clear all entities and executions)
- REQ-5.2.6.4: Bulk entity operations (add/modify/replace/delete with atomicity, cache invalidation, audit logging)
  - REQ-5.2.6.4.1: Bulk execution operations (identifier, entity type, source reference, status, progress, timestamps)
  - REQ-5.2.6.4.2: Bulk test operations (identifier, name, version, description, tags, block references)
  - REQ-5.2.6.4.3: Bulk suite operations (identifier, name, version, test references)
  - REQ-5.2.6.4.4: Bulk regression operations (identifier, name, version, suite references, scheduling)
  - REQ-5.2.6.4.5: Bulk environment operations
  - REQ-5.2.6.4.6: Bulk profile operations
  - REQ-5.2.6.4.7: Bulk block operations
  - REQ-5.2.6.4.8: Bulk artifact operations
  - REQ-5.2.6.4.9: Bulk report operations
  - REQ-5.2.6.4.10: Bulk configuration operations
  - REQ-5.2.6.4.12: Bulk plugin operations (custom plugins)
:::

## AI assistants

::: basics
An AI assistant must be able to build and run Tests in WAVE. It connects to the MCP server, which is off until you turn it on. You can watch its work and take over.

::: details
These pages tell what the requirements mean for you:

| You want to | Read |
|---|---|
| Turn the MCP server on, set its port and its password, and see who is connected | [AI assistants](../guide/13-ai-assistants/index.md) |
| Know what an assistant can look up, change, run and report, and how it handles a secret | [What an assistant can do](../guide/13-ai-assistants/01-what-an-assistant-can-do.md) |
| Read or write a Test as a recipe | [Recipes](../guide/13-ai-assistants/02-recipes.md) |
| Take over from an assistant, or let it take over | [Work in the same Test](../guide/13-ai-assistants/03-work-in-the-same-test.md) |
| Watch an assistant build or change a Test | [Watch an assistant build](../guide/13-ai-assistants/04-watch-it-build.md) |

::: details design
- REQ-5.2.7.1: Embedded MCP server, off by default, enabled from Settings > MCP Server persistently or until-restart, with configurable port, bind scope (local-only or network), and optional HTTP Basic authentication (username plus sealed, write-only password, with a strength score shown while a new password is typed that never blocks saving); every change on the page, enablement included, is staged and written on Save, and a Save that restarts a running endpoint or widens the bind scope to the network is confirmed first; the settings live in the config file
- REQ-5.2.7.2: Assistant acts as an ordinary client (same services, validation, and masking as the web UI; no privileged path; executions attributed to the assistant client)
- REQ-5.2.7.3: Recipe-based test authoring (structural control flow, catalog-driven block settings, inline local functions, published Function references by name and version; no geometry or wiring authored)
- REQ-5.2.7.4: Recipe compilation to canvas tests with generated wiring and deterministic automatic layout, stability-preserving on amendments
- REQ-5.2.7.5: Two-stage validation relayed in recipe terms (step, problem, proposed fix or stated blocker); invalid recipes are never persisted
- REQ-5.2.7.6: Recipe round-trip (any test retrievable as a recipe, with an explicit signal for inexpressible hand-built constructs)
- REQ-5.2.7.7: Self-serve recipe format guide and worked examples served over MCP
- REQ-5.2.7.8: Discover tools (block catalog, Function library contract cards with deep inspect, tests, suites, regressions, environments, profiles, system and global variables, executions)
- REQ-5.2.7.9: Author tools (tests via recipe, suites, regressions, profiles, system and global variables)
- REQ-5.2.7.10: Run tools (start and monitor test, suite, and regression executions)
- REQ-5.2.7.11: Report tools (structured failure report with outcome, failed blocks and errors, warning-and-above log excerpts, pending manual action items; generated report retrieval)
- REQ-5.2.7.12: Secret write modes per secret (provided value, server-side file reference, or declare-empty with manual action items in the authoring summary)
- REQ-5.2.7.13: Secret read policy mirrors system masking settings; reveal requires explicit per-retrieval user consent; the MCP never widens reveal policy
- REQ-5.2.7.14: MCP status visibility in System Config (running state, port, connected clients, recent activity) with per-session detail (client identity, address, connection and activity times) and administrative session termination
- REQ-5.2.7.15: Single-active-session workbench ownership (one lock holder mutates; all other viewers mirror live, read-only, with holder badge and take-over control; an assistant's run opens in every viewer with the whole test in view)
- REQ-5.2.7.16: Take-over semantics (continues the visible draft; discard is always explicit; take-over of uncommitted changes requires explicit consent; human take-over pauses the assistant resumably)
- REQ-5.2.7.17: Watch-mode authoring (assistant builds through the live session step by step, creating and saving the test immediately; releases the session on completion or when human input is needed; each viewer's view frames the finished test as a build or a watched change starts and holds still while it fills in or changes, or, for a test too big to show whole, starts on its top and moves only to bring an off-screen block into view)
- REQ-5.2.7.18: Watched change of a saved test (offered to the person as a choice beside the fast change, as with creating; the assistant changes the test through the live session, so it plays live in every tab that has the session; making room comes first, as one step the person can follow: every block that moves glides to its new place, all at once, in about a third of a second, or moves without the glide with reduced motion set, and removed blocks go; only then does each added and each changed block take its turn in flow order at the build's pace, the added blocks appearing in the space made; the test is saved once and the session is handed back to the tab that gave way; a person holding unsaved work refuses it and nothing is written)
:::
