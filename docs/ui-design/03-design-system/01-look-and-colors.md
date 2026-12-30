# Look and colors

::: basics
WAVE has a calm, clean look that shows much information on one screen. It has a light and a dark theme, and each color has a fixed use.

::: details
This page describes the look of WAVE and the colors that it uses. The design system is the one source for all visual decisions. Each color is a design token: a name with one value in the light theme and one in the dark theme.

::: design
This document defines the complete visual design system for WAVE. Every value is concrete and directly usable during implementation. This is THE source of truth for all frontend visual decisions.

All colors are defined with exact hex values. CSS custom property names are provided for implementation.
:::

## The look

::: basics
WAVE is for test engineers who work in it for hours. So the data comes first, and text is easy to read. Nothing on the screen is there only to decorate.

::: details
Test engineers spend hours in WAVE to design, run and study complex Tests. So these rules hold for every screen:

- Much information on one screen is better than large empty areas.
- Text that is easy to read is more important than decoration.
- A clear function is more important than a beautiful effect.
- The parts of the UI stay in the background, and the data is in front.
- The look is modern and professional, but not cold or boring.
- Every visual part has a purpose.

Three other products show what WAVE takes as an example:

::: design
**"A clean, data-dense engineering tool with subtle depth and exceptional readability."**

WAVE is built for test engineers who spend hours designing, executing, and analyzing complex workflows. The interface prioritizes:

- **Information density** over whitespace-heavy minimalism
- **Readability** over decorative elements
- **Functional clarity** over aesthetic flourish
- **Quiet confidence** over attention-seeking UI

::: details design
| Application | What to Adopt |
|-------------|---------------|
| **Linear** | Subtle gradients, bold typography hierarchy, keyboard-first interactions, polished dark mode option |
| **VS Code** | Data-dense layouts, syntax highlighting palette, panel-based workspace, command palette |
| **Vercel Dashboard** | Clean card layouts, status indicators, execution timeline visualization |

::: design
- **Minimal chrome, maximum content** - UI elements fade into background; data takes center stage
- **Professional, not corporate** - Modern and polished without being sterile or boring
- **Functional beauty** - Every visual element serves a purpose; decoration is functionality
:::

## Light and dark theme

::: basics
The light theme is the main one. The dark theme does the same job, for people who like it better or who work in low light.

::: details
The light theme is the primary theme, because it is the easiest to read. The dark theme is fully supported, for people who like it better or who work in low light.

Both themes have the same set of colors, with the same names and the same uses. Only the values differ. To change the theme, see [Find your way around](../../guide/04-find-your-way-around.md).

::: design
Light mode is the primary theme for WAVE, providing optimal readability and a clean, professional appearance. Dark mode is fully supported as an alternative for user preference or low-light environments.
:::

## Backgrounds and borders

::: basics
In the light theme, the page is white. In the dark theme, it is almost black. Cards and the item under the pointer have a slightly different shade, so you can tell them from the page.

::: details
| Background | Where you see it |
|---|---|
| Page | Behind everything: white in the light theme, almost black in the dark theme |
| Card | Cards, panels and sidebars |
| Elevated | Menus and windows that open over the page |
| Overlay | The dark layer behind an open window |
| Subtle | The row or item under the pointer |
| Muted | Disabled parts, and lines that divide |

Borders have three strengths:

| Border | Where you see it |
|---|---|
| Default | Around cards, and as a line between parts |
| Subtle | Light lines that separate |
| Strong | A field under the pointer, and the card of a Block on the canvas |

::: design
### Backgrounds and borders in the light theme

**Background Colors**

