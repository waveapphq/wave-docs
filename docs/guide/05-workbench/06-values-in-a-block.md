# Values in a Block

::: basics
A Block works with the values that you give it, such as an address, a number or a file. You set them in the fields of the Block's window.

::: details
Every plugin, control and Function uses the same kind of field for its values. [The Block window](05-block-window.md) tells how to open, save and close the window around it.

::: design
Plugin parameter values are edited through the same shared value editor as variables, with a per-parameter contract that keeps strict fields strict and free-form fields flexible.
:::

## Set a value

::: basics
Type a value in its field. Gray text in a field is the default, and WAVE uses it until you type your own value. To go back to the default, click the reset icon.

::: details
The type of a field decides what it takes. The two diagonal arrows beside it open its full editor.

| Type | In the field | In the full editor |
|---|---|---|
| String | The text on one line. A long text, or one with line breaks, is cut with `…`. | [The whole text](#edit-a-long-text) |
| Integer | A whole number, also a negative one. The field keeps every digit. | - |
| Float | A whole or a decimal number, also a negative one. The field keeps every digit. | - |
| Boolean | A checkbox for true or false. | - |
| Choice list | One of the values in the list. | - |
| Array, Map | The value as one line of text. | [Rows or JSON](#fill-in-an-array-a-map-or-a-table) |
| Table | The table as one line of text. | [Rows and columns](#fill-in-an-array-a-map-or-a-table) |

These buttons and icons show only in a field that can use them:

| Button or icon | What it does |
|---|---|
| `{x}` | Switches the field between a plain value and an [expression](#use-an-expression-or-a-template). |
| Reset icon | Brings the default back. It shows only when you set your own value. |
| `∅` | Sets the field to null. It shows only where the whole field can be null. |
| Folder icon, 'Browse' | Opens the picker for [a file](#a-file). |
| Clock or lock | Marks a time or a secret. |

::: design
Every value on a plugin, control or Function Block window is one field, with one look and one set of states on every Block window: a row's value and every value box inside a control's own editors.
:::

### Defaults

::: details
You can select and copy a gray default. WAVE saves nothing for a field that you did not set. When a run starts, the field takes the default of that moment.

| To do this | Do this |
|---|---|
| Set your own value | Type or paste. This replaces the whole default. |
| Change a part of the default | Open the full editor. It starts with the default filled in. |
| Go back to the default | Click the reset icon, or select all and press `Delete`. |

A value that you set stays yours, also when it equals the default. `Delete` or `Backspace` on a gray default changes nothing.

Choice lists and Booleans get a real value when you add the Block, so they have no gray default and no reset icon. When that value comes from [Settings](../14-settings/index.md), a later change there reaches only new Blocks. A copy of a Block keeps the values of the original.
:::

### Empty text and null

::: details
Empty text and [null](../06-variables/09-null.md) are different values. Both show in gray italics:

- **`<empty string>`**: The field holds empty text. A text field gets it when you type something and delete it again.
- **`null`**: The field is null. A field that can be null and has no default starts like this.

When you clear a field of another type that can be null, it becomes null. In a text field, click `∅`. A field that has a default does not take null.
:::

### Secrets

::: details
A saved secret shows as dots. You can replace it, but not read it there, unless [a setting of WAVE](../07-secrets/01-masking-and-reveal.md#show-secrets-in-all-of-wave) shows it. It has no full editor and no template, and `{x}` first asks you to discard it. After 'Delete & Edit', you fill in the field like any other. An expression in a secret field stays readable, and WAVE masks its result.
:::

## Use an expression or a template

::: basics
Click `{x}` beside a field to write an expression, and WAVE works out the value in the run. A template mixes fixed text with values from the run.

::: details
A field holds one of three kinds of value at a time:

| Kind | What it is | How you choose it |
|---|---|---|
| Literal | The value as you typed it. | A field starts with this kind. |
| [Template](../06-variables/08-templates.md) | Text with `{{ }}` parts that WAVE fills in during the run. | Pick 'Template' in the full editor of a text. |
| [Expression](../06-variables/07-expressions.md) | A piece of Python that gives the value during the run. | Click `{x}` beside the field. |

In expression mode, an empty field means the default. It shows as a gray hint in Python form, such as `['a', 'b']`. The expression `None` gives null.

A switch into or out of expression mode never keeps the value. When the field holds one, WAVE asks first, with `Switch the field to an expression?` or `Switch the field to a plain value?`:

| Button | What it does |
|---|---|
| 'Cancel' | Keeps the field as it is. |
| 'Clear & Default' | Clears the value, so the field uses its default. With no default, the button reads 'Clear'. |
| 'Clear & Empty' | Puts in an empty value. In expression mode, that is `''`, `[]` or `{}`. Only text, arrays, maps and tables have this button. |

These have no `{x}`:

- A value that WAVE only stores, such as the default of a Function input or a value in a connection profile.
- A row that shows or hides other rows, such as 'TLS' in [SQL](../../blocks/05-databases/01-sql.md) or 'Mode' in [OpenSearch](../../blocks/05-databases/02-opensearch.md).
- The choice of a mode in a control, such as 'Branching Mode', 'Wait Mode' or 'Join Mode', and 'Fail Current Scope'.
- The paths of a Try / Catch, and the scope and status of a Halt.
- The names of branches, cases and lanes. They take no template either.

::: design
**REQ-3.4.2.2** Plugin parameter definition

A parameter value can be a literal, a template, or an expression. Literal versus template is chosen inside the value editor; expression versus non-expression is toggled on the parameter row itself, so the editor only ever offers literal and template. The three kinds are mutually exclusive per parameter. A parameter declared as never taking an expression shows no Kind control in the editor at all: its value is always a literal, and its row already hides the expression toggle (PYRUN-16).

**REQ-3.1.3.13** Computed variables with expressions and runtime evaluation

The same expression capability is available on plugin parameter values, including the structured-content fields (a JSON or XML body): the parameter row's expression toggle drives the whole value from an expression that resolves to a string at runtime, in which case the literal data-format validation is skipped (the resolved text is validated when it is produced). See [Edit a long text](#edit-a-long-text) (REQ-3.4.2.2) for the parameter-side editing contract.
:::

## Edit a long text

::: basics
Click the two arrows beside a field to open a larger editor. It colors JSON, XML and YAML, marks mistakes and can tidy the text for you.

::: details
A text opens in the 'Edit value' window. Its controls are at the bottom:

| Control | What it does |
|---|---|
| Kind | Sets the text to 'Literal' or 'Template'. A field that takes only a literal does not show it. |
| Format list | Sets how the editor colors and checks a literal: 'Auto', 'Plain', 'JSON', 'XML' or 'YAML'. |
| 'Format' button | Rewrites JSON, XML or YAML with clean indentation. It does not show for plain text or a template. |
| 'Save' | Puts the value in the field and keeps the editor open. `Ctrl+Enter` does the same. It is off until you change the value. |
| 'Close' | Closes the editor. With unsaved changes, WAVE asks first. |

'Auto' finds the format from the text and shows it, such as `Auto (JSON)`. WAVE does not store the format that you pick, so the editor opens in 'Auto' the next time.

The field decides which formats you can pick and what a mistake does:

| The field takes | Format list | A mistake in the text |
|---|---|---|
| Any text, such as an HTTP body or a log message | You can pick a format. | The editor underlines it, and you can still save. |
| Only one data format, such as the content for a JSON parser | Locked to that format. | 'Save' is off until the text is right. A line in the editor names the problem. |
| Only plain text, such as a URL, a file path, a certificate or a secret | Not shown. | No check of the format. |

In a field that takes one data format, WAVE checks a template or an expression only in the run, when its final text exists. The check of XML looks at its form, not at a schema.

The 'Format' button can also convert. Pick 'JSON' and click 'Format' to turn YAML into JSON, or pick 'YAML' for the other way. In YAML, it can repair the uneven indentation of pasted text. It leaves XML with mistakes as it is.

A Python script has [an editor of its own](../../blocks/06-system/02-python.md#the-script-editor), with suggestions, a check while you type and a 'Run' button.

::: design
Multi-format string editing (per-format validation, conversion, and formatting across plain / JSON / XML / YAML) is provided by the shared value editor's string body - the same type-aware surface described in [Add and edit a variable](../06-variables/02-add-and-edit-a-variable.md), opened from any string value's editor (variable, Variable Setter, profile parameter, plugin parameter, entity-scope variable). There is no separate text-editor dialog.

**REQ-3.4.2.2**

Each string parameter declares the set of text formats its value may take, and that declared set drives the editor:

- A parameter that permits a single format locks the editor to it, and the value is never auto-detected as another format. A structured-content field (a JSON, XML or YAML body) locks to its data format: the Format control is shown but disabled, pinned to that format. A field that takes plain text only (a URL, a host, a file path, a PEM certificate, a secret, a script body read as plain text) locks to plain text and shows no Format control at all, so a literal value is never wrongly highlighted or detected as JSON or YAML. A profile field follows the same rule: the profile type marks its URL, host and certificate fields as plain text, and a secret parameter is always plain text.
- A parameter that permits several formats, or declares none, offers the full enabled Format control with auto-detection (a free-form HTTP request body or a log message can be authored in any format).
- A parameter declared as a Python script body opens the editor in a Python mode (PYRUN-13): Python coloring using the editor's existing highlight styles for keywords, strings, numbers, comments and function names, with identifiers, operators and brackets in the normal text color in both themes; line numbers; a syntax check by the same Python parser the expression editor already loads, and live checks of names, methods and operators on that same parse; and autocomplete offering the block's Input Variables by name plus the full Python builtins catalog, because a script is not an expression and the blocked-builtins filter does not apply. The editor shows neither the Kind nor the Format control for the body: it is never template-expanded, so `{{` in the script is just Python, and its format is fixed. The footer's left side carries one chip, `F1 Help`, which opens a help popover with the keyboard list and a `Show tips` section, closed at first and kept for the browser session once opened; no hints or tips appear anywhere else on the sheet. Syntax errors show as underlines in the text and in the validation strip, the first message with a "(+N more)" expander; a syntax error never blocks Save but marks the block invalid on the canvas, so a block with a syntax error cannot run. The check has two halves. While the author types it is the editor's own Python parser, in the browser, with no request: it reports one entry per error, each naming the line and saying what that parser can say about it. On Save and on Run the server checks the same script with the interpreter's own parser and its precise sentence replaces the editor's wording in the strip and in the block's issue. Neither half ever blocks a save - not the editor's Save, not the configuration dialog's, not the test's. The same parse, with no request, also checks the script for what the expression field already catches, wherever that check holds for a whole script: a name read that nothing defines where Python would look (no binding in a scope Python searches, following Python's module, function, lambda, comprehension and class scopes, and not an Input Variable, a global the bridge sets or a Python builtin), reported as the expression field's unknown-function message for a call and its unknown-variable message, with its "Did you mean" suggestion, otherwise; an unknown method or a wrong argument count on an Input Variable whose type is known and that the script never rebinds, checked against the Python type the script receives; and a binary operator on literals or such Input Variables whose types Python rejects at run time, such as a float Input Variable, which arrives as Decimal, times 1.5. There is no flow analysis. A script with a star import or dynamic namespace access is not checked, and a script with a syntax error shows its syntax errors only. Each finding is underlined on its name, method or operator with the expression field's underline and listed in the validation strip with the syntax errors, in line order; the findings are warnings that never block Save, never disable Run and never mark the block invalid, and they appear in the block's issues as warnings. The editor opens at 720 by 460 in this mode, has a maximize control in its header, and offers no pretty-print. Python mode adds the editor facilities of PYRUN-18: auto-indent, bracket matching and auto-close, comment toggle, find and replace, go to line, code folding and active-line and selection-match highlight, and offers no format on save, hover or select-next-occurrence. Completion, documentation and rename are server-backed (PYRUN-19): the server introspects the block's interpreter for member completions with a documentation panel beside the list, and F2 Rename symbol renames every use in the script and the matching Input Variable or Variable Export row; a request never blocks typing and degrades to the catalog when it fails. The footer's right side reads Close, Save, Run, with Run primary and Shift+Enter as its shortcut (PYRUN-21). Run never saves and leaves the sheet open; the saved block, on the canvas and on the server, is untouched. When a debug run is paused at this block, Run is the Paused Toolbar's Repeat Step with the editor's script used for that one execution, and the session stays paused on the block afterwards, so the next Run is another repeat. This is the one editor a run in flight leaves live: the author edits the script and runs it although the configuration sheet around it is read-only, and because that sheet offers no Save while it is read-only, the edited script runs without ever being written. Otherwise Run executes only this block, exactly as the canvas's Run Current does, and it runs what the block's Save would save: the configuration sheet's whole unsaved draft, every editor open from it, and this editor's script, for that one run only. It runs against the Environment selected in the canvas toolbar and asks for one only when none is selected, and an Environment picked there becomes the toolbar's selection; it runs this block alone and ends when the block ends, so the next Run again runs this block alone. Run is disabled while a run is in progress, unless that run is paused at this block, and while something other than this script would block the sheet's Save - then it says why with that same note. For every parameter of every block the Cancel button is Close; Save and Ctrl+Enter apply the value and keep the editor open, and Save is disabled until the value differs from what was last saved; Close closes the editor, and Close with unsaved changes asks Keep Editing / Close / Save, where Save applies the value and then closes (PYRUN-20).

For a parameter locked to a data format, a literal body is validated eagerly against that format, and the validation is blocking: an ill-formed body raises a validation strip (with a "(+N more)" expander when several problems exist, identical to the complex-value Code view) and disables Save until the body parses. A template or expression body skips this gate, because its final text is produced at runtime and validated there.

**REQ-3.6.2.1** YAML syntax validation

The shared string value editor provides real-time YAML syntax validation via a custom CodeMirror linter that wraps `js-yaml`. On each document change, the linter parses the content and reports parse errors with position information. Error positions are clamped to document bounds to prevent crashes on partial edits. Non-YAML exceptions are silently ignored (empty diagnostics returned).

**REQ-3.6.2.2** JSON syntax validation

JSON syntax validation uses CodeMirror's built-in `jsonParseLinter` from `@codemirror/lang-json`. Errors appear inline as the user types. For a free-form string the lint is advisory - a string is valid as a string, so an invalid-JSON body never blocks saving. For a parameter whose format is locked to JSON (a strict data parameter such as a JSON parser's content), the same well-formedness check is promoted to a blocking gate: an invalid literal body raises a validation strip and disables Save until the body parses. A template or expression body bypasses the gate - its final text is produced at runtime and validated there.

- **REQ-3.6.2.3** JSON Schema validation for JSON files
- **REQ-3.6.2.4** XML editor with XSD validation support

The shared string value editor provides XML syntax validation via a custom CodeMirror linter that uses the browser's native `DOMParser`. Invalid XML produces a `parsererror` element whose text content is extracted as the error message. The linter attempts to extract line and column numbers from the error message (format varies by browser engine) and maps them to document positions for inline error display. As with JSON, this check is advisory for a free-form string and blocking for a parameter whose format is locked to XML: an ill-formed literal body disables Save until it is well-formed. Schema (XSD) validation is not applied - well-formedness only, matching the runtime parser.

- **REQ-3.6.2.5** XSD loading and referencing in XML editor
- **REQ-3.6.2.6** Format conversion (JSON↔YAML)

The shared string value editor supports cross-format conversion. When the user selects JSON format and clicks Format on YAML content, the modal parses via `js-yaml` and serializes to JSON with 2-space indentation. This enables a one-click YAML-to-JSON workflow. The reverse direction (JSON-to-YAML) works the same way - select YAML format, click Format on JSON content.

- **REQ-3.6.2.7** Diff view for comparing versions
- **REQ-3.6.2.8** JSON formatter/beautifier (indent, sort keys)

JSON formatting uses `JSON.parse` followed by `JSON.stringify` with 2-space indentation. If content is not valid JSON but is valid YAML, the formatter falls back to parsing via `js-yaml` and serializing to indented JSON.

**REQ-3.6.2.9** YAML formatter (proper indentation, alignment)

YAML formatting uses `js-yaml` parse-then-dump with 2-space indentation and infinite line width (no wrapping). A fallback path handles inconsistent indentation by stripping all leading whitespace from each line before re-parsing, enabling recovery from copy-paste artifacts.

**REQ-3.6.2.10** XML formatter (indent, attribute formatting)

XML formatting uses the `xml-formatter` library with 2-space indentation. The `collapseContent` option keeps text-only elements on a single line (e.g., `<item>Hello</item>` remains inline rather than splitting the text node onto a separate line). This preserves readability for data-oriented XML where element values are typically short strings. The formatter handles processing instructions, self-closing tags, and nested structures. Malformed XML is returned unmodified (the formatter does not throw).
:::

## Fill in an array, a map or a table

::: basics
An array holds several values in order, and a map holds keys, each with a value. Type one on one line, or open the editor to fill it in row by row. Each entry can be a fixed value, an expression or null.

::: details
The editor has two views of the same value. 'Visual' shows the entries as rows, and 'Code' shows them as JSON.

- **Type**: Each entry of an array or a map has a type: String, Integer, Float, Boolean, Array or Map. A new type puts in its default value, and WAVE asks first when you would lose a value. Some fields take one type only.
- **Keys**: Each key of a map can be there only once.
- **Expression**: Click `{x}` on an entry to make only that entry an expression. You cannot save it empty. When you switch an entry that has a value, WAVE asks first.
- **Null**: Click `∅` on an entry or on a table cell. Some Blocks use the null in their own way, and others fail and name the field and the entry.
- **Array or Map entry**: It opens in an editor of its own, up to 10 levels deep. Its items are plain values. For a computed one, make the whole entry an expression.
- **Secret**: An entry is secret only when its value comes from a secret. In a secret map, every value is secret.

An expression entry shows as `{{ expression }}` in the one-line field and in 'Code'. A field with such an entry changes only in the editor. When you type `{{` in a plain text entry, it stays plain text.

In a [table](../06-variables/06-tables.md), each column needs a name of its own, and each cell must fit the type of its column. Change the columns in 'Visual', because 'Code' changes only cells and rows. Both views name the first problem and turn 'Save' off.

### Fields with their own editor

| Field | What its editor does |
|---|---|
| 'Arguments' in Shell Script and Python | Shows the rows with their position, `$1`, `$2` and so on. Add a row with '+ Add argument', and move it with the arrows. The Block gets the rows from top to bottom, and an empty row as an empty value. |
| 'Out arguments' in SQL | Shows the names as rows that you can add, move and delete. |
| 'Cipher Suites' | Opens a picker. WAVE checks the names that you type against the TLS versions. In gray, the field shows the default list for these versions. |
| 'Parts' in [HTTP](../../blocks/03-network/01-http.md#parts-of-a-multipart-body) | Shows the parts of the body. |
| 'Fields' and 'Stats' in OpenSearch | 'Fields' suggests the names of fields. 'Stats' has a picker for the stats. |
| 'From' and 'To' in OpenSearch | Opens a time picker: 'Absolute', 'Relative' or 'Now'. 'Save' keeps the time. 'Cancel', `Esc` or a click outside discards it. |

::: design
**REQ-3.4.2.2**

**Ordered argument lists** (SHRUN-4): an array parameter declared as an ordered list is a one-line list field on the config sheet, and its expand opens the shared list editor (FIELD-10). There each row is a value with its own expression toggle and null icon, labeled with its position (`$1`, `$2`, `$3` and so on), moved with the up/down arrow pair and removed with its delete button; "+ Add argument" sits under the list and appends a row. The order of the rows is the order of the value: the block receives the list top to bottom, and an empty row is passed as an empty value.
:::

## Pick a file or a variable

::: basics
Click the folder icon beside a field to pick a file of your Test, or type a path. Where a Block asks for a variable, pick it from a list that you can search.
:::

### A file

::: details
A field that takes a path has the button 'Browse', a folder icon. It opens a picker, and its title says what you can pick:

| Title | What you pick | Example |
|---|---|---|
| 'Choose a file' | A file. | The script file of Python |
| 'Choose a file or folder' | A file or a folder. | The source of an SFTP upload |
| 'Choose a folder' | A folder. Files show in gray. | The working directory of Shell Script |
| 'Save as' | A folder, and a name for what the Block writes there. | The destination of an SFTP download |

1. Open the tab 'Test Data' for the files of the Test, or 'Artifacts' for the files that this session wrote. In 'Test Data', you can filter the files and upload more.
2. Click a file or a folder to select it. In 'Save as', type a name in 'Name', or click a file to take its name.
3. Check the line 'Reference'. It shows the exact value for the field, and you can type the path there.
4. Click 'Select'. A double-click on a file or `Enter` does the same.

'Save as' and the source of a File I/O move show only 'Artifacts', because WAVE must be able to change these files. A Block can read an artifact only after an earlier Block in the same run wrote it.

**Type a path.** For a file outside [Test Data](../11-results/04-test-data.md) and [Artifacts](../11-results/03-artifacts.md), type the path in the field itself. A relative path works in all these fields. An empty field shows what it takes, such as `testdata://…, artifact://…, or a path`. A path that is too long for the field shows its end, so you see the file name.

**When 'Browse' does not show.** It is not there in expression mode, on a read-only canvas, or when the Block runs on the remote host of a [Remote Execution](../../blocks/04-remote/04-remote-execution.md). On the remote host, [most fields](../11-results/04-test-data.md#use-a-file-in-a-block) refuse a path in Test Data or Artifacts. A Block with the badge `L` in that body runs on the WAVE host and keeps 'Browse'.

Paths on an SFTP server or in a pod, certificates and keys never have 'Browse'. [Test Data](../11-results/04-test-data.md#pick-a-file) lists the settings that have it.

::: design
**REQ-3.4.2.2**

**File references** (TDATA-8, TDATA-9, TDATA-10): a parameter descriptor marks a string value as a file reference in one of four modes fixed per field - file, file-or-folder, folder, or save-as - and the row gains a Browse icon button between the value field and the expression toggle. Browse is hidden in expression mode and on read-only canvases. Inside a Remote Execution body it is hidden only for a block that runs on the remote host, which refuses `testdata://` and `artifact://` paths at run time, except in the few file settings that WAVE reads itself and sends with the request; a block that runs on WAVE inside the body (the L badge) keeps it, because its paths are WAVE paths. It opens one floating picker sheet of the config sheet's sub-editor family (the shell the value editor and the cipher picker use, 520 px). A field opens its Edit value sheet or its picker, never both: pressing the field while its picker is open, or Browse while its Edit value sheet is open, closes the open sheet first, and when that sheet holds unsaved changes it asks Keep Editing, Close or Save - Keep Editing leaves it open and brings it to the front, Close discards its changes, Save writes them into the field so the other sheet opens on the new value. Switching the field to an expression closes whichever of the two is open, under the rule for a row the surface takes away. The picker's primary button reads Select in every mode. The file mode is titled "Choose a file" and selects files; file-or-folder is titled "Choose a file or folder" and selects whichever of the two is picked; folder is titled "Choose a folder", shows files muted and selects folders; save-as is titled "Save as" and lists the session's artifacts only under the hint "Folders and files in this session's artifacts".

The picker body offers a Test Data tab and an Artifacts tab; save-as has no Test Data tab, and a field marked artifacts-only drops it too, because those fields name something that must be writable. The Test Data tab lists the open test's files with a filter and an Upload button. Single click selects, double click chooses, Enter confirms. Save-as adds a Name field under the tree: picking a folder keeps the Name, picking a file takes its name, and for Copy and Move the Name is preset to the source's file or folder name. Every mode ends with a Reference line showing the exact value that will be written - the scheme of the tab in front, fixed (`testdata://` on Test Data, `artifact://` on Artifacts, the only tab of save-as and of an artifacts-only field), followed by the path under it, which can be typed - and Cancel. Each tab keeps its own path, and the picker opens on the tab of the scheme the field already holds; a field value under neither scheme opens with an empty path and stays as it is until Select. A path outside both schemes is typed in the field itself, not through Browse. The Artifacts tab states that a block reads only what an earlier block in the same run wrote; its empty state reads "Files this session wrote appear here. Type a path an earlier block writes."

The fields that carry Browse, and their modes: File I/O Read Path (file); Write Path, Copy and Move Destination, and Create folder Path (save-as); Copy Source, Delete Path and Stats Path (file-or-folder); Move Source (file-or-folder, artifacts only); List Path (folder); HTTP File Source and multipart file parts (file) and File Path, the download target (save-as; empty keeps the automatic name and location, an explicit path replaces an existing file, an automatic name keeps its numbered suffix); Excel Workbook on Read (file) and on Write (save-as); K8s Copy's path outside the pod, Source when To Pod (file-or-folder) and Target when From Pod (save-as); Helm Install and Upgrade Chart (file-or-folder; a WAVE-side file or folder is resolved before helm is invoked when the block runs on WAVE, and helm's single-argument model of name, path or OCI reference is kept); Shell Script's Script File (file); Python Script File (file); Netcat File (file); SQL's SQLite File, SQL File and Load table Table (file); SFTP Upload Source (file-or-folder) and Download Destination (save-as); Shell Script, Shell Exec and Python Working Directory (folder). The SSH Script working directory, SFTP server-side paths, pod-side paths, certificates and keys, the K8s Apply manifest and the CSV and Excel schema sources are not file references. On every row that carries Browse, the value preview truncates from the start so the file name at the end of the reference stays visible.

**File field hints**: an empty file field shows one hint as its placeholder, in the muted text color (`--color-text-muted`), with the same words and the same order of choices on every block. The order follows the picker's tabs, Test Data first (TDATA-9). A row that reads, and so accepts `testdata://`, shows `testdata://…, artifact://…, or a path`; a row that writes, or refuses `testdata://` as Move Source does, shows `artifact://…, or a path`. The read hint is on File I/O Read, Stats and List Path and Copy Source; Excel Workbook on Read; SQL File and SQL SQLite File; Netcat File; Python and Shell Script Script File; HTTP File Source and multipart file parts; K8s Copy Source Path when To Pod; and SFTP Upload Source. The write hint is on File I/O Write, Delete and Create folder Path, Move Source, and Copy and Move Destination; Excel Workbook on Write; and K8s Copy Target Path when From Pod. A row whose empty value has a meaning of its own keeps its own text or none: Working Directory, HTTP File Path, SFTP Download Destination, Helm Chart, Helm Path and SQL Load table Table. No hint asks for an absolute path, because a relative path works on every one of these rows (REQ-3.4.3.12).

**Plain path rows**: a row that takes a file path is plain text only, so its Edit value sheet shows no Format control and its footer reads Literal, Close, Save, like File I/O Path. That holds for every row that carries Browse and for these path rows: Python and Shell Script Script File, SQL File, SQL SQLite File, K8s Copy Source Path when To Pod and Target Path when From Pod, Helm Chart, Helm Path, and Working Directory on Shell Script, Shell Exec and Python.
:::

### A variable

::: details
The same list of variables opens in a [condition](../../blocks/02-controls/01-conditions.md), in a filter or a sort of a table, and under ['Assign to'](../06-variables/10-block-outputs.md#store-an-output-in-a-variable) for an output. Type a part of a name to find it. The list shows the type of each variable. Point at a long name to read it whole.

The names `system`, `suite` and `regression` are groups, so the list does not offer them. It offers the variables in them, such as `system.x`, but not under 'Assign to'. In an expression, type the name of the group and a dot first.

::: design
**REQ-3.5.1.20** Switch/Case multi-branch decisions

**Variable Selection**: Every surface that picks an existing variable - the condition rows of Switch, If/Else, Assert, While and Wait Until, the table transform's filters and sorts, output bindings and variable-reference parameters - uses one searchable variable picker. Long names truncate with the full name available on hover while the type label stays pinned and legible, and typing narrows the list. Namespace roots (`system`, `suite`, `regression`) are not variables and are never offered for selection; only their members appear, each with its real type. Expression autocomplete keeps offering the bare roots, since there the root is the prefix the author types before dotting into it.
:::

## Correct a wrong value

::: basics
WAVE marks a wrong or missing value in red, with a message that says what to correct. Correct them all, and you can save the Block.

::: details
The message shows under the field, such as `Value is required`. [The Block window](05-block-window.md#errors) tells when an error shows and what it does to 'Save'. Some fields have checks of their own:

- **Numbers**: Some fields have a lowest and a highest value. WAVE marks a number outside the range and keeps what you typed. It does not check an expression or an empty field.
- **A limit from another field**: In [Ping](../../blocks/03-network/02-ping.md), 'Minimum replies' above 'Count' shows `Minimum replies cannot exceed Count`. While 'Pass when' is 'At least N replies', WAVE also refuses to save the Test or the Function.
- **One of a group**: With 'Stop on pattern' on, [Shell Script and Shell Exec](../../blocks/06-system/01-shell-script-and-shell-exec.md) show `Set a pass pattern, a fail pattern or both`.
- **Names in a map**: In 'Input Variables' of Shell Script and Shell Exec, a wrong name such as `my-var` shows `Invalid variable name: 'my-var'`. A name such as `WAVE_ID` shows `Variable names may not start with WAVE_: 'WAVE_ID'`.

::: design
**REQ-3.4.2.2**

When a node cannot be saved, the reason is never hidden behind a silently-disabled Save. Every missing or invalid field that blocks the save is outlined and labeled at the point of the problem - a query with no assigned name, a required body left empty, an invalid query path - by the one error rule (FIELDERR-3): an empty required field, an empty list and a just-added row stay quiet until the author leaves that field or presses Save, and a value typed or picked that is wrong is flagged at once, while the author is still in the field. Save stays enabled while every problem is still hidden; pressing it shows them all at once, saves nothing, keeps the sheet open and scrolls the first shown problem into view without moving focus, so the obstacle is always visible without the user probing each field. The value editor's minimum size always accommodates its full footer (kind, format, format action, close, save) so no control is ever clipped outside the sheet.

The configuration sheet owns the floating editors opened from it. Its Save stays disabled while nothing has changed in the sheet or in any editor open from it. Once anything has changed, Save writes every open editor's unsaved value into the sheet's draft and saves once, as a single undo step, and closing the sheet - its X, its Cancel button or Escape - asks first: Keep Editing returns, Close discards the sheet's draft and every open editor's, and Save is the sheet's own Save. A read-only sheet asks with Keep Editing and Close only. When the sheet's own fields show an error, or an editor that has changes cannot be saved, both Saves are disabled and carry a red note naming what blocks them - "Save is disabled: the settings have errors" for the sheet's own fields, "Save is disabled: the Input Variables editor has errors" for an editor, by the row it was opened from. An editor showing errors it has made no change to blocks nothing. An action that would take away a row whose editor holds unsaved changes - a mode switch that hides the row, or deleting the row - asks the same question with Keep Editing and Close only: Keep Editing leaves the row exactly as it was, Close carries the action out and the row, its editor and its unsaved text all go.

A run in flight makes the configuration sheet read-only: the READ-ONLY badge in its header, no Save in its footer, and frozen fields both on the sheet and in every editor open from it. The one exception is the open script editor of the block a debug run is paused at. That editor stays live, so the author edits the script and presses Run, which repeats the paused block with the edited script. The row it was opened from is frozen like every other, so the editor is the one the author already had open when the run reached the block. Every other editor of that sheet, and every other block's sheet, stays frozen, and because the sheet still offers no Save the edited script reaches neither the canvas nor the server until the run ends.

**At least one of a group of rows** (SHRUN-13): a group of rows can require that at least one of them holds a value, optionally only while a condition holds. No row in the group is required on its own and any number of them may be set; when every row is empty the group reports one message for the group rather than a required-field message on each row. Shell Script's and Shell Exec's Pass pattern and Fail pattern form such a group while Stop on pattern is ticked, and the message reads "Set a pass pattern, a fail pattern or both".

**Map key rules** (SHRUN-5): a map parameter can constrain its keys with a name pattern and with prefixes a key may not start with, each carrying its own message. A key is checked against the pattern first and against the prefixes only once it passes; a failing key is flagged in the map editor and as a canvas issue. Shell Script's and Shell Exec's Input Variables use the shell identifier rule and refuse the WAVE_ prefix, with "Invalid variable name: '{name}'" and "Variable names may not start with WAVE_: '{name}'".

**Numeric bounds** (PING-17, PING-18): a numeric parameter declares the lowest and the highest value it accepts, once, in the block's parameter definition, and that declaration is real on both sides of the wire. The configuration sheet flags a literal number outside the declared range on the block, and the block's own validation still refuses the value when the block runs, in the block's own words: the declaration feeds the sheet, it never takes over what a block says at run time. A bound may name another row rather than a fixed number, so Minimum replies is flagged while it exceeds Count; that is the numeric form of the ordering rule already used for ordered choices, and it carries its own message the same way: the sheet reads "Minimum replies cannot exceed Count". The save refuses it too: a Test or Function save, the canvas Save included, refuses a literal Minimum replies above a literal Count while Pass when is At least N replies, and the canvas Save lists the finding in its validation dialog, so such a block is never stored to fail only at run. The rule is deliberately narrow. A value written as an expression is never range-checked, because its value is not known until the run, and neither is a blank row. Nothing is clamped, rewritten or refused at the keystroke: what the author typed is kept and the block is flagged instead, because silently rewriting a typed value is worse than refusing it. A range problem draws no new surface; it appears wherever a block's other configuration problems already appear, in the sheet and on the canvas. And a numeric row that declares no bound is not range-checked at all, so a row is exactly as strict as its own declaration.
:::

## Values in a connection profile

::: details
A [connection profile](../12-connection-profiles.md) has the same types of values, with these differences:

- Each environment keeps its own value, and you edit the one of the selected environment.
- A value takes no expression and no template.
- You edit numbers and Booleans in the row. Text, arrays, maps and tables open in the 'Edit value' window.
- When you edit a secret, WAVE clears the old value first. When you remove the secret mark from a parameter with a value, WAVE clears that value too.

::: design
Profile parameter values are edited through the shared type-aware value bodies - the same family used across the Variable Manager and the Variable Setter - so the profile form carries no private value editors.

| Type | Affordance |
|------|-----------|
| integer / float / boolean | Edited inline in the parameter row (typed input with validation; boolean as a true/false control) |
| string | Opens the shared "Edit value" surface (single-line and multi-line text with format-aware highlighting) |
| array / map / table | Opens the shared "Edit value" surface (typed Visual and raw Code views, per-column / per-element types, and validation that gates saving) |

The editor operates on the value for the currently selected environment; each environment keeps its own value. Profile values are literal only - a profile parameter has no expression or template editing, because a profile value is bound verbatim and has no run-time render step.

Secret parameters present a masked value with a clear-and-edit affordance: editing a protected value clears it before a new value is entered, and removing the secret flag from a parameter that holds a value clears that value. The secret flag itself is toggled by the per-parameter secret control in the row, not inside the value editor.

Table values are presented to the typed editor as named columns and rows and stored back in the profile's column / row form.
:::

::: design
## Design decisions

### One value field

| ID | Decision |
|----|----------|
| FIELD-1 | The value cell of every plugin, control and Function Block row, and every value box inside a control's own editors (FIELD-14), is the variable window's value field (VMGR-110), followed by two fixed icon columns: expand (two diagonal arrows) and {x}. Expand opens the field's full editor, and in {x} mode the expression editor; numbers, choice lists and true / false have no full editor, so their expand column stays empty. {x} sits on every field WAVE evaluates at run, Function Block inputs included; a value WAVE only stores - a Function input's default, Allowed values, suite / regression / system and profile values - has no {x}, and a save that sends one is refused. A row that shows or hides other rows has no {x} either (FIELD-8). Icons that belong to the value sit inside the field: a clock (a time value) or a lock (a secret) on the left, the reset or the null icon on the right. A masked secret has no expand and no Template, and its {x} asks to discard the secret first; after Delete & Edit it is a normal field with the lock, expand and {x}, and an expression on it stays readable while its result is masked. SQL Load Table's file is a file path field with Browse, and a Browse button sits at the field's height; a number field keeps every digit typed. Every {x} button in WAVE is one shared toggle with one size and one look; pressed, it shows the primary tint and primary icon color, as the pressed ∅ does. |
| FIELD-2 | Not set: a free-entry field (text, number, list, map, table, code) that nobody set shows its default in gray - Text Muted, upright, real text that can be selected and copied - in literal mode, and as the gray hint in {x} mode, written as a Python literal (`True`, `['a', 'b']`). Typing or pasting replaces the whole default, whatever is selected; Delete or Backspace shows the tooltip "Not set, so the default is used. Type to use your own value." and the gray text is never edited in part. To change part of the default, expand opens the editor with the default filled in: any edit there makes it the user's value, and Save with no change keeps the field not set. Any change makes the user's value, even one equal to the default, and choosing the default in the editor after a user value keeps it the user's value. Select all + Delete in the field takes it back to not set. Save stores nothing for a field that is not set, and the run fills it from the default current at run time. |
| FIELD-3 | Reset: a small reset icon inside the field at the right end, shown only when a field that has a default holds the user's own value; a click brings the gray default back and the field is not set again. It never sits beside the null icon, and choice lists and true / false have none (FIELD-8). |
| FIELD-4 | Empty text shows `<empty string>` inside the field, in Text Muted gray and italic like `null`, and cannot be selected. Focus alone changes nothing: the text hides while the field has focus and comes back on leaving without typing; any typing, even deleted back to nothing, leaves empty text. |
| FIELD-5 | Null: a field that can be null (a Function input that is optional with no default, a data field that accepts null) and is not set, with no default, shows italic gray `null` (VMGR-93). The null icon (∅) sits inside the field at the right end, only where a whole null is allowed; pressed means null. A field of any type but text gives null when cleared. A text field hides `null` on focus, keeps null when left without typing and holds text once typed into; ∅ is the way back to null. `None` in {x} also gives null. A field that refuses a whole null has no ∅, and an optional field with a default refuses a whole null (REQ-3.1.3.21). |
| FIELD-6 | A one-line list or map field holding {x} entries draws each entry in its own look: an {x} entry shows as `{{ expr }}` in the expression color without quotes, and a text entry that reads the same keeps its quotes. While any entry is {x} the line can be clicked, selected and copied but not edited; any key shows the tooltip "Has {{ }} entries. Open the editor to change it.", and a click never opens the editor, only expand does. An entry's mode is set, never guessed: plain or {x} - and inside a Variable Setter row's value, Template for a text entry (VARSET-7) - on a list item or a map value at the first level only; the items inside a List or Map entry are plain values, edited in that entry's own editor one level deeper (FIELD-13), and a computed nested value means making the entry or the whole field {x}. A literal `{{` in plain text is never read. Each first-level item keeps its Type picker (String, Integer, Float, True/false, List, Map); a List or Map item shows on its row as one JSON line and opens in its own editor, and an {x} item hides its picker. An entry is secret only when its value comes from a secret, and a secret map field keeps sealing every value. |
| FIELD-7 | Switching {x} on or off while the field holds a value asks first, in a dialog that never names the field: title `Switch the field to an expression?` (switching back: `Switch the field to a plain value?`), body `The current value is cleared.`, buttons Cancel, Clear & Default and Clear & Empty (primary). Clear & Empty is offered only for text, list, map and table; a number, true / false or choice list gets Cancel and Clear & Default; on a field with no default, Clear & Default reads Clear. Switching never carries a value into the other mode. In {x} mode Clear & Empty puts the empty value in as an expression (`''`, `[]`, `{}`), and Clear & Default leaves the box empty with the default as its gray hint. List items and map entries in the editors ask with the same dialog when {x} is switched on an entry that holds a value; an entry has no default, so the clear button reads `Clear`, and `Clear & Empty` is offered for text, List and Map entries. |
| FIELD-8 | Choice lists and true / false always hold a real value, written when the Block is created - palette drop, Quick Add, recipe compile or MCP - shown in normal color, with no gray look and no reset. Every choice list declares a default; a choice whose default lives in Settings, such as the SSH host key action (SSH-12), takes the Settings value at creation. A Settings change reaches only Blocks created after it; duplicate and paste copy the Block's own value. A Function Block's choice-list and true / false inputs start on the Function's default, Required included (VMGR-112, VMGR-113). A hidden choice row stores nothing at Save, like any hidden row (SHELL-10); when it shows again it starts on its default, written at that moment. A row that shows or hides other rows, a switch such as the SQL block's TLS or a choice such as the OpenSearch block's Mode, takes no expression and has no {x}; the rows that depend on it are hidden while it is off, or set to a choice that does not use them; and it is never stored on a profile (K8SPROF-8). |
| FIELD-9 | A time value (OpenSearch From and To) is the same text field under every rule above, with its clock icon inside on the left. Expand in literal mode opens the time picker (Absolute / Relative / Now), which ends with Cancel and Save: Save keeps the value, and Cancel, Esc and a click outside discard it. The picker opens below the field with its right edge under the expand button, inside the window; Cancel is the outlined button, Save the primary one. |
| FIELD-10 | List settings with their own editors are one-line list fields whose expand opens that editor. Cipher Suites is a typeable list: not set, it shows in gray the default cipher list the run uses for the chosen TLS versions, which follows those versions while the field is not set; in {x} mode the default stays the gray hint; expand in literal mode opens the cipher picker; typed names are checked against the TLS versions. Multipart Parts opens the Parts editor. Shell and Python Arguments and SQL Out arguments open the shared list editor, with move, delete, {x} and ∅ on each item. OpenSearch Fields opens its own editor with field names suggested from the pulled fields, and Stats opens its own editor with its stat picker; a row that suggests names (an index pattern, a field) keeps its suggestion list inside the field. In every list, map and table editor, each row part (Key, value, null value, {x} value, the row's own inputs) is one 32 px box, and the Value box is wider than the Key box (1 : 1.4). Where an editor's item type is fixed, the Type column shows a read-only type pill, sized to the pill. |
| FIELD-11 | Icons: the two diagonal arrows mean only "open the editor" and stay on every field's expand. Inspect on a Variable Manager row is a magnifying glass. A window's full-size button is a four-corner frame, and four inward corners take it back. The canvas Fit View menu entry keeps its four-corner icon, since it is a labeled menu entry. |
| FIELD-12 | The variable, input and output windows mark required fields with a red star after the label: Name always, and Allowed values and Default value while Create enum is on. Every error shows as soon as the window opens, Name included: a new window shows "Name is required" under the empty Name field, outlined in red, with Create disabled. |
| FIELD-13 | Entries: null is allowed in every list item, map value and table cell, with no locks. The editors offer ∅ on every entry, inside the value box at its right end, in table cells too, always visible and hidden only while the entry is {x}; a null item keeps its type. A null entry reaches the Block as null, whether it was stored or came from an expression, and each Block decides per field whether it uses it its own way or fails naming the field and the entry. Helm set passes a null as `key=null`; a null SQL out-argument name and a null in a CSV or Excel sort or filter fail naming the field and the entry; Cipher Suites names the null entry. A Function Block's inputs take null entries. An {x} entry left blank blocks Save with the field's required error naming the entry, while a whole field's blank {x} still means the default. Text, List, Map and {x} entries have expand: text opens the text editor, an {x} entry its expression editor, and a List or Map entry the same `Edit value` editor one level deeper, as editable as the first level, up to 10 nested levels (at the tenth the List / Map expand is disabled with the tooltip `Up to 10 nested levels`); a nested item's type is read from the stored value. A null entry keeps its expand, disabled. Changing an entry's type sets the type's default value, and when a value would be dropped `Change entry type?` (list items: `Change item type?`) asks first with `Changing type to <next> will clear 1 existing <prev> value. This cannot be undone.` |
| FIELD-14 | Control Blocks use the one field. Every value box in a control Block's window is the one field: a condition's compare value, a Variable Setter row's value and a Parallel lane's time limit (PARALLEL-3) with their expand and {x} columns, and every plain row of For, For Each, While, Wait Until, Parallel, Halt, Delay and Try/Catch, with {x} where the field takes one. Everything else in a control window is drawn as its own decisions describe: branch and case cards with their badges, label boxes, Break switches, move and delete; the condition rows' variable box, type pill, AND / OR pills and groups; Parallel lane cards; the Variable Setter's Name, Type and Secret columns; and the Break and Continue Target Loop select of the enclosing loops, with the innermost loop picked when none is stored. Branch labels, case names and lane names are names, not values: plain text boxes with no {x}, no Template and no expand. Assert Branching Mode and Fail Current Scope, Wait Until Wait Mode and Fail Current Scope, and Parallel Join Mode sit in their option section at the bottom of the window, hold a value from creation (FIELD-8) and take no {x}. For's Count has the null icon (FIELD-5). Every control field is kept, saved, change-checked and save-checked by the shared Block code, and an open window follows a change made on the canvas. |
| FIELD-15 | Condition rows (If/Else, Switch, Assert, While, Wait Until; the CSV and Excel filters without the variable box, the type pill and the up and down buttons, CSV-12): one line per row in the order variable box, type pill, operator list in the shared choice look, compare value, expand, {x}, delete, up, down. The compare value is the one field and takes the free width. Text and {x} values have expand; a number has none, and its empty 32 px slot keeps the {x} column in line with the rows around it; within one nesting level the expand and {x} columns line up. A text compare value can be a template (Literal / Template in its string editor). The compare value never takes null and has no ∅. An expression row keeps its braces marker and has expand in the expand column, its {x} slot empty. Errors sit under the row in the one field's message style (FIELDERR-1, FIELDERR-2) and show by the error rule (FIELDERR-3), a just-added row staying quiet until its field is left or Save is pressed: `Choose a variable.` under the variable box when no variable is picked, and `Value is required` under the value when the compare value is blank, a blank {x} included; the row grows so a message never covers the AND / OR pill. |
| FIELD-16 | The windows that hold the check Blocks' condition rows, Variable Setter rows or Parallel lane rows - If/Else, Switch, Assert, While, Wait Until, the Variable Setter and Parallel - open 880 px wide, so a row is one line with its value whole. Every other Block window opens at the standard width, the CSV Parser and Excel windows with their filter rows included: a filter row has no variable box and no type pill, so it fits there with its value and expand. Every window resizes between 520 and 1200 px. |
| FIELD-17 | One focus look for every text field, multi-line field, code box, search box and select in WAVE: a 1px ring in `--ring`, a neutral gray, with the border unchanged, by click and by Tab. A field with an error keeps its red border and gets the same ring |
| FIELD-18 | The search in every dropdown is a boxed field with 8px around it, focused at opening, above the list |

### Variable picker

> Applies to every surface that picks an existing variable: condition rows (Switch, If/Else, Assert, While, Wait Until), table filters and sorts, output bindings, variable references.

| ID | Decision |
|----|----------|
| VARPICK-1 | One variable picker serves every pick-a-variable surface. A long variable name truncates with its full value available on hover, the type label stays pinned and legible, and the list is searchable. Surfaces do not hand-roll their own list. |
| VARPICK-2 | Namespace roots (`system`, `suite`, `regression`) are namespaces, not variables, and never appear as selectable entries. Only their members (`system.x`, `suite.x`, `regression.x`) are offered, each with its real type. Expression autocomplete continues to offer the bare roots, because there the root is the path a user types before dotting into it. |

### Formats, tables and Save

| ID | Decision |
|----|----------|
| VMGR-65 | A string watcher carries a Format selector in the footer view slot (the slot a literal string otherwise leaves empty): Plain / JSON / XML / YAML / Auto. Same text-label trigger + chevron and upward text + check menu as the Mode and View selectors. It governs the string body's syntax highlighting; when a string value is edited, the same selector lives in the "Edit value" editor (VMGR-110). |
| VMGR-66 | Auto is the default format. The format is detected live from the value (the trigger reads `Auto (JSON)` / `Auto (YAML)` / `Auto (XML)`, or plain `Auto`); detection follows the text while the user types, and a manual pick holds for that watcher. The format is a display and edit aid, not part of the value, so it is never persisted - a watcher reopens in Auto. |
| VMGR-67 | Per-format linting is advisory: a malformed region is underlined but Save is never blocked, because a string value is valid as a string whether or not it parses (the deliberate contrast with the complex Code view, where invalid JSON gates Save). |
| VMGR-68 | While editing in a data format in the "Edit value" editor (VMGR-110), a Format button beside the selector pretty-prints the current text in the active format in place (a string is freeform, so it reformats the current draft rather than reverting to a last-valid structure); the button is absent for Plain. |
| VMGR-69 | A table column whose name is empty or duplicates another column's name is marked with the same destructive border the cells use, on the header name input, and gates Save. Column names must be present and unique - the table type's own rule - so the editor never saves the silent row-object key collision that drops a column's data. |
| VMGR-70 | One shared table-schema validator backs both the Visual and the Code view and feeds a single validation strip: every offending cell and header is marked in place, and the strip states the first problem by priority - column-name problems before cell-type problems, in reading order within a class - naming the cell or column and the type expected, with a `(+N more)` count when several remain. Save is gated on the same result in both views, so the Code view is never a path to save a table the Visual view would reject. |
| VMGR-71 | The Code (JSON) view type-checks cell values against the column schema the Visual view owns, not just JSON syntax: a value whose type contradicts its column, or a reshaped JSON that adds or drops a column, blocks Save - a structural change is reported with a message pointing back to the Visual view. The Code view is data-only; it edits cell values and rows within the schema and cannot redefine the table's columns. |
| VMGR-81 | Table column widths are sticky editor state, not transient body state: a manual resize survives add / remove / move column and the Visual <-> Code round-trip. The widths live in the persistent complex-value editor (beside the carried column schema) and reset only on a fresh edit session (re-enter edit, or change the variable's type); column ops transform the widths in place (add appends an auto-fit width, delete drops it, move swaps it) instead of re-seeding all of them. The read-only value grid is unaffected. |
| VMGR-82 | The complex Visual editors (array / map / table) read as a contained data section: the grid is wrapped in an outlined, rounded container with an isolated quiet header row (subtle fill + bottom border, small uppercase muted labels) - array `#  /  Value  /  Type`, map `Key  /  Value  /  Type`, the table's existing column header banded the same way. Rows are value-first (the value field leads; the type pill is a smaller trailing tag) with hairline dividers, so the value - not the type - is the primary column. |
| VMGR-88 | a string parameter whose value may take a single text format LOCKS the editor to it - the Format dropdown is shown but disabled, pinned to that format (e.g. `JSON`, `XML`), or not shown at all when that format is plain text, with no Auto entry and no live auto-detection, so a literal value is never wrongly highlighted or detected. A parameter permitting several formats (or none) keeps the full enabled picker with Auto. |
| VMGR-89 | for a parameter locked to a data format (JSON / XML), a LITERAL body is validated eagerly and the validation is blocking - an ill-formed body raises the shared validation strip (with a `(+N more)` expander when several problems exist, identical to the complex-value Code view) and disables Save until it parses. Template and expression bodies skip the gate (resolved at runtime). Free-form string fields keep their advisory (non-blocking) lint. |
| VMGR-90 | strict connection string fields (URL, CA certificate, and file paths when wired) lock to Plain text (no Format picker, no Auto, no Format pretty-print button), so the value is never auto-detected as JSON or YAML. |
| VMGR-91 | a block that cannot be saved never hides behind a silently-disabled Save - every save-blocking missing or invalid field is outlined red and labeled at the point of the problem by the one error rule (FIELDERR-3): a query with no assigned name shows `Name is required` and a required body left empty is flagged once the field is left or Save is pressed, and an invalid query path is flagged at once, so the obstacle is always visible. The value editor's minimum size always fits its full footer so no control is clipped outside the sheet. |
| VMGR-92 | a query-parser (JSON / XML) configuration is organized into four peer sections in execution order - Input Parameters (the content field only), Queries (its own section, not nested under outputs), Output Mode (its own section: a Combined / Individual radio block consistent with the assertion control's branching-mode option group), and Output Variables (the success / errors / results bindings). The output mode is a fixed enumeration with no expression toggle; combined returns one results map, individual emits each query result as its own output variable. |
:::
