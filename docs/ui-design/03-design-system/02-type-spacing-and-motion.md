# Type, spacing and motion

::: basics
WAVE uses two kinds of font: one for the text on the screen, and one for code. Text sizes, gaps, corners, shadows and motion each have a fixed scale.

::: details
WAVE asks the browser for two kinds of font:

- **Text and headings**: Plus Jakarta Sans, which has clean, simple shapes.
- **Code**: A font whose characters all have the same width, such as JetBrains Mono. It makes characters that look alike easy to tell apart.

When your computer does not have a font, the browser takes the next one from a list, down to a font of the system.

When a long heading takes more than one line, its lines get about the same length. So no single word is left alone on the last line.

::: design
WAVE uses these fonts:

| Usage | Font Stack |
|-------|------------|
| Body (UI and headings) | `"Plus Jakarta Sans", system-ui, -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif` |
| Monospace (Code) | `"JetBrains Mono", "Fira Code", "SF Mono", Consolas, monospace` |

**Font Pairing Rationale:**
- **Plus Jakarta Sans**: Clean geometric sans-serif, excellent for UI text and headings
- **JetBrains Mono**: Purpose-built for code with ligatures and clear character distinction

**Heading Wrapping**: A heading that wraps onto more than one line balances its lines, so no single word is left alone on the last line.
:::

## Text sizes and weights

::: basics
Text has eight sizes and four weights. Page titles are big, body text is smaller, and badges have the smallest text. Headings and buttons are bolder than body text.

::: details
The design has eight sizes, from the smallest to the biggest text:

| Size | What it is for |
|---|---|
| 1, the smallest | Badges and captions |
| 2 | Secondary text, table cells and input fields |
| 3 | Body text. This is the base size. |
| 4 | Subheadings |
| 5 | Titles of sections |
| 6 | Titles of pages |
| 7 | Hero text |
| 8, the biggest | Display text |

It has four weights, from the lightest to the boldest text:

| Weight | What it is for |
|---|---|
| Normal | Body text and descriptions |
| Medium | Labels and navigation |
| Semibold | Headings, buttons and emphasis |
| Bold | Strong emphasis and alerts |

::: design
Base size: `16px` (1rem)

| Token | Size (rem) | Size (px) | Line Height | Letter Spacing | Usage |
|-------|------------|-----------|-------------|----------------|-------|
| `text-xs` | 0.75rem | 12px | 1.5 (18px) | 0.01em | Badges, captions |
| `text-sm` | 0.875rem | 14px | 1.5 (21px) | 0 | Secondary text, table cells, inputs |
| `text-base` | 1rem | 16px | 1.5 (24px) | 0 | Body text |
| `text-lg` | 1.125rem | 18px | 1.5 (27px) | -0.01em | Subheadings |
| `text-xl` | 1.25rem | 20px | 1.4 (28px) | -0.01em | Section titles |
| `text-2xl` | 1.5rem | 24px | 1.3 (31px) | -0.02em | Page titles |
| `text-3xl` | 1.875rem | 30px | 1.25 (38px) | -0.02em | Hero text |
| `text-4xl` | 2.25rem | 36px | 1.2 (43px) | -0.02em | Display text |

| Token | Weight | Usage |
|-------|--------|-------|
| `font-normal` | 400 | Body text, descriptions |
| `font-medium` | 500 | Labels, table headers, navigation |
| `font-semibold` | 600 | Headings, buttons, emphasis |
| `font-bold` | 700 | Strong emphasis, alerts |
:::

## Text in code and editors

::: basics
Code is a little smaller than body text, so more of it fits on the screen.

::: details
The editors for code and configuration use a font for code in a slightly smaller size, so more lines fit. Code inside a sentence is also a little smaller than the words around it.

The [Console](../../guide/09-run-and-debug/07-console.md) has a setting of its own for the text size.

::: design
Code and configuration editors use monospace font at slightly smaller sizes for density:

| Context | Size | Line Height |
|---------|------|-------------|
| Inline code | 0.875em | inherit |
| Code blocks | 14px | 1.6 (22px) |
| Editor panels | 13px | 1.5 (20px) |
| Terminal output | 13px | 1.4 (18px) |
:::

## Spacing

::: basics
Things that belong together are close to each other. Things that do not belong together have a bigger gap.

::: details
The design has one scale of 15 steps for gaps, which is built on one small base unit.

- Items that belong together have a small gap. Other items have a gap of about twice that size.
- Sections have a bigger gap, and so does the margin of a page.
- A card has a normal form, and a compact form with less space inside. A window has more space inside than a card.
- Buttons and input fields have the same space above and below their text. A button has more space at its sides.

::: design
Base unit: `4px`