| Token | Hex | CSS Variable | Usage |
|-------|-----|--------------|-------|
| Background Page | `#FFFFFF` | `--color-bg-page` | Main page background |
| Background Card | `#FAFAFA` | `--color-bg-card` | Cards, panels, sidebars |
| Background Elevated | `#FFFFFF` | `--color-bg-elevated` | Dropdowns, popovers, modals |
| Background Overlay | `#00000066` | `--color-bg-overlay` | Modal backdrop (40% opacity) |
| Background Subtle | `#F4F4F5` | `--color-bg-subtle` | Hover states |
| Background Muted | `#E4E4E7` | `--color-bg-muted` | Disabled backgrounds, dividers |

**Border Colors**

| Token | Hex | CSS Variable | Usage |
|-------|-----|--------------|-------|
| Border Default | `#E4E4E7` | `--color-border-default` | Card borders, dividers |
| Border Subtle | `#F4F4F5` | `--color-border-subtle` | Subtle separators |
| Border Strong | `#A1A1AA` | `--color-border-strong` | Input hover borders, active states |

### Backgrounds and borders in the dark theme

**Background Colors**

| Token | Hex | CSS Variable | Usage |
|-------|-----|--------------|-------|
| Background Page | `#09090B` | `--color-bg-page` | Main page background |
| Background Card | `#0F0F12` | `--color-bg-card` | Cards, panels, sidebars |
| Background Elevated | `#18181B` | `--color-bg-elevated` | Dropdowns, popovers, modals |
| Background Overlay | `#000000CC` | `--color-bg-overlay` | Modal backdrop (80% opacity) |
| Background Subtle | `#1A1A1E` | `--color-bg-subtle` | Hover states |
| Background Muted | `#27272A` | `--color-bg-muted` | Disabled backgrounds, dividers |

**Border Colors**

| Token | Hex | CSS Variable | Usage |
|-------|-----|--------------|-------|
| Border Default | `#27272A` | `--color-border-default` | Card borders, dividers |
| Border Subtle | `#1F1F23` | `--color-border-subtle` | Subtle separators |
| Border Strong | `#3F3F46` | `--color-border-strong` | Input hover borders, active states |
:::

## Text

::: basics
Important text has the strongest color. Hints and disabled text are paler.

::: details
| Text | What it is for |
|---|---|
| Primary | Headings and important text |
| Secondary | Body text and descriptions |
| Muted | Hints, and the example text in an empty field |
| Disabled | Parts that you cannot use. Its contrast is low on purpose. |

::: design
### Text in the light theme

**Text Colors**

| Token | Hex | CSS Variable | Usage | Contrast on #FFFFFF |
|-------|-----|--------------|-------|---------------------|
| Text Primary | `#09090B` | `--color-text-primary` | Headings, important text | 19.5:1 ✓ |
| Text Secondary | `#3F3F46` | `--color-text-secondary` | Body text, descriptions | 10.4:1 ✓ |
| Text Muted | `#71717A` | `--color-text-muted` | Placeholders, hints | 4.6:1 ✓ |
| Text Disabled | `#A1A1AA` | `--color-text-disabled` | Disabled states | 2.6:1 (decorative) |

### Text in the dark theme

**Text Colors**

| Token | Hex | CSS Variable | Usage | Contrast on #09090B |
|-------|-----|--------------|-------|---------------------|
| Text Primary | `#FAFAFA` | `--color-text-primary` | Headings, important text | 19.5:1 ✓ |
| Text Secondary | `#A1A1AA` | `--color-text-secondary` | Body text, descriptions | 7.2:1 ✓ |
| Text Muted | `#71717A` | `--color-text-muted` | Placeholders, hints | 4.6:1 ✓ |
| Text Disabled | `#52525B` | `--color-text-disabled` | Disabled states | 3.2:1 (decorative) |
:::

## Blue for actions

::: basics
Blue marks what you can click and what is active. For example, the main button of a page is blue, and so are its links.

::: details
| When | What you see |
|---|---|
| At rest | Blue on primary buttons, links and active parts |
| Under the pointer | On a primary button, a darker blue in the light theme and a lighter blue in the dark theme |
| Selected | A blue background, such as the page that you are on in the sidebar |

