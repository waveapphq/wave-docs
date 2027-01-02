# Place and connect Blocks

::: basics
You build a Test on the canvas. Drag Blocks from the Tools Palette onto it, then connect them in the order in which they must run.

::: details
The canvas is the area with the dot grid in the Workbench. A Test has one canvas, and each Function has a canvas of its own for its body. On a canvas, you place Blocks and connect them from Start downward.

A Suite and a Regression have no canvas. They are ordered lists, and you add to them on their own pages, with 'Add Tests' and 'Add Suites'.

::: design
**REQ-3.1.1.1** Drag-and-drop interface for block arrangement

The drag-and-drop interface enables visual workflow construction through direct manipulation, allowing test engineers to build test sequences by dragging elements from a palette onto a canvas. This interaction model makes test creation accessible to users of all technical levels while providing the precision power users expect.

**Drag-and-Drop Model**: The interface implements a source-to-target drag model with two scenarios: palette-to-canvas drags that create new element instances, and canvas-to-canvas drags that reposition existing elements. Both share consistent visual feedback while applying context-appropriate behavior.

**Canvas Drop Zone**: The workflow canvas accepts elements from the palette or repositioned from other locations. A dot grid background aids spatial orientation. A dropped element lands with its center at the cursor release point.
:::

![A small Test on the canvas: Start leads to the Blocks Get order, Check order and Log result](../pictures/first-flow.webp)

## Place a Block

::: basics
Drag a Block from the palette and drop it on the canvas. When you drop it close to the bottom of Start or of another Block, WAVE connects the two for you.

