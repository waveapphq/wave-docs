# Regressions

::: basics
A Regression is a list of Suites that you run together, for example to check one release of a product.

::: details
A Regression holds [Suites](02-suites.md), and each Suite holds its Tests. Give the Regression the name of the product and its version, such as `Wave 2.5.0`.

You work with a Regression in almost the same way as with a Suite. A Regression has a page, a list of Suites that you put in order, and variables of its own.

::: design
> REQ-5.2.1.37 | REG-1 through REG-22, FORM-31 through FORM-38, LISTRUN-1 through LISTRUN-17
:::

## Create a Regression

::: basics
Open 'Regressions' and click 'New Regression'. Give it a name, and click 'Create'. WAVE opens the page of the new Regression, where you add Suites.

::: details
Open 'Regressions' in the sidebar and click 'New Regression'. The window 'Create Regression' has these fields:

| Field | What to write | Required |
|---|---|---|
| Name | The product and its version, such as `Wave 2.5.0` | Yes |
| Description | What the Regression validates | No |
| Tags | Labels to find the Regression by | No |

The name follows the same rules as the name of a [Suite](02-suites.md#create-a-suite), and no two Regressions have the same name.

Click 'Create'. WAVE opens the page of the Regression, where you [add Suites](#add-order-and-remove-suites). You cannot run a Regression with no Tests in its Suites.

To change the name, the description or the tags later, click the pencil icon beside 'Details' on that page.

::: design
**Forms**: Create modal (400px, Name/Description/Tags). Edit in a modal dialog on the detail page. Delete (simple confirmation only - warning: "Suites will not be deleted").

After Create, WAVE opens the page of the new Regression. The name of a Regression is unique, and the rules for the name of a Suite hold for it too. WAVE refuses to run a Regression with no Suites. In the list of Regressions, the Run button is disabled while the Suites have no Tests.
:::

## The page of a Regression

::: basics
Click a Regression in the list to open its page. The left side shows its details and variables, and the main part shows its Suites. Click 'Run' at the top to start it.

::: details
Click a Regression in the list to open its page. It looks like the page of a Suite. You can close the left part to give the Suites more room.

| Part | What it shows |
|---|---|
| Left | Description, status and tags, the dates when the Regression was created and last changed, and its variables |
| Main | The Suites of the Regression, in the order in which they run |

The table shows the place of each Suite in the order, its name, its status and its last run. The status and the last run are the same as in the [list of Suites](02-suites.md#the-list-of-suites).

The columns 'Tags', 'Created At' and 'Updated At' are hidden at first. To show them, use 'Columns'. Search the table by name, or filter it by status or tags. The status filter has the same choices as in the [list of Regressions](#the-list-of-regressions).

At the top of the page, you can do this:

- **Run**: WAVE asks for an environment and starts the run. See [Run Suites and Regressions](../09-run-and-debug/03-run-suites-and-regressions.md).
- **Export**: Save the Regression to a file.
- **Delete**: WAVE asks you to confirm before it deletes the Regression. The Suites stay.

You cannot debug a Regression, and its page has no Console. To find a problem step by step, [debug the Test](../09-run-and-debug/05-debug-a-test.md) itself.

::: design
**Detail** (2-panel): Collapsible metadata sidebar (left) + Suites DataTable (main). Same layout pattern as [Suite Detail](02-suites.md).

- Sidebar: "REGRESSION INFO" header, Suites count, Avg Duration, Created/Updated, Execution History, Changelog, Tags, Description, Variables editor
- Suites table: Order, Name, Status, Last Run, Actions, with Tags, Created At and Updated At offered in Columns. Filter: Search, Status, Tags, Columns.
- Edit mode: drag-to-reorder suites, add/remove via suite picker modal, save/cancel
- Suite row actions: Run/Edit (opens Suite Detail), Remove (non-destructive), Duplicate, Delete
- Header actions: Save/Cancel | Add Suites, Create Suite, Run
- Variables: editable, regression scope only, collision validation against suite variables

The columns Tags, Created At and Updated At are hidden at first.
:::

## Add, order and remove Suites

::: basics
On the page of the Regression, click 'Edit Suites'. Click 'Add Suites' to pick Suites from a list, drag a Suite to change the order, and click 'Save'. A Suite that you remove from a Regression is not deleted.

When you leave the page before you save the list, WAVE asks if you want to save your changes.

::: details
1. On the page of the Regression, click 'Edit Suites'.
2. Change the list:
   - To add Suites, click 'Add Suites'. A window lists your Suites. Search it by name or filter it by tags, select one or more Suites, and click 'Add Selected'.
   - To change the order, drag a Suite by its handle.
   - To remove a Suite, click 'Exclude from regression' at the end of its row. To remove several, click 'Mass Action', select them, and pick 'Exclude from regression'. The Suites themselves stay in WAVE.
3. Click 'Save'. To leave the Regression as it was, click 'Cancel'.

The window works like the one that [adds Tests to a Suite](02-suites.md#pick-tests-from-the-list).

When you leave the page with changes to the list that are not saved, the window 'Unsaved changes' opens:

- **Cancel**: You stay on the page and keep your changes.
- **Discard**: WAVE drops your changes and leaves the page.
- **Save**: WAVE saves the list and then leaves the page.

The page of a Suite has the same window, and [Add, order and remove Tests](02-suites.md#add-order-and-remove-tests) tells when it opens. It does not open when you reload the page or close the browser tab, so save the list first.

::: design
**REQ-5.2.1.37** Last Run of a Regression

**Suite Picker Modal**: Large searchable, filterable modal with multi-select checkboxes for adding suites to regression. Same pattern as [test picker modal for suites](02-suites.md).

In edit mode, the remove button of a row has the label 'Exclude from regression'. The Mass Action menu has the same action for several rows.
:::

## Open a Suite or a Test

::: basics
Click a Suite in the table to open its page. When you then open a Test, the path at the top of the page shows the Regression and the Suite that you came from.

::: details
Click a Suite in the table to open its page. WAVE remembers that you came from the Regression. When you then open a Test, the path at the top of the Workbench shows the Regression, the Suite and the Test. The back arrow beside the path leads to the Suite, and the one on the page of the Suite leads to the Regression.

::: design
**REQ-5.2.1.37**

**Breadcrumb Context**: Detail page passes regressionId as query param when navigating to suite detail or workbench. Workbench breadcrumb builds hierarchical path: Regression Name > Suite Name > Test Name. Back button returns to originating detail page.

**REQ-5.2.1.37** Leaving With an Unsaved List

A Regression page in edit mode with an unsaved list of Suites asks before it is left, with the window and the rules of the Suite page (REQ-5.2.1.36 Leaving With an Unsaved List, SUITE-26).
:::

## Regression variables

::: basics
A Regression can have variables of its own, such as the version of the release. You use them in the expressions of a Test.

::: details
Write `regression.` before the name to use a variable of the Regression in a Test, such as `regression.release_version`. The field for an expression offers these names while you type.

To change the variables, click the pencil icon beside 'Variables' on the page of the Regression. The page shows only the variables of the Regression, not the ones of its Suites.

Variables with the same name must have the same type. WAVE compares these variables when you save:

- The variables of the Regression with the ones of its Suites.
- The variables of its Suites with each other.
- The variables of the Regression with the ones of every other Regression that has one of its Suites.

When two types differ, WAVE does not save the change. It names the variable, both types and the Suite or Regression with the other type. Change the type or the name of one variable. When you added a Suite and the conflict is with a Suite, you can also click 'Remove conflicting suites'. WAVE takes these Suites out of the list, and you save again.

::: design
**REQ-5.2.1.37**

**Expression Autocomplete**: `regression.` namespace in workbench expression fields. Same architecture as `suite.` namespace - namespace entries registered via variable helpers, recognized by expression completion source.

WAVE also compares the variables of the Suites with each other, and the ones of the Regression with every other Regression that has one of its Suites. When two variables have the same name and different types, WAVE does not save the change. When a change of the list of Suites causes a conflict with a Suite, the window has the button 'Remove conflicting suites'.
:::

## The list of Regressions

::: basics
The 'Regressions' page lists all Regressions with the number of Suites and Tests, the status and the last run of each one. Click the header of a column to sort the list.

::: details
| Column | What it shows | At first |
|---|---|---|
| Name | The name of the Regression | Shown |
| Suites | The number of Suites | Shown |
| Tests | The number of Tests in all its Suites | Shown |
| Status | The status of the latest run | Shown |
| Last Run | The time of the latest run | Shown |
| Tags | The tags of the Regression | Hidden |
| Created At | When the Regression was created | Hidden |
| Updated At | When the Regression was last changed | Hidden |

The list opens sorted by name, from A to Z. Click the header of any column to sort by it. The order covers all pages, not only the one that you see. Regressions with no tags come first when you sort upward by tags.

[Lists](01-lists.md#read-the-status-and-the-last-run) tells what the status and 'Last Run' show during a run and after it. It also tells how to search, filter and act on several rows at once.

The status filter offers 'Running', 'Passed', 'Failed', 'Stopped', 'Skipped' and 'Never Run'. When you sort by status, the rows follow this order.

::: design
**List**: DataTable with columns: Name, Version, Suites, Tests (total), Status, Last Run, Tags, Created At, Updated At, Actions. Mass Action: Export, Duplicate, separator, Delete (red). Server-side sorting (REQ-5.2.1.37 [Regressions List Sorting](#the-list-of-regressions)). Column visibility toggle. Default visible: Name, Version, Suites, Tests, Status, Last Run.

**REQ-5.2.1.37** Last Run of a Regression

Last Run on the Regressions list says when the Regression's latest run ended, and while a run is in progress Status reads Running and Last Run shows the time it started, the same rule as for Suites (REQ-5.2.1.36 Last Run of a Suite). The list refreshes while open (REQ-5.2.1.35). The `last_run` and `status` an assistant reads from MCP `list_regressions` follow the same rule.

**Rows on the Regression Page**: Each Suite in the Regression's suites table shows its real status, last run, creation time and update time, the same as its row on the Suites list. Skipped and the Status filter follow the rules for Suites (REQ-5.2.1.36 Last Status and the Status Filter).

**REQ-5.2.1.37** Regressions List Sorting

The Regressions list opens sorted by Name, ascending, and every header it shows sorts on the server: Name, Version, Status, Last Run, Suites, Tests, Tags, Created At and Updated At. A header click asks the server for that field and direction, so the order holds across pages. Tags sort by the same rule as the Tests list: each regression's tags sorted A to Z, joined and lowercased, with no tags first in ascending order.
:::

## Import and export

::: basics
Export a Regression to save it as a file. To bring such a file into WAVE, click 'Import' on the 'Regressions' page.

::: details
You can export one Regression from its page or from its row in the list. To export several at once, select them in the list and use 'Mass Action'.

To import, click 'Import' on the 'Regressions' page. WAVE first checks the file and changes nothing. You then see the result and choose what to do with each Regression that already exists.

[Import and export](05-import-and-export.md) tells more about these choices.

::: design
**Import/Export**: Same pattern as [Suite import/export](02-suites.md). Single export from detail page + row actions. Batch export from list. Import from list page with dry-run validation and conflict resolution.
:::

::: design
## Design decisions

### The page of a Regression

| ID | Decision |
|----|----------|
| REG-1 | Same panels as Suite Detail |
| REG-2 | No Console |
| REG-3 | URL: `/regressions/{id}` |
| REG-4 | Breadcrumb: `{Name}` |
| REG-5 | Actions: Save/Cancel \| Add Suites, Create Suite, Run |
| REG-6 | Run opens environment dialog |
| REG-7 | No Debug at regression level |
| REG-8 | "REGRESSION INFO" header |
| REG-9 | Shows: Suites, Avg Duration, Created/Updated, History, Changelog |
| REG-10 | Tags/Description same as Suite |
| REG-11 | Columns: Order, Name, Status, Last Run, Actions; Tags, Created At and Updated At are offered in Columns. Every value is the Suite's own, as on the Suites list |
| REG-12 | A Suite whose last run ended skipped reads Skipped, and Never Run shows only for a Suite that never ran (LIST-7) |
| REG-13 | Filter: Search, Status (LIST-32), Tags, Columns |
| REG-14 | Actions: Run/Edit inline, Remove/Duplicate/Delete in menu |
| REG-15 | Run: environment dialog |
| REG-16 | Edit: opens Suite Detail |
| REG-17 | Remove: non-destructive |
| REG-18 | Duplicate: "Copy of {name}" |
| REG-19 | Delete: confirmation |
| REG-20 | Only REGRESSION SCOPE (top of hierarchy) |
| REG-21 | Variables editable |
| REG-22 | Same controls as Suite |

### Create and edit a Regression

| ID | Decision |
|----|----------|
| FORM-31 | Same structure as Suite: 400px, Name/Description/Tags |
| FORM-32 | Titles: "Create/Edit Regression" |
| FORM-33 | Name placeholder: "Enter regression name..." |
| FORM-34 | Description placeholder: "What does this regression validate?" |
| FORM-35 | Sample: "Wave 2.5.0" |
| FORM-36 | Simple delete only (no enhanced) |
| FORM-37 | Warning: "Suites will not be deleted" |
| FORM-38 | Delete button: red #dc2626 |
:::