| Token | Value | Pixels | Usage |
|-------|-------|--------|-------|
| `space-0` | 0 | 0px | Reset |
| `space-0.5` | 0.125rem | 2px | Tight inline spacing |
| `space-1` | 0.25rem | 4px | Icon gaps, tight padding |
| `space-1.5` | 0.375rem | 6px | Compact elements |
| `space-2` | 0.5rem | 8px | Button padding (y), input padding |
| `space-3` | 0.75rem | 12px | Card padding (compact), gaps |
| `space-4` | 1rem | 16px | Card padding (default), section gaps |
| `space-5` | 1.25rem | 20px | Medium gaps |
| `space-6` | 1.5rem | 24px | Section padding, large gaps |
| `space-8` | 2rem | 32px | Page margins, major sections |
| `space-10` | 2.5rem | 40px | Hero spacing |
| `space-12` | 3rem | 48px | Large section dividers |
| `space-16` | 4rem | 64px | Page-level spacing |
| `space-20` | 5rem | 80px | Extra large spacing |
| `space-24` | 6rem | 96px | Maximum spacing |

| Context | Recommended Spacing |
|---------|---------------------|
| Button padding | `space-2` (8px) vertical, `space-4` (16px) horizontal |
| Input padding | `space-2` (8px) vertical, `space-3` (12px) horizontal |
| Card padding | `space-4` (16px) default, `space-3` (12px) compact |
| Modal padding | `space-6` (24px) |
| Section gaps | `space-6` (24px) to `space-8` (32px) |
| Page margins | `space-8` (32px) |
| Related items gap | `space-2` (8px) to `space-3` (12px) |
| Unrelated items gap | `space-4` (16px) to `space-6` (24px) |
:::

## Rounded corners

::: basics
Most corners in WAVE are a little round. Tags are fully round at their ends, and tables have sharp corners.

::: details
| Corners | Where you see them |
|---|---|
| Sharp | Tables |
| A little round | Input fields, buttons and menus |
| Rounder | Cards, and the notices in the corner of the screen |
| Fully round | Tags, and most badges |

::: design
| Token | Value | Pixels | Usage |
|-------|-------|--------|-------|
| `rounded-none` | 0 | 0px | Sharp corners (tables, code blocks) |
| `rounded-sm` | 0.125rem | 2px | Subtle rounding |
| `rounded` | 0.25rem | 4px | Inputs |
| `rounded-md` | 0.375rem | 6px | Buttons |
| `rounded-lg` | 0.5rem | 8px | Modals, large cards |
| `rounded-xl` | 0.75rem | 12px | Feature cards, hero elements |
| `rounded-2xl` | 1rem | 16px | Large containers |
| `rounded-full` | 9999px | pill | Badges, avatars, pills |

| Component | Border Radius |
|-----------|---------------|
| Buttons | `rounded-md` (6px) |
| Inputs | `rounded` (4px) |
| Cards | `rounded-lg` (8px) |
| Modals | `rounded-xl` (12px) |
| Dropdowns | `rounded-md` (6px) |
| Tags/Badges | `rounded-full` (pill) |
| Avatars | `rounded-full` (circle) |
| Toast notifications | `rounded-lg` (8px) |
:::

## Shadows

::: basics
A shadow shows that a thing is above the page, such as an open menu or window.

::: details
| Part | Shadow |
|---|---|
| Button | None. A button stands out by its color. |
| Card that you can click | Medium while the pointer is on it |
| Menu | Medium |
| Window, or a notice in the corner of the screen | Large |

In the dark theme, shadows matter less. There, a menu stands out from the page by its lighter background.

::: design
Shadows provide subtle depth. In dark mode, shadows are de-emphasized; elevation is conveyed through background color differences.

| Token | CSS Value | Usage |
|-------|-----------|-------|
| `shadow-none` | `none` | Flat elements |
| `shadow-sm` | `0 1px 2px 0 rgb(0 0 0 / 0.05)` | Subtle lift |
| `shadow` | `0 1px 3px 0 rgb(0 0 0 / 0.1), 0 1px 2px -1px rgb(0 0 0 / 0.1)` | Cards |
| `shadow-md` | `0 4px 6px -1px rgb(0 0 0 / 0.1), 0 2px 4px -2px rgb(0 0 0 / 0.1)` | Dropdowns, popovers |
| `shadow-lg` | `0 10px 15px -3px rgb(0 0 0 / 0.1), 0 4px 6px -4px rgb(0 0 0 / 0.1)` | Modals |
| `shadow-xl` | `0 20px 25px -5px rgb(0 0 0 / 0.1), 0 8px 10px -6px rgb(0 0 0 / 0.1)` | Floating sheets |

