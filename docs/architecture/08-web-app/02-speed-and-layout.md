# Speed and layout

::: basics
The web app has two goals for its speed: to open in less than two seconds, and to change pages in less than 100 milliseconds. It runs in the browsers of desktop computers and laptops.

::: details
This page tells how fast the web app has to be and how its layout follows the width of the window:

| Goal | Limit |
|---|---|
| From the first request until you can use the app | Less than 2 seconds |
| From your click or key until the next page shows and you can use it | Less than 100 milliseconds |

WAVE runs in desktop browsers only, on workstations and laptops.

::: design
**REQ-5.2.1.17** Responsive layout with desktop and tablet breakpoints

WAVE runs in desktop browsers only. Responsive layout enables the application to adapt its presentation across desktop viewport sizes, ensuring usability on workstations and laptops.
:::

## The first load

::: basics
The frame of the app shows first, with its menu. The content follows as it arrives. So you soon see where you are, even before all data is there.

::: details
The two seconds cover the network, the reading of the code and the first drawing of the page. Each phase has a limit of its own:

::: design
**REQ-5.2.1.13** Initial load time under two seconds

Initial load time represents the duration from navigation initiation until the application becomes interactive and responsive to user input. The two-second budget encompasses network transfer, parsing, and rendering phases. Achieving this target requires deliberate architectural decisions about bundle composition, asset delivery, and rendering priorities that minimize time-to-interactive while maintaining application functionality.

**Performance Budget Allocation**: The two-second budget distributes across distinct loading phases, each with explicit time constraints that together ensure the overall target is met.

::: details design
| Phase | Budget | Description |
|-------|--------|-------------|
| DNS + Connection | 100ms | DNS resolution, TCP handshake, TLS negotiation |
| Initial HTML | 200ms | Document request and response delivery |
| Critical JavaScript | 400ms | Minimal JS for initial interactivity |
| First Contentful Paint | 800ms | Total time to meaningful visual content |
| Time to Interactive | 1800ms | Full interactivity with 200ms buffer |

::: details
The app draws the frame first: the menu, the layout and the signs that something loads. Then the structure of the page and its data follow:

::: design
**Critical Rendering Path**: The initial paint prioritizes the application shell, providing immediate visual feedback while deferred content loads asynchronously. The shell includes navigation structure, loading indicators, and layout scaffolding that orient users within the application before data-dependent content appears.

::: details design
| Priority | Content | Rendering Approach |
|----------|---------|-------------------|
| Highest | Application shell | Synchronous render |
| Medium | Page structure | Skeleton placeholders during data fetch |
| Lower | Data-dependent content | Progressive loading with loading states |
| Lowest | Non-essential features | Lazy loaded on interaction or idle |
:::

## What loads when

::: basics
The code of the app comes in parts. The browser gets the parts that you need now, and the others when you go to them.

::: details
The app is not one large file. The build splits its code into chunks, at each page and at each import that loads later. Each kind of chunk loads at its own time:

| Chunk | When it loads | What it holds |
|---|---|---|
| Frame | At once | The menu and the layout |
| Page | When you open the page | The components and the logic of that page |
| Feature | When you use the feature | Large features, such as the Workbench and the code editor |
| Libraries | Once, then the browser can keep them | Code from others that seldom changes |
| Shared | With the pages that need it | Code that several pages use |

The build also leaves out code that nothing uses, and it makes the files smaller:

::: design
**REQ-5.2.1.13**

**Bundle Architecture**: The application bundle splits into discrete chunks loaded on demand rather than a monolithic bundle loaded upfront. This chunking strategy ensures users download only the code necessary for their immediate context, deferring additional functionality until needed.

| Chunk Category | Loading Strategy | Contents |
|----------------|------------------|----------|
| Critical shell | Immediate | Navigation, layout frame, authentication state |
| Route chunks | Route-based lazy | Page-specific components and logic |
| Feature chunks | Interaction-triggered | Heavy features like workflow builder, code editor |
| Vendor chunks | Cached aggressively | Third-party libraries with stable versions |
| Shared chunks | Extracted automatically | Common code used by multiple routes |

