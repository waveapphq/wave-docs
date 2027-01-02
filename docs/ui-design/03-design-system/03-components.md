# Components

::: basics
A component is a ready part of the screen, such as a button, a text field or a window. WAVE uses the same components on every page, so a part that you know from one page works the same on the next.

::: details
WAVE builds its pages from one set of shared components: buttons, text fields, search boxes, cards, tables, windows, tooltips and notices. This page tells how each one looks and what it does. The colors, the text sizes and the spacing behind them are in [Look and colors](01-look-and-colors.md) and [Type, spacing and motion](02-type-spacing-and-motion.md).

::: design
Authoritative reference for shadcn/ui component mapping. Design decisions are in the section [Design decisions](#design-decisions) of each page.
:::

## Libraries behind the components

::: details
Four open source libraries carry the components:

| Library | What it gives | License |
|---|---|---|
| shadcn/ui | The basic components | MIT |
| Radix UI | The base for accessibility | MIT |
| Tailwind CSS | The styles | MIT |
| Lucide Icons | The [icons](04-icons-canvas-and-tokens.md) | ISC |

WAVE adds form components of its own on top of shadcn/ui, such as the [tag field](#the-tag-field).

::: design
| Library | Purpose |
|---------|---------|
| shadcn/ui | Component primitives (MIT) |
| Radix UI | Accessibility foundation (MIT) |
| Tailwind CSS | Styling system (MIT) |
| Lucide Icons | Iconography (ISC) |

**shadcn/ui components**: sidebar, breadcrumb, switch, command, scroll-area, input, collapsible, accordion, resizable, popover, tabs, dropdown-menu, dialog, select, badge, table, button, checkbox, radio-group, toggle, card, kbd, textarea, pagination, skeleton, alert, alert-dialog, form, label, navigation-menu, progress

> `src/components/ui/`

Custom reusable form components extending shadcn/ui primitives.
:::

## Buttons

::: basics
Blue marks the primary action, and red marks a dangerous one. A faded button is disabled. A button that is busy shows a spinner.

::: details
A button has one of four looks:

| Button | How it looks |
|---|---|
| Primary | Blue with white text |
| Secondary | A plain background with a border |
| Ghost | No border, and no background until the pointer is on it |
| Danger | Red with white text |

It has one of three sizes:

| Size | Height | Space at each side | Text |
|---|---|---|---|
| Small | 32 px | 12 px | 14 px |
| Medium | 40 px | 16 px | 14 px |
| Large | 48 px | 24 px | 16 px |

A button that holds only an icon is a square of one of four sizes:

| Size | Where you see it |
|---|---|
| 36 px | The standard size, also for the row actions of 'Executions', 'Reports' and 'Artifacts'. |
| 32 px | The two buttons at the bottom of the sidebar and the action bar of the Workbench. The back arrow on the page of an item. The row actions in 'Settings' and in the lists of Tests, Suites, Regressions and Functions. |
| 28 px | Close, Refresh and Maximize of a window, the back arrow of the Workbench and the button for the shortcuts on the canvas. |
| 24 px | The header of the Console and the actions of a Note. |

A button changes with its state:

- **Under the pointer**: The background changes its shade. The button does not grow.
- **Disabled**: The button is half faded, and the pointer shows that a click is not allowed.
- **Busy**: The word stays, and a spinner takes the place of the icon. With no icon, the spinner comes before the word. The button keeps its width, so nothing around it moves. [Loading and empty states](../04-feedback/02-loading-and-empty-states.md) tells more.

::: design
**Sizes**

| Size | Height | Padding (x) | Font Size | Icon Size |
|------|--------|-------------|-----------|-----------|
| `sm` | 32px | 12px | 14px | 16px |
| `md` | 40px | 16px | 14px | 18px |
| `lg` | 48px | 24px | 16px | 20px |

**Variants**

| Variant | Background | Text | Border | Hover Background |
|---------|------------|------|--------|------------------|
| Primary | `--color-primary` | `#FFFFFF` | none | `--color-primary-hover` |
| Secondary | `--color-bg-elevated` | `--color-text-primary` | `--color-border-default` | `--color-bg-subtle` |
| Ghost | transparent | `--color-text-secondary` | none | `--color-bg-subtle` |
| Danger | `#DC2626` | `#FFFFFF` | none | `#B91C1C` |

**States**

- **Hover**: Background shift, no scale
- **Active/Pressed**: Darker background, slight inset shadow
- **Disabled**: 50% opacity, cursor not-allowed
- **Loading**: The word stays; the spinner takes the place of the icon, or comes before the word when there is no icon; the width stays

**REQ-5.2.1.6** Icon Button Sizes

A button that holds only an icon is a square, drawn at one of four named sizes with no side padding. Every icon button names its size, so the size on screen is the size it asked for. Buttons with a word keep the sizes of 15.9.8.1.

| Size | Where |
|------|-------|
| 36px | The standard icon button, the row actions of the Executions, Reports and Artifacts lists included |
| 32px | The theme and panel buttons of the sidebar, the back arrow of a detail page, the row actions of the Tests, Suites, Regressions and Functions lists and of the Settings tables, the buttons of a condition or query row, the Workbench action bar |
| 28px | Close, Refresh and Maximize of every window and side sheet, the back arrow of the Workbench, the panel toggles, the shortcuts button on the canvas, the edit pencils and exclude buttons on the Suite and Regression pages |
| 24px | The console header and its text size buttons, the actions of a Note, Add in the Profile binding window, Dismiss on a Test Data upload |
:::

## Text fields

::: basics
A ring shows the field that you type in, and a red border shows a wrong value. Near the maximum length, a counter shows how many characters you have used.

::: details
The look of a text field shows its state:

| State | What you see |
|---|---|
| Focus | A thin gray ring around the field. The border does not change. |
| Error | A red border. With the focus, the field keeps it and gets the gray ring too. |
| Disabled | A half faded field, and a pointer that shows that you cannot type there |

Every field has this same ring, whether you click into it or reach it with `Tab`:

- A field for text of one line or more, or for a number
- A code editor, with the ring around its frame
- A search box, with the ring around its icon and its cross too
- A dropdown that holds a value
- The [tag field](#the-tag-field)

Buttons, rows, cards, switches, checkboxes and Blocks are not fields. Each of them shows the focus in its own way.

A row of 'Settings' whose feature is off is faded as a whole. There, a disabled field looks like the rest of the row, so it does not fade twice.

A code editor never has the same background as the window around it, so you can see where the editor starts.

::: design
| Property | Value |
|----------|-------|
| Height | 40px (md), 32px (sm), 48px (lg) |
| Padding | 8px vertical, 12px horizontal |
| Border | 1px solid `--color-border-default` |
| Border Radius | 4px (`rounded`) |
| Background | `--color-bg-card` |
| Font Size | 14px |

**States**

| State | Style |
|-------|-------|
| Default | Border: `--color-border-default` |
| Hover | Border: `--color-border-strong` |
| Focus | Border unchanged, Ring: 1px `--ring`, a neutral gray (REQ-5.2.1.33) |
| Error | Border: `--color-error-border`; with the focus it keeps that border and gets the same gray ring |
| Disabled | Background: `--color-bg-muted`, opacity: 0.5, cursor: not-allowed; hover does not change the border |

The Disabled state holds for every disabled text input and search input. Inside a row that is already faded as a whole (opacity 0.5, such as a Settings row whose feature is switched off), a disabled input takes none of the Disabled styles and looks as the row does, so it is never faded twice.

**REQ-5.2.1.33** One Focus Look for Every Field

A person who clicks into a field, or reaches it with Tab, sees the same thing everywhere: a thin gray ring around the field, 1px in `--ring`, with the border unchanged (FIELD-17).

| Kind of field | Where the ring stands |
|---------------|-----------------------|
| Text field, number field, multi-line field | Around the field |
| Code box, such as an expression, JSON or script editor | Around the editor's frame |
| Search box, on a page, in a panel or in a dropdown | Around the box, its icon and clear button included |
| Select and other dropdowns that hold a value | Around the closed control |
| Field that opens a list of tags | Around the field |

A field with an error keeps its red border and gets the same gray ring, so the error stays in view while it is corrected. Buttons, rows, cards, switches, checkboxes, canvas Blocks and resize handles are not fields and keep their own focus look.
:::

### Long values and length limits

::: details
Blocks, connection profiles, environments, the Variable Manager and the windows for names all use the same text fields. So these rules hold in each of them:

- A field fills the width that it has, and its content never makes it wider.
- When a value is longer than the field, the text scrolls sideways while you edit. The cursor stays in view.
- A value of several lines opens in an editor window of its own, so a row of fields keeps its height.

Names have a maximum length:

| Name of | Longest name |
|---|---|
| A Block | 32 characters |
| A variable of any kind | 64 characters |
| A Suite, a Regression, an environment or a connection profile | 64 characters |
| A Test | 255 characters, because the name of a Test often describes what it checks |

At the maximum, the field takes no more characters. A counter below the field tells you before that:

- Below 80 percent of the length, there is no counter.
- From 80 percent, a gray counter shows how many characters you have used and how many you can use.
- At the maximum, the counter turns red.

A screen reader reads the counter out when it first shows.

A new form uses these shared fields for names, descriptions and values. A plain field is only for a place where none of them fits, such as a quick filter or a table that you edit in place.

::: design
The application standardizes text-shaped form inputs onto a small set of shared primitives. Plugins, controls, profiles, environments, the variable manager, and entity-name dialogs all render text inputs through these primitives so that overflow handling, length-cap enforcement, and character feedback are identical across surfaces.

**Layered architecture**

| Layer | Responsibility |
|-------|----------------|
| Base | Owns the visual contract: width, focus / blur overflow behavior, optional length cap, optional character counter. Carries no type-specific logic, parsing, or validation |
| Specialized | Composes the base for a specific role (display name, variable name, parameter literal value, etc.) and adds role-specific defaults and validation |

Type-shaped fields that are not text (booleans, enums) are unaffected and continue to use their dedicated controls.

**Overflow contract (applies to every text-shaped primitive)**

| State | Behavior |
|-------|----------|
| Container width | The field's parent always declares it can shrink, so the field cannot grow horizontally with content |
| Field width | Always fills its parent up to the parent's width |
| Content shorter than field | Rendered fully, no overflow effects |
| Content longer than field, blurred | Truncated with an ellipsis at the right edge |
| Content longer than field, focused | Native horizontal scroll within the field; cursor stays in view |

Multi-line content edits open in a dedicated text editor modal rather than a sized-down inline textarea, so the inline cell stays at single-row height across every form surface.

**Length-cap contract**

When a primitive is configured with a maximum length, the cap is enforced natively (the input rejects further characters) and the user is given graduated feedback rather than a single error state at the limit.

| Filled fraction of cap | Counter display |
|------------------------|-----------------|
| Below 80 percent | Hidden |
| Between 80 and 99 percent | Muted "X / N" below the field |
| 100 percent | Same counter rendered in destructive color |

The counter is announced politely to assistive technology when it crosses the 80-percent threshold.

**Length constants**

Four centralized constants govern name-length caps across the application. Forms must reference these constants rather than duplicating numeric values.

| Constant | Value | Applies to |
|----------|-------|-----------|
| Element name length | 32 | Display name shown on canvas elements |
| Variable name length | 64 | Any variable name (workflow, system, suite, regression, test, global) |
| Entity name length | 64 | Suite, regression, environment, profile names |
| Test name length | 255 | Test names only |

Tests carry the larger cap because they describe specific scenarios and benefit from longer descriptive names. Suites, regressions, environments, and profiles are categories or identifiers and follow the same 64-character contract as variables.

**Adoption rule**

Any new form that needs a text input adopts the appropriate specialized primitive. Direct usage of bare HTML inputs and textareas is reserved for cases where none of the primitives apply (search-as-you-type quick filters, in-place table editors with bespoke keyboard handling, etc.); new bare usages for entity names, variable names, parameter literal values, or descriptions are not added.
:::

## Search boxes

::: basics
Type to make a list shorter. Click the cross on the right to empty the box and get the whole list back.

::: details
Every box that searches or filters a list looks and works the same. You find one in these places:

- The list pages and their filters
- The Tools Palette, the Functions Library and the Variable Manager
- The windows that choose an environment or start a run
- The window that copies values into a connection profile

The magnifying glass on the left is only a sign, and a click on it does nothing. The cross on the right shows only while the box holds text. Click it, or select it with the keyboard and press `Enter` or `Space`. The box is then empty, the whole list is back, and the cursor stays in the box. The cross never picks a row of the list below. On a list page, in the Tools Palette and in the Variable Manager, `Esc` empties the box too.

A dropdown with a search has the box at its top and the list below it. When you open the dropdown, the cursor is already in the box.

A screen reader calls the cross `Clear search`. In the Variable Manager, it is `Clear filter`.

::: design
**REQ-5.2.1.7** Search Boxes

Every box that searches or filters a list looks and works the same, so a person always knows where to type and how to get the whole list back. This holds for the list pages, filter popovers, the Functions Library, the Environment window, the Run dialogs, the Copy values window of a Profile and the Variable Manager.

| Part | Rule |
|------|------|
| Search icon | Always at the left, 16px, `--color-text-muted`, or the text color at 50% opacity in a popover or the Quick Insert list; decorative, it takes no click |
| Clear button | At the right, 16px X, `--color-text-muted`, `--color-text-primary` on hover; shown only while the box holds text |
| Name of the clear button | `Clear search`; in the Variable Manager `Clear filter` |

A click on the clear button, or Enter or Space on it, empties the box, keeps the cursor there and brings the whole list back. It never picks a row of the list below.

**Search inside a dropdown** (FIELD-18): A dropdown with a search opens with a bordered search box at its top, with 8px of space around it, the search icon inside at the left and the cursor in it. The list stands below the box. The box has the focus look of every field, never a bare line under the text.

On a list page, in the Tools Palette and in the Variable Manager, `Esc` in the search box empties it too.
:::

## Cards and tables

::: basics
A card is a box with a thin border, such as the cards on the Dashboard. A table shows one thing in each row. The row under the pointer changes its background, and a card that you can click gets a shadow.

::: details
A card has a thin border, round corners and 16 px of space inside, or 12 px in a compact card. A card that you can click changes in two cases:

- Under the pointer, it gets a stronger shadow, another background or both.
- When it is selected, it gets a blue border and a blue tint.

A table has lines between its rows, and none between its columns. The header row has a background of its own. The rows do not alternate in color. The row under the pointer gets another background instead.

::: design
### Cards

| Property | Value |
|----------|-------|
| Background | `--color-bg-card` |
| Border | 1px solid `--color-border-default` |
| Border Radius | 8px (`rounded-lg`) |
| Padding | 16px default, 12px compact |
| Shadow | `shadow-sm` (light - primary), `shadow-none` (dark) |

**Interactive Cards**

| State | Style |
|-------|-------|
| Hover | Background: `--color-bg-subtle`, shadow: `shadow-md` |
| Selected | Border: `--color-primary`, Background: `--color-primary-muted` |

### Tables

| Property | Value |
|----------|-------|
| Row Height | 48px (default), 40px (compact), 56px (comfortable) |
| Cell Padding | 12px horizontal, centered vertical |
| Header Background | `--color-bg-subtle` |
| Header Font | `font-medium`, `text-sm`, `--color-text-secondary` |
| Zebra Striping | No (use row hover instead) |
| Row Hover | Background: `--color-bg-subtle` |
| Border | Horizontal only: `--color-border-subtle` |
:::

## Windows and forms

::: basics
A window opens over the page and darkens it. Its buttons are at the bottom right.

::: details
A window opens over the page, and the page behind it turns darker. The window comes and goes at once, and only the dark layer fades in. The focus goes into the window. When you close the window, the focus goes back to what opened it. When you have already clicked into another field, the focus stays there.

Each window has three parts:

- The header, with the title. Most windows also have a cross here that closes them.
- The body, which scrolls when it is too long for the window
- The footer, with the buttons on the right

A window that covers the page has these sizes:

- Most windows take at most 85 percent of the height of the browser window. The window that starts a run and a [confirmation window](../04-feedback/03-errors-and-confirmations.md#the-confirmation-window) can take 90 percent.
- On a low screen, the window scrolls, so you can always reach its buttons. The windows that create or edit a connection profile scroll as a whole, with the title and the buttons.
- The window that runs a Suite or a Regression is 960 by 680 px, or 90 percent of a smaller screen. It has two columns, and you can drag the line between them.
- You cannot resize the window itself. Only a floating window, such as the [window of a Block](../../guide/05-workbench/05-block-window.md), has a corner for that.

The window that creates or edits a Suite or a Regression has the fields 'Name', 'Description' and 'Tags'. 'Cancel' is a secondary button, and the button that saves is the primary one.

In 'Settings', a row can have a help line under its label. The control of such a row is centered next to the two lines. A message about a wrong value shows under the control. A screen reader reads it out when it appears or changes.

::: design
| Property | Value |
|----------|-------|
| Width | `sm`: 400px, `md`: 500px, `lg`: 640px, `xl`: 800px, `full`: 100% - 32px |
| Max Height | 85vh; the Run window and a confirmation window 90vh |
| Padding | 24px (`space-6`) |
| Border Radius | 12px (`rounded-xl`) |
| Shadow | `shadow-lg` |
| Backdrop | `--color-bg-overlay` |

**Structure**

- Header: 24px bottom margin, flex with close button
- Body: Scrollable if needed, 24px bottom margin
- Footer: Flex end, button gap 12px

**REQ-5.2.1.6** Shared Blocking Window

Every window that blocks the page comes from one shared part, the Run window, Edit Profile, Create Profile and Copy Values included. The part owns the backdrop, the height limit, the focus and the way a window appears, so a rule changed there holds everywhere (WIN-1).

| Rule | Behavior |
|------|----------|
| Appearing and leaving | The window appears at once and leaves at once, with no fade; only the backdrop fades in (15.9.7). Menus, popovers and tooltips keep their short fades |
| Size | A blocking window has no resize corner. Floating sheets keep theirs |
| Low screen | The window is as high as the shared limit and scrolls inside, so its buttons can always be reached |
| Run window for a Suite or a Regression | 960 by 680px, 90% of a smaller screen, two columns with a line to drag between them (LISTRUN-16, LISTRUN-17) |
| Run window with one column | Keeps its own width and height rule (ENV-3) |
| Edit Profile and Create Profile | Scroll as a whole, title and buttons included |
| Focus | Goes into the window at opening and back to what opened it at closing, unless the person has moved it since |

Other pieces that several pages use are shared the same way: one part remembers the columns of the detail tables, one part draws a section that opens and closes, and one check decides whether a name is cut and needs a tooltip.

> FORM-1 through FORM-38

| Element | Component | Customization |
|---------|-----------|---------------|
| Container | `dialog` | 400px (FORM-5) |
| Form | `form` | react-hook-form + zod |
| Fields | `input`, `textarea`, `select`, `label` | Name, Description, Tags |
| Buttons | `button` | Cancel (secondary), Submit (primary), Delete (destructive, left, edit only) |
:::

### The tag field

::: details
The tag field holds several tags at once. The windows for a connection profile, an environment, a Suite and a Regression have one.

1. Click the field to open the list of tags.
2. Type to search the list, then pick a tag.
3. When no tag matches, pick 'Create' with your text to make a new tag.

Each chosen tag shows in the field with a cross. Click the cross to take the tag away. The keys `Tab`, `Enter` and the arrow keys work in the field too.

A form can set the text that shows while the field is empty. It can also give the field a maximum number of tags, or disable it.

::: design
> `tags-input.tsx`

Multi-select tag input with inline tag creation. Used in Profile and Environment forms.

| Element | Component | Behavior |
|---------|-----------|----------|
| Container | `div` | Input wrapper with border |
| Selected tags | `badge` | Displayed inline with X remove button |
| Trigger | `button` | Opens dropdown/popover |
| Dropdown | `popover` + `command` | Search, filter, select existing tags |
| Create new | `command` item | "Create \"{search}\"" option when no match |
| Keyboard | native | Tab, Enter, Arrow keys navigation |

| Prop | Type | Purpose |
|------|------|---------|
| value | `string[]` | Selected tags |
| availableTags | `string[]` | Suggestions from existing data |
| onChange | `(tags: string[]) => void` | Selection callback |
| disabled | `boolean` | Disable all interactions |
| placeholder | `string` | Input placeholder |
| maxTags | `number` | Optional limit |
:::

## Tooltips and notices

::: basics
A tooltip is a short hint that shows when the pointer is on a control. A notice is a message in the bottom right corner that tells you how an action went.

::: details
Every hint in WAVE is the same tooltip: on a button, a badge, a name that is cut, a lane of a Block or a disabled control. It has a plain surface with an outline, because a color such as blue marks what is selected or the primary action. It works the same everywhere:

- An arrow points at the control that the tooltip describes, because many controls stand only a few pixels apart.
- The tooltip shows above the control. It shows below when it would cover the content of the card that the control is on.
- It is never behind another part of the page.
- It shows after half a second. The hint of a disabled control shows after a tenth of a second, because you want to know why a click did nothing.
- It also shows when you reach the control with the keyboard. It never shows on a touch screen.
- It closes when the pointer leaves the control, or when you press `Esc`.
- A long text, such as a name or a path, wraps to several lines.
- When a key or a mouse action does the same as the control, a small badge in the tooltip names it.

One tooltip is different. When you click the copy icon of the [Console](../../guide/09-run-and-debug/07-console.md#copy-or-download-lines), a tooltip says what you copied. When the copy has only a part of the lines, the tooltip has the link 'Download All'. It then stays open while the pointer is on it, and `Tab` takes you to the link. The download icon beside the copy icon gives you the same file.

::: design
A tooltip is a floating surface, styled from the same family as menus and popovers rather than from an accent color. Accent colors in WAVE carry meaning - selected, primary action - and a hover hint claims neither. The surface is outlined so it holds its shape when it lands over a panel of the same tone, and in the light theme it is filled one step off the page so it separates by shade as well as by edge.

| Property | Value |
|----------|-------|
| Surface | `--color-bg-card` (light) / popover surface (dark) |
| Border | One step stronger than the default border (light); `--color-border-default` at low opacity (dark) |
| Text | `--color-text-primary` |
| Radius | 6px (`rounded-md`) |
| Padding | 5px vertical, 10px horizontal |
| Font size | 12px |
| Shadow | `shadow-md` |
| Arrow | Present, pointing at the trigger, carrying the same fill and outline as the surface |
| Placement | Above the trigger by default; below where the trigger sits at the bottom edge of a card whose own content would be covered |

The arrow is not decoration. Tooltips frequently attach to controls sitting a few pixels apart - the icons in a block's action cluster, a row of table controls - and without an arrow a floating label near three icons does not say which of them it describes.

A tooltip may carry a key badge naming the input that reaches the same action. Badges use the shared key-badge component with its own faint outline, so they stay legible against the tooltip surface instead of dissolving into it. Where the affordance is a mouse gesture rather than a key, the badge carries a pointer glyph and names the gesture. Multiline tooltips wrap and cap their width; the surface, outline and badge treatment are identical.

**One tooltip, one component.** Every hover hint in WAVE - on a button, a badge, a clipped name, a canvas handle, a disabled control - comes from the single shared tooltip. There is no second implementation and no hand-assembled variant at a call site. A product that shows four different hover chips reads as four products.

The component owns the behavior a call site must not re-decide:

| Fixed by the component | Why it is not an option |
|------------------------|-------------------------|
| Appearance | One surface, or the convergence is undone at the first call site that disagrees |
| Stacking above other layers | A tooltip that can be covered is a bug, not a preference |
| Escape dismisses | Consistent escape behavior across every overlay in the product |
| Closes when the pointer leaves the trigger | The popup is a label, not a surface to move onto |

**The one exception** (SHELL-7e): The tooltip of Copy logs in the console opens on the click, to say what was copied. After a partial copy it holds the link `Download All`, so it stays open while the pointer is on it, Tab reaches the link and Escape closes it. The same download is always offered by the Download logs button beside it, so nothing depends on the tooltip.

What a call site may choose:

| Option | Purpose |
|--------|---------|
| Reveal delay | One default for ordinary hints; a shorter one for disabled or inert controls, where the user is asking why a click did nothing and the answer must arrive quickly |
| Side and alignment | So a tooltip near an edge, or below a control whose own label sits above it, points the right way |
| Wide wrapping variant | For content of unbounded length - entity names, paths, breadcrumb segments - which would otherwise render as a screen-wide ribbon |
| No content means no tooltip | Passing empty content renders the trigger untouched, so "show only when there is something to say" needs no conditional at the call site |

The default reveal delay is half a second, and the shorter one is a tenth of a second.

A tooltip also shows when its trigger gets the focus from the keyboard. It never shows on a touch screen.
:::

### Notices

::: details
A notice, which the code calls a toast, shows in the bottom right corner, 16 px from both edges. It is 320 to 400 px wide, slides up and fades in. A notice of a success or with information closes by itself after 5 seconds. A notice of an error or a warning stays until you close it.

Several notices lie in a pile with three cards in view, and the pile opens into a stack. [Notices](../04-feedback/01-notices.md) tells the rest.

::: design
| Property | Value |
|----------|-------|
| Position | Bottom-right, 16px from edges |
| Width | 400px max, 320px min |
| Padding | 16px |
| Border Radius | 8px (`rounded-lg`) |
| Shadow | `shadow-lg` |
| Animation | Slide up + fade in (300ms) |
| Auto-dismiss | Success and info only: 5000ms (configurable), with a bar of the time left that stands still while the pile is open; errors and warnings stay until closed |
| Stack | Open: 8px gap between toasts. At rest: a pile, each card 8px up and left of the one in front, three cards seen |
:::

## The sidebar

::: basics
The sidebar takes you to each part of WAVE. Collapse it, and only the icons stay. The button at its bottom brings the labels back.

::: details
The sidebar is for navigation only, so it has no search box. It is 200 px wide. Collapsed, it is 56 px wide and shows only the icons. It opens and closes at once, with no motion. The button that expands it again is always at its bottom.

The page that you are on has a blue background in the sidebar. [Find your way around](../../guide/04-find-your-way-around.md) tells what each item opens.

::: design
| Property | Value |
|----------|-------|
| Width (expanded) | 200px |
| Width (collapsed) | 56px |
| Item Height | 40px |
| Item Padding | 12px horizontal |
| Item Border Radius | 6px (`rounded-md`) |
| Active Indicator | Background `--sidebar-primary`, icon and label `--sidebar-primary-foreground` |
| Icon Size | 20px |
| Transition | None on opening and closing (SHELL-11) |

The sidebar carries navigation only. It holds no search field: a search box that accepts text and does nothing teaches the reader that the product is unfinished. Collapsing the sidebar hides labels, never the way back - the expand control lives at the bottom of the rail.
:::

## Pointer, focus and selection

::: basics
A card, a row or a menu item changes when the pointer is on it. This works the same on every page, in both themes.

::: details
Each state for the pointer, the focus and the selection shows in both themes. A component that reacts in one place reacts in every place.

| Part of the page | What changes under the pointer |
|---|---|
| A card that you can click, also on the Dashboard | The shadow, the background or both |
| An item of a menu | The background |
| A row of a table | The background |

The headers of the groups in the Variable Manager have a light tint of their own all the time.

A selected Block on the canvas gets a dashed outline. Its border does not change. [Icons, canvas and tokens](04-icons-canvas-and-tokens.md#blocks-and-connections) tells more about Blocks.

::: design
**REQ-5.2.1.7** Interaction States Draw Everywhere

Every hover, focus and selected state this section defines draws on every surface that uses it, in both themes. A color the design system names is a theme token, and its hover and focus variants work wherever the plain color works, so no card, menu item or row shows a hover style in one place and nothing in another. The selected state of a block on the canvas is its dashed outline ([Icons, canvas and tokens](04-icons-canvas-and-tokens.md)), never a border change.

**REQ-5.2.1.9** Hover and Resting Tints

| Surface | State | Style |
|---------|-------|-------|
| Interactive card (Dashboard cards included) | Hover | Background `--color-bg-subtle`, shadow `shadow-md` ([Cards](#cards)) |
| Dropdown menu item | Hover | Background `--color-bg-subtle` |
| Table row | Hover | Background `--color-bg-subtle` ([Tables](#tables)) |
| Variable Manager group header | Rest | Background `--color-bg-subtle` at 40 percent, border `--color-border-default` at 40 percent |
:::

::: design
## Design decisions

### Code editor fields

| ID | Decision |
|----|----------|
| GEN-6 | A code editor field never shares the background of the dialog or sheet that holds it: it stands apart from it, as the dark theme's gray editor does on its black dialog |

### Rows of the settings pages

| ID | Decision |
|----|----------|
| NET-11 | A settings row with a help line centers its control vertically against the label and the help line. It is a rule of the shared settings row, so it holds on every page that uses the row: the Network pages, the Secret Masking rows in General and the MCP Server rows. The rule touches only rows with a help line. A message under a row's control is read out by a screen reader when it appears or changes, and stays attached to its control. |
:::