::: design
### Blue in the light theme

**Primary Accent (Blue)**

| Token | Hex | CSS Variable | Usage | Contrast on #FFFFFF |
|-------|-----|--------------|-------|---------------------|
| Primary Default | `#2563EB` | `--color-primary` | Buttons, links, active states | 5.3:1 ✓ |
| Primary Hover | `#1D4ED8` | `--color-primary-hover` | Hover states | 6.6:1 ✓ |
| Primary Active | `#1E40AF` | `--color-primary-active` | Pressed states | 8.2:1 ✓ |
| Primary Muted | `#DBEAFE` | `--color-primary-muted` | Selected backgrounds | - |

### Blue in the dark theme

**Primary Accent (Blue)**

| Token | Hex | CSS Variable | Usage | Contrast on #09090B |
|-------|-----|--------------|-------|---------------------|
| Primary Default | `#3B82F6` | `--color-primary` | Buttons, links, active states | 4.7:1 ✓ |
| Primary Hover | `#60A5FA` | `--color-primary-hover` | Hover states | 6.8:1 ✓ |
| Primary Active | `#2563EB` | `--color-primary-active` | Pressed states | 4.0:1 (large text) |
| Primary Muted | `#1E3A5F` | `--color-primary-muted` | Selected backgrounds | - |
:::

## Colors with a meaning

::: basics
Green means success, amber means a warning, red means an error, and cyan gives information.

::: details
| Color | What it means |
|---|---|
| Green | Success |
| Amber | Warning |
| Red | Error |
| Cyan | Information |

Each of the four has one color for the background of an alert, one for its text and one for its border. In the light theme, the background is pale. In the dark theme, the background is dark and the text is bright.

