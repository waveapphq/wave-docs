# Web app

::: basics
The web app is the part of WAVE that you see in the browser. You build Tests in it, watch them run and read their results. The app is one web page that changes its content as you move around.

::: details
The web app is a single-page application. The browser loads it once, and the app then changes its own content as you move from page to page. It gets its data from the server through the [REST client and a WebSocket connection](01-server-connection.md).

The app is built for pages that hold much data and for runs that change while you watch.

::: design
**REQ-5.2.1.1** React 19 application with Vite build system

The frontend application architecture provides the foundational structure for WAVE's web-based user interface, built as a modern single-page application optimized for the complex, data-dense workflows that test engineers interact with daily. The architecture emphasizes performance, maintainability, and seamless integration with the WAVE design system while supporting the real-time capabilities required for execution monitoring and debugging.
:::

## Pages and addresses

::: basics
Each important page has an address of its own. Save it as a bookmark or send it to a colleague. The back button of the browser undoes your last step, such as a filter or a new page. The app asks before unsaved changes are lost.

::: details
The addresses follow the parts of the app. The first level is a main area, such as the Tests, the Suites, the Regressions or the runs. The next level is one page in that area: a detail page, an editor or the results of a run.

- **Links**: The address bar always shows where you are in the app. An address opens its page directly, and you do not go through a start page first. It brings back what the page showed, also after a reload.
- **A new tab**: A control that only opens another page is a link. A click with `Ctrl` or `Cmd`, or a middle click, opens the page in a new tab. A control that also does something else is a button, such as the name of a Test in the list of Tests.
- **Moves by the app**: The app can change the page itself, for example after you save a form or create an item. These moves are in the browser history too.
- **A page that does not load**: When the code of a page fails to load, for example because of the network, you can try again. You do not have to start the whole app again.