::: details
Drag a plugin or a control from the [Tools Palette](02-tools-palette.md) onto the canvas. Two buttons at the bottom of the palette, 'New Function' and 'Function Lib', add [Functions](../08-functions/02-use-a-function.md). The palette offers the same on the canvas of a Function. To add a Block with the keyboard, use [Quick Insert](02-tools-palette.md#quick-insert).

While you drag, a half-transparent copy of the Block follows the pointer and shows how the Block will look. Its center is at the pointer. When you release it, the Block lands with its center there, at any zoom. The cursor shows where you cannot drop it.

### Connect as you drop

Hold the Block below an output that has no connection yet, and WAVE offers to connect the two:

1. A gray dashed line shows between that output and your Block, and the output glows green.
2. Release the Block, and the line becomes a real connection.
3. To place the Block without a connection, move it away until the line is gone, then release it.

This works for Start and for every Block with a free output. It also works when you move a Block that is already on the canvas and has no connection into it. A Block that already has one gets no such offer.

::: design
**REQ-3.1.1.1**

**Element Palette**: The palette contains plugins and control elements organized by category, displaying each item's icon and name. Dragging creates a visual clone that follows the cursor while the original remains in place. The palette supports scrolling. Plugins are the leaf executors that perform actions; control elements manage flow logic.

**Adding to a Canvas**: The controls at the bottom of the palette add Functions to the canvas; suites and regressions are ordered lists, not canvases, and add their members from their detail pages:

| Editing Context | Available Actions |
|-----------------|-------------------|
| Inside Test | Palette (plugins, control elements), "+ New Function" and "Function Lib" |
| Inside Function | Palette (plugins, control elements), "+ New Function" and "Function Lib" |
| Suite detail | "+ Add Tests" button |
| Regression detail | "Add Suites" button |

**Drag Visual Feedback**: While a Block is dragged from the palette, the canvas draws the Block card as it will land and the browser's own drag image is hidden. The preview is 240 pixels wide at the canvas zoom, its center at the pointer, and follows the pointer; the Block lands with its center there too, at any zoom; opacity reduction (50%) and subtle scale increase (1.02×) distinguish it from placed elements. Every drag source inside the palette shows this preview: list and grid items, the collapsed rail flyouts and "+ New Function". Drags from the Function Library and Quick Insert keep their own look. The preview is decorative and hidden from screen readers; it appears at 1.02× at once, with no scale animation, and it is gone after the drop or a canceled drag. The cursor changes to grabbing during drags and indicates not-allowed over invalid targets.

**Drop Target Indication**: Drop target feedback includes a highlight zone at the drop position and insertion indicators when dragging near existing elements, showing where new elements will connect.

**Placement Behavior**: Elements dropped near connection points (including the start point's output handle) automatically establish connections, supporting fluid workflow construction.

**Canvas Drop Handler Flow**: When a user drops an element from the palette onto the canvas:

1. Canvas receives drop event with `application/wave-block` data containing element type and metadata
2. Drop position is calculated relative to canvas viewport, so the Block's center is at the pointer
3. New block is created with unique ID, position, and element type data
4. Block appears on canvas at drop location with default label
5. If dropped near start node output or another block's output handle, edge auto-connects

The drop handler validates that the drop occurred within the canvas bounds and that the element type is permitted in the current editing context.

**REQ-3.1.1.2** Sequential flow connections between blocks

**Auto-Connection Proximity Feedback**: When dragging a new element from the palette or repositioning an existing element that has no incoming connection, the system provides real-time visual feedback indicating that releasing will auto-connect to a nearby element:

| Condition | Visual Feedback |
|-----------|----------------|
| Drag within proximity threshold of a free output | Ghost edge appears from source output to dragged element's input position |
| Ghost edge | Dashed stroke, neutral gray at 60% opacity |
| Source output handle | Glow ring in `--color-success` with pulse animation |
| Drag leaves proximity threshold | Ghost edge and handle glow disappear immediately |
| Drop within threshold | Ghost edge transitions to solid real edge |

Proximity detection uses a distance threshold from the source element's output handle center to the dragged element's position. Only elements with a free output handle (no existing outgoing edge) participate as proximity sources. Elements that already have an incoming connection do not trigger proximity feedback when repositioned.
:::

## Connect Blocks

::: basics
A connection says which Block runs next. Drag from the bottom of one Block to the top of the next one, then release.

::: details
A Block has its input at the top and its output at the bottom. The output shows a small arrow that points down. Start has only an output, and a [Halt](../../blocks/02-controls/10-halt.md) has only an input.

A lane is an output together with the Blocks that follow it, such as the lane `body` of a [loop](../../blocks/02-controls/05-loops.md). A Block with several outputs has several lanes.

1. Drag from the output of a Block, or of Start. A line follows the pointer.
2. Move to the input of the next Block. The input lights up when you can connect there.
3. Release the mouse button. When you release it anywhere else, WAVE makes no connection.

To reach a Block outside the view, hold the line at the edge of the canvas. The canvas then scrolls slowly in that direction, so you do not lose a Block that you aim at.

The finished connection is a curved line. [Connections between Blocks](04-blocks-on-the-canvas.md#connections-between-blocks) tells how to select it, change its shape or delete it.

### What you can connect

| Rule | What it means |
|---|---|
| One connection from an output | Each output leads to one next Block. |
| Several outputs on some Blocks | A control that branches, such as [If / Else](../../blocks/02-controls/02-if-else.md), has one output for each branch. Each output takes its own connection. |
| Several connections into a Block | [Branches can come together](#split-the-flow-and-bring-it-together) at one Block. |
| No connection to itself | WAVE refuses a line from a Block to the same Block. |
| No second connection between the same two Blocks | WAVE refuses it. |
| No way back | WAVE refuses a connection that leads back to an earlier Block. To repeat Blocks, use a loop. |
| No way out of a lane | The lanes of a loop, a [Try / Catch](../../blocks/02-controls/06-try-catch.md) and a [Remote Execution](../../blocks/04-remote/04-remote-execution.md) are closed. WAVE refuses a connection from one of their Blocks to another lane or to the main flow, and one into the lane from outside. A Block with no connection yet can join the lane. |

For the last two rules, a red round arrow shows at the top of the Block while you drag.

### Change a connection

- **Add one to a Block that has one**: Drag a line close to the Block. A green + shows at its top. Release the line on the +.
- **Replace one**: Release the line on an input that has a connection. Before you release, that connection turns dashed and shows a red x. Move away to keep it.
- **Move one to another Block**: Drag from the output or the input where the connection is, and release it on the other Block. When you release it on the empty canvas, nothing changes.
- **Delete one as you drag it**: While you move a connection, it shows an x. Release on the x, and the connection is gone.

::: design
**REQ-3.1.1.2** Sequential flow connections between blocks

Sequential flow connections define execution order within the WAVE hierarchy. Every canvas (a Test's flow, a Function's flow) has a start point that must connect to child elements to establish the execution path. Elements without incoming connections are inactive and ignored during execution.

**Edge Creation Interaction**: Users create connections by dragging from an output handle (bottom of element or start point) to an input handle (top of target element). A temporary edge follows the cursor during the drag. Valid drop targets highlight when the cursor approaches. Releasing over a valid input completes the connection; releasing elsewhere cancels it.

**Connection Feedback**: During edge creation, visual feedback guides the user:
- Temporary edge renders as a dashed line following the cursor
- Valid target handles display a highlight glow effect
- Invalid targets (self-connection, duplicate edge) show not-allowed cursor
- When the drop onto an occupied handle would replace an existing edge, that edge shows dashed (6/4), 2 px, at 40% opacity, with a red x, whether or not Start reaches its Blocks; Blocks that Start does not reach keep their dimmed look
- The start point pulses subtly when no connections exist (prompting user action)

**Edge-Scroll During a Connection Drag**: Holding a connection drag at the canvas edge scrolls the canvas, so a target outside the visible area can be reached without releasing. The scroll rate is deliberately low: a block the user is aiming at must stay inside the ingress trigger range long enough to correct, otherwise its ingress affordance disappears mid-gesture and the release silently does nothing. This makes blocks sitting near the canvas edge targetable at the cost of a longer hold to reach genuinely off-screen ones.

**Validation Rules**: The connection system enforces sequential flow constraints at connection time. The connection validator rejects invalid connections before they are created:

| Rule | Validation | Rejection Behavior |
|------|-----------|-------------------|
| Multiple ingress | Each input can receive multiple incoming connections | Enables branch convergence (e.g., If/Else branches merging downstream) |
| Single egress per handle | Each output handle sends exactly one outgoing connection | Source handle does not highlight; edge preview snaps back |
| No self-connections | Element cannot connect to itself | Not-allowed cursor shown |
| No duplicates | Same source-target pair cannot have multiple edges | Not-allowed cursor shown |

WAVE also refuses a connection that leads back to an earlier Block, and one that goes into or out of a lane of a loop, a Try / Catch or a Remote Execution. A red round arrow shows at the top of the Block while you drag. A Block in a lane can lead to a Block that has no connection yet, which then belongs to the lane.

- Start point has one output that connects to the first element
- Branching controls (If/Else, Assert split mode) have multiple named output handles, each allowing one outgoing edge
- Non-branching elements have a single output handle and follow the single-egress constraint
- Branch convergence is achieved naturally via multiple incoming edges on a downstream block

A lane is an output together with the Blocks that follow it, such as the lane `body` of a loop.

A Halt has no output, because nothing runs after it.

While you drag a line close to a Block that has a connection into it, a green + shows at its top. A drop on the + adds a connection.

A drag from an output or an input that has a connection moves this connection to another Block. A drop on the empty canvas leaves it as it was.

While you move a connection, it shows an x. A drop on the x deletes the connection.

### Look of a connection

**REQ-3.1.1.2**

**Edge Rendering**: Established edges render as smooth bezier curves. The path calculation creates natural-looking curves that flow top-to-bottom, matching the execution direction. An arrow marker at the target end indicates flow direction.

**Edge States**: Edges reflect workflow and execution status:

| State | Visual Treatment | Usage |
|-------|-----------------|-------|
| Default | Solid stroke, muted color | Normal connection |
| Selected | Neutral gray, thicker stroke | User-selected edge |
| Hover | Lightened stroke | Cursor over edge |
| Executing | Green when the run took it, red on a fail lane, dimmed when the run did not take it | Active flow during execution |

**Visual Integration**: Edge and handle styling derives from the design system:

| Element | Property | Token/Value |
|---------|----------|-------------|
| Edge stroke | Color (default) | `--color-border-strong` |
| Edge stroke | Color (selected) | Neutral gray (zinc-400) |
| Edge stroke | Width | 2px |
| Edge path | Style | Bezier curves |
| Arrow marker | Size | 8px filled triangle |
| Executing | Color | Green when taken, red on a fail lane, dimmed when not taken |
| Executing | Animation | None |
| Temporary edge | Style | Dashed stroke |
| Valid target highlight | Color | `--color-primary` at 50% opacity |
| Valid target highlight | Border | 2px solid `--color-primary` |

**Connection Handles**: Input and output handles use a pill/capsule shape for improved click targets and visual clarity:

| Element | Property | Token/Value |
|---------|----------|-------------|
| Handle | Shape | Rounded pill (capsule) |
| Handle | Size | 16px wide × 8px tall |
| Handle (regular) | Color | Solid neutral gray (no alpha - dark theme compatibility) |
| Handle (start node) | Color | `--color-success` (green, matches start point color scheme) |
| Handle | Border | None |
| Handle (hover) | Ring | 2px ring outline in neutral gray (regular) or green (start node) |
| Output handle | Icon | Downward chevron (▾) indicating flow direction |
| Input handle | Icon | None (plain pill) |
| Input handle | Position | Top center, 50% translated up |
| Output handle | Position | Bottom center, 50% translated down |
:::

## Which Blocks run

::: basics
Every flow begins at Start, which is already on the canvas. Only the Blocks that you can reach from Start run. The other ones look gray.

::: details
Start is the point where the flow begins. WAVE puts it on every canvas, and you cannot move it. It is green, and it pulses while the canvas is empty. Connect it to the first Block, or no Block runs.

WAVE runs the Blocks in the order of the connections. When A leads to B and B leads to C, then A runs first, then B, then C.

When you run the Test, WAVE leaves out a Block with no connection into it. It also leaves out the Blocks that only follow such a Block. The icon and the name of these Blocks are gray. Look for gray Blocks before you run a Test, to find a connection that you forgot.

What sets the order depends on what you run:

::: design
**REQ-3.1.1.1**

**Start Point**: Each canvas (a Test's flow, a Function's flow) has an intrinsic start point that appears automatically when the canvas is created. The start point is not draggable - it represents the entry into execution flow and must connect to the first child element.

**REQ-3.1.1.2**

**Execution Hierarchy**: WAVE uses a nested container model. Suites and regressions are ordered lists, and connections determine flow on a canvas:

::: details design
| Container | Contains | Order Set By |
|-----------|----------|-------------------|
| Regression | Suites | List order |
| Suite | Tests | List order |
| Test | Blocks | Canvas connections |
| Function | Blocks | Canvas connections, within the Function's scope |

::: details
A Function can hold plugins, controls and other Functions. It keeps its own variables apart from the Test around it.

::: design
Plugins are leaf elements - the actual executors that perform actions. Functions serve as scope managers that can contain other Functions or plugins, providing variable isolation and logical grouping.

**Start Point Model**: Each canvas displays a start point - a distinct visual element representing the entry into that canvas's execution flow. The start point must connect to the first child element to activate execution. Without this connection, no child elements execute.

**Connection Semantics**: Connections define what executes and in what order:
- Connected elements execute in the sequence defined by the flow
- Elements with no incoming connection are orphaned and completely ignored
- The flow `A→B→C` means A executes first, then B, then C

**Orphan Indication**: Elements without incoming connections display a visual indicator showing they are inactive. This helps users identify incomplete workflow definitions where elements exist but won't execute.

**Start Point Visual**: The start point is visually distinct from regular elements:

| Element | Property | Token/Value |
|---------|----------|-------------|
| Start point | Shape | Rounded rectangle with play icon |
| Start point | Background | `--color-success-muted` |
| Start point | Border | 2px solid `--color-success` |
| Start point | Label | "Start" text |
| Start point (no connection) | Animation | Subtle pulse |

**Orphan Element Visual**: Inactive elements display their orphan state:

| Element | Property | Token/Value |
|---------|----------|-------------|
| Orphan indicator | Opacity | 50% |
| Orphan indicator | Border style | Solid, as in every state |
| Orphan indicator | Badge | "Inactive" label |
:::

## Split the flow and bring it together

::: basics
A control such as If / Else splits the flow into branches. To bring the branches together again, connect the last Block of each one to the same next Block.

::: details
Blocks can follow each other in these ways:

- **One after another**: Each Block leads to the next one.
- **Branches**: A control has one output for each branch, and each branch has Blocks of its own.
- **Together again**: Several branches lead to the same Block. You need no extra Block to join them. The run goes on there, whichever branch it took.
- **At the same time**: Use [Parallel](../../blocks/02-controls/07-parallel.md) to run branches side by side.

[If / Else](../../blocks/02-controls/02-if-else.md) takes one branch, and the flow goes on at the end of that branch. [Switch](../../blocks/02-controls/03-switch.md) can take several branches, one after the other, and comes back after each one. Connect the Block that comes after a Switch to its lane `then`, not to the branches.

::: design
**REQ-5.2.1.35** Save workflow as test

**Control Flow Graph Structure**: The edge graph forms a directed acyclic graph (DAG) supporting control flow patterns:

| Pattern | Structure | Example |
|---------|-----------|---------|
| Sequential | One-to-one | Start → Plugin A → Plugin B → End |
| Branching | One-to-many via control | If/Else → (Branch 1: Script A) or (Branch 2: Script B) |
| Convergence | Many-to-one | Both branches → single Log plugin → continue |
| Parallel | Explicit Parallel control | Parallel control manages concurrent execution |

**Branch Convergence**: Control elements create conditional branches that converge on a common successor element (many-to-one), so execution continues regardless of which branch was taken. The transformation preserves these convergence points in the model. No explicit merge block is required - downstream blocks simply accept multiple incoming edges. If/Else takes exactly one branch and hands it to the main flow. Switch/Case can take several branches in one pass and returns from each, converging instead on its own `then` egress.
:::

## Select and move Blocks

::: basics
Click a Block to select it, and drag it to move it. Its connections move with it.

::: details
To delete a Block, copy it or open its settings with a key, select it first. Click the empty canvas to clear the selection.

Drag a Block to a new place, and its connections follow while you drag. When several Blocks are selected, they move together and keep their places relative to each other.

[Keyboard and mouse](07-keyboard-and-mouse.md#select-and-move-with-the-mouse) lists the ways to select several Blocks. [Blocks on the canvas](04-blocks-on-the-canvas.md) tells what each part of a Block shows.

::: design
**REQ-3.1.1.1**

**Block Selection Interaction**: Clicking a block selects it, making it the active element for editing operations. Clicking the canvas background deselects all blocks. Selection is a prerequisite for operations like delete, configure, and copy.

**Element Repositioning**: Existing elements support drag-to-reposition while maintaining connections - edge paths update dynamically during movement. Multi-select enables moving groups as a unit, preserving relative positions.

**REQ-3.1.1.2**

**Edge Updates During Drag**: When elements are repositioned, connected edges update in real-time. The bezier path recalculates smoothly, maintaining visual continuity during canvas interactions.
:::

## Zoom and pan

::: basics
Turn the mouse wheel to zoom, and drag the empty canvas to move around. Click 'Fit View' to see the whole Test at once.

::: details
| To do this | Do this |
|---|---|
| Zoom in or out | Turn the mouse wheel. The zoom centers on the pointer. |
| Zoom one step | Click the 'Zoom In' or the 'Zoom Out' button on the canvas. |
| Move around | Drag the empty canvas. |
| See every Block | Click the 'Fit View' button on the canvas, or right-click the empty canvas and pick 'Fit View'. |

The zoom goes from 25 to 200 percent, and the button is disabled at the end. Both ways to use 'Fit View' give the view that you get when a Test opens for the first time. You can also zoom and pan while you drag a Block, and while you only watch.

::: design
**REQ-3.1.1.1**

**Canvas Navigation**: The canvas supports pan and zoom for navigating larger workflows:

| Interaction | Behavior |
|-------------|----------|
| Mouse wheel | Zoom in/out centered on cursor |
| Click-drag on background | Pan canvas |
| Fit View (zoom controls button or canvas menu) | Adjusts zoom to show all elements, with the one Fit View padding |
| Zoom Out button | Zooms out one step, down to 25 percent; disabled at 25 percent |

Pan and zoom operate smoothly during all canvas interactions including drag operations.

**One Fit View Framing**: Every fit frames the test the same way, with one padding of 0.2 around the elements: the Fit View button in the zoom controls, Fit View in the canvas menu, and every fit the canvas makes by itself. Pressing either Fit View gives the same view as opening the test, with the same margin under the lowest Block as above the highest.

**Zoom Range**: The canvas zooms out to 25 percent at the smallest. Zoom Out disables at 25 percent, and watched builds and runs use the same smallest zoom.

The Zoom In button zooms in one step, up to 200 percent, and is disabled there.
:::

## When the view moves by itself

::: basics
WAVE keeps the part of the canvas that you look at. It fits the view on its own when you first open a Test.

::: details
When you open a Test for the first time, WAVE fits the view to all its Blocks. [Open a Test](01-open-a-test.md#which-part-of-the-canvas-you-see-first) tells what you see in every other case.

While you work, WAVE fits the view only when you open the body of a Function for the first time in this Test.

WAVE remembers your zoom and your place in the open Test, and in each Function body of it. You get them back when you return from a Function, and when you come back to the Workbench from another page. WAVE forgets them when you close the Test, open another Test or reload the page. When the Test has unsaved changes, its [draft](09-save-a-test.md#get-unsaved-work-back) brings the view back after a reload.

These do not move the view:

- A pause, a step or 'Continue'.
- A new run after you stop a paused one.
- A save, or the fix of a validation issue.
- A [takeover](../13-ai-assistants/03-work-in-the-same-test.md) of the session.

There is one exception when you [debug](../09-run-and-debug/05-debug-a-test.md) a Test with Functions. When the run pauses in a different Function than the one you look at, the canvas goes to that Function. It then shows the view that you last had there. When you never opened that Function in this Test, it fits the view.

Other rules hold while an assistant or another person works and you watch. [Follow a run or a build](#follow-a-run-or-a-build) tells them.

::: design
**REQ-3.1.1.1**

**When the View Changes by Itself**: The canvas fits the view on its own only when a test opens for the first time after it was closed, and when a Function's body opens for the first time in this test; the person can fit it at any time with either Fit View. Nothing else moves the view: pausing, stepping, Continue, a Run after a Stop while paused, saving, the Fix action of a validation issue, returning from a Function's body, coming back to the Workbench from another page and taking over the session all keep the view as it is. The view the person sets, by panning, zooming or Fit View, is remembered for each test and for each Function body in it while the page stays loaded, across opening a Function and returning from it and across visiting another WAVE page and coming back to the Workbench. Closing the test forgets its views, so its next open fits again, and so does a reload of the page, unless the draft of unsaved changes brings the view back. A debug run inside a Function body keeps the view the same way: a pause, Step Over and Continue move the canvas to another level only when the run pauses in a different Function than the one in view, which then shows its remembered view; Continue leaves the Function in view only when the next pause is outside it; and the first pause inside a Function body not yet opened in this test fits that body, as opening it would. Watched builds and runs keep following new Blocks, as Watched Build and Run Framing and Follow Changes describe in [Follow a run or a build](#follow-a-run-or-a-build).

WAVE keeps the views of one Test only, the open one, so another Test that opens clears them.
:::

## Follow a run or a build

::: basics
During a run, click 'Focus Current' to go to the Block that runs now. When you watch another person or an AI assistant work, click 'Follow Changes' to see each change as it happens.

::: details
These two controls move the view only. They change nothing in the Test or in the run, so you can use them while you only watch.

- **'Focus Current'** is in the toolbar during a run. Click it to center the Block that runs or is paused now. It works only while there is such a Block.
- **'Follow Changes'** is in the banner while you watch another session. While it is on, the view centers each Block that changes.

Both find a Block at any depth. When the Block is inside a Function, the canvas opens the body of that Function first. 'Focus Current' also goes back out of a Function when it must.

A ring lights up for a moment around each Block that the other person or the assistant adds, moves or edits. You can pan without turning 'Follow Changes' off. To stop, click 'Stop Following', the name that the button has now.

### When an assistant builds or runs a Test

When an assistant works while you [watch](../13-ai-assistants/04-watch-it-build.md), WAVE sets the view. For a build, these rules hold only while 'Follow Changes' is off:

- **A new Test**: The view first shows the space of the whole finished Test, and the Blocks then fill it in. The view stays still, and you can pan at any time.
- **A change of a saved Test**: The Blocks that stay glide to their final places first, in about a third of a second. The new Blocks appear after that. The view shows the whole finished Test and stays still here too. When your system asks for reduced motion, the Blocks move without the glide.
- **A Test that is too big to fit at 25 percent**: For a new Test, the view starts at the top, where the build begins. The view moves only when a new Block would appear outside it, and only as far as needed.
- **A run**: When an assistant starts a run that plays in your tab, the view first fits the whole Test.

::: design
**REQ-3.1.1.1**

**Focus a Block**: The canvas exposes a single focus-a-block capability that pans and zooms to center one block in the viewport. This capability is available whether the canvas is being edited or only watched, since panning and zooming remain live even when editing is locked.

**Focus Current**: A Focus Current control on the run toolbar centers the block that is "current" right now - the running or paused block during a run. If that block lives inside a function the viewer is not currently looking at, Focus Current first navigates to that function's level, drilling in or popping out as needed, and then centers it, so the current block is always reachable in a single action regardless of nesting depth. The control appears only while a run is active and is disabled when there is no current block. Because it only moves the viewport, it stays available to a watcher mirroring another holder's session.

**Watched Build and Run Framing**: When an assistant starts building a test live in a viewer's tab - the holder that yields to it and every tab watching - the viewport first frames the finished test. Every block of the build lands at its final position, so the finished test's footprint is known before the first block appears; the frame is the one Fit View makes for the complete test, with the same padding. The viewport then does not move while the blocks fill in place, and a viewer who pans during the build is not pulled back. When the finished test does not fit even at the canvas's smallest zoom, the view starts at that smallest zoom on the top of the test, where the build begins, and moves only when a new block would appear off screen - just far enough to bring it into view, never re-centering on every block. A watched change of a saved test is framed the same way: its first step moves every block that stays to its final place, the view frames the finished test and holds still through the turns that follow, and for a test too big to fit it moves only when a turn's block would appear off screen. In that first step every block that moves glides to its new place, all at once, in about a third of a second, before the new blocks appear; with reduced motion set, the blocks move without the glide. When an assistant starts a run that plays in a viewer's tab, the viewport likewise fits the whole test, the same fit as Fit View, before the run paints.

**Follow Changes**: While mirroring another holder's session, a viewer can turn on Follow Changes from the watch banner. The viewport then re-centers automatically on whatever block just changed - the block the assistant places during a live build or adds or changes during a watched change, or any block the holder moves or edits - re-firing on each change, including a repeated change to the same block, and drilling into a function's interior when the changed block is nested there. While it is on, it takes the place of the build framing. The block that changed carries a one-shot highlight ring on each change. Panning does not turn following off; only toggling it off does. Following only moves the viewport and never takes control, so a watcher can track a live build without interrupting it.
:::

::: design
## Look of the canvas and the Blocks

**REQ-3.1.1.1**

**Workflow Element Node**: Each plugin, control, or Function placed on the canvas renders as a single shared element-node component whose full visual contract lives in [Blocks on the canvas](04-blocks-on-the-canvas.md). The card has a body region (icon + entity-type title + optional multiline description) and a persistent status bar at the bottom (badges left, action cluster right). Notes are the single explicit exception ([Note](../../blocks/02-controls/12-note.md)).

**Visual Integration**: The interface derives visual properties from the design system:

| Element | Property | Token/Value |
|---------|----------|-------------|
| Canvas background | Color (light) | `#FAFAFA` (`--color-bg-card`) |
| Canvas background | Color (dark) | `#09090B` (`--color-bg-page`) |
| Grid dots | Color (light) | `#E4E4E7` (`--color-border-default`) |
| Grid dots | Color (dark) | `#27272A` (`--color-border-default`) |
| Grid | Spacing | 20px |
| Grid | Dot size | 1px |
| Drag preview | Opacity | 50% |
| Drag preview | Scale | 1.02 |
| Drag preview | Width | 240px at the canvas zoom (the Block card as it will land) |
| Drop target highlight | Border style | dashed |
| Drop target highlight | Border color | `--color-primary` |
| Drop target highlight | Background | `--color-primary-muted` at 30% opacity |
| Insertion indicator | Color | `--color-primary` |
| Insertion indicator | Width | 2px |
| Invalid drop cursor | Style | not-allowed |
| Workflow block | Background | `--color-bg-card` |
| Workflow block | Border | 1px solid `--color-border-default` in every state |
| Workflow block | Run state | Ring outside the card, taking no room inside it: 2px in the status color, 3px amber when paused, 1px violet on the Block the watched holder is working on, none when idle ([Blocks on the canvas](04-blocks-on-the-canvas.md)) |
| Workflow block | Border radius | `rounded-lg` (8px) |
| Workflow block | Padding | 12px |
| Workflow block | Width on creation (placed by hand) | 240px |
| Workflow block | Min width | 160px (192px for a Function block) |
| Workflow block | Max width | 360px |
| Workflow block | Icon size | 24px |
| Workflow block | Label size | `text-sm` (14px) |
:::

::: design
## Design decisions

> Focus Current is a control on the run toolbar (visible while running or paused); its cross-level centering is proven by the watch-mode functional tests.

| ID | Decision |
|----|----------|
| FOCUS-1 | The canvas has a single focus-a-block capability: pan and zoom to center one block in the viewport. Because it only moves the viewport, it stays available whether the canvas is being edited or only watched. |
| FOCUS-2 | Focus Current is a control on the run toolbar that centers the current block - the running or paused block during a run - and is disabled when there is no current block. When the current block sits inside a function the viewer is not looking at, Focus Current first navigates to that function's level (drilling in or popping out) and then centers it, so the current block is always one action away regardless of nesting depth. Because it only moves the viewport it stays available to a watcher mirroring a holder's run. Tracking a live build as it grows is the separate Follow Changes behavior (WATCH-7). |
:::
