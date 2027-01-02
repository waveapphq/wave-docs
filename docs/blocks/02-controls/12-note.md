# Note

::: basics
A Note is a sticky note on the canvas. Write in it what a part of the Test does, what is still to do, or what others must know.

A Note changes nothing in a run.

::: details
A Note is a card with your own text and a color. It is in the group 'Misc' of the [Tools Palette](../../guide/05-workbench/02-tools-palette.md). Use it to:

- Explain a difficult part of the flow, right beside its Blocks.
- Mark a part that is not finished.
- Leave instructions or a warning for other people who open the Test.
- Give the sections of a large Test a title, so that you find them fast.

A Note has no window with settings. You change its text and its color on the canvas.

::: design
The note control is a canvas annotation element that serves as visual documentation within workflows. It belongs to the `misc` category - a dedicated palette group for non-executable utility elements. The note does no work of its own: it has an input and an output handle so it can sit in a flow as a placeholder for a future block, and the run passes straight through it.

**Control Purpose and Use Cases**: The note control allows test designers to annotate workflows with contextual information directly on the canvas. Primary use cases include documenting complex flow logic near the relevant blocks, marking TODO or placeholder areas in workflows under construction, providing instructions or caveats for other team members viewing the workflow, and labeling sections of large workflows for navigation clarity. Notes are visible in the canvas and do nothing when a run passes through them.

**Category and Palette Placement**: The note is the first control in the `misc` category, which appears as the last group inside CONTROLS in the block palette, above PLUGINS. The category uses slate coloring (`text-slate-400`) to convey its utility/non-executable nature.

The Note is a free-form annotation card on the canvas, visually distinct from execution-bearing blocks. It serves as a sticky-note style element for documenting workflows, marking TODOs, or labeling sections of complex flows. The Note is the single explicit exception to the canonical element-node visual structure ([Blocks on the canvas](../../guide/05-workbench/04-blocks-on-the-canvas.md)): it has no cog button and no dig-in glyph, and its persistent status bar morphs between an idle layout and an edit layout. All other rules from [Blocks on the canvas](../../guide/05-workbench/04-blocks-on-the-canvas.md) (persistent status bar always visible, badges left / actions right, selection halo only) apply unchanged.
:::

## Write in a Note

::: basics
Double-click the Note, type your text, and click the green check to keep it. Click the red cross to go back to the old text.

::: details
1. Double-click the text of the Note, or open its `⋮` menu and pick 'Edit'. The border changes from a dashed line to a solid blue line.
2. Type your text. It can have more than one line.
3. Click the green check to keep the text, or the red cross to go back to the old text. `Esc` does the same as the red cross.

Only the green check keeps your text. There is no key for it.

The box grows while you type, with no height limit. When the text is taller than the card, you scroll inside the card. You can still scroll and move the canvas while you write.

A Note can stay empty. It then shows the gray words `Add your note here…`.

When a Note has the focus, `Enter` or `Space` selects it. A selected Note has a second dashed line, outside its border.

::: design
**Modes and Transitions**: A Note has two modes; selection is a state inside either mode and only changes the halo.

| Mode | Border | Persistent status bar contents | Trigger to enter |
|------|--------|--------------------------------|------------------|
| Idle | Dashed, color preset's muted border | Kebab only | Default; also entered when leaving Edit |
| Edit | Solid 2 px blue | Color picker (left); accept (green check) + cancel (red X) (right) | Double-click body or More options (kebab) > Edit; Enter or Space on a focused Note selects it |

Selection in either mode adds the dashed halo from [Blocks on the canvas](../../guide/05-workbench/04-blocks-on-the-canvas.md); it does not change the bar's contents or the body border. Idle mode and Edit mode differ in both bar contents and body border simultaneously - this is the single allowed chrome morph and applies only to Notes.

**Status bar (edit)**: Same 32-pixel slim bar, same color tint. The left cluster shows a single color-dot button - clicking opens a vertical dropdown of all five color presets as labeled swatches. The right cluster shows an accept button (green check) and a cancel button (red X). Accept commits the textarea contents and returns to Idle; Cancel restores the text only and returns to Idle. A color picked in Edit mode applies at once and stays after Cancel. Escape on the textarea is equivalent to Cancel; nothing on the textarea is equivalent to Accept until the user activates the accept button.

**Inline Text Editing**: Entering Edit mode focuses an in-place textarea over the body. The textarea expands vertically as the user types, with no height limit; when the text is taller than the card, the body scrolls internally. Scrolling and panning the canvas do not interfere with text editing. The body border switches to solid blue during Edit, providing an unambiguous "you are editing" affordance distinct from the dashed selection halo.
:::

## Change the color

::: basics
A Note is yellow, pink, blue, green or slate, which is a gray. Double-click the Note, then click the color dot to pick another color.

::: details
A new Note is slate, which is a gray. The other colors are yellow, pink, blue and green. Each color has a light shade for the card and a matching border, and it adapts to dark mode.

1. Double-click the Note, or pick 'Edit' in its `⋮` menu.
2. Click the color dot at the bottom left of the Note.
3. Pick a color from the list. The Note changes at once.
4. Click the green check or the red cross.

