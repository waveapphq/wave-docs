# Function library

::: basics
The library holds the published Functions, ready for use in your Tests. Open it in the Workbench to add a Function to a Test. Open the page 'Functions' to look at the Functions, or to import, export and delete them.

::: details
The library holds every published Function. You reach it in two places:

- **In the Workbench**: 'Function Lib' in the [Tools Palette](../05-workbench/02-tools-palette.md) opens the library as a window over the canvas. Use it to add a Function to a Test.
- **In the sidebar**: 'Functions', under 'LIBRARY', opens a page with all Functions. Use it to look at a Function, and to import, export or delete Functions.

You cannot make a new Function in the library. Build it in a Test first, then [publish it](04-publish-and-versions.md).

The library shows each Function once, with its latest version. Search and tags look at that version too. The older versions are in the [Version list of a Block](04-publish-and-versions.md#the-version-that-a-block-uses) and on the [page of the Function](#look-at-one-function).

::: design
**REQ-3.1.2.2** Version control for Functions with metadata

**Library surface.** The library surface (the in-canvas Functions Library modal and the standalone library page) shows one entry per identifier, a card in the modal and a table row on the page, displaying the latest version. Cards drive an instance creation at the latest version when dragged onto a canvas; users switch the pin on the instance afterwards through the instance configuration surface. Tag and search filters are evaluated against the latest version's metadata; older versions remain reachable through the version dropdown on an instance pinned to the entry.

| ID | Decision |
|----|----------|
| FNLIST-4 | No "New" affordance - Functions are born local in a Test; the library has no from-scratch create |
| FNLIST-11 | Sidebar: the LIBRARY section holds Functions (FunctionSquare icon, route `/functions`) |
:::

![The page Functions with six Functions and their versions](../pictures/function-library.webp)

## Open the library in the Workbench

::: basics
Click 'Function Lib' in the Tools Palette. The library opens in a window over the canvas, and you can still work on the canvas behind it.

::: details
Click 'Function Lib' in the Tools Palette. The window 'Functions Library' opens over the middle of the canvas, and the canvas stays ready for work.

- Drag the header to move the window. WAVE keeps the place for this browser session only. When you open the window again, it has the place and size you left it at. Once the Functions are loaded, its height fits them.
- Drag the right edge to make the window wider. A wider window shows more cards side by side.
- Drag the corner to set the height too. WAVE then keeps that height.
- Click the cross at the top or press `Esc` to close it. A click outside does not close it.

The library can be open together with the windows of Blocks. Click a window to bring it to the front. `Esc` closes the one in front.

The window of a Shared Function Block has a link that starts with 'From library'. Click it to open the library with the search set to that Function.

::: design
**REQ-5.2.1.38** Function library browser (extension of § 15.4.0.5 Block Palette)

The palette's "Function Lib" affordance opens a non-blocking, draggable sheet that browses the published library, built on the same shared floating-panel primitive as the element configuration sheets: header-as-drag-handle with viewport clamping, right-edge width resize, ESC closing the front-most sheet, click-outside never dismissing, and pointer-down bringing the sheet to front. The library sheet can be open side by side with configuration sheets - the "From library" link inside a Function instance's configuration sheet opens or focuses the library pre-filtered to the source entry without closing anything. The sheet's chrome (search input, single tag-popover button, card grid, drag-source cards, filtered-empty + Clear Filters affordance) reuses the WAVE `EntityFilters` pattern verbatim so consistency with the entity list pages is automatic. Tag filtering uses multi-select any-tag semantics, the same as every tag filter in WAVE (LIST-30): a card matches if any selected tag is present on its entry.

**A reopened sheet**: A sheet that the person moved or widened reopens at its last place and size, and holds that height while the first read of the Functions runs. When the read ends, also when it fails, the height follows the cards again, and the sheet grows or shrinks around its center. A sheet resized by its corner keeps the height the person gave it (REQ-5.2.1.50).
:::

## Find a Function

::: basics
Type a word in the search field, or pick one or more tags. Scroll down to see more Functions.

::: details
Search and tags cover the whole library, also the Functions that are not on the screen yet:

- **Search** looks in the name, the description and the tags.
- **'Tags'** lists every tag of the library and has a search field of its own. When you pick several tags, a Function shows if it has at least one of them. The button then shows the number, such as '2 tags'.
- **'Clear Filters'** shows while a search or a tag is set, and removes both.

The library loads 25 Functions at a time. Empty placeholder cards show until the first ones arrive. Scroll down to load the next ones, and 'Loading…' shows at the bottom for that time. While there are more, a line at the bottom tells how many match in all, such as '60 Functions - refine your search to narrow down'.

The Refresh button in the header loads the list again from the start and keeps your search and tags. The same happens when the library changes, or when you publish a Function while the window is open.

If the window shows no cards, it says why:

- `No published Functions yet. Build one in the canvas, then Publish it.` The library is empty.
- `No Functions match these filters.` Change the search or the tags, or click 'Clear Filters'.

::: design
**REQ-5.2.1.38**

The grid reads the library from the server 25 Functions at a time, the way Quick Insert reads its Functions half: the next page is read when the grid is scrolled within 100 px of its bottom and its cards are appended, and an answer that arrives after the query changed is dropped (LIB-PAGE-1). Search text and selected tags go to the server with every page read, so they apply to the whole library, a tag filter finds a Function not loaded yet, and the Tags popover lists every tag in the library; a change to either restarts at page 1 (LIB-PAGE-3). A refresh, a change to the library or a publish while the sheet is open restarts at page 1 and keeps the search and the tags (LIB-PAGE-4). A footer strip below the grid, with a top border, holds the "Loading…" pill while a page loads and the line "{total} Functions - refine your search to narrow down" while more Functions remain; it shows only while one of them shows (LIB-PAGE-2). While the first read runs the grid shows 12 skeleton cards and no empty copy; the empty copy "No published Functions yet. Build one in the canvas, then Publish it." shows only after a first read that found no Functions (CANVAS-206).
:::

## Add a Function to a Test

::: basics
Drag a card from the library onto the canvas. A Function Block appears where you drop it.

::: details
Drag a card onto the canvas and drop it. WAVE adds a Function Block at that place, and the Block uses the latest version of the Function.

Each card shows one Function:

| Part of the card | What it shows |
|---|---|
| Name | The name on one line. If it is cut, point to it to see all of it. |
| Description | One line of the description. |
| Tags | The tags that fit. A sign such as '+2' counts the others. Point to it to see all tags. |
| Version | The latest version, at the bottom right. |

To set up the Block, see [Use a Function in a Test](02-use-a-function.md). To move it to another version, see [Publish a Function](04-publish-and-versions.md#the-version-that-a-block-uses).

::: design
**REQ-5.2.1.38**

Cards are drag sources. Dragging a card and releasing it on the canvas materializes a published Function reference at the drop position; this is how a Test gains a Published Function instance without ever entering the publish flow on the consuming side. The card body deliberately omits the lifecycle badge - the whole modal is the library, so every entry is Shared by definition and a per-card badge would be redundant. The card grid is responsive: columns are added as the modal is resized (minimum one column, card minimum width 220px).
:::

## The page 'Functions'

::: basics
Click 'Functions' in the sidebar to see all published Functions in a list. Click the name of a Function to read about it.

::: details
The page works like the [other lists](../10-organize-tests/01-lists.md) in WAVE. It has these columns:

| Column | What it shows |
|---|---|
| Name | The name, with one line of the description. |
| Tags | The tags of the Function. This column is hidden at first. Turn it on under 'Columns'. |
| Version | The latest published version. |
| Updated | When the Function last changed. |
| Actions | The eye icon opens the page of the Function. The `⋯` menu has 'Export' and 'Delete'. |

- Search by name, or filter by one or more tags. 'Columns' shows and hides 'Tags', 'Version' and 'Updated'.
- Click the name of a Function to open [its own page](#look-at-one-function).
- Click 'Mass Action' to select several Functions, and export or delete them together.
- Click 'Import' to [import Functions](07-import-and-export.md) from a file. When one is already in the library, you choose between 'Auto-rename', 'Overwrite' and 'Skip'.

An empty page tells you to build a Function in the Workbench and publish it.

::: design
| ID | Decision |
|----|----------|
| FNLIST-1 | Mirrors the entity-list pattern (Tests/Suites/Regressions/Profiles): same DataTable, filters, sticky Name/Actions, pagination |
| FNLIST-2 | Columns: Name (with one-line description), Tags, Version, Updated, Actions |
| FNLIST-3 | Version column shows the latest published version as an indigo monospace pill |
| FNLIST-5 | Toolbar: Import (always); mass-export appears in selection mode |
| FNLIST-6 | Filters: search (name) + Tags multi-select + Columns toggle; no Status filter |
| FNLIST-7 | Row actions: View (opens detail), Export, Delete |
| FNLIST-8 | Row click navigates to the detail page (`/functions/{id}`) |
| FNLIST-9 | Empty state points to the Workbench palette (build a local Function and publish it) |
| FNLIST-10 | Bulk: mass-export + bulk delete only (no run/duplicate/add-to-suite) |
| FNLIST-12 | Import review: a conflicting row carries a muted sub-line naming why it conflicts - "Name already in use" (name conflict) or "ID already in library" (UUID collision); when both collide, "Name and ID already in library". Default resolution is Auto-rename. Clean (OK) and Blocked rows carry no sub-line. Reuses the shared rename/overwrite/skip resolver (no separate dialog). |

The Tags column is hidden at first, and the Columns menu turns it on.
:::

## Look at one Function

::: basics
The page of a Function shows its versions on the left. Click a version to see what it does, what changed in it and which Tests use it.

::: details
The page is for reading only. Everything on it belongs to the version that you pick on the left.

The versions are in groups by major number, such as 2.x and 1.x, with the newest first. Click a group to open or close it. The latest version has a badge, and pre-releases are gray. Each version shows how many Tests and Functions use it.

At the top you see the version, its description and tags, the date it was published, and how many Tests and Functions use it. Below are sections that you can open and close:

| Section | What it holds |
|---|---|
| Changelog | What changed in this version. It is open at the start. |
| Details | The longer documentation. |
| Inputs | Each input, with its description. |
| Outputs | Each output, with its description. |
| Usage | The Tests and Functions that use this version. Click one to open it. |

The Changelog and the Details can have Markdown formatting. A long text in Details scrolls inside its section.

Click 'View workflow' to see the Blocks inside this version on a [read-only canvas](02-use-a-function.md#open-a-function-from-the-library), where you can also run the Function. The back arrow returns to the page 'Functions'.

::: design
| ID | Decision |
|----|----------|
| FNDETAIL-1 | Metadata and workflow are split into two surfaces: this read-only metadata page + a read-only canvas reached via "View workflow" |
| FNDETAIL-2 | Read-only and versioned: all metadata reflects the selected version |
| FNDETAIL-3 | Layout: left version nav \| main (per-version metadata header + collapsible sections) |
| FNDETAIL-4 | Version nav grouped by major (collapsible parents, e.g. 2.x / 1.x), newest first; latest badge; pre-releases marked and muted |
| FNDETAIL-5 | Each version row carries its own usage count and a per-version delete (trash) |
| FNDETAIL-6 | Metadata header (always visible): version + latest badge, description, tags (own row), author, published date (date only, no "UTC"), usage count |
| FNDETAIL-7 | Usage count "Used in N tests, M functions" covers Tests AND Functions; the full click-through list lives in the collapsible Usage section |
| FNDETAIL-8 | Collapsible sections: Changelog (expanded by default), Details, Inputs, Outputs, Usage |
| FNDETAIL-9 | Changelog and Details render Markdown; Details scrolls within a max-height for long content |
| FNDETAIL-10 | Inputs/Outputs tables include a Description column (the same descriptions that drive the config-modal info icon) |
| FNDETAIL-11 | "View workflow" opens the Function's body in a read-only canvas (inspect view) |
| FNDETAIL-12 | Header (function-level): back, Export, Delete Function (red) |
:::

## Delete a Function or a version

::: basics
You can delete one version or the whole Function. WAVE does not stop you when a Test still uses it. That Test then does not run until you fix it.

::: details
On the page of a Function:

- To delete one version, point to it in the list of versions and click the trash icon.
- To delete the Function with all its versions, click 'Delete' at the top.

You can also delete Functions from the page 'Functions', one at a time or several together. WAVE always asks before it deletes, and you cannot undo it.

WAVE lets you delete a version that is in use, so look at the section Usage first. Usage counts another published Function only when its latest version uses this one. An older version of it can need this version too.

WAVE does not change the Tests that use it. Such a Test does not save or run until you [fix the Block](04-publish-and-versions.md#fix-a-missing-version).

::: design
| ID | Decision |
|----|----------|
| FNDETAIL-13 | Delete is never blocked by usage: per-version delete (Versions list) + whole-Function delete (header); a Test pinned to a removed version surfaces the existing missing-version alert |

WAVE asks for a confirmation before it deletes a version or a Function, and the delete cannot be undone.

Usage counts another published Function only when its latest version uses this version.
:::

::: design
## Design decisions

### The library window

| ID | Decision |
|----|----------|
| CANVAS-204 | Functions Library modal is non-blocking (no fullscreen backdrop overlay) so the canvas behind remains interactive; users drag cards out of the modal onto the canvas. The modal is draggable via its header (initial position centered over the canvas; not persisted across sessions). |
| CANVAS-205 | Functions Library modal contents: search input (filters name + description + tags), tag filter with multi-select any-tag semantics (LIST-30), card grid where each card carries icon + name + 1-line description + tag chips. Search and tags apply to the whole library, not only the loaded cards (LIB-PAGE-3). Each card is a drag-source whose drag-end on the canvas creates a published Function reference at the drop position. |
| CANVAS-206 | Functions Library modal loading and empty states. While the first read runs, the card grid shows 12 skeleton cards, each the size of a card and laid out in the same grid; a reopened window that is lower than the 12 cards cuts them at its edge, with no scroll bar; the skeletons are hidden from screen readers, the sheet body reads as busy until the first read settles, and no empty copy shows. A first read that finds no Functions shows "No published Functions yet. Build one in the canvas, then Publish it." A first read that finds Functions shows the first page of cards (LIB-PAGE-1). Filtered-empty (search or tags match nothing): "No Functions match these filters." with the Clear Filters button in the toolbar (FN-LC-7). Close affordances: ✕ in the header and Escape key. |
| LIB-PAGE-1 | The card grid is read from the server 25 Functions per page. The next page is requested when the grid is scrolled within 100 px of its bottom, and its cards are appended below the loaded ones. An answer that arrives after the search, the tags or the library changed is dropped, so the grid never mixes cards from two queries. Every Function in the library is reachable by scrolling, however large the library is (PICKER-1, CANVAS-241). |
| LIB-PAGE-2 | A footer strip sits at the bottom of the sheet, below the scrolling grid, with a top border. It holds the "Loading…" pill (spinner + label, announced politely as a status) while a page loads, and the line "{total} Functions - refine your search to narrow down" while fewer Functions are loaded than the server's total for the active search and tags. The total is a refine signal, not a running count (PICKER-3). The strip shows only while the pill or the line shows: once every matching Function is loaded and no page is loading, it is gone. Under reduced motion the pill's spinner does not turn. |
| LIB-PAGE-3 | Search text and selected tags are sent to the server with every page read, so they apply to the whole library and a tag filter finds a Function that is not loaded yet; a Function matches if it carries any selected tag (CANVAS-205). Changing either restarts the grid at page 1. The tag list in the Tags popover holds every tag in the library, read from the server, not only the tags of the loaded cards. |
| LIB-PAGE-4 | A refresh from the sheet header, a change to the library, or a publish while the sheet is open restarts the grid at page 1 and keeps the search text and the selected tags. |

### Cards and filters

| ID | Decision |
|----|----------|
| FN-LC-6 | Functions Library modal card grid is responsive: `grid-template-columns: repeat(auto-fill, minmax(220px, 1fr))`. Columns are added as the user resizes the modal; the minimum is one column. The modal itself remains draggable and non-blocking per CANVAS-204. |
| FN-LC-7 | Tag filtering inside the Functions Library modal reuses the existing WAVE `EntityFilters` tag-popover pattern (`frontend/src/components/shared/filters/entity-filters.tsx`): a single h-9 / w-[120px] button rendered as "Tags ▾" when no filter is active and "N tags" with accent border when one or more tags are selected. Popover content is a search input + multi-select checklist. "Clear Filters" appears next to the tag button in the WAVE warning-toned outline style only when filters are active. No tag-chip strip is rendered in the toolbar. |
| FN-LC-8 | Library card composition: icon (Function `ƒ` glyph) + name (bold, single-line ellipsis) on row 1; 1-line description (truncated) on row 2; tag chips on row 3. The S lifecycle badge is NOT rendered on library cards (the whole modal is the library = always shared, so the badge would be redundant). Each card is a drag source; drag-end on the canvas materializes a published Function reference at the drop position. |
| FN-VER-12 | Library cards carry a version pill at the bottom-right of the card on the tags row. Pill is mono-font indigo, matches S-badge palette. Layout: row 1 `f-icon + name` (full width, truncates), row 2 description (truncated), row 3 `[tags clipped][+N chip][version pill]` with the pill anchored right via flex `justify-content: space-between`. No version-count chip - keep card density minimal; full history is in the instance config modal. |
| FN-VER-13 | Two hover-tooltip affordances on the library card: (a) truncated name → tooltip with the full name (cursor:help on the name span); (b) `(+N)` tag overflow chip → tooltip listing all tags. The overflow chip uses a neutral chip color so it doesn't compete with the indigo tag chips. Both follow the shadcn-style tooltip pattern. |
:::