**Asset Optimization Standards**: JavaScript and CSS undergo build-time optimization to minimize transfer size.

::: details design
| Asset Type | Optimization |
|------------|--------------|
| JavaScript | Minification, tree-shaking |
| CSS | Purging unused styles, minification |
:::

## What the browser keeps

::: basics
The browser can keep the files of the app, so your next visit is faster. After an update, it gets the new files.

::: details
The build puts a hash, a mark of the content, into the name of each file of the code. A file with the same name has not changed, so the browser can keep it for your next visit. A changed file gets a new name, so you get the new code after an update.

::: design
**REQ-5.2.1.13**

**Caching Architecture**: Browser caching reduces load times for returning visitors by storing static assets locally. Cache headers and file naming strategies ensure efficient cache utilization while enabling updates when needed.

| Resource Type | Cache Strategy | Cache Duration |
|---------------|----------------|----------------|
| HTML documents | No cache / revalidate | Always fresh |
| Hashed JS/CSS bundles | Immutable | 1 year |
| Static images | Long-term with versioning | 1 year |
:::

## Move between pages

::: basics
A new page shows almost at once after your click. The old page stays until the new one is ready, so the window is never empty in between.

::: details
The time runs from your click or key until the new page shows useful content and you can use it. In less than 100 milliseconds, a change feels immediate. Most of the time goes into drawing the new page:

::: design
**REQ-5.2.1.14** Route transitions under 100 milliseconds

Route transition time measures the duration from user navigation intent (click or keyboard action) until the destination route renders meaningful content and becomes interactive. The 100-millisecond threshold represents the upper bound of perceived instantaneous response, ensuring navigation feels immediate rather than delayed.

**Transition Performance Budget**: The 100-millisecond budget allocates across distinct phases of the navigation lifecycle, with the majority reserved for rendering.

::: details design
| Phase | Budget | Description |
|-------|--------|-------------|
| Event handling | 5ms | Click/keyboard event processing and router invocation |
| Route resolution | 5ms | URL matching and route configuration lookup |
| Component instantiation | 15ms | React component tree construction for destination route |
| Initial render | 40ms | First render pass producing DOM structure |
| Layout and paint | 25ms | Browser layout calculation and pixel painting |
| Interactivity | 10ms | Event handlers attached and responsive to input |

::: details
The old page stays on the screen until the new page has its first content, so the window is never empty in between.

::: design
**Navigation State Management**: During the brief transition window, visual continuity maintains user orientation. The outgoing route remains visible until the incoming route produces its first render, preventing blank flashes.

| State | Duration | Visual Behavior |
|-------|----------|-----------------|
| Navigation initiated | 0ms | Outgoing route visible, navigation indicator activates |
| Route resolving | 0-10ms | Outgoing route remains, subtle loading hint appears |
| Component mounting | 10-60ms | Outgoing route holds, incoming route renders offscreen |
| Swap | 60ms | Incoming route replaces outgoing in single frame |
| Complete | 60-100ms | Incoming route interactive, navigation indicator clears |

::: details
The limit depends on where you go:

| Move | Limit |
|---|---|
| To a page of the same level, or to another main area | Less than 100 milliseconds |
| From a list to one of its items | Less than 100 milliseconds |
| Back to the page before | Less than 50 milliseconds |
| Straight to a page from a link | Less than 2 seconds, because the app loads first |

::: design
**Route Transition Categories**: Different navigation types have distinct performance characteristics and measurement approaches.

| Transition Type | Expectation | Notes |
|-----------------|-------------|-------|
| Same-level navigation | < 100ms | Sibling routes in navigation hierarchy |
| Drill-down navigation | < 100ms | Parent to child route |
| Back navigation | < 50ms | Return to cached previous route |
| Deep link entry | < 2s | Initial load, follows REQ-5.2.1.13 budget |
| Cross-section navigation | < 100ms | Between major application areas |

**Transition Animation Coordination**: Visual animations enhance perceived performance but must not block interactivity. Animation runs parallel to the transition, never extending time-to-interactive.

