# Create a Test

::: basics
A Test checks one feature of your system, so that you notice when the feature stops working. You start a new Test from the list of Tests and build it on a canvas.

::: details
Create a Test when you want to check a feature again and again, and catch the day when it breaks. You name the Test, build it from Blocks on a canvas, and save it. You can put it in a Suite later.

::: design
**Will** (daily), **Ashley** (when building new automation)

"Create a test for [feature] so I can catch regressions"
:::

## Start a new Test

![The window New Test with a name, a description and two tags filled in](pictures/new-test.webp)

::: basics
1. Open 'Tests' in the sidebar.
2. Click 'New Test'.
3. Fill in the name of the Test, and click 'Create Test'.

The Test then opens on an empty canvas.

::: details
1. Open 'Tests' in the sidebar.
2. Click 'New Test'. The window 'New Test' opens.
3. Fill in the name. You can also give a description and tags.
4. Click 'Create Test'. 'Cancel' closes the window, and WAVE creates no Test.

The Test then opens on an empty canvas in the [Workbench](05-workbench/index.md). The window does not ask for a Suite, because a Test does not need one. You can [add the Test to a Suite](#add-a-test-to-a-suite) at any time.

'New Test' on the Dashboard opens an empty canvas at once. The first save then asks for the name.

::: design
Users start from the Tests page:

| Entry Point | When Used | Suite Assignment |
|-------------|-----------|------------------|
| **Tests nav → + New Test** | Exploring an idea, Suite undecided | Optional (can assign later) |

New Test on the Dashboard opens an empty canvas with no dialog, and the first Save asks for the name.
:::

## Build the flow

::: basics
Drag a Block from the Tools Palette onto the canvas, fill in its settings, and connect it to the Block before it. Do the same for each Block that you need.

::: details
An empty canvas shows the hint `Drag a Block from the palette or press Ctrl+Space.` Repeat these steps until the Test is complete:

1. Drag a Block from the [Tools Palette](05-workbench/02-tools-palette.md) onto the canvas. Or press `Ctrl+Space` and pick the Block in [Quick Insert](05-workbench/02-tools-palette.md#quick-insert).
2. Fill in the settings of the Block. See [The Block window](05-workbench/05-block-window.md).
3. Connect the Block to the others. See [Place and connect Blocks](05-workbench/03-place-and-connect-blocks.md).

When the Test was saved once, 'Run' and 'Debug' use it as it is on the canvas, with the changes that you have not saved yet. See [Run a Test](09-run-and-debug/01-run-a-test.md).

::: design
```mermaid
flowchart TD
    subgraph Entry["Entry Points"]
        A1[Tests nav] --> A2[+ New Test]
    end

    A2 --> B[New Test dialog:<br/>name, description, tags,<br/>Create Test]
    B --> C[Test Canvas opens]

    subgraph Canvas["Canvas Work"]
        C --> D{Canvas empty?}
        D -->|Yes| E[Show onboarding hint:<br/>'Drag a Block from the palette<br/>or press Ctrl+Space.']
        D -->|No| F[Resume editing]
        E --> G[Build workflow]
        F --> G

        G --> H[Add Blocks/Plugins<br/>from palette]
        H --> I[Configure parameters]
        I --> J[Connect nodes]
        J --> K{More to add?}
        K -->|Yes| H
        K -->|No| L[Workflow complete]
    end

    subgraph Save["Save Flow"]
        L --> M{User action?}

        M -->|Save| N[Save Test]
        N --> AB[Success: Test saved]

        M -->|Run/Debug| W[Execute the working state]

        M -->|Exit| Y[Guard prompt:<br/>'Unsaved changes']
        Y --> Z{User choice?}
        Z -->|Save and Close| N
        Z -->|Discard and Stay| G
        Z -->|Discard and Close| AA[Exit without saving]
        AA --> AE[Canvas closed<br/>changes lost]
        Z -->|Cancel| G
    end

    style AB fill:#22c55e,color:#fff
    style AE fill:#f59e0b,color:#fff
```
:::

## Save or close the Test

::: basics
Click 'Save' to keep your work. When you close a Test with unsaved changes, WAVE asks whether to save them.

::: details
Click 'Save' in the toolbar. When the Test is saved, the 'Save' button turns off. You can then run the Test, debug it or go on with your changes.

You can save a Test with an empty canvas. This gives you a place for a Test that you want to finish later.

To close the Test, click the cross in the toolbar. With unsaved changes, WAVE asks first: you can save them, discard them, or cancel and go on. [Save a Test](05-workbench/09-save-a-test.md#close-a-test) tells what each button does.

A Test can be large. WAVE sets no limit on the number of Blocks, and it is tested with more than 200 Blocks on one canvas. To move around in a large Test, [zoom the canvas and drag it](05-workbench/03-place-and-connect-blocks.md#zoom-and-pan).

::: design
| Decision | Trigger | Options |
|----------|---------|---------|
| **Save or Discard?** | Exit with unsaved changes | Cancel / Discard and Stay / Discard and Close / Save and Close |

| Outcome | Indicator | Next Action Available |
|---------|-----------|----------------------|
| **Test saved** | The Save button becomes disabled, and the breadcrumb shows the test name | Run, Debug, Edit |

- **Empty canvas save**: Allowed. Creates a placeholder Test. Useful for "I'll finish this later."
- **Very large workflow**: Canvas supports zoom/pan. No artificial node limit. Performance tested to 200+ nodes.
:::

## When a save fails

::: basics
WAVE shows a message when it cannot save. Your work stays on the canvas. Fix the problem, such as a Block with a red triangle, and save again.

::: details
| Problem | What you see | What to do |
|---|---|---|
| The name is empty in the window 'New Test' | An error under the field. | Type a name, and click 'Create Test' again. |
| In a saved Test, a Block is not complete, for example because a required setting is empty | The window 'Cannot Save Test', which [lists each problem](05-workbench/10-check-a-test.md#when-a-save-or-a-run-is-stopped) with its Block. | Fix the Blocks, and click 'Save' again. |
| At the first save of a new Test, a Block is not complete | The window 'New Test' stays open and shows only the number of errors, such as `Test has 2 validation error(s)`. | Click 'Cancel', fix the Blocks with a [red triangle](05-workbench/10-check-a-test.md#the-red-triangle-on-a-block), and save again. |
| WAVE cannot save, for example because the network fails | A 'Save Failed' notice with the reason. In the window 'New Test', the reason shows at the bottom. | Click 'Save' again, or go on with your changes. You lose no work. |

::: design
| Error | User Sees | Recovery Path |
|-------|-----------|---------------|
| **Validation error** (missing required field) | Inline error on field, Save blocked | Fix the field, retry Save |
| **Network error** (save failed) | Toast: "Save Failed" with the reason. In the New Test dialog, the reason shows in the footer | Save again or continue editing (work not lost) |

The first save of a new test shows no list of problems: the New Test dialog stays open and shows one line with the number of errors, such as `Test has 2 validation error(s)`.
:::

## Add a Test to a Suite

::: basics
Saving a Test does not put it in a Suite. To do that, open the menu with three dots at the end of its row in the list, and pick 'Add to Suite'. Then pick the Suite and confirm.

::: details
WAVE never adds a Test to a Suite when you save it. You do this yourself, when you are ready. You need a [Suite](10-organize-tests/02-suites.md#create-a-suite) first: while there is none, the menu of a row has no 'Add to Suite'.

1. Open 'Tests' in the sidebar.
2. For one Test, open the menu with three dots at the end of its row. For several Tests, click 'Mass Action', select the Tests, and click the button again.
3. Pick 'Add to Suite', and pick the Suite from the list.
4. Click 'Add' to confirm.

You can also add Tests on the page of a [Suite](10-organize-tests/02-suites.md#add-order-and-remove-tests).

::: design
Assignment is **not** part of the Save flow. It's a deliberate action the user takes when ready:

| Method | Where | When Used |
|--------|-------|-----------|
| **Bulk assign** | Tests list - select multiple → "Add to Suite" | Organizing many tests |

On the Tests list, Mass Action shows the checkboxes, and its menu then holds Add to Suite. The menu of a row has Add to Suite for one test, once at least one suite exists. After a pick of the suite, a dialog asks to confirm with Add.
:::

## Find and open a Test

::: basics
Search the list on the 'Tests' page, or open a Suite and look at its Tests. Click a Test to open it on the canvas.

::: details
Click a Test in one of these places to open it on the canvas:

| Where to look | Use it when |
|---|---|
| The list on the 'Tests' page | You want to look around, or you do not know the exact name. |
| The table of Tests in a Suite | You know the Suite. |
| The tag filter of the list | You want one kind of Test from all Suites, such as all Tests with the tag `smoke`. |
| The status filter of the list | You want the Tests with one result, such as all Tests that failed. |

After you find a Test, you can do these things with it:

- Look at its Blocks and settings, or change them and save.
- Run it, and watch the run.
- Duplicate it. The copy is a new Test in the list, and you can open it there.
- Delete it. WAVE asks you first.

[Lists](10-organize-tests/01-lists.md#find-a-row) tells more about search and filters, and [Open a Test](05-workbench/01-open-a-test.md) tells what you see when a Test opens.

::: design
**Will** (primary - daily task)

"Find a specific test so I can modify or rerun it"

```mermaid
flowchart TD
    subgraph Find["Find Test"]
        B1[Tests nav] --> B2[Tests list]
        B2 --> B3[Search/Filter]
        B3 --> B4[Click test row]

        C1[Suite Detail] --> C2[Tests table]
        C2 --> C3[Find in list]
        C3 --> C4[Click test row]
    end

    B4 --> D[Test Detail / Canvas]
    C4 --> D

    D --> E{Action?}

    E -->|View only| F[Review configuration]
    E -->|Edit| G[Make changes]
    E -->|Run| H[Execute test]
    E -->|Duplicate| I[Create copy]
    E -->|Delete| J[Confirm deletion]

    G --> K{Save?}
    K -->|Save| L[Changes persisted]
    K -->|Discard| M[Changes lost]

    H --> N[Execution view]
    I --> O[New test in list, highlighted]
    O --> O1{User action?}
    O1 -->|Open| O2[Edit canvas]
    O1 -->|Duplicate again| I
    J --> P[Test removed]

    style L fill:#22c55e,color:#fff
    style N fill:#3b82f6,color:#fff
```

| Method | Best For |
|--------|----------|
| **Tests list + filter** | Browsing, don't know exact name |
| **Suite → Tests table** | Know the Suite, browsing within |
| **Filter by tag** | Cross-cutting query ("all smoke tests") |
| **Filter by status** | "Show me failing tests" |
:::

## Edit a Test in a text editor

::: basics
You can export a Test to a file, change the file in any text editor, and import it again. This helps people who like to work with text.

::: details
You can export Tests, Suites, Regressions, connection profiles, environments and Functions, one at a time or many together. Pick YAML or JSON as the format. When you export many items, you get one ZIP file. For items that can hold secrets, you also choose what the file holds in their place. By default, the file hides them.

The file holds the full definition. In the file of a Test, you can change its structure, its settings, its variables and its connections.

An import has two steps:

1. Upload the file. WAVE checks it and shows the errors and warnings for each item. Nothing is saved yet.
2. When a name is already in use, choose what to do for that item: 'Auto-rename', 'Overwrite' or 'Skip'. Then start the import.

WAVE checks a file that you changed by the same rules as a Test from the canvas. A file that you did not change imports without errors.

[Import and export](10-organize-tests/05-import-and-export.md) explains every choice.

::: design
- **REQ-4.2.1** No-code test creation for basic users
- **REQ-4.2.2** Code access for power users

Power users work with test assets as code through two complementary surfaces: the entity import/export round-trip and in-place expression editing.

**Import/export round-trip**: Every persistable entity - tests, suites, regressions, profiles, environments, and library Functions - exports to YAML or JSON, individually or in bulk (bulk exports produce a ZIP archive). The export dialog offers a format picker and for entities that can hold secrets, a choice for their values: Mask (the default, which writes masked placeholders), Keep encrypted or Decrypt. The exported documents are the full entity definitions: a user can edit a test's structure, parameters, variables, and wiring in any text editor and re-import the result. Import is a two-step flow - upload and validate first (structural errors and warnings are reported per item before anything persists), then commit with an explicit conflict-resolution strategy per colliding name (auto-rename, overwrite, or skip). The round-trip property holds in both directions: an unmodified export re-imports cleanly, and a hand-edited export is held to the same validation rules the visual builder enforces.
:::

## Use Python in a setting

::: basics
Some fields have the button `{x}`, which shows curly braces. Click it to write a Python expression in the field in place of a fixed value.

::: details
A field with the button `{x}`, which shows curly braces, can take a Python expression in place of a fixed value. You can write the expression in the field, which suggests names of variables, or open the full editor. The full editor colors the code and takes one line or many lines. While you type, it marks errors and warnings, and suggests variables that fit the type and the functions of Python.

WAVE checks that each variable in the expression exists at that place in the Test. The value of a variable can be an expression too. WAVE then also finds variables that depend on each other in a circle.

See [Expressions](06-variables/07-expressions.md).

::: design
**REQ-4.2.1, REQ-4.2.2**

**Expression editing**: Parameter fields accept Python expressions wherever the expression toggle (`{}`) is present. Each expression field offers an inline editor with variable autocomplete and a full editor modal providing a micro-IDE experience: Python syntax highlighting, live design-time validation with inline error and warning decorations, type-aware completion for workflow variables and Python builtins, and single- or multi-line modes. Variable references inside expressions are validated at design time against the variable scope visible to the element. Computed variables use the same expression engine with reference-cycle detection.
:::