The [notices](../04-feedback/01-notices.md) in the corner of the screen and the [rings of a run](04-icons-canvas-and-tokens.md#colors-of-a-run) use green, amber and red in the same way.

::: design
### Meaning in the light theme

**Semantic Colors - Success (Green)**

| Token | Hex | CSS Variable | Usage |
|-------|-----|--------------|-------|
| Success Background | `#DCFCE7` | `--color-success-bg` | Success alert background |
| Success Text | `#166534` | `--color-success-text` | Success messages (6.4:1 ✓) |
| Success Border | `#86EFAC` | `--color-success-border` | Success alert border |

**Semantic Colors - Warning (Amber)**

| Token | Hex | CSS Variable | Usage |
|-------|-----|--------------|-------|
| Warning Background | `#FEF3C7` | `--color-warning-bg` | Warning alert background |
| Warning Text | `#92400E` | `--color-warning-text` | Warning messages (5.8:1 ✓) |
| Warning Border | `#FCD34D` | `--color-warning-border` | Warning alert border |

**Semantic Colors - Error (Red)**

| Token | Hex | CSS Variable | Usage |
|-------|-----|--------------|-------|
| Error Background | `#FEE2E2` | `--color-error-bg` | Error alert background |
| Error Text | `#991B1B` | `--color-error-text` | Error messages (7.1:1 ✓) |
| Error Border | `#FCA5A5` | `--color-error-border` | Error alert border |

**Semantic Colors - Info (Cyan)**

| Token | Hex | CSS Variable | Usage |
|-------|-----|--------------|-------|
| Info Background | `#CFFAFE` | `--color-info-bg` | Info alert background |
| Info Text | `#155E75` | `--color-info-text` | Info messages (5.7:1 ✓) |
| Info Border | `#67E8F9` | `--color-info-border` | Info alert border |

### Meaning in the dark theme

**Semantic Colors - Success (Green)**

| Token | Hex | CSS Variable | Usage |
|-------|-----|--------------|-------|
| Success Background | `#052E16` | `--color-success-bg` | Success alert background |
| Success Text | `#4ADE80` | `--color-success-text` | Success messages (7.8:1 ✓) |
| Success Border | `#166534` | `--color-success-border` | Success alert border |

**Semantic Colors - Warning (Amber)**

| Token | Hex | CSS Variable | Usage |
|-------|-----|--------------|-------|
| Warning Background | `#422006` | `--color-warning-bg` | Warning alert background |
| Warning Text | `#FBBF24` | `--color-warning-text` | Warning messages (9.4:1 ✓) |
| Warning Border | `#92400E` | `--color-warning-border` | Warning alert border |

**Semantic Colors - Error (Red)**

| Token | Hex | CSS Variable | Usage |
|-------|-----|--------------|-------|
| Error Background | `#450A0A` | `--color-error-bg` | Error alert background |
| Error Text | `#F87171` | `--color-error-text` | Error messages (6.2:1 ✓) |
| Error Border | `#991B1B` | `--color-error-border` | Error alert border |

**Semantic Colors - Info (Cyan)**

| Token | Hex | CSS Variable | Usage |
|-------|-----|--------------|-------|
| Info Background | `#083344` | `--color-info-bg` | Info alert background |
| Info Text | `#22D3EE` | `--color-info-text` | Info messages (8.9:1 ✓) |
| Info Border | `#155E75` | `--color-info-border` | Info alert border |
:::

## Colors in code

::: basics
In code, each kind of word has its own color. For example, keywords are purple and the names of functions are blue.

::: details
The editors use these colors:

| Part of the code | Color |
|---|---|
| Keywords and control flow | Purple |
| Names of functions | Blue |
| Variables | Almost black in the light theme, almost white in the dark theme |

In the dark theme, strings are green and comments are gray. Its shades are lighter than those of the light theme.

::: design
**Syntax Highlighting (Light Theme)**

| Token | Hex | CSS Variable | Usage |
|-------|-----|--------------|-------|
| Syntax Keyword | `#7C3AED` | `--color-syntax-keyword` | Keywords, control flow |
| Syntax String | `#059669` | `--color-syntax-string` | String literals |
| Syntax Number | `#DB2777` | `--color-syntax-number` | Numbers, constants |
| Syntax Function | `#2563EB` | `--color-syntax-function` | Function names |
| Syntax Variable | `#09090B` | `--color-syntax-variable` | Variables, identifiers |
| Syntax Comment | `#6B7280` | `--color-syntax-comment` | Comments |
| Syntax Type | `#D97706` | `--color-syntax-type` | Types, classes |
| Syntax Operator | `#475569` | `--color-syntax-operator` | Operators, punctuation |
| Syntax Property | `#0891B2` | `--color-syntax-property` | Object properties, attributes |
| Syntax Tag | `#DB2777` | `--color-syntax-tag` | HTML/XML tags |

**Syntax Highlighting (Dark Theme)**

| Token | Hex | CSS Variable | Usage |
|-------|-----|--------------|-------|
| Syntax Keyword | `#C084FC` | `--color-syntax-keyword` | Keywords, control flow |
| Syntax String | `#86EFAC` | `--color-syntax-string` | String literals |
| Syntax Number | `#FDA4AF` | `--color-syntax-number` | Numbers, constants |
| Syntax Function | `#60A5FA` | `--color-syntax-function` | Function names |
| Syntax Variable | `#F9FAFB` | `--color-syntax-variable` | Variables, identifiers |
| Syntax Comment | `#6B7280` | `--color-syntax-comment` | Comments |
| Syntax Type | `#FBBF24` | `--color-syntax-type` | Types, classes |
| Syntax Operator | `#94A3B8` | `--color-syntax-operator` | Operators, punctuation |
| Syntax Property | `#67E8F9` | `--color-syntax-property` | Object properties, attributes |
| Syntax Tag | `#F472B6` | `--color-syntax-tag` | HTML/XML tags |
:::

::: design
## Design decisions

| ID | Decision |
|----|----------|
| GEN-4 | Dark theme: #FAFAFA for primary text |
:::