| Element | Animation | Duration | Blocking |
|---------|-----------|----------|----------|
| Page content | Fade/slide transition | 150-300ms | Non-blocking, runs after interactive |
| Navigation indicator | Progress or activity hint | Variable | Non-blocking, cosmetic only |
| Scroll position | Restoration or reset | Instant | Non-blocking, browser-native |
:::

## Size of the pages

::: basics
A page with less code opens faster. So each kind of page has a goal for its size.

::: details
The goals count the compressed size of the code:

| Kind of page | Goal | Why |
|---|---|---|
| Main pages | Less than 50 KB | They must open fast on a slow connection too. |
| Pages with more features | Less than 100 KB | A short wait is fine for more functions. |
| Heavy pages, such as the Workbench and the code editor | Less than 200 KB | What they do needs more code. |

::: design
**REQ-5.2.1.14**

**Route Chunk Size Constraints**: Transition speed depends on chunk size. Size budgets ensure acceptable performance.

| Route Category | Size Budget | Rationale |
|----------------|-------------|-----------|
| Primary routes | < 50KB compressed | Core navigation must load quickly on slow connections |
| Feature routes | < 100KB compressed | Acceptable brief delay for complex functionality |
| Heavy routes | < 200KB compressed | Workflow builder, editor justify larger payload |
:::

## Long lists

::: basics
A long list, such as the lines in the Console, stays quick. The browser draws only the rows that you can see and a few more.

::: details
A list can hold more than 1,000 items and still scroll smoothly. The browser draws only the rows in view and a few above and below them. The scrollbar shows the size of the whole list.

These lists work this way:

- The lines in the [Console](../../guide/09-run-and-debug/07-console.md).
- The variables in the [Variable Manager](../../guide/06-variables/01-variable-manager.md), when there are more than 50.
- The lists from which you pick a variable, when they have more than 50 entries.

With 50 entries or fewer, the last two draw all their rows, and you see no difference. This is how a long list works:

- **Keyboard**: The arrow keys, `Home` and `End` move through the whole list. In the Console and the Variable Manager, `Page Up` and `Page Down` do too. You can reach every item, and you always see where you are.
- **Focus**: The focus stays on its item while you scroll. When that item goes, the focus moves to the nearest one.
- **Screen reader**: In the Console and in the lists of variables to pick from, it tells the place of an item in the whole list.
- **Motion**: The list respects your setting for less motion.

These are the goals for the speed of a long list:

::: design
**REQ-5.2.1.18** Virtualized lists for large datasets

List virtualization renders only visible items plus a small buffer, enabling smooth 60fps scrolling for collections exceeding 1,000 items. The system operates transparently - scrolling, keyboard navigation, and visual presentation remain indistinguishable from fully-rendered lists.

**Windowed Rendering**: A rendering window tracks the visible viewport region, shifting as the user scrolls. Spacer elements above and below maintain accurate scrollbar proportions while the total height reflects the full collection size. During rapid scrolling, placeholder content may appear briefly before resolving within a single frame.

**Item Size Strategy**: Fixed-height mode enables direct position calculation and offers superior performance. Variable-height mode accommodates dynamic content but requires item measurement and cumulative indexing.

| List Context | Size Mode | Item Height |
|--------------|-----------|-------------|
| Execution log | Fixed | 40px (compact row) |
| Variable inspector | Variable | Dynamic |

**Overscan Buffer**: Items render beyond the viewport to prevent blank space during scrolling. Buffer size varies by context: 3-5 items for standard scrolling and 1-2 for keyboard navigation.

**Keyboard and Focus**: Arrow keys, Page Up/Down, and Home/End navigate sequentially with the window shifting to keep focused items rendered. Focus persists across render cycles and transfers to the nearest item when the focused item is removed. Screen readers announce position within the full collection.

**System Integration**: Collections below 50-100 items bypass virtualization entirely.

The lists that work this way are the Console, the Variable Manager and the lists from which a person picks a variable. The last two do so with more than 50 rows.

**Performance Targets**:

