# Icons, canvas and tokens

::: basics
The design system gives WAVE one look on every page. This part covers the icons, the canvas where you build a Test, and the named values behind every color and size.

::: details
This page covers four parts of the design system: the icons, the canvas with its Blocks, the screen sizes and the design tokens. The buttons, fields and windows are in [Components](03-components.md).

::: design
This design system addresses the following requirements:

| Requirement | Coverage |
|-------------|----------|
| REQ-5.2.1.6 | Shared blocking window ✓ |
| REQ-5.2.1.7 | Modern design system with consistent styling ✓ |
| REQ-5.2.1.8 | Light and dark theme support ✓ |
| REQ-5.2.1.9 | Professional color palette with semantic colors ✓ |
| REQ-5.2.1.10 | Typography system ✓ |
| REQ-5.2.1.11 | Icon library integration (Lucide) ✓ |
| REQ-5.2.1.12 | Smooth animations and micro-interactions ✓ |
| REQ-5.2.1.17 | Responsive layout (desktop breakpoints) ✓ |
| REQ-5.2.1.33 | One focus look for every field ✓ |
| REQ-5.2.1.34 | Sufficient color contrast ratios |

| Requirement | Coverage |
|-------------|----------|
| REQ-5.2.1.1 | Visual workflow builder (React Flow + shadcn) |
| REQ-5.2.1.2 | Block palette (resizable, collapsible) |
| REQ-5.2.1.3 | Entity management forms |
| REQ-5.2.1.4 | Execution controls |
| REQ-5.2.1.5 | Variable manager panel |
| REQ-5.2.1.6 | Console output panel |
| REQ-5.2.1.7 | Design system integration |
| REQ-5.2.1.36 | Suite management |
| REQ-5.2.1.37 | Regression management |
| REQ-5.2.1.40 | Execution history |
:::

## Icons

::: basics
All icons come from one open library, Lucide, so they have the same line style. Each control has a set icon that stands for what it does.

