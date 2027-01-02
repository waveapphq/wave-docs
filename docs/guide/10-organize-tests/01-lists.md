# Lists

::: basics
WAVE shows your Tests, Suites, Regressions and runs in lists. Each kind has its own page with one row for each item. You search and sort all of them in the same way.

::: details
The list pages share these parts:

| Part | What you do with it |
|---|---|
| Buttons beside the title | Create an item, such as a new Test, or [import](05-import-and-export.md) items from a file. A list of results, such as 'Executions', has no such button. |
| Search | [Find rows](#find-a-row) by their name. |
| Filters | Show only the rows that match, such as one status or some tags. |
| 'Mass Action' | Act on several rows at once. Every list but 'Reports' has it. |
| 'Columns' | Show or hide columns. |
| Table | Read one item in each row. |
| Actions at the end of a row | Use the button for the most common action, or open the menu for the others. |

::: design
> LIST-1 through LIST-30, BULK-1 through BULK-4

All entity lists follow a consistent pattern:

```
┌────────────────────────────────────────────────────────────────────────┐
│  {Entity Name}                                    [+ New {Entity}]     │
├────────────────────────────────────────────────────────────────────────┤
│  🔍 Search...     [Filter ▾]     [Columns ▾]                           │
├────────────────────────────────────────────────────────────────────────┤
│  Name              │ Version │ Count  │ Status  │ Actions              │
├────────────────────┼─────────┼────────┼─────────┼──────────────────────┤
│  {Item Name}       │ x.y.z   │ N      │ ✓ Pass  │ ▶  ⋮                 │
│  {Item Name}       │ x.y.z   │ N      │ ✗ Fail  │ ▶  ⋮                 │
└────────────────────┴─────────┴────────┴─────────┴──────────────────────┘
```

| Component | Purpose |
|-----------|---------|
| **Header** | Title + primary action button |
| **Search** | Filter by name/description, or by name/user in Executions and Reports |
| **Filter dropdown** | Status, date range, tags, etc. |
| **Columns dropdown** | Show/hide secondary columns |
| **Table** | Primary + secondary (toggleable) columns |
| **Quick action (▶)** | Most common action (usually Run) |
| **More menu (⋮)** | Edit, Duplicate, Delete, Export |

| Element | Component | Customization |
|---------|-----------|---------------|
| Table | `table` | Sortable, sticky header, hover |
| Pagination | `pagination` + `select` | Count, 10/25/50/100 |
| Row checkbox | `checkbox` | Selection column |
| Row actions | `dropdown-menu` | Edit, Delete, Duplicate, Run |
| Mass action | `button` + `dropdown-menu` | Disabled when 0 (BULK-4) |
| Loading | `skeleton` | 9 rows (LIST-4) |
| Empty | Custom + `button` | Icon, message, CTA (LIST-6) |
| Error | `alert` + `button` | Red icon, Try Again (LIST-5) |
| Blocked | `card` + `collapsible` + `button` + `tooltip` | Warning icon, alert role, Try Again, folded Details with a copy control; non-modal card rendered outside the inert route content, shell unaffected (LIST-10 through LIST-26) |
| Filters | `input`, `select`, `popover` + `command`, `dropdown-menu` | Search, Status, Tags, Columns |
:::

## What each list shows

::: basics
A row of a Test, a Suite or a Regression shows its name, status and last run, and a 'Run' button. Click the name to open the item. For runs, see [Past runs](../11-results/01-past-runs.md).

::: details
| List | What a row tells you | Button in the row |
|---|---|---|
| Tests | Name, Suite, status and last run | Run |
| [Suites](02-suites.md) | Name, number of Tests, status and last run | Run |
| [Regressions](03-regressions.md) | Name, number of Suites and Tests, status and last run | Run |
| [Profiles](../12-connection-profiles.md) | Name, type, environments and usage | Edit |
| [Executions](../11-results/01-past-runs.md) | Name, type, who started the run, start, duration and status | View |
| [Reports](../11-results/02-reports.md) | Name, type, status, end of the run, duration and report | View |
| [Artifacts](../11-results/03-artifacts.md) | The run, its type and status, its end, number of files and size | Open |

Click the name of a Test to open it in the [Workbench](../05-workbench/index.md). The name of a Suite or a Regression opens its page.

In the list of Tests, the 'Suite' column shows the Suite that has the Test. When several Suites have it, the column shows their number, such as '3 suites'. Click the number to see their names.

::: design
| List | Primary Columns | Quick Action |
|------|-----------------|--------------|
| Regressions | Name, Version, Suites count, Status | ▶ Run |
| Suites | Name, Tests count, Status, Last Run | ▶ Run |
| Tests | Name, Suite, Status, Last Run | ▶ Run |
| Profiles | Name, Type, Environments, Usage | Edit |
| Executions | ID, Entity, Started, Duration, Status | View |
| Reports | Name, Type, Status, Finished, Duration, Report | View |
| Artifacts | Execution, Type, Status, Finished, Artifacts, Size | Open |

**Tests List Page Changes**: Suite column shows count ("3 suites") with click-to-open popover listing suite names. "Move to Suite" bulk action replaced with "Add to Suite". New "Remove from Suite" bulk action.

When a Test is in one Suite, the Suite column shows the name of that Suite.

A click on the name of a Test opens it in the Workbench. The name of a Suite or a Regression opens its page.
:::

## Find a row

::: basics
Type a part of the name in the search field, and the list shows the matches while you type. Filters make the list shorter, for example to show only failed Tests.

::: details
The list changes while you type. Where the search looks depends on the list:

| List | Where the search looks |
|---|---|
| Tests, Suites and Regressions | The name and the description |
| 'Executions' and 'Reports' | The name, and the user who started the run |
| 'Profiles' and 'Artifacts' | The name |

The Tests list has these filters:

| Filter | What it shows | Example |
|---|---|---|
| Suite | The Tests of the Suites that you pick | 'TLS Validation' |
| Status | The Tests with the status that you pick | 'Failed' |
| Tags | The Tests with at least one of the tags that you pick | `critical`, `smoke` |

The lists of Suites and Regressions have the filters for status and tags. In these three lists, you can pick the statuses 'Running', 'Passed', 'Failed', 'Stopped', 'Skipped' and 'Never Run'. The lists 'Reports' and 'Artifacts' have a status filter too, with 'Passed', 'Failed', 'Stopped' and 'Skipped'.

When you pick two tags, you see the rows with either tag. Every tag filter in WAVE works this way.

'Clear Filters' takes away the search and all filters at once. It shows only while you use one of them.

The search, the filters, the page and the page size are in the address of the page. Each change is one step, so the 'Back' button of your browser undoes it. The sort is not in the address.

::: design
| Filter | Purpose | Example |
|--------|---------|---------|
| Name/Description | Find by text | "opensearch", "healthcheck" |
| Suite | Scope to feature area | Suite = "TLS Validation" |
| Labels/Tags | Find by category | tag:critical, tag:smoke |
| Status | Find by result | Running, Passed, Failed, Stopped, Skipped, Never Run |

In the lists of Profiles and Artifacts, the search looks only in the name.

While a search or a filter is on, the button 'Clear Filters' takes all of them away.

Applies to: **Tests, Suites, Regressions, Executions, Reports**

```mermaid
flowchart TD
    A[Any list view] --> B{More rows than the page size?}

    B -->|No| C[One page, page buttons disabled]
    B -->|Yes| D[Paginated view]

    D --> E[Show N per page - user configurable]
    E --> F[Filters essential]
    F --> G[Search indexes name + description, or name + user in Executions and Reports]

    G --> H{User searching?}
    H -->|Yes| I[Instant results as you type]
    H -->|No| J[Encourage filtering]

    I --> K[Results highlight matches]
    J --> L[Suggest: 'Try filtering by Suite or tag']
```
:::

## Sort the rows and pick the columns

::: basics
Click the header of a column to sort the list by it. Use 'Columns' to show or hide columns.

::: details
Click the header of a column to sort the list by it.

The 'Tags' header sorts the Tests by their tags. WAVE puts the tags of each Test in order from A to Z and compares them as one text. Capital and small letters count as the same. A Test with no tags comes first when you sort upward. Every list treats an empty column this way.

'Columns' shows and hides the less important columns. In the lists of Tests, Suites and Regressions, the columns 'Tags', 'Created At' and 'Updated At' are hidden at first.

When a table is wider than the page, scroll it sideways. The name on the left and the actions on the right stay in view.

::: design
**REQ-5.2.1.35** Tests List Sorting, Mass Action and Bulk Delete

**Sort by Tags**: The Tags header sorts the Tests list by its tags: each test's tags are sorted A to Z, joined and lowercased, and the lists compare on that text. A test with no tags sorts first in ascending order, the same rule the other lists follow for an empty column.

In the lists of Tests, Suites and Regressions, the columns Tags, Created At and Updated At are hidden at first.
:::

## Move through the pages

::: basics
A long list has several pages. Below the list, you see how many rows there are. Go to another page there, or show more rows on one page.

::: details
Below the table you see the number of rows, the page size and the buttons for the first, previous, next and last page.

A page shows 10, 25, 50 or 100 rows. The default is 25, and 10 in the lists 'Executions', 'Reports' and 'Artifacts'.

WAVE keeps the page size of each table for the browser session. When the [address of the page](#find-a-row) has a page size, that one wins. For other choices that WAVE keeps, see [Find your way around](../04-find-your-way-around.md#what-wave-remembers).

When all rows fit on one page, the controls still show, but you cannot use the page buttons. A table with no rows shows no controls, also when a search or a filter finds nothing.

::: design
| Setting | Default | Options |
|---------|---------|---------|
| Items per page | 25 | 10, 25, 50, 100 |

The chosen page size is kept in the page URL and, per table, for the browser session (REQ-5.2.1.50). The URL wins when it holds a page size.

The lists Executions, Reports and Artifacts start with 10 rows on a page.

| Scenario | Target |
|----------|--------|
| Initial list load (1000 items) | < 500ms |
| Filter application | < 200ms |
| Search results | < 100ms (debounced) |
| Pagination | < 200ms |
:::

## Read the status and the last run

::: basics
A Test, a Suite or a Regression shows the result of its latest run. The list updates by itself, so you see a run start and end.

::: details
The status has a colored dot and one of these words:

| Status | Color |
|---|---|
| 'Passed' | Green |
| 'Failed' | Red |
| 'Running' | Blue, with a dot that pulses |
| 'Stopped' | Gray |
| 'Skipped' | Gray |
| 'Never Run' | Gray |

A run can end as 'Skipped' when a [Halt](../../blocks/02-controls/10-halt.md) stops it. A row that ran at least once never shows 'Never Run'. The dot does not pulse when your system asks for less motion.

A Test shows 'Running' while a run of it goes on, also when the run is paused. This holds for a run from a list, a run from the Workbench and a debug run.

A restart of WAVE does not change the result or the time of a Test's last run. A run that the restart cut off shows 'Stopped', with the time when WAVE started again.

'Last Run' shows the start time while a run goes on. After the run, it shows the time when the run ended. A Suite or a Regression also shows 'Running' during its run, and its 'Last Run' follows the same rule.

The lists of Tests, Suites, Regressions and Executions read their rows again every 5 seconds. They stop while the browser tab is hidden. An update changes only the rows with news. Your scroll position, selection, open menus, sort, filters and page stay as they are. When an update fails, the last good rows stay.

::: design
**REQ-5.2.1.35** Lists refresh while open

The Tests, Suites, Regressions and Executions lists stay current while they are open, so a run that starts or ends shows on its row without a reload (LIST-28).

**Refresh**: Each of the four lists reads its rows again every 5 seconds while its page is visible, and stops while the browser tab is hidden. A run's start or end therefore shows within about 5 seconds.

**No Flash**: A read that brings no change moves nothing on screen: no loading state, no skeleton and no row drawn again; scroll position, row selection, an open row menu or filter menu, sort, filters and page all stay as they are, and focus never moves. A read that brings a change shows it in the rows it changes. A failed read keeps the last good rows on screen, as LIST-26 says for every timed read.

**Running Rows** (LIST-29): A Test's row on the Tests list reads `Running` with the pulsing blue dot of LIST-7 while a run of that Test is in progress: a tracked run, a run from the Workbench's own Run, and a debug run, also while it is paused. While running, Last Run shows the time the run started; after the end, the row shows the result and Last Run the time the run ended. A restart of WAVE changes neither: the last result of a Workbench run is kept too, and a run the restart cut off reads `Stopped`, its Last Run the time WAVE started again. The pulsing dot follows the reduced-motion rule. Suites and Regressions follow the same Last Run rule (REQ-5.2.1.36 Last Run of a Suite, REQ-5.2.1.37 Last Run of a Regression).
:::

## Act on one row or on several

::: basics
Click 'Run' in a row, or open the `⋯` menu beside it for other actions, such as 'Edit'. To act on several rows, click 'Mass Action' and select them.

::: details
The `⋯` menu of a Test, a Suite or a Regression has these actions:

| Action | What it does |
|---|---|
| 'Edit' | Opens a window with the name, description and tags of a Test. For a Suite or a Regression, it opens its page. |
| 'Duplicate' | Makes a copy with the name `<name> (Copy)`. When another item of the same kind has this name, WAVE makes no copy and shows the notice 'Duplicate Failed'. |
| 'Export' | Saves the item to a [file](05-import-and-export.md). |
| 'Add to Suite', 'Remove from Suite' | Changes the Suites of a Test. Pick the Suite and confirm. |
| 'Delete' | [Deletes](#delete-from-a-list) the item. |

To act on several rows:

1. Click 'Mass Action'. A column with checkboxes shows, and the button now shows how many rows are selected.
2. Select the rows.
3. Click the button again and pick an action.

The cross beside the button ends the selection.

| List | Actions for several rows |
|---|---|
| Tests | 'Export', 'Duplicate', 'Add to Suite', 'Remove from Suite', 'Delete' |
| Suites | 'Export', 'Duplicate', 'Delete' |
| Regressions | 'Export', 'Duplicate', 'Delete' |

In these three lists, the menu opens with no row selected, but you cannot pick an action. You cannot start several rows at once. Start a run from its row or from the page of the item. See [Run Suites and Regressions](../09-run-and-debug/03-run-suites-and-regressions.md).

'Executions' and 'Artifacts' have other actions for several rows. See [Past runs](../11-results/01-past-runs.md#find-a-run) and [Artifacts](../11-results/03-artifacts.md#download-artifacts).

::: design
**REQ-5.2.1.35**

**Mass Action**: The Mass Action menus of the Tests, Suites and Regressions lists hold no Run (BULK-3); a run starts from a row's Run action or a detail page's Run button ([Run Suites and Regressions](../09-run-and-debug/03-run-suites-and-regressions.md)). The Tests list offers Export, Duplicate, Add to Suite and Remove from Suite, then Delete; the Suites list Export and Duplicate, then Delete; the Regressions list Export and Duplicate, then Delete.

The menu of a Test row also has Add to Suite and Remove from Suite. Edit on a Test opens a window with its name, description and tags, and on a Suite or a Regression it opens the page. A copy gets the name `<name> (Copy)`. When another item of the same kind has this name, WAVE makes no copy and shows the notice 'Duplicate Failed'.

The cross beside the Mass Action button ends the selection.

The list of Reports has no Mass Action.
:::

## Delete from a list

::: basics
Pick 'Delete' in the menu of a row and confirm. You cannot undo it. WAVE keeps an item that a run uses. Stop the run first, then try again.

::: details
WAVE asks you to confirm, and a delete has no undo.

WAVE takes a deleted Test out of every Suite that has it, and a deleted Suite out of every Regression that has it. The Tests of a deleted Suite and the Suites of a deleted Regression stay.

WAVE refuses to delete a Test, a Suite or a Regression while a run of it goes on. It also refuses to delete a Test in these cases:

- A Suite or a Regression with the Test runs or is paused.
- A run of the Test in the Workbench goes on or is paused.

When a run is in the way, the notice 'Cannot delete test' shows, or the same for a Suite or a Regression. It says `Execution <id> is still running. Stop it and try again.` Click 'View execution' in the notice to open the run and stop it. Stop a run of the Workbench in the Workbench. The notice stays until you close it.

The Test that is open in the Workbench stays open with its unsaved changes, unless you deleted that Test.

### Delete several items

'Delete' under 'Mass Action' asks you first, in the lists of Tests, Suites, Regressions, [Functions](../08-functions/05-function-library.md), [Profiles](../12-connection-profiles.md) and [Environments](../14-settings/index.md#environments). The title of the window gives the number, such as `Delete 3 items?`. The number counts every row that you selected, also rows on other pages and rows that a search hides. Click 'Delete All' to go on, or 'Cancel'.

The window can also list the names, 10 at most. With more names than that, it lists none:

- For Environments and Profiles, the names of all selected rows count.
- For the other lists, only the names of the selected rows on the screen count.

When a profile uses one of the environments, the values that profiles keep for them go too. You cannot bring them back, so 'Delete All' stays off until you type `delete` in the window.

### When WAVE refuses some of the items

When you delete or duplicate several items, WAVE does all that it can. The items that it refuses stay in the list, and the selection ends. One notice, 'Delete Failed' or 'Duplicate Failed', tells how many items worked. It names each refused item, with the reason in parentheses:

`3 of 5 suites were deleted. Not deleted: "Login", "Checkout" (running or paused).`

| Reason | What it means |
|---|---|
| `running or paused` | A run of the item goes on or is paused, or such a run uses the Test. |
| `used by a Test` | A Test uses the profile. |
| Another text, such as `not found` | The WAVE host tells why it refused the item. |

This holds for the six lists above, and for a delete of several runs in 'Executions'. A Suite in a Regression is no reason to refuse it. A Function that is in use goes too.

::: design
Delete attempts against a test, suite, or regression currently referenced by a running or paused tracked execution are rejected at the server with `409 Conflict`. A test is also blocked while a running or paused suite or regression execution carries it, or while a workbench session is running or paused on it. The response payload carries the identifiers of the blocking executions and workbench sessions so the UI can route the user to the right place to resolve the block.

**Toast Surface**: The UI does not open a modal for this case. The user initiated the delete, so the inline toast channel described in REQ-5.2.1.19 is the appropriate acknowledgment. The toast uses the destructive severity and includes a link action navigating to the execution detail view where the user can stop the blocking execution and retry the delete.

| Element | Property | Value |
|---------|----------|-------|
| Severity | Variant | Destructive |
| Title | Pattern | "Cannot delete `<entity type>`" |
| Description | Pattern | "Execution `<id>` is still running. Stop it and try again." |
| Action link | Label | "View execution" |
| Action link | Target | `/executions/<id>` |
| Dismissal | Behavior | Stays until closed |

**No Pre-Check**: The UI does not pre-flight a "can I delete?" request before opening its confirmation dialog. The user confirms the delete in the usual destructive-action dialog, the delete request fires, and if the server returns `409` the destructive toast replaces the success feedback. Avoiding the pre-check keeps the interaction symmetric with every other destructive action in the product and sidesteps the race where an execution starts between the pre-check and the delete.

**Bulk Delete With a Refused Test**: A bulk delete of tests deletes every selected test that is free and refuses the one that is running or paused; a paused test counts as running. The list never stays silent about it: one error toast reports the outcome by name, the refused test stays in the list, and selection mode ends as after any bulk delete. The toast and its text are the same on every list (REQ-5.2.1.35 Refused Items of a Bulk Action in [Delete from a list](#delete-from-a-list)).

**REQ-5.2.1.35**

**Tests List Bulk Delete**: When a bulk delete is refused for a test that is running or paused ([Delete from a list](#delete-from-a-list)), the other tests are deleted, the refused test stays in the list, selection mode ends, and one error toast reports it by name (REQ-5.2.1.35 Refused Items of a Bulk Action). A paused test counts as running. The test open in the Workbench stays open, with its unsaved edits, unless it is one of the tests deleted (REQ-5.2.1.35 in [Save a Test](../05-workbench/09-save-a-test.md)).

**REQ-5.2.1.35** Refused Items of a Bulk Action

A bulk Delete or Duplicate does everything it can and names what it could not (BULK-5). One rule holds for the Tests, Suites, Regressions, Functions, Profiles and Environments lists, and for the delete of Executions. Artifacts keep their own text.

**The Toast**: One error toast reports the whole action. It says how many of how many landed, then names every refused item once, in quotes, grouped by reason, with the reason after the names in parentheses.

| Case | Title | Text |
|------|-------|------|
| Some deletes refused | `Delete Failed` | `3 of 5 suites were deleted. Not deleted: "Login", "Checkout" (running or paused).` |
| Several reasons | `Delete Failed` | `1 of 3 profiles were deleted. Not deleted: "A" (used by a Test), "B" (<reason>).` |
| Every delete refused | `Delete Failed` | `0 of 2 suites were deleted.` and the names as above |
| Some duplicates refused | `Duplicate Failed` | `2 of 3 tests were duplicated. Not duplicated: "A" (<reason>).` |

**Reasons**: `running or paused` for a Test, Suite or Regression that a run holds; `used by a Test` for a Profile; for anything else the server's own reason, without the quoted ID and the final period, such as `not found`. A Suite that a Regression lists is not refused for that, and a Function that is in use is deleted all the same.

**After a Refusal**: The rest of the selection is still done, on Environments too; the refused rows stay, the selection is cleared and the list is read again.

**REQ-5.2.1.35** Question Before a Mass Delete

Every mass delete on the Tests, Suites, Regressions, Functions, Profiles and Environments lists asks first, in the one shared confirmation window (BULK-6, REQ-5.2.1.23). Its title gives the number, `Delete 3 items?`, which on every list counts every selected row, rows on other pages or hidden by a search included. The buttons are `Cancel` and `Delete All`.

Names are listed under the text, ten at most; when there are more than ten to list, none show. Which rows are named depends on the list:

- **Environments and Profiles** name every selected row, rows on other pages or hidden by a search included, so above ten selected no names show.
- **Tests, Suites, Regressions and Functions** name only the selected rows on screen, also when more than ten are selected in all.

| List | Text | Typed word |
|------|------|------------|
| Profiles | `This action cannot be undone. All selected profiles will be permanently removed.` | None |
| Environments, none used by a Profile | `This action cannot be undone. All selected environments will be permanently removed.` | None |
| Environments, at least one used by a Profile | The same, then `The values that profiles store for them are removed too.` | `delete`, in a field labeled `Type delete to confirm`; Delete All stays off until it is typed |

The typed word guards the values the Profiles store, which go with the Environment and cannot be brought back (SETTINGS-12).

| Element | Component | Customization |
|---------|-----------|---------------|
| Container | `alert-dialog` | Standard confirmation |
| Icon | AlertTriangle | Warning |
| Enhanced | Custom children list, `input` when it asks for a typed word | Type `delete` to confirm, only for several Environments when a Profile uses one of them (FORM-25 through FORM-30) |

A delete has no undo.

WAVE takes a deleted Test out of every Suite that has it, and a deleted Suite out of every Regression that has it. The Tests of a deleted Suite and the Suites of a deleted Regression stay.
:::

## Empty lists and errors

::: basics
An empty list of Tests, Suites or Regressions shows a button to create your first item. When WAVE cannot read the list, click 'Try Again'.

::: details
| What you see | What it means | What to do |
|---|---|---|
| Bars in place of rows | WAVE reads the list for the first time. | Wait. |
| An icon and a short text | The list has no items yet. | Click the button to create the first one. A list of results has no such button. It fills when you run your Tests. |
| 'No matching tests found', or the same for another list | No row fits the search and the filters. | Click 'Clear Filters', or change the search. |
| A red alert icon and 'Try Again' | WAVE could not read the rows. | Click 'Try Again'. |
| A card over the page, with 'Try Again' and 'Details' that you can open and copy | WAVE has the rows but could not read something else that the page needs, such as the tags for the filter. | Click 'Try Again'. |

The card names everything that did not load. You cannot use the list while the card shows, but the rest of WAVE works. You never see the red alert and the card together.

'Try Again' reads everything that failed, so one click is enough. When a list that has rows reads them again, the rows stay in view.

::: design
Error and Blocked answer different failures. Error replaces the page when the records themselves could not be read; Blocked leaves the page rendered but unusable when any other read failed, which is the only honest state for a list whose rows arrived but whose filter menus or editing surfaces would open on data that never came. Only the records are primary: the types and tags a list filters by are supporting reads and block on failure like every other. The two states never appear together, because a failed records read wins outright and clears any block the same load would otherwise have raised; a card over the full-page error state would render that state's own Try Again inert underneath it and make recovery two steps instead of one. When several supporting reads fail in the same load, the Blocked card names all of them and its Try Again re-runs exactly that set. Both retries behave the same way: the Error state's Try Again and the card's each re-run every read of that page that failed, so leaving a failed load is one press and nothing on screen is a remembered reason (LIST-24).

A list with no match for the search and the filters shows 'No matching tests found', or the same for its own kind, and the button 'Clear Filters'.
:::

::: design
## Design decisions

### Lists

| ID | Decision |
|----|----------|
| LIST-1 | Name (left) and Actions (right) columns sticky on horizontal scroll |
| LIST-2 | Full pagination: count, page size (10/25/50/100), first/last navigation |
| LIST-3 | Single-page: all controls shown, right side disabled (`--color-text-disabled`) |
| LIST-4 | Loading: 9 skeleton rows, skeleton pagination, varying bar widths. Skeletons stand in for the first read, and for a later read only when there are no rows to hold. A list that already has rows keeps them while it refreshes, so nothing the reader has open on a row is taken away under them |
| LIST-5 | Error: empathetic tone, "Try Again" button, red alert icon |
| LIST-6 | Empty: entity-specific icon, encouraging message, primary CTA |
| LIST-7 | Status: Passed (green), Failed (red), Running (blue), Stopped (gray), Skipped (gray), Never Run (gray) - no "Mixed". A run that ended skipped reads Skipped and never Running. A row that has ever run never reads "Never Run", so the status always agrees with the last-run timestamp beside it. This holds after a restart of WAVE too, for a Test that ran only in the Workbench as well |
| LIST-8 | Executions list has no "New" button |
| LIST-9 | Regression names follow "AppName Version" pattern |
| LIST-27 | A table with no rows draws no paging footer: no Showing line, no page size and no page controls, under the empty message. A search or filter that matches nothing draws none either. The rule lives in the shared table footer, so every table that uses it follows, among them the Network tables, the suite and regression detail views and the execution detail tables; LIST-2 and LIST-3 apply from the first row |
| LIST-28 | The Tests, Suites, Regressions and Executions lists read their rows again every 5 seconds while the page is visible, so a run's start and end show within about 5 seconds. A read with no change moves nothing: no loading state, no row drawn again, and scroll, selection, open menus, sort, filters, page and focus all stay |
| LIST-29 | A Test's row reads Running (LIST-7) while a run of it is in progress: a tracked run, a Workbench run and a debug run, also while paused. Last Run shows the start time while a run is in progress and the end time of a finished run, on the Tests, Suites and Regressions lists. A run cut off by a restart of WAVE reads Stopped, and its Last Run is the time WAVE started again |
| LIST-30 | Every tag filter in WAVE shows the rows that carry any of the picked tags; picking two tags shows rows with either |
| LIST-31 | Every table outside a dialog keeps its search, filters, page and page size in the page address, never its sort. Each change is one step, and the browser's Back undoes it on screen (REQ-5.2.1.5) |
| LIST-32 | The Status filter offers Running, Passed, Failed, Stopped, Skipped, Never Run, in that order, on the Tests, Suites and Regressions lists and the tables of the Suite and Regression pages; Reports and Artifacts offer Passed, Failed, Stopped, Skipped |
| BULK-1 | Selection button 118px, dropdown 155px |
| BULK-2 | Checkbox column 28px, prepended when selection active |
| BULK-3 | Actions: Export/Duplicate, then the list's own entries (Tests: Add to Suite, Remove from Suite), separator, Delete (red); no Run, a run starts from a row or a detail page |
| BULK-4 | 0 selected: dropdown items disabled (`--color-text-disabled`), menu still opens |
| BULK-5 | A bulk Delete or Duplicate that refused items shows one error toast: how many of how many landed, then every refused name once, grouped by reason, the reason in parentheses. The rest is done, the refused rows stay and the selection is cleared |
| BULK-6 | A mass delete asks first in the shared window: `Delete 3 items?`, up to ten names, Cancel and Delete All. Environments ask for the typed word `delete` when a Profile uses at least one of them (SETTINGS-12); Profiles and the other lists need no typed word |

### Delete confirmation

| ID | Decision |
|----|----------|
| FORM-20 | Two variants: Simple and Enhanced |
| FORM-21 | Simple: title, question, warning, Cancel + Delete |
| FORM-22 | Enhanced: + warning icon, count, list, cascade warning |
| FORM-23 | Warning icon: orange triangle-alert |
| FORM-24 | List shows actual names |
| FORM-25 | Cascade warning explains behavior |
| FORM-26 | Delete button: red #dc2626 |
| FORM-27 | Cancel: gray `--color-bg-muted` |
| FORM-28 | Enhanced: 380px (vs 200px) |
| FORM-29 | List in scrollable container (`--color-bg-subtle`/`--color-border-default`) |
| FORM-30 | ~5 items visible, scrollbar track `--color-bg-subtle`, thumb `--color-bg-muted` |
:::