::: details design
| Metric | Target | Measured Against |
|--------|--------|------------------|
| Initial render | < 50ms | 10,000 item collection |
| Scroll frame time | < 16ms | Continuous scrolling |
| Memory per 1,000 items | < 1MB overhead | Fixed-height items |
| Keyboard navigation | < 100ms response | Focus shift latency |

::: design
**Accessibility**: All items keyboard-reachable, focus clearly visible, screen reader position announcements accurate, no content flashing, reduced motion preferences honored.
:::

## Width of the window

::: basics
The layout follows the width of the window. WAVE is made for windows that are 1024 pixels wide or more.

::: details
WAVE supports windows from 1024 pixels wide. The layout can change at these widths, in pixels:

| Width of the window | Made for |
|---|---|
| 1024 to 1279 | Small laptops |
| 1280 to 1535 | Normal laptops and desktops |
| 1536 or more | Large and very wide screens |

There are two smaller steps, at 640 and 768 pixels. They are below the range that WAVE supports.

Most changes of the layout are CSS alone, so the browser makes them at once. While you change the size of the window, the app waits for a pause of 100 milliseconds before it takes the new size.

The widths come from the tokens of the [design system](../../ui-design/03-design-system/04-icons-canvas-and-tokens.md).

::: design
**REQ-5.2.1.17**

**Breakpoint Scale**: Five breakpoints define meaningful shifts in layout strategy. The `sm` breakpoint at 640px and the `md` breakpoint at 768px sit below the supported desktop range. The `lg` breakpoint at 1024px serves small laptops. The `xl` breakpoint at 1280px targets standard laptops and desktops with full feature density. The `2xl` breakpoint at 1536px accommodates large desktops and ultrawide displays with maximum content width and enhanced spacing.

**Container Behavior**: Content containers constrain maximum width and apply consistent horizontal padding. At 1024px and above, containers constrain to their breakpoint width (1024px, 1280px, or 1440px maximum) with 32px padding, preventing content from stretching uncomfortably wide on large displays.

**Visual Integration**: The responsive system derives its values from the design system tokens. The following table maps breakpoint boundaries to design system definitions:

| Breakpoint | Min Width | CSS Variable | Container Max | Padding |
|------------|-----------|--------------|---------------|---------|
| Base | 0 | - | 100% | `space-4` (16px) |
| `sm` | 640px | `--breakpoint-sm` | 100% | `space-6` (24px) |
| `md` | 768px | `--breakpoint-md` | 100% | `space-6` (24px) |
| `lg` | 1024px | `--breakpoint-lg` | 1024px | `space-8` (32px) |
| `xl` | 1280px | `--breakpoint-xl` | 1280px | `space-8` (32px) |
| `2xl` | 1536px | `--breakpoint-2xl` | 1440px | `space-8` (32px) |

**Viewport State Management**: The application tracks viewport dimensions through a centralized mechanism, debouncing resize events at 100ms intervals. Components subscribe to breakpoint changes rather than raw dimensions, receiving notifications when crossing thresholds.

**Performance Considerations**: Layout recalculations during resize must remain efficient. CSS-based breakpoints handle presentation changes where possible. Components memoize breakpoint-dependent renders. Transitions disable during active resize to prevent animation overhead.
:::

## Sidebar and cards

::: basics
The sidebar on the left is always there. You can collapse it to make it narrow. The Dashboard shows four cards in a row.

::: details
- **Sidebar**: It is always visible and does not move. It is 200 pixels wide, or 56 pixels when you collapse it. The content starts beside it.
- **Cards**: The Dashboard shows four cards in a row.

[Find your way around](../../guide/04-find-your-way-around.md) tells how you use the sidebar, and when it collapses by itself.

::: design
**REQ-5.2.1.17**

**Sidebar Adaptation**: The sidebar serves as the primary navigation mechanism. It remains fixed and always visible at 200px width expanded and 56px collapsed, with the main content area offset accordingly.

**Grid Columns**: Multi-column layouts adjust based on available width. Card grids display three columns from 1024px to 1279px and four columns at 1280px and above. Form layouts use two columns. Data tables display fully.
:::