::: details
WAVE uses [Lucide](https://lucide.dev/), an open library of line icons with the ISC license. An icon takes the color of the text around it, unless it has a color of its own.

The design system has six sizes for icons, from 14 px to 32 px. For example:

| Size | What it is for |
|---|---|
| 14 px | Badges in a line of text |
| 16 px | Small buttons and the actions in a table |
| 20 px | Large buttons, the headers of sections and the sidebar |
| 24 px | Pages that show an error, and Blocks |
| 32 px | Pages and lists that are empty |

::: design
**Primary**: [Lucide Icons](https://lucide.dev/) - ISC licensed, consistent stroke width, excellent coverage

| Token | Size | Stroke Width | Usage |
|-------|------|--------------|-------|
| `icon-xs` | 14px | 1.5px | Inline badges |
| `icon-sm` | 16px | 1.5px | Buttons (sm), table actions |
| `icon-md` | 18px | 2px | Buttons (md) |
| `icon-lg` | 20px | 2px | Buttons (lg), section headers, navigation |
| `icon-xl` | 24px | 2px | Error states, feature highlights |
| `icon-2xl` | 32px | 2px | Empty states, hero elements |

Icons inherit text color by default. Use `currentColor` for stroke.

```css
.icon {
  stroke: currentColor;
  fill: none;
}
```
:::

### Icons of the controls

::: details
Each control has a set icon, which stands for what the control does:

| Control | Lucide icon | What it stands for |
|---|---|---|
| If / Else | GitFork | Paths that split |
| Switch | ListTree | A choice between many branches |
| Assert | CheckCircle | A check |
| For Loop | Repeat | A loop that counts |
| For Each | IterationCw | A loop over a collection |
| While Loop | RefreshCw | A loop with a condition |
| Break | LogOut | The way out of a loop |
| Continue | SkipForward | The jump to the next round |
| Parallel | Split | Work at the same time |
| Try / Catch | ShieldCheck | Errors that are handled |
| Halt | OctagonX | The end of the run |
| Variable Setter | Variable | A variable that gets a value |
| Delay | Timer | A fixed pause |
| Wait Until | Hourglass | A pause with a condition |
| Note | StickyNote | An annotation on the canvas |

Each plugin has an icon too. When WAVE does not know the name of an icon, it shows a default one. So the page still shows, and you see that something is missing.

The code asks a registry for an icon by its name. This works the same for controls and for plugins.

::: design
**REQ-5.2.1.46** Icon Name to Component Mapping

The icon registry provides a centralized mapping from string identifiers to Lucide React components. This enables components to reference icons by name rather than direct imports, supporting both hardcoded control definitions and dynamic plugin data from the backend API.

**Architecture**: A single registry module exports a lookup function that resolves icon names to their corresponding React components. The registry validates icon names at compile time using TypeScript union types.

**Control Icons**: Controls use predefined icon names that map to semantic representations of their function:

| Control | Icon Name | Lucide Component | Purpose |
|---------|-----------|------------------|---------|
| If/Else | GitFork | `GitFork` | Branching paths |
| Switch/Case | ListTree | `ListTree` | Multi-branch selection |
| Assert | CheckCircle | `CheckCircle` | Validation checkpoint |
| For | Repeat | `Repeat` | Count-based iteration |
| ForEach | IterationCw | `IterationCw` | Collection iteration |
| While | RefreshCw | `RefreshCw` | Condition-based loop |
| Break | LogOut | `LogOut` | Exit loop early |
| Continue | SkipForward | `SkipForward` | Skip to next iteration |
| Parallel | Split | `Split` | Concurrent execution |
| Try/Catch | ShieldCheck | `ShieldCheck` | Error handling |
| Halt | OctagonX | `OctagonX` | Stop execution |
| Variable Setter | Variable | `Variable` | Variable assignment |
| Delay | Timer | `Timer` | Fixed time pause |
| Wait Until | Hourglass | `Hourglass` | Condition-based pause |

The Note has the icon `StickyNote`, which stands for an annotation on the canvas.

**Plugin Icons**: Plugins specify icon names in their backend metadata. The registry resolves these to components at render time.

**Fallback Behavior**: Unknown icon names resolve to a default placeholder icon (e.g., `HelpCircle`) to prevent render failures while indicating missing configuration.
:::

## Plugins and controls in the palette

::: basics
The Tools Palette holds the Blocks that you can drag onto the canvas. It shows every plugin of WAVE and a fixed set of controls. The color of an icon tells the group of the Block.

::: details
**Plugins**: The open palette, the collapsed palette and Quick Insert all use the same data, so a plugin is in all three or in none. Each plugin names its category, and the palette groups the plugins by it. A category with no plugins does not show at all.

**Controls**: The controls ship with WAVE, and you cannot add your own. Each one shows its icon and its name, and the color tells its group:

| Group | Color | What the group is for | Controls |
|---|---|---|---|
| Conditionals | Orange | Decisions and branches | If / Else, Switch, Assert |
| Loops | Cyan | Repeated work | For Loop, For Each, While Loop, Break, Continue |
| Flow | Green | Changes to the path of the run | Parallel, Try / Catch, Halt, Variable Setter |
| Timing | Yellow | Pauses | Delay, Wait Until |
| Misc | Gray | Blocks that do nothing in a run | Note |

Drag a Block from the palette to the canvas to use it. [Tools Palette and Quick Insert](../../guide/05-workbench/02-tools-palette.md) tells more.

::: design
**REQ-5.2.1.47** Plugin Palette Renders From Registry Data

The plugin side of the palette is a projection of the plugin registry, never a list maintained by hand. A plugin appears in the palette because it is registered and declares a category; it disappears when it is not. The palette therefore has no plugin knowledge of its own to fall out of date.

The projection is total: the same registry data drives the expanded palette panel, the collapsed rail's flyouts, and the canvas Quick Insert catalog, so a plugin is present in all three or in none. Category grouping comes from each plugin's declared category rather than from a layout decision, which is what lets a new category appear without a palette change.

A category with no plugins projected into it is not rendered - no header, no count, no empty state. The rule is a property of the projection rather than an exclusion naming a particular category: an empty group is simply absent, and fills in by itself when plugins declare it. A group that can only ever report that it is empty spends a reader's trust in the groups that do carry blocks.

**REQ-5.2.1.48** Hardcoded Control Definitions

Controls are a fixed set of flow modifiers that ship with WAVE. Unlike extensible plugins, controls are not user-definable. The frontend maintains hardcoded control definitions that include all metadata needed for palette rendering and canvas interaction.

**Control Definition Structure**:

| Field | Type | Purpose |
|-------|------|---------|
| id | string | Unique identifier (e.g., "if-else", "delay") |
| name | string | Display name (e.g., "If / Else", "Delay") |
| category | enum | One of: conditional, loop, flow, timing |
| iconName | string | Icon registry key (e.g., "GitFork", "Timer") |
| colorClass | string | Tailwind color class for category theming |

**Control Categories and Colors**:

| Category | Color Class | Semantic Meaning |
|----------|-------------|------------------|
| Conditional | `text-orange-500` | Decision and branching |
| Loop | `text-cyan-500` | Iteration and repetition |
| Flow | `text-green-500` | Execution path modification |
| Timing | `text-yellow-500` | Time-based operations |

**Control Inventory**:

| Category | Controls |
|----------|----------|
| Conditional | If/Else, Switch/Case, Assert |
| Loop | For, ForEach, While, Break, Continue |
| Flow | Parallel, Try/Catch, Halt, Variable Setter |
| Timing | Delay, Wait Until |

The palette also has the group Misc, in gray (`text-slate-400`), for Blocks that do nothing in a run. It holds the Note.

**Palette Integration**: The block palette renders controls from these definitions. Each control displays its icon (resolved via registry), name, and category color. Controls support drag-to-canvas interaction for workflow construction.
:::

## Canvas

::: basics
The canvas is where you build a Test from Blocks. It has a grid of small dots behind the Blocks. You can zoom in and out.

::: details
The canvas is almost white in the light theme and almost black in the dark theme. Its grid is made of dots, 1 px each and 20 px apart. An empty canvas starts with a zoom of 100 percent. The zoom goes from 25 percent to 200 percent.

::: design
The workflow builder is the centerpiece of WAVE. These specifications ensure a polished, professional appearance.

| Property | Value |
|----------|-------|
| Background (dark) | `#09090B` |
| Background (light) | `#FAFAFA` |
| Grid Pattern | Dots |
| Grid Dot Color (dark) | `#27272A` |
| Grid Dot Color (light) | `#E4E4E7` |
| Grid Spacing | 20px |
| Grid Dot Size | 1px |
| Min Zoom | 0.25 (25%) |
| Max Zoom | 2.0 (200%) |
| Default Zoom | 1.0 (100%) |
:::

## Blocks and connections

::: basics
Each Block is a card with an icon and a name. A selected Block has a dashed outline. Curved lines connect one Block to the next.

::: details
A Block is a card with round corners and a thin gray border. The border is the same for every kind of Block and in every state. The icon and the bold name are at the top of the card, and the color of the icon tells the group of the Block.

| Size of a Block | Value |
|---|---|
| Width when you place it by hand | 240 px |
| Smallest width | 160 px, or 192 px for a Function |
| Largest width | 360 px, or more when the Block has many lanes that need the room |
| Height | Follows the name and the description. You cannot set it. |

A connection is a curved gray line, 2 px thick. When you select it, it stays gray and gets 3 px thick.

You see these marks while you work on the canvas:

- A selected Block gets a dashed outline 4 px outside its card, white in the dark theme. The outline does not cover the state of the run.
- When you select several Blocks at once, the selection box has a blue border.
- While you drag a Block, it is half transparent. A Block that you drag from the palette is also a little larger.

[Blocks on the canvas](../../guide/05-workbench/04-blocks-on-the-canvas.md) tells what you can do with Blocks and connections.

::: design
### Blocks

**Base Node Style**

| Property | Value |
|----------|-------|
| Width on Creation | 240px for a block placed by hand |
| Min Width | 160px (192px for a Function block) |
| Max Width | 360px |
| Height | Follows the title and description; never set by hand |
| Border Radius | 8px (`rounded-lg`) |
| Border Width | 1px in every state |
| Run-State Ring | Outside the card, taking no room inside it: 2px in the status color, 3px amber when paused, 1px violet on the Block the watched holder is working on, none when idle |
| Padding | 12px |
| Shadow | `shadow-sm` |

**Node Header**

| Property | Value |
|----------|-------|
| Height | None of its own: the body with the title only is 44px high |
| Background | The same as the body |
| Font Size | 14px (`text-sm`) |
| Font Weight | `font-bold` (700) |
| Icon Size | 24px |
| Icon Gap | 8px |

**Node Colors by Type**

| Type | Border Color | Header BG (Light) | Header BG (Dark) |
|------|--------------|-------------------|------------------|
| Default Block | `#A1A1AA` / `#3F3F46` | none | none |
| Plugin Block | `#A1A1AA` / `#3F3F46` | none | none |
| Control Flow | `#A1A1AA` / `#3F3F46` | none | none |
| Parallel Branch | `#A1A1AA` / `#3F3F46` | none | none |
| Error Handler | `#A1A1AA` / `#3F3F46` | none | none |

A Block is wider than the maximum width when it has many lanes that need the room.

### Connections

| Property | Value |
|----------|-------|
| Stroke Width | 2px |
| Color (default) | `--color-border-strong` |
| Color (selected) | Neutral gray (zinc-400), 3px wide |
| Style | Bezier curves |
| Arrow | Filled triangle, 8px |
| Executing | Taken by the run: green, or red on a fail lane. Not taken: dimmed |

### Selection and dragging

| State | Style |
|-------|-------|
| Hover | Border color lightens, subtle glow |
| Selected | Dashed 2px outline 4px outside the card, white in the dark theme and `--color-border-strong` in the light theme; the card's run-state border is unchanged |
| Multi-select | Selection box: dashed primary border |
| Drag preview | 50% opacity, slight scale (1.02) |
| Drop target | Dashed border, background highlight |
:::

## Colors of a run

::: basics
While a Test runs, each Block gets a ring in the color of its state. Blue means running, green means passed and red means failed.

::: details
The ring is outside the card, so the Block keeps its size and its text does not move. The ring shows the state of the Block:

| State | Color of the ring | Color of the badge |
|---|---|---|
| Running | Blue, with a glow that grows and shrinks every 2 seconds | Cyan |
| Passed | Green | Green |
| Warning | Amber | Amber |
| Failed | Red | Red |
| Passed by, because the run took another path | Gray | No badge |
| Skipped by its own result, such as a Halt that ends the run as skipped | Amber | Amber |
| Marked by you to be skipped | No ring | Amber |
| Stopped | Amber | Orange |

The ring is 2 px thick for these states. Two rings look different:

- When the run is paused at a Block, its ring is amber and 3 px thick.
- When you watch a session of someone else, the Block that this person works on has a thin violet ring.

A connection that the run took turns green, or red when it leaves a fail lane. A connection that the run did not take is dimmed.

A Block with no state has no ring. [Watch a run](../../guide/09-run-and-debug/04-watch-a-run.md) tells what each state means.

::: design
| State | Ring Color | BG Tint (Light) | BG Tint (Dark) | Badge Color |
|-------|-------------|-----------------|----------------|-------------|
| Pending | `#A1A1AA` / `#3F3F46` | none | none | none |
| Running | `#3B82F6` | none | none | cyan |
| Success | `#22C55E` | none | none | `#22C55E` |
| Warning | `#F59E0B` | none | none | `#F59E0B` |
| Failed | `#EF4444` | none | none | `#EF4444` |
| Skipped | `#71717A` | none | none | amber when skipped on purpose, else none |
| Stopped | `#F59E0B` | none | none | orange |

| Animation | Duration | Style |
|-----------|----------|-------|
| Running pulse | 2000ms | A blue glow around the ring grows from 0 to 4 px and back; the card does not change |
| Edge flow | None | No motion: the color of the edge shows whether the run took it |
| State change | 300ms | Background color fade |
| Node highlight | 150ms | Border color transition |

A Block whose own result is a skip, such as a Halt that ends the run as skipped, has an amber ring and an amber badge. A Block that the user marked to be skipped has an amber badge and no ring. A Block that the run passes by has a gray ring and no badge.
:::

## Screen sizes

::: basics
WAVE is made for the screen of a laptop or a desktop computer. On a wider screen the pages have more room, and the text keeps its size.

::: details
The pages fit windows that are 1024 px wide or wider:

| Window width | Typical screen |
|---|---|
| From 1024 px | Small laptop |
| From 1280 px | Laptop or desktop |
| From 1536 px | Large or very wide desktop screen |

The styles also know the widths 640 px and 768 px, but they are below what WAVE supports.

These things are the same at every supported width:

- The sidebar is always there, 200 px wide or 56 px when it is collapsed. In a narrow window, it [collapses by itself](../../guide/04-find-your-way-around.md#use-the-sidebar).
- Body text is 16 px, and the text of the controls on a page is 14 px.
- The Dashboard shows four cards in a row, and a table takes the full width.
- The mark of the keyboard focus is always visible.
- The rules for people who prefer less motion hold.

On a wider screen, only the layout and the spaces change. The pages keep working when you zoom the browser to 200 percent.

The styles start from a base for all widths. Each larger width adds to it or changes it.

::: design
WAVE's layouts adapt across desktop viewports using defined breakpoints.

| Token | Min Width | CSS Variable | Tailwind Prefix | Target Devices |
|-------|-----------|--------------|-----------------|----------------|
| `sm` | 640px | `--breakpoint-sm` | `sm:` | Below the supported desktop range |
| `md` | 768px | `--breakpoint-md` | `md:` | Below the supported desktop range |
| `lg` | 1024px | `--breakpoint-lg` | `lg:` | Small laptops |
| `xl` | 1280px | `--breakpoint-xl` | `xl:` | Laptops, desktops |
| `2xl` | 1536px | `--breakpoint-2xl` | `2xl:` | Large desktops, ultrawide |

| Breakpoint | Container Max Width | Padding (horizontal) |
|------------|---------------------|----------------------|
| lg (1024px+) | 1024px | 32px (`space-8`) |
| xl (1280px+) | 1280px | 32px (`space-8`) |
| 2xl (1536px+) | 1440px | 32px (`space-8`) |

**Sidebar Navigation**

| Breakpoint | Behavior |
|------------|----------|
| ≥ 1024px | Fixed sidebar, always visible (200px width expanded, 56px collapsed) |

**Main Content Area**

| Breakpoint | Behavior |
|------------|----------|
| ≥ 1024px | Content area with sidebar offset |

**Grid Columns**

| Context | 1024px+ | 1280px+ |
|---------|---------|---------|
| Card grids | 3 col | 4 col |
| Form layouts | 2 col | 2 col |
| Dashboard widgets | 4 col | 4 col |
| Data tables | Full | Full |

Font sizes remain consistent across breakpoints. Only layout and spacing adapt.

| Element | All Breakpoints |
|---------|-----------------|
| Headings | Fixed sizes per type scale |
| Body text | 16px base |
| UI text | 14px |

The responsive system applies base styles, with progressive enhancements applied at each breakpoint threshold using minimum-width conditions.

| Approach | Description |
|----------|-------------|
| Base styles | Applied to all viewports |
| Breakpoint overrides | Applied at `min-width` thresholds (sm, md, lg, xl, 2xl) |
| Progressive enhancement | Each larger breakpoint adds or modifies styles |
| Cascade order | Larger breakpoints override smaller ones naturally |

Responsive layouts integrate with the accessibility considerations defined in [Type, spacing and motion](02-type-spacing-and-motion.md):

| Consideration | Responsive Behavior |
|---------------|---------------------|
| Reduced motion | Animation and transition behavior defined in [Type, spacing and motion](02-type-spacing-and-motion.md) applies across all breakpoints |
| Focus indicators | Visible focus states maintained at all breakpoints |
| Zoom support | Layouts remain functional up to 200% browser zoom |
:::

## Design tokens

::: basics
A design token is a name for one value of the design, such as a color, a text size or a space. The components of WAVE use these names.

::: details
The components take their colors, sizes, spaces, corners, shadows and motion from tokens. The light and the dark theme give the same color names other values.

Each kind of token has its own form of name:

| Kind | Form of the name | Where the values are |
|---|---|---|
| Color | `--color-` and what the color is for | [Look and colors](01-look-and-colors.md) |
| Text size | `text-` and the size | [Type, spacing and motion](02-type-spacing-and-motion.md) |
| Space | `space-` and the step | Type, spacing and motion |
| Round corner | `rounded-` and the size | Type, spacing and motion |
| Shadow | `shadow-` and the level | Type, spacing and motion |
| Motion | `duration-` and the time, `ease-` and the type | Type, spacing and motion |

The components are built with Radix UI for the behavior and Tailwind CSS for the styles. They follow the way of shadcn/ui: their code is part of WAVE, so WAVE can change each of them.

The design system has this many tokens:

::: design
All components use tokens from the [design system](01-look-and-colors.md):

| Category | Pattern | Reference |
|----------|---------|-----------|
| Colors | `--color-{semantic}` | [Look and colors](01-look-and-colors.md) |
| Typography | `text-{size}` | [Type, spacing and motion](02-type-spacing-and-motion.md) |
| Spacing | `space-{scale}` | [Type, spacing and motion](02-type-spacing-and-motion.md) |
| Border Radius | `rounded-{size}` | [Type, spacing and motion](02-type-spacing-and-motion.md) |
| Shadows | `shadow-{level}` | [Type, spacing and motion](02-type-spacing-and-motion.md) |
| Animation | `duration-{ms}`, `ease-{type}` | [Type, spacing and motion](02-type-spacing-and-motion.md) |

```css
:root {
  /* Colors - Light theme (Primary) */
  --color-bg-page: #FFFFFF;
  --color-bg-card: #FAFAFA;
  --color-text-primary: #09090B;
  /* ... all light theme tokens ... */
}

:root.dark,
[data-theme="dark"] {
  /* Colors - Dark theme */
  --color-bg-page: #09090B;
  --color-bg-card: #0F0F12;
  --color-text-primary: #FAFAFA;
  /* ... all dark theme tokens ... */
}
```

These tokens map directly to a Tailwind configuration extending the default theme.

Components are built using:
- **Radix UI** primitives for accessibility and behavior
- **Tailwind CSS** for styling
- **Custom tokens** defined in the pages of the design system, such as [Look and colors](01-look-and-colors.md)

This approach follows the shadcn/ui pattern: copy-paste components with full ownership and customization control.

::: details design
| Category | Count |
|----------|-------|
| Background colors | 12 (6 per theme) |
| Text colors | 8 (4 per theme) |
| Border colors | 6 (3 per theme) |
| Primary accent | 8 (4 per theme) |
| Semantic colors | 24 (12 per theme) |
| Syntax highlighting | 20 (10 per theme) |
| Typography sizes | 8 |
| Font weights | 4 |
| Spacing scale | 15 |
| Border radius | 8 |
| Shadows | 12 (6 per theme) |
| Animation durations | 6 |
| Icon sizes | 6 |
| Responsive breakpoints | 5 |
| **Total** | **142 tokens** |
:::