| Token | CSS Value | Usage |
|-------|-----------|-------|
| `shadow-none` | `none` | Flat elements |
| `shadow-sm` | `0 1px 2px 0 rgb(0 0 0 / 0.3)` | Subtle lift |
| `shadow` | `0 1px 3px 0 rgb(0 0 0 / 0.4), 0 1px 2px -1px rgb(0 0 0 / 0.4)` | Cards |
| `shadow-md` | `0 4px 6px -1px rgb(0 0 0 / 0.5), 0 2px 4px -2px rgb(0 0 0 / 0.5)` | Dropdowns |
| `shadow-lg` | `0 10px 15px -3px rgb(0 0 0 / 0.6), 0 4px 6px -4px rgb(0 0 0 / 0.6)` | Modals |
| `shadow-xl` | `0 20px 25px -5px rgb(0 0 0 / 0.7), 0 8px 10px -6px rgb(0 0 0 / 0.7)` | Floating sheets |

| Element | Shadow Level |
|---------|--------------|
| Cards (resting) | `shadow-sm` or `shadow` |
| Cards (hover) | `shadow-md` |
| Buttons | `shadow-none` (rely on color) |
| Dropdowns/Popovers | `shadow-md` |
| Modals | `shadow-lg` |
| Toast notifications | `shadow-lg` |
:::

## Motion

::: basics
Motion in WAVE is short: most of it takes 300 milliseconds or less. For example, a menu grows as it opens, and a notice slides into the corner of the screen.

::: details
| What moves | How | Time |
|---|---|---|
| A part under the pointer | Its color changes. | 150 ms |
| A menu | It grows and fades in. | 200 ms or less |
| A window | The window opens at once. Only the layer behind it fades in. | 200 ms |
| The sidebar | It opens and closes at once. | None |
| A notice in the corner of the screen | It slides and fades in. | 300 ms |
| A spinner, while something loads | It turns all the time. | 1 second for each turn |

Most motion starts and ends slowly. A notice starts fast and ends slowly when it appears, and does the opposite when it goes away. [Notices](../04-feedback/01-notices.md) tells more about notices, and [Loading and empty states](../04-feedback/02-loading-and-empty-states.md) about spinners.

::: design
| Token | Duration | Usage |
|-------|----------|-------|
| `duration-75` | 75ms | Micro-interactions (checkbox) |
| `duration-100` | 100ms | Quick feedback (button press) |
| `duration-150` | 150ms | Default transitions (hover states) |
| `duration-200` | 200ms | Dropdowns, popovers |
| `duration-300` | 300ms | Toasts |
| `duration-500` | 500ms | Page transitions |

| Token | CSS Value | Usage |
|-------|-----------|-------|
| `ease-linear` | `linear` | Progress bars |
| `ease-in` | `cubic-bezier(0.4, 0, 1, 1)` | Exit animations |
| `ease-out` | `cubic-bezier(0, 0, 0.2, 1)` | Enter animations |
| `ease-in-out` | `cubic-bezier(0.4, 0, 0.2, 1)` | Default easing |
| `ease-bounce` | `cubic-bezier(0.34, 1.56, 0.64, 1)` | Playful emphasis (sparingly) |

```css
transition: all 150ms cubic-bezier(0.4, 0, 0.2, 1);
```

| Element | Animation |
|---------|-----------|
| Hover states | Color/background transitions (150ms) |
| Focus rings | Opacity fade (150ms) |
| Dropdowns | Scale + opacity (200ms) |
| Modals | None on the window, which appears at once; the backdrop fades in (200ms) |
| Navigation sidebar | None, it opens and closes at once (SHELL-11); hover colors keep their transition |
| Toasts | Slide in + opacity (300ms) |
| Loading spinners | Continuous rotation (1000ms) |
| Skeleton loaders | Shimmer effect (1500ms) |
:::

## Turn motion off

::: basics
Your system has a setting to reduce motion. When it is on, the screen changes at once, and almost nothing moves.

::: details
WAVE follows the setting for reduced motion of your system. When the setting is on, nothing moves, and a spinner stands still. Only a notice in the corner of the screen still fades in and out, and its time bar still gets shorter.

A large image that loads never has motion, whatever the setting is.

::: design
- Layout shifts (avoid CLS)
- Large images loading
- Initial page render
- Any animation when `prefers-reduced-motion: reduce` is set, except that toasts still fade and their time bar still shrinks

```css
@media (prefers-reduced-motion: reduce) {
  *, *::before, *::after {
    animation-duration: 0.01ms !important;
    animation-iteration-count: 1 !important;
    transition-duration: 0.01ms !important;
  }
}
```
:::

::: design
## Design decisions

| ID | Decision |
|----|----------|
| GEN-5 | All spacing on 4px grid |
:::
