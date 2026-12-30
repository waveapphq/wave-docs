# Suites

::: basics
A Suite is a list of Tests that belong together, such as all Tests for one feature. When you run the Suite, WAVE runs its Tests one after the other.

::: details
Use Suites to put your Tests in groups, so that a large number of Tests stays easy to manage. A Suite runs its Tests one at a time, in the order of its list.

You can put several Suites in a [Regression](03-regressions.md) and run them together.

::: design
> REQ-5.2.1.36 | SUITE-21 through SUITE-25, LIST-1 through LIST-9, FORM-1 through FORM-19

**Will** (day-to-day organization), **Ashley** (architecture decisions)

"Organize tests into logical groups so I can manage complexity"
:::

## Create a Suite

::: basics
Open 'Suites' and click 'New Suite'. Give the Suite a name, and click 'Create'. WAVE opens the page of the new Suite, where you add Tests.

::: details
1. Open 'Suites' in the sidebar and click 'New Suite'.
2. Fill in the fields of the window 'Create Suite'.
3. Click 'Create'. WAVE opens the page of the Suite.

| Field | What to write | Required |
|---|---|---|
| Name | A name that no other Suite has | Yes |
| Description | What the Suite is for | No |
| Tags | Labels to find the Suite by | No |

A name has at most 64 characters: letters from A to Z, digits, spaces, hyphens, underscores, periods and parentheses.

A tag shows as a small label. Click its cross to remove it.

The new Suite is in the list of Suites. A Suite can be empty: you can create it now and add Tests later. You cannot run a Suite with no Tests.

::: design
**Creation**: Modal dialog from list page (Name, Description, Tags). On save, navigate to suite detail view.

The name of a Suite is unique. It has at most 64 characters: letters from A to Z, digits, spaces, hyphens, underscores, periods and parentheses.

| Entry Point | When Used |
|-------------|-----------|
| **Suites nav → + New Suite** | Creating a new grouping |
| **Tests list → Select tests → Add to Suite** | Adding existing tests to a suite |
| **Suite Detail → Tests list** | Managing tests within a Suite |

```mermaid
flowchart TD
    subgraph Create["Create New Suite"]
        A1[Suites nav] --> A2[+ New Suite]
        A2 --> A3[Modal: name, description, tags]
        A3 --> A4[Save Suite]
        A4 --> A5[Navigate to Suite Detail]
    end

    subgraph Populate["Add Tests to Suite"]
        A5 --> B1{How to populate?}

        B1 -->|From suite editor| B2[+ Add Tests button]
        B2 --> B3[Test picker modal]
        B3 --> B4[Search, filter, multi-select]
        B4 --> B5[Add selected tests]

        B1 -->|From tests list| B6[Select tests checkbox]
        B6 --> B7[Actions - Add to Suite]
        B7 --> B8[Select destination Suite]
        B8 --> B9[Confirm add]

        B1 -->|Shared test| B10[Same test in multiple suites]
        B10 --> B11[Test referenced, not copied]
    end

    subgraph Manage["Manage Suite Contents"]
        C1[Suite Detail] --> C2[Edit mode]
        C2 --> C3{Action?}

        C3 -->|Reorder| C4[Drag to reorder]
        C3 -->|Remove| C5[Remove from suite]
        C3 -->|Add tags| C6[Select - Add tags]
        C3 -->|Run| C7[Run in the page header]
    end

    B5 --> D[Suite has tests]
    B9 --> D
    C4 --> D
    C5 --> E[Test removed from this suite only]
    C6 --> D
    C7 --> F[Execution starts]

    D --> G[Success: Suite organized]

    style G fill:#22c55e,color:#fff
    style E fill:#f59e0b,color:#fff
```

| Outcome | Indicator |
|---------|-----------|
| **Suite created** | Appears in Suites list, ready for tests |
| **Tests added** | Tests appear in suite's test list. Test remains in any other suites it belongs to. |
| **Tests removed** | Test removed from this suite only. Test itself and other suite memberships unaffected. |