A change of page has a [goal for its speed](02-speed-and-layout.md#move-between-pages). [Find your way around](../../guide/04-find-your-way-around.md) tells how you move in the app.

::: design
**REQ-5.2.1.2** Client-side routing with navigation history

The routing architecture provides seamless navigation throughout the WAVE application, enabling users to move between different views and features without full page reloads while maintaining full browser history integration. The routing system serves as the backbone of the single-page application experience, coordinating view rendering, state preservation, and deep linking capabilities that test engineers rely on for efficient workflow navigation.

**Client-Side Navigation Model**: The application implements client-side routing where navigation between views occurs entirely within the browser without requiring server round-trips for each page change. When users click navigation links or interact with elements that trigger route changes, the routing system intercepts these interactions and updates the view by rendering the appropriate component tree for the new route. This approach eliminates the latency and visual disruption of traditional page loads, providing instantaneous feedback that meets the performance target of route transitions completing in under 100 milliseconds. The browser's address bar updates to reflect the current route, enabling users to see their location within the application at all times.

**Route Hierarchy and Structure**: Routes are organized in a hierarchical structure that mirrors the application's information architecture. Top-level routes correspond to major application sections such as test management, suite organization, regression runs, and execution monitoring. Child routes represent specific views within these sections, including detail pages for individual entities, editing interfaces, and execution result views. This hierarchy enables intuitive URL structures that users can understand and manipulate directly, supporting workflows where engineers share links to specific tests, execution results, or configuration screens with colleagues.

**Deep Linking Support**: Every significant view within the application is addressable through a unique URL, enabling deep linking that supports collaboration and workflow efficiency. Users can bookmark specific pages to return to frequently accessed resources directly. Links shared through communication tools open directly to the intended view rather than requiring navigation from a landing page. The routing system parses URL parameters and path segments to restore the complete view state, including selected entities, active tabs, applied filters, and pagination positions where applicable.
:::

### Back and forward

::: details
One action is one step in the browser history. Back undoes that step on the screen, and forward takes it again. The keyboard shortcuts of the browser do the same.

| Action | Steps |
|---|---|
| You open another page. | One |
| You search. | One, when the search takes effect after you stop typing |
| You pick a filter, another page of a table or another page size. | One for each |
| You open or leave a Function in the Workbench. | One, however many levels it passes |
| WAVE fills in or changes an address by itself. | None |

::: design
**REQ-5.2.1.2**

**Navigation History Integration**: The routing system integrates fully with the browser's native history API, ensuring that standard navigation patterns work as users expect. Every change on screen that changes the address is one step, and the browser's back button undoes exactly that step: it goes back one page, one filter, one table page or one Function, and never just leaves the page (REQ-5.2.1.5 View State in the Page Address). The forward button takes the step again. Users can navigate through their session history using standard keyboard shortcuts, and the history stack accurately reflects the sequence of views visited during the session. This integration extends to programmatic navigation triggered by application logic, such as redirecting after a successful form submission or navigating to a newly created resource.
:::

### Leave a page with unsaved changes

::: details
The app asks you first in these cases, also when you leave with the back button:

- You leave a page of ['Settings'](../../guide/14-settings/index.md#leave-a-page-with-unsaved-changes) with changes that you did not save.
- You leave the page of a [Suite](../../guide/10-organize-tests/02-suites.md#add-order-and-remove-tests) or a Regression with a list that you did not save.
- You open another Test or Function in the Workbench, in place of the open one with its unsaved changes.
- You close or reload the browser tab while the open Test has unsaved changes.

When you only go from the Workbench to another page, the app does not ask. The canvas keeps your work.

::: design
**REQ-5.2.1.2**

**Navigation Guards and Transitions**: The routing system supports navigation guards that can intercept route transitions to enforce business rules or prevent data loss. When users attempt to navigate away from a view with unsaved changes, by Back, a link or the menu, a confirmation asks first, so no change is lost by accident. The Settings pages that hold changes until Save and the Suite and Regression pages with an unsaved list ask with one shared window (REQ-5.2.1.36 Leaving With an Unsaved List). The Workbench asks when another Test or Function would replace the open one, and asks nothing when the user only opens another page, because the canvas keeps its work. Authentication guards redirect unauthenticated users to appropriate entry points while preserving their intended destination for post-authentication redirect. Route transitions apply subtle visual feedback consistent with the design system's animation specifications, providing continuity without introducing perceptible delay.
:::

### What an address holds

::: details
The address of the [Workbench](../../guide/05-workbench/index.md) holds the open Test and the Function that you are in. Each table keeps its search, its filters, its page and its page size in the address. It does not keep the sort order there. A table in a window keeps nothing in the address.

| Part of the address | What it holds |
|---|---|
| `search` | The text of the search |
| `status`, `tags`, `type`, `user`, `date` | The filters that the table has |
| `suiteIds` | The filter for Suites in the list of Tests |
| `page`, `pageSize` | The page, and the number of entries on it |

An address with no `status` shows the default filter of the table. For example, a table of a run hides the rows that are 'Excluded'. When you clear its status filter, the address has `status=all`.

The page 'Certificates' has two tables. There, the names start with `builtin-` for 'Built-in Authorities' and with `additional-` for 'Additional Certificates'.

An address that matches no page shows the page 'Page Not Found', which leads you back into the app. A mistyped address under 'Settings' does the same. `/settings` and the address of a group of its pages, such as `/settings/network`, open their first page.

::: design
**REQ-5.2.1.2**

**Error Handling and Fallbacks**: The routing system handles navigation errors gracefully, displaying appropriate feedback when users attempt to access non-existent routes or resources they lack permission to view. A catch-all route shows the Page Not Found page for every unmatched URL, a mistyped Settings address included, guiding users back to valid application areas. When route components fail to load due to network issues or other errors, the error boundary system provides recovery options without requiring a full application restart.

**REQ-5.2.1.5** View State in the Page Address

The address of a page says what the page shows, so a reload, a bookmark and a shared link open the same view, and the browser's Back and Forward move through what the user did.

**Links**: Every control that only opens another page is a link and keeps the look it has. A plain click opens the page; a click with Ctrl or Cmd, or a middle click, opens it in a new tab; the browser offers its own link menu. A control that also does something else stays a button, such as a Test's name on the Tests list, which can first ask about unsaved work.

**One Action, One Step**: One action of the user is one step in the browser history, however many parts of the address it changes. Back undoes that step on screen, not only in the address bar.

| Change | Step |
|--------|------|
| A finished search | One step, once the search takes effect after typing stops, not one per letter |
| A filter choice, a page, a page size | One step each; Back after the first page size change shows the earlier size again |
| Entering or leaving a Function in the Workbench | One step, however many levels it passes |
| An address WAVE fills in or changes by itself | No step; the current entry is replaced |

**Tables** (LIST-31): Every table outside a dialog keeps its search, its filters, its page and its page size in the address. No table keeps its sort there. A table inside a dialog keeps nothing in the address, because a dialog has no address. The rule covers the lists, the Artifacts list, the Settings tables, and the tables on the Suite, Regression, Suite run and Regression run pages.

| Part of the address | Holds |
|---------------------|-------|
| `search` | The search text |
| `status`, `tags`, `type`, `user`, `date` | The filters of the table, each where the table has it |
| `suiteIds` | The Suites filter of the Tests list |
| `page`, `pageSize` | The page and the entries per page |

- **Default filter**: No `status` in the address means the table's own default. A run table hides Excluded rows by default, so clearing its Status filter writes `status=all`.
- **Two tables on one page**: The Certificates page prefixes the names, `builtin-` for Built-in Authorities and `additional-` for Additional Certificates, so neither table changes the other.
- **Other parts stay**: A table change leaves the rest of the address as it is, such as the Regression a Suite page was opened from.

**Mistyped Settings Address**: An address under Settings that names no page shows the Page Not Found page with the address in its box, and never another Settings page under a wrong address. Its title uses the heading color `--color-text-primary`. `/settings` and the address of a group of pages, such as `/settings/network` and `/settings/network/proxy`, open the first page they hold; an unknown page under a group is mistyped.

**The Workbench**: Its address holds the open Test and the Function the user is inside (REQ-5.2.1.5 Workbench Address in 15.4.0).
:::

## The tools behind the app

::: basics
The app is written in TypeScript, a form of JavaScript that finds many mistakes before the code runs. It uses React to draw the pages and Vite to build the files that the browser loads.

::: details
| Tool | What it does in WAVE |
|---|---|
| React 19 | Draws the pages from components. It keeps the app quick to use while much data changes. |
| TypeScript | Checks the types of all code before it runs. The types also document what each component and each data structure holds. |
| Vite | Serves the source files during development and builds the files for production. |
| Zustand | Holds the data that several parts of the app share. |

::: design
**REQ-5.2.1.1**

**Technology Foundation**: The application is built on React 19, selected for its concurrent rendering capabilities that enable smooth interactions even during intensive state updates, its mature ecosystem providing battle-tested solutions for common challenges, and its component model that aligns naturally with the design system's component patterns. TypeScript provides compile-time type safety throughout the codebase, enabling early error detection, enhanced IDE support with intelligent autocomplete and refactoring tools, and self-documenting code through explicit type definitions that serve as living documentation for component contracts and data structures.
:::

## Layers of the code

::: basics
The code has four layers. One draws the page, one holds the logic, one holds the shared data and one talks to the server.

::: details
| Layer | What it does |
|---|---|
| Presentation | Draws the page and takes the clicks and keys. Its components hold no state of their own where that is possible. |
| Container | Holds the logic, and connects the presentation layer to the shared data and the server. |
| State | Holds the shared data in stores, and changes it in a set way. |
| Service | Talks to the API, gets the data, and turns errors into one form. |

The files are sorted by feature, not by technical type. The folder of a feature holds its own components, state and helper functions. The shared components have one place that every feature can use. The global stores, the clients for the server and the shared helper functions have modules of their own at the top level.

::: design
**REQ-5.2.1.1**

**Application Layer Architecture**: The frontend follows a component-driven architecture with clear separation of concerns across four distinct layers. The presentation layer handles UI rendering and user interaction through components that are stateless where possible and comply with the design system specifications. The container layer manages business logic and data orchestration, connecting presentation components to state stores and service clients. The state layer provides centralized application state management with predictable update patterns through well-defined stores. The service layer abstracts API communication and data fetching from the UI, handling error transformation and request lifecycle management.

**Project Organization**: The codebase follows a feature-first organization pattern where related components, hooks, and utilities are co-located within feature modules rather than separated by technical type. Each feature module contains its own components, local state management, and utility functions, enabling developers to understand and modify features without navigating across multiple directory hierarchies. Shared components from the design system reside in a dedicated location accessible to all features, ensuring consistency while avoiding duplication. Global state stores, service clients, and cross-cutting utilities occupy their own modules at the application root level.
:::

## Shared data

::: basics
The app keeps its shared data in stores. A store holds the data of one topic, such as the current run. When that data changes, the page changes too.

::: details
Each topic has a store of its own. No store holds everything:

| Store | What it holds |
|---|---|
| Run | The status of a run while it goes on. |
| Canvas | The places of the Blocks, what is selected, and the undo history. |
| Workbench | The lines of the Console, the WebSocket connection and the session of the browser tab. It also holds the Recent and Most Used lists, the uploads of test data, and the notice for a Test that was deleted while open. |
| Functions | The Function library. |
| App | The sidebar, the time zone, the window size and the layout choices of the browser session. It also holds the blocked state of a page that did not load, the settings for masking and SSH hosts, and the place in Settings. |

The stores follow these rules:

- **Parts of a store**: A component asks only for the part of a store that it needs. A change of another part does not draw it again. This keeps full pages, such as the Workbench, quick.
- **Between stores**: A store can listen to the changes of another store. Apart from that, the stores stay separate.
- **Results**: A store keeps lists that it filtered and totals that it counted. It counts them again only when their data changes.
- **Live data**: Messages from the WebSocket connection go into the stores as they arrive. After a [lost connection](01-server-connection.md#when-the-connection-breaks), they bring their data up to date.
- **Requests**: While a store gets data from the REST API, it says that it loads. When the request fails, it holds the error.
- **After a restart of the browser**: The most important data stays in the browser. When the browser cannot store it, the app goes on without it.
- **Tests**: You can test a store alone, without drawing a page.

A theme provider holds light and dark mode, not a store. The mode follows your choice or your system. The app sets it before it draws the first page, so no wrong color shows for a moment.

::: design
**REQ-5.2.1.5** Zustand state management stores

The state management architecture provides centralized, predictable application state across all frontend features, enabling components to access and update shared data through selective subscriptions that minimize re-renders. The architecture supports workflow building, execution monitoring, and real-time updates that test engineers depend on daily.

**State Management Philosophy**: Zustand serves as the state management solution, selected for its minimal boilerplate, TypeScript-first design, and hooks-based API that integrates naturally with React. State updates occur through simple function calls with Zustand handling immutability internally, reducing developer overhead while maintaining centralized state predictability.

**Store Organization**: Application state is organized into domain-specific stores rather than a single monolithic store. The authentication store manages session state and login status. The execution store tracks real-time status during test runs. The workflow store maintains canvas state including node positions, selections, and undo history. Workbench stores hold the console log entries, the WebSocket connection, the session a tab holds, the palette's Recent and Most Used lists, test data uploads in progress, and the notice for a test deleted while open. The functions store holds the Function library. Application stores hold the sidebar state, the time zone, the viewport size, layout choices for the browser session, the blocked state of a page whose load failed, the secret masking settings, the SSH host policy, and the Settings navigation state. Light and dark mode, with system preference detection, is held by a theme provider rather than a store.

**Cross-Store Communication**: Stores coordinate through subscription-based patterns without tight coupling. Execution state changes trigger automatic notifications. Authentication logout clears sensitive cached data across stores. Explicit subscriptions ensure state flow remains traceable.

**Persistence and Hydration**: Critical state persists across browser sessions via local storage. Theme preference restores synchronously before first render to prevent flash. The persistence layer handles serialization and graceful degradation when storage is unavailable.

**Real-Time Integration**: WebSocket message handlers dispatch updates to appropriate stores, updating execution progress and status indicators as events arrive. Stores maintain connection awareness and reconcile state when connectivity resumes.

**API Client Integration**: Stores coordinate with the REST API client for data fetching and backend synchronization. Fetch operations translate network concerns into loading indicators and error states.

**Selective Subscriptions**: Components subscribe via selector functions extracting only required state slices, preventing re-renders from unrelated changes. This granular model maintains responsive interaction in data-dense views like the workflow builder.

**Computed State**: Stores expose memoized derived values including filtered lists and aggregated statistics, avoiding redundant calculations while invalidating on underlying state changes.

**Testing**: Stores instantiate outside React for isolated unit testing without component rendering.
:::

## Components

::: basics
Buttons, fields, tables and windows come from one shared set. So a button looks and works the same on every page. All of them work with the keyboard and with a screen reader.

::: details
The components belong to the app itself. They do not come from an outside package, so each part of them can change. Ready-made primitives give them their behavior and their accessibility. The [design system](../../ui-design/03-design-system/01-look-and-colors.md) gives them their look, and [Components](../../ui-design/03-design-system/03-components.md) describes each one.

There are three tiers:

| Tier | What it is | Examples |
|---|---|---|
| Primitive | One small part with one job | Button, input, badge, icon |
| Composite | A few primitives that often go together | A field with its label and error message, a search field with a clear button, a menu of actions |
| Feature | A whole part of a page | A table that you can sort and page through, a window with a form, a stack of notices |

The components take their colors, spaces and fonts only from design tokens. A token is a named value that says what it is for. So a change of a token reaches every component, and light and dark mode need no code in a component.

Components have these variants and states:

| Component | Variants and states |
|---|---|
| Button | Primary, secondary, ghost or danger, in small, medium or large |
| Input | Default, hover, focus, error or disabled |
| Card | Default, interactive or selected |

- **Disabled fields**: A disabled text or search field has a gray background and is half faded. The pointer shows that you cannot use it, and the border does not change under the pointer. In a row that is already faded, the field looks like the row.
- **Keyboard and screen reader**: You can use every control with the keyboard, and a visible mark shows where you are. The app also tells changes to a screen reader.
- **Content**: Windows and tables take their content as parts, not as plain text. A window has a header, a body and a footer. A table has a header, a body and rows, and a cell can hold any content.
- **Forms**: Every kind of field takes its value, reports a change and shows an error in the same way. The spaces and the places of the labels are the same in every form.
- **Loading, errors and no data**: While data loads, placeholders of the same size and shape stand where the data will be. An error says what you can do, and offers another try where that helps. An empty page says what to do next.
- **Motion**: Dropdowns open with an animation. Windows appear at once, and only the page behind a window that blocks it darkens with a fade. When your system asks for less motion, every change happens at once.

::: design
**REQ-5.2.1.6** Reusable UI component library

The component library provides a comprehensive set of reusable, accessible UI building blocks that implement the WAVE design system specifications, ensuring visual and behavioral consistency across all application features while enabling rapid development of new interfaces.

**Architectural Approach**: The component library follows a headless-first architecture where behavioral logic and accessibility are provided by proven primitives, with styling applied through the design system's token-based approach. This separation enables components to maintain consistent behavior and accessibility compliance while allowing complete visual customization through design tokens. Components are owned by the application rather than consumed from an external package, providing full control over implementation details, bundle size, and the ability to customize without fighting framework constraints.

**Component Hierarchy**: Components are organized into three tiers based on their complexity and composition patterns. Primitive components form the foundation layer, providing atomic building blocks such as buttons, inputs, badges, and icons that implement single, well-defined responsibilities. Composite components combine primitives into commonly used patterns such as form fields with labels and validation feedback, search inputs with clear actions, and action menus with keyboard navigation. Feature components assemble primitives and composites into complete UI sections such as data tables with sorting and pagination, modal dialogs with form content, and notification stacks with auto-dismiss behavior.

**Design Token Integration**: All components consume design tokens exclusively for visual styling, never hardcoding colors, spacing, typography, or other visual properties. This integration enables automatic theme switching between light and dark modes without component-level logic, ensures visual consistency with the design system specifications, and provides a single point of control for design updates that propagate throughout the application. Components reference semantic tokens that describe purpose rather than appearance, allowing the design system to evolve without requiring component changes.

**REQ-5.2.1.1**

**Design System Integration**: The application integrates tightly with the [WAVE design system](../../ui-design/03-design-system/01-look-and-colors.md), consuming design tokens through CSS custom properties that automatically adapt to theme changes. Color tokens reference theme-aware values that switch between light and dark palettes based on user preference or system settings. Typography tokens apply the defined font families, size scale, and weight specifications consistently across all text rendering. Spacing tokens enforce the defined scale throughout layouts and component internal spacing. Component patterns from the design system provide standardized variants, states, and interaction behaviors that ensure visual and behavioral consistency across the application.

**REQ-5.2.1.6**

**Accessibility Foundation**: Every component is built on accessible primitives that handle complex accessibility requirements including keyboard navigation patterns, focus management, screen reader announcements, and ARIA attribute management. Focus indicators follow the design system specifications for visibility, and all interactive elements support keyboard operation following platform conventions.

**Component Variants and States**: Components expose variant and state APIs that correspond directly to the design system's component specifications. Button variants include primary, secondary, ghost, and danger with size options of small, medium, and large. Input states cover default, hover, focus, error, and disabled with consistent visual treatment: a disabled text input or search input looks disabled on every screen, with the muted background, half opacity, the not-allowed cursor and no hover border, except inside a row that is already faded as a whole, where it looks as the row does ([Components](../../ui-design/03-design-system/03-components.md)). Card variants support default, interactive, and selected states. This alignment between design specification and component API ensures that designers and developers share a common vocabulary and that implemented components match design expectations exactly.

**Composition Patterns**: Components follow composition-over-configuration principles, exposing slots and children for flexible content while providing sensible defaults for common cases. Modal components accept header, body, and footer sections as discrete elements rather than string properties, enabling rich content without API complexity. Table components compose from header, body, and row primitives, allowing custom cell rendering and row behaviors. This approach keeps components focused on layout and behavior while delegating content decisions to consuming code.

**Form Integration**: Form-related components integrate with form state management patterns, supporting controlled and uncontrolled modes, validation feedback display, and error message association. Input components expose consistent APIs for value binding, change handling, and validation state regardless of input type. Form layout components enforce consistent spacing and label positioning across all form instances.

**Loading and Error States**: Components that represent data or async operations provide built-in support for loading skeletons, error states, and empty states. Loading skeletons match the component's dimensions and visual structure, providing perceived performance during data fetching. Error states display actionable feedback with retry mechanisms where applicable. Empty states guide users toward productive actions rather than displaying blank content.

**Animation and Transitions**: Components implement the design system's animation specifications for state changes, entrance and exit transitions, and interactive feedback. Hover and focus transitions apply the specified duration and easing. Dropdowns animate according to their defined pattern. Windows appear at once; only the page behind a window that blocks it darkens with a fade. All animations respect the user's reduced-motion preference, falling back to instant state changes when motion is disabled.
:::

## Load code when it is needed

::: basics
The app loads its code in parts, so it starts sooner. [Speed and layout](02-speed-and-layout.md#what-loads-when) tells which part loads when.

::: details
The app loads its code in parts, so it starts sooner. [Speed and layout](02-speed-and-layout.md#what-loads-when) lists each part and when the browser loads it.

::: design
**REQ-5.2.1.1**

**Performance Architecture**: The architecture incorporates performance optimizations at multiple levels to meet the requirement of responsive interaction even with large datasets and complex workflows. Automatic code splitting ensures the initial bundle contains only the code necessary for the landing experience, with additional code loaded on-demand as users navigate to different features. Component lazy loading defers the loading of non-critical features until they are needed, reducing initial load time. Build-time static analysis identifies optimization opportunities including unused exports, redundant dependencies, and suboptimal import patterns.

**REQ-5.2.1.2**

**Route-Based Code Organization**: The routing structure aligns with the code splitting strategy defined in the application architecture, with route boundaries serving as natural split points for lazy-loaded code bundles. When users navigate to a route for the first time, the associated component bundle loads on demand, keeping the initial application bundle focused on immediately necessary code.
:::

## Develop and build the app

::: basics
When you change the code of the app, the open page shows the change in less than a second, and you keep your place. For production, Vite builds the files that the browser loads.

::: details
During development, Vite serves the source files directly to the browser and makes no bundle first:

- The development server starts almost at once, however large the app is.
- A change replaces only the changed components, in less than a second. The state of the page stays.
- An error of the code or the build shows over the page, with its stack trace and its place in the source.
- Source maps let you debug the source code in the browser. The type check is separate from the server, so it does not slow it down.
- Your code editor shows a type error while you write the code.
- Path aliases replace long relative import paths.

For production, Vite builds small files that [load in parts](02-speed-and-layout.md#what-loads-when) and that [the browser can keep](02-speed-and-layout.md#what-the-browser-keeps).

::: design
**REQ-5.2.1.1**

**Build System Architecture**: Vite serves as the build system, chosen for its exceptional development experience and optimized production output. During development, Vite leverages native ES modules to serve source files directly to the browser, eliminating the bundling step entirely and enabling near-instant server startup regardless of application size. Hot module replacement operates at the component level, preserving application state while updating only the modified components, providing sub-second feedback during development iterations. Source maps are generated automatically for full debugging support, and type checking runs in parallel to avoid blocking the development workflow. For production builds, Vite produces tree-shaken bundles with dead code elimination, automatically splits code along route boundaries and dynamic import points, applies minification and compression to all assets, and generates content-hashed filenames for optimal browser caching with cache invalidation on updates.

**Development Workflow**: The development experience prioritizes rapid iteration and immediate feedback. Fast refresh preserves component state across edits, allowing developers to see the effect of changes without losing their place in the application flow. An error overlay displays runtime errors and build failures directly in the browser with full stack traces and source locations, eliminating context switches to terminal output. TypeScript integration provides instant type feedback in the IDE, catching errors as code is written rather than at build time. Path aliases eliminate complex relative import paths, making code more readable and refactoring-friendly.
:::