The new color stays in both cases, because the red cross brings back only the text.

::: design
**Visual Appearance**: The Note appears as a colored card with a dashed muted border and tinted background in idle mode. Five color presets are available (Yellow, Pink, Blue, Green, Slate). A new Note starts Slate. Each preset uses a light tint for the card fill with a matching muted border, adapting automatically to dark mode. When the Note has no text, the body shows the placeholder "Add your note here…" in muted italic.

**Color Picker**: The color picker lives in the status bar's left cluster but only in Edit mode. To recolor an existing Note without changing its text, the user enters Edit mode, picks a color (the swatch dropdown closes immediately on selection and the new color applies at once), and leaves Edit mode with Accept or Cancel; the new color stays either way, since Cancel restores the text only. There is no canvas-visible affordance to change color outside Edit mode - this keeps the idle status bar to its single kebab and matches the "Notes morph only on Edit" rule.
:::

## Resize, copy or delete a Note

::: basics
Select the Note, then drag an edge or a corner to change its size. Open the `⋮` menu on the Note to copy or delete it.

::: details
Select the Note, then drag any edge or corner. You see no handles, but the mouse pointer changes there. The smallest size is 120 x 60 pixels. A Note keeps the size that you give it. A new size counts as a change of the Test, and you can take it back with one [undo](../../guide/05-workbench/08-undo-and-redo.md).

The `⋮` menu at the bottom right has these actions: 'Edit', 'Duplicate', 'Copy', 'Cut', 'Unlink' and 'Delete'. A right-click on the Note opens the same menu, without 'Edit'. The actions work as they do for [other Blocks](../../guide/05-workbench/04-blocks-on-the-canvas.md#right-click-menus).

A Note does no work, so you cannot configure, skip or disable it, and it has no connection profiles.

::: design
**Status bar (idle)**: A slim 32-pixel bar with the color preset's tint as background. The right cluster contains a kebab button only. The left cluster is empty. The kebab menu provides: Duplicate, Copy, Cut, Unlink, Delete, and Edit (which enters Edit mode). Actions specific to execution-bearing blocks (Configure, Profiles, Skip, Disable) are not available.

A right-click on the Note opens the same menu, without 'Edit'.

**Resizing**: The Note is resizable in all directions (vertical, horizontal, diagonal). Resize affordance is cursor-only - no visible grab handles. Minimum size is 120 x 60 pixels. The status bar height contributes to the visual bottom of the card, so dragging the bottom edge resizes from the bar's bottom. A Note keeps its hand-set width and height. A resize marks the test changed and is one undo step, `Resize note`, as [Blocks on the canvas](../../guide/05-workbench/04-blocks-on-the-canvas.md) describes under Sizing for Blocks.

You can drag an edge or a corner only while the Note is selected.
:::

## A Note in the flow

::: basics
You can leave a Note on its own, or connect it between two Blocks. A run passes through a connected Note and does nothing there.

::: details
A Note has one input and one output, like other Blocks. Connect it to keep a place in the flow for a Block that you will add later.

- When the run reaches a Note, it goes straight on to the next Block. The Note has no outputs and changes nothing.
- This works everywhere: in the main flow, in a loop, in a Function and in every branch or lane.
- Where paths come together, such as after an [If / Else](02-if-else.md), the Note shows one input for each connection.
- A run never reaches a Note without connections.

::: design
**Execution Behavior**: A note does nothing when the run reaches it. Connected in a flow through its input and output handles, it passes the flow straight on, producing no output variables and no side effects, at the top of the flow and inside any body, section, branch or lane. Where paths join, as after a conditional, it shows one input for each connection coming in, as a block does. A note with no connections is never reached.

**Flow handles**: A Note has one input and one output handle, like other Blocks, so it can stand in a flow as a placeholder for a Block not yet added; where paths join, as after an If/Else, it shows one input for each connection coming in, as a Block does. When the run reaches a Note, it passes the flow straight on, with no outputs and no side effects, at the top of the flow and inside any body, section, branch or lane. A Note that nothing connects to is an annotation only, and the run never reaches it.
:::

::: design
## Stored fields and checks

**Parameter Schema**: The control declares two optional fields, kept, stored and save-checked like any Block field (REQ-3.1.1.5) and edited on the canvas, since a Note has no configuration window:

| Parameter | Type | Default | Description |
|-----------|------|---------|-------------|
| `text` | string | `""` | Free-form note content (multiline) |
| `color` | string enum | `"slate"` | Visual color preset for the note card |

The `color` parameter accepts one of five values: `yellow`, `pink`, `blue`, `green`, or `slate`. The save check refuses any other color, as it refuses any value outside a field's allowed values; a stored color it does not know renders as `slate`.

**Validation**: The note has minimal validation. The `text` parameter is fully optional - an empty note is valid. The `color` parameter is validated against the enum of accepted values. No required-parameter checks apply since both parameters have sensible defaults.

**Stored fields**: A Note's text and color are its two declared fields, stored and save-checked like any Block field: the text is free text, empty by default, and the color is one of the five presets, Slate by default. They are edited only on the canvas, as above; a Note has no configuration window.
:::