WAVE refuses to run a Suite with no Tests. In the list of Suites, the Run button of such a Suite is disabled.
:::

## The page of a Suite

::: basics
Click a Suite in the list to open its page. The left side shows its description, tags and variables, and the main part shows its Tests.

::: details
Click a Suite in the list to open its page. The page has two parts. You can close the left part to give the Tests more room.

| Part | What it shows |
|---|---|
| Left | Description, status and tags, the dates when the Suite was created and last changed, and its variables |
| Main | The Tests of the Suite, in the order in which they run |

The pencil icon beside 'Details' opens a window to change the name, the description and the tags of the Suite.

The table shows the place of each Test in the order, its name, its status and its last run. The status and the last run are the same as in the [list of Tests](01-lists.md#read-the-status-and-the-last-run). They tell about the latest run of the Test, alone or in a Suite or a Regression.

The columns 'Tags', 'Created At' and 'Updated At' are hidden at first. To show them, use 'Columns'. Search the table by name, or filter it by status or by the tags of its Tests. The status filter has the same choices as in the [list of Suites](#the-list-of-suites).

At the top of the page, you can do this:

- **Run**: WAVE asks for an environment and starts the run. See [Run Suites and Regressions](../09-run-and-debug/03-run-suites-and-regressions.md).
- **Export**: Save the Suite to a file.
- **Delete**: WAVE asks you to confirm before it deletes the Suite. The Tests stay, because a Suite only links to them. A Regression that has the Suite loses it.

::: design
**Detail/Edit** (2-panel, same route with toggle): Collapsible left sidebar (~250px) | Tests list (flex)

Left sidebar contains:
- **Top section**: Name, Description, Tags (read-only in the sidebar, edited in a modal dialog)
- **Bottom section**: Suite variables table (read-only in the sidebar; in the edit dialog the name / type / secret columns are authored inline and the Value column uses the shared type-aware value editing surface - see [Variable Type Editors](../06-variables/02-add-and-edit-a-variable.md))

The sidebar also shows the status of the Suite and the dates when it was created and last changed.

Tests list contains:
- Summary bar: pass/fail/never_run counts
- Table columns: #, Test Name, Status, Last Run, Actions; Tags is offered in Columns and hidden by default. Each row shows the Test's real status and last run, the same as its row on the Tests list
- Drag-and-drop reordering via grip handles (edit mode only)
- Run order: a suite runs its tests one at a time, in list order; tests have no per-test parallel flag

**REQ-5.2.1.36** Tag filters match any picked tag

**Suite Test Rows Carry Tags**: Each Test row of a Suite's tests table carries the Test's own tags, the same ones the Tests list shows. The Tags column is offered in Columns, hidden by default, and shows each Test's tags when turned on. The Tags filter of the table offers every tag of the Suite's Tests.

The table also has a search by name. Created At and Updated At are offered in Columns too, hidden at first.
:::

## Add, order and remove Tests

::: basics
On the page of the Suite, click 'Edit Tests'. Click 'Add Tests' to pick Tests from a list, drag a Test to change the order, and click 'Save'. A Test that you remove from a Suite is not deleted.

When you leave the page before you save the list, WAVE asks if you want to save your changes.

::: details
On the page of the Suite:

1. Click 'Edit Tests'.
2. Change the list:
   - To add Tests, click 'Add Tests', select them and click 'Add Selected'.
   - To change the order, drag a Test by its handle.
   - To remove a Test, click 'Exclude from suite' at the end of its row. To remove several, click 'Mass Action', select them, and pick 'Exclude from suite'.
3. Click 'Save'. To leave the Suite as it was, click 'Cancel'.

When you leave the page with changes to the list that are not saved, the window 'Unsaved changes' opens:

| Button | What it does |
|---|---|
| 'Cancel' | You stay on the page and keep your changes. |
| 'Discard' | WAVE drops your changes and leaves the page. |
| 'Save' | WAVE saves the list and then leaves the page. When it cannot save, you stay on the page with your changes. |

The window opens when you go back, click a link or use the menu. It does not open when the list is the same as the saved one. A search, a filter or another page of the table keeps your changes.

WAVE does not ask about the list when you reload the page or close the browser tab, so save it first.

While you do not edit the list, click the name of a Test to open it in the [Workbench](../05-workbench/index.md). The pencil icon at the end of its row does the same.

You can also start from the list of Tests. Select one or more Tests there, and use 'Add to Suite' or 'Remove from Suite'. See [Lists](01-lists.md#act-on-one-row-or-on-several).

::: design
| Header Action | Behavior |
|---------------|----------|
| Edit/Save/Discard | Toggle between detail and edit mode |
| + Add Tests | Opens test picker modal (large, searchable, filterable, multi-select) |
| Run | Launches execution |
| Export | Suite export dialog |

| Test Action | Behavior |
|-------------|----------|
| Run | Single test execution |
| Edit | Opens Test Canvas |
| Remove | Removes test reference from this suite (non-destructive - test itself unaffected) |

In edit mode, the remove button of a row has the label 'Exclude from suite'. The Mass Action menu has the same action for several rows. Outside edit mode, a click on the name of a Test opens it in the Workbench, as Edit does.
:::

## Pick Tests from the list

::: basics
'Add Tests' opens a window with your Tests. Search by name or filter by tags, select the Tests that you want, and click 'Add Selected'.

::: details
The window shows each Test with its status and tags. You cannot select a Test that is already in the Suite. The same window adds Suites to a Regression.

- **Search and tags**: Both look through all Tests, not only the ones on the screen. A new search or tag starts the list from the top.
- **More rows**: The window loads 25 Tests at a time. Scroll near the end of the list to load the next ones. 'Loading…' shows over the rows while they load. While more are left, a line below the list shows the total number and asks you to refine your search.
- **Selection**: Your selection stays when you scroll, search or change the tags. The button 'Add Selected' shows how many Tests are selected. It works only when you select at least one.

When WAVE cannot load the list or the tags, the window says what failed. Click 'Try Again' to load both. When only the next Tests of a long list fail to load, the rows and your selection stay. Click 'Try Again' at the end of the list to load those Tests.

::: design
Shared modal invoked by Suite Detail (add tests) and Regression Detail (add suites). Server-paginated with incremental scroll loading.

> PICKER-1 through PICKER-5

Shared modal for searching, filtering, and selecting entities to add to a parent. Invoked by Suite Detail (add tests to a suite) and Regression Detail (add suites to a regression). Results are server-paginated and loaded incrementally as the user scrolls.

| Element | Component | Customization |
|---------|-----------|---------------|
| Container | `dialog` | Title, description, filter row, list, footer |
| Filters | Shared search input with search icon and clear button, `popover` + `command` (tags) | Debounced search, multi-select tags; both apply to every page request |
| Row | Custom `button` | Checkbox + name + status/tags badges; excluded rows disabled |
| List | Scroll container | Renders the first page; appends the next page when scrolled near the bottom |
| Incremental load | Floating badge | Spinner + "Loading…" anchored bottom-center of the list while the next page loads; overlays rows without displacing them |
| Failed next page | Floating `button` | Refresh icon + "Try Again" in the badge's place; the rows already loaded stay on screen and no further page is requested until it succeeds |
| More-available hint | Custom | Subtle line below the list while more remain: "{total} {entity} - refine your search to narrow down" |
| Error | `alert` + `button` | Alert icon, "Unable to load {what failed}", "Try Again"; reuses the shared list error pattern (LIST-5), replacing the list when the first page or the tag list fails |
| Footer | `button` | Cancel, Add Selected (disabled when none selected) |

The page size is fixed; changing the search or tag filter restarts paging from the first page. Selection persists across page loads and filter changes. What a failed read does depends on whether there is a list to keep. The reads that build the list - the first page and the tag list when the modal opens, the first page again after every search or tag change - replace the list with the error state whichever of them failed, and that one Try Again re-reads the first page and the tag list together. A next page requested by scrolling has a list behind it, so it keeps it: the loaded rows and the selection made from them stay, the loading badge is replaced in the same spot by a Try Again that re-requests only that page, and paging waits there until it succeeds. The modal is the surface its own reads serve, so a failure lands in the modal and never blurs the page behind it (LIST-18).
:::

## Use one Test in several Suites

::: basics
A Suite links to its Tests and does not copy them. One Test can be in many Suites, and a change to the Test shows in all of them.

::: details
There is one copy of each Test. A Suite only links to it, so these rules hold:

- A Test can be in several Suites, or in none.
- When you change a Test, it changes in every Suite that has it.
- When you remove a Test from a Suite, the Test itself and its other Suites stay the same.

The 'Suite' column in the [list of Tests](01-lists.md#what-each-list-shows) tells which Suites have a Test.

This example has three Suites. All of them use the same Test to prepare the system, and two of them use the same Test to clean up. Tags group the Tests in a second way, across all Suites.

::: details design
```
Suite: "TLS Validation" (full regression)
├── Test: "Deploy TLS Service" [tag:setup]       <-- shared prep test
├── Test: "Certificate expiry" [tag:critical]
├── Test: "Handshake timeout" [tag:performance]
├── Test: "Cipher negotiation" [tag:security]
└── Test: "Teardown TLS Service" [tag:cleanup]   <-- shared teardown test

Suite: "TLS Quick Smoke" (mini-suite)
├── Test: "Deploy TLS Service" [tag:setup]       <-- same prep test
├── Test: "Certificate expiry" [tag:critical]     <-- same test
└── Test: "Teardown TLS Service" [tag:cleanup]   <-- same teardown test

Suite: "API Health"
├── Test: "Deploy TLS Service" [tag:setup]       <-- same prep test, reused
├── Test: "Endpoint 200" [tag:critical, tag:smoke]
└── Test: "Rate limiting" [tag:performance]
```

::: design
**Test-Suite Model**: Many-to-many. Tests are independent entities referenced by suites like playlists. A test can belong to multiple suites. Removing a test from a suite only removes the reference.

| Rule | Rationale |
|------|-----------|
| **Tests can belong to multiple Suites** | Same test reusable across suites (e.g., prep/teardown tests, mini-suites referencing subsets). Suites act as playlists. |
| **Unassigned is valid** | Tests can exist independently (drafts, orphans, standalone) |
| **Adding references, not copies** | Suites reference tests. One test definition, many suite memberships. Updating the test updates it everywhere. |
| **Suites can be empty** | Placeholder for future tests, or all tests removed |
| **Removing does not delete** | Removing a test from a suite only removes the reference. The test itself is unaffected and may remain in other suites. |

Tests are independent entities. Suites reference tests like playlists. This enables:

Tags provide additional cross-cutting organization alongside suite membership.
:::

## Suite variables

::: basics
A Suite can have variables of its own, such as a timeout. Every Test in the Suite can use them.

::: details
The Tests of a Suite can use its variables. Write `suite.` before the name to use a variable of the Suite in a Test, such as `suite.timeout`. The Variable Manager of a Test does not show these variables.

To change them, click the pencil icon beside 'Variables' on the page of the Suite. Each variable has a name, a type, a value and a mark that makes it secret. The value field depends on the type, as in [Add and edit a variable](../06-variables/02-add-and-edit-a-variable.md).

Two Suites that share a Test can have a variable with the same name only when it has the same type in both. Otherwise WAVE does not save the change:

- When you change the variables, the window shows the conflict. Change the type or the name of the variable.
- When you change the Tests, the window 'Variable type collision' names the variable and the other Suite. Click 'Remove conflicting tests' to take these Tests out of the list, and save again.

::: design
Suite variables are accessed via `suite.var_name` namespace in test expressions (same pattern as profile references). They are NOT shown in the test's variable manager.

WAVE does not save a Suite when one of its variables has the same name as a variable of another Suite that shares a Test with it, and a different type. After a change of the Tests, the window 'Variable type collision' names the variable and the other Suite, and 'Remove conflicting tests' takes the Tests out of the list.
:::

## The list of Suites

::: basics
The 'Suites' page lists all Suites with the number of Tests, the status and the last run of each one. Use tags to find a Suite.

::: details
The list shows the name, the number of Tests, the status and the last run of each Suite. 'Last Run' gives the time relative to now.

[Lists](01-lists.md#read-the-status-and-the-last-run) tells what the status and 'Last Run' show during a run and after it. It also tells how to search, filter, sort and select rows.

The status filter offers 'Running', 'Passed', 'Failed', 'Stopped', 'Skipped' and 'Never Run'. When you sort by status, the rows follow this order. The tag filter shows the Suites with any of the tags that you pick.

::: design
**List**: Same as [Entity Lists](01-lists.md). Columns: Name, Tests count, Status, Last Run, Actions. The list refreshes while open (REQ-5.2.1.35).

**REQ-5.2.1.36** Last Run of a Suite

Last Run on the Suites list says when the Suite's latest run ended, so the time and the status beside it describe the same finished run (LIST-7, LIST-29). While a run of the Suite is in progress, Status reads Running and Last Run shows the time it started. The time keeps the list's relative format. The `last_run` an assistant reads from MCP `list_suites` follows the same rule, and its `status` is the status the list shows.

**Rows on the Suite Page**: Each Test in the Suite's tests table shows its own last status and last run, whether it ran alone or in a Suite or Regression, by the rules of the Tests list.

**REQ-5.2.1.36** Last Status and the Status Filter

**Skipped** (LIST-7): A run that ended skipped reads `Skipped`, in gray, wherever a last status shows: the Tests, Suites and Regressions lists, the tables on the Suite and Regression pages, the Dashboard, Reports and Artifacts, and the answers an assistant reads over MCP. It never reads Running once it has ended.

**One Status Filter** (LIST-32): The Status filter offers the same six values, in the same order, on the Tests, Suites and Regressions lists and in the tables on the Suite and Regression pages.

| Surface | Values |
|---------|--------|
| Tests, Suites, Regressions, the tables on the Suite and Regression pages | Running, Passed, Failed, Stopped, Skipped, Never Run |
| Reports, Artifacts | Passed, Failed, Stopped, Skipped |

Sorting by status on the Tests, Suites and Regressions lists follows the order of the six values. The window that adds Tests to a Suite, or Suites to a Regression, shows each item's status by the same names, so a run that was stopped or skipped is never shown as Never Run.

**REQ-5.2.1.36** Leaving With an Unsaved List

Leaving a Suite page in edit mode with an unsaved list asks first, whether the user leaves by Back, a link or the menu (SUITE-26). The question is the shared unsaved changes window the Settings pages use.

| Element | Value |
|---------|-------|
| Title | `Unsaved changes` |
| Text | `You have unsaved changes. What would you like to do?` |
| `Cancel` | Stays on the page with the edits |
| `Discard` | Drops the edits and leaves |
| `Save` | Saves and leaves once the save succeeded |

**When It Asks**: Only when the list differs from the saved one; edit mode alone asks nothing. A search, a filter or a page change of the table stays on the same page, so it asks nothing and keeps the edits. When the save shows its own window about conflicting Tests, only that window shows, and after it closes the page stays with the edits. A reload or a closed tab asks nothing about the list.

**One Matching Rule** (LIST-30): Every tag filter in WAVE shows the rows that carry any of the picked tags: picking two tags shows rows with either tag, and rows with both. The rule is the same on every surface that filters by tag: the Tests, Suites, Regressions and Profiles lists, Settings Environments, the Functions list and the Functions library, a Suite's tests table and a Regression's suites table.
:::

## Import and export

::: basics
Export a Suite to save it as a file. Import such a file to bring the Suite into WAVE.

::: details
You can export a Suite as a YAML or JSON file. Several Suites go into one ZIP file. You choose what happens to secret values in the file. The file names the Tests of the Suite, but does not hold them.

To import, click 'Import' on the 'Suites' page. When a Suite with the same name exists, you choose to rename the new one, overwrite the existing one or skip it.

[Import and export](05-import-and-export.md) tells more about these choices.

::: design
**Import/Export**: Same pattern as tests - YAML/JSON format, ZIP for multiple, secrets handling choice (mask, keep encrypted or decrypt), conflict resolution on import (rename/overwrite/skip).
:::

::: design
## Design decisions

### The page of a Suite

| ID | Decision |
|----|----------|
| SUITE-21 | Run: prompts for environment |
| SUITE-22 | Edit: opens Test Canvas |
| SUITE-23 | Remove: non-destructive |
| SUITE-24 | No Duplicate on a Test row of a Suite |
| SUITE-25 | No Delete on a Test row of a Suite, only Remove |
| SUITE-26 | Leaving a Suite or Regression page in edit mode with an unsaved list, by Back, a link or the menu, asks with the shared Unsaved changes window: Cancel, Discard, Save. Edit mode with nothing changed asks nothing, and so does a search, filter or page change of the table |

### Create and edit a Suite

| ID | Decision |
|----|----------|
| FORM-1 | Modal dialog, not full page |
| FORM-2 | Same structure for Create and Edit |
| FORM-3 | Fields: Name (required), Description, Tags |
| FORM-4 | Overlay: #00000080 |
| FORM-5 | Modal width: 400px |
| FORM-6 | Create title: "Create Suite" |
| FORM-7 | Empty fields with placeholders |
| FORM-8 | Footer: [Cancel] [Create] right-aligned |
| FORM-9 | No Delete in Create |
| FORM-10 | Edit title: "Edit Suite" |
| FORM-11 | Fields pre-filled |
| FORM-12 | Tags as removable pills (blue ✕) |
| FORM-13 | Footer: "Delete Suite" (red, left) \| [Cancel] [Save Changes] |
| FORM-14 | "Save Changes" not "Save" |
| FORM-15 | Delete triggers confirmation |
| FORM-16 | 0 linked regressions: simple confirmation |
| FORM-17 | 1+ linked: enhanced with affected list |
| FORM-18 | Delete cascades |
| FORM-19 | Same pattern for Test deletion |

### The window to pick Tests or Suites

| ID | Decision |
|----|----------|
| PICKER-1 | Server pagination, 25 per page; the next page auto-loads when the list is scrolled near the bottom (infinite scroll). The active search + tag filter apply to every page; changing either restarts from page 1. |
| PICKER-2 | A floating "Loading…" pill (spinner + label) is anchored to the bottom-center of the list while the next page is fetched; it overlays the rows and never displaces them. Mirrors the console's loading indicator. If that page fails, a "Try Again" pill takes the same spot and re-requests it; the rows already loaded stay on screen and no further page is fetched until the retry succeeds. |
| PICKER-3 | While more results remain, a subtle line below the list reads "{total} {entity} - refine your search to narrow down". The total is shown as a refine signal, not a running "N of M" count. Hidden once everything is loaded or the set fits one page. |
| PICKER-4 | A read that fails before there is a list to keep - the first page or the tag list when the modal opens, and the first page after a search or tag change - shows the shared error state in the list area (alert icon + "Unable to load {what failed}" + "Try Again"; reuses LIST-5) instead of a silent empty list, and that "Try Again" re-reads the first page and the tag list together. The title names the read that failed rather than always naming the entity, because a tag failure that reads "Unable to load tests" says something untrue about the tests. A failed additional page does not come here: rows and a selection are already on screen, this state would throw both away over one page that did not arrive, and the pill it is retried from (PICKER-2) is where the user was already looking. |
| PICKER-5 | Selection persists across page loads and filter changes; "Add Selected" reflects the running count. |
:::
