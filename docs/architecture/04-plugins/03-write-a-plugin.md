# Write a plugin

::: basics
You can add a new kind of Block to WAVE. You describe its settings and outputs, and you write the code that does the work. WAVE builds the window of the Block from your description.

::: details
A new plugin adds a new kind of Block to WAVE. It has two parts: a description for the web app, and the code that runs on the server. The web app builds the window of the Block from the description, so you write no code for the user interface.

Use the plugin of the [HTTP](../../blocks/03-network/01-http.md) Block as your model.

::: design
This guide explains how to add a new plugin to WAVE's visual workflow builder. The HTTP plugin serves as the canonical reference implementation.

WAVE uses a schema-driven plugin architecture. No plugin-specific UI code is needed - the generic parameter table and editor modals handle all parameter types automatically. A plugin developer defines data schemas in four frontend registry files and implements the backend execution logic.
:::

## What you add

::: basics
In the web app, you add the plugin to a list and describe its settings, its documentation and its icon. On the server, you add the code and register it. Pick a category, which decides the group in the Tools Palette.

::: details
| Where | What you add |
|---|---|
| List of plugins | One row with the ID, the name, the category, the icon, and whether the Block can run on a remote host. The color comes from the category. |
| Settings and outputs | One new file with the settings and the outputs. It can also hold groups and the names of secret fields. Register the file in the index of all plugins. |
| Documentation | One new Markdown file with the version history, the changelog and the details. The first version in it is the live one. |
| Icons | The Lucide icon, in the list of icons. |
| Canvas icons | The icon and its name, for the Block on the canvas. |
| Server code | One new class that extends the shared base of all plugins. |
| Server registration | An import of the class in the package of the plugins, and an entry in the list of the start code. WAVE registers the classes of this list when it starts. |

The category puts the Block in a group of the Tools Palette:

| Category | Blocks in it |
|---|---|
| `network` | HTTP, Ping, Netcat |
| `remote` | SSH sessions, SSH tunnels, SFTP, Remote Execution |
| `database` | SQL, OpenSearch |
| `system` | Shell Script, Shell Exec, Python, File I/O, Log |
| `kubernetes` | Connect, and one Block for each kubectl verb: Get, Events, Logs, Top, Apply, Delete, Scale, Rollout, Exec, Script, Copy |
| `helm` | Install, Upgrade, Rollback, Uninstall, Test, Status |
| `data` | CSV, Excel, XML, JSON |

::: design
Adding a new plugin requires changes to these files:

**Frontend Definitions (4 touchpoints):**

| File | What to Add |
|------|-------------|
| `frontend/src/features/workbench/lib/plugin-definitions.ts` | One `def(...)` row: id, name, category, iconName, remotable (color derives from category) |
| `frontend/src/features/workbench/lib/node-parameters/plugins/<plugin-id>.ts` | New file exporting `inputs` / `outputs` (+ optional `groups`, `secretMaskFields`); register it in the maps in `node-parameters/index.ts` |
| `frontend/src/features/workbench/docs/plugins/<plugin-id>.md` | Version history frontmatter, changelog, details markdown (the first `versions:` entry IS the plugin's live version; `0.0.x` renders as a stub) |
| `frontend/src/features/workbench/lib/icon-registry.ts` | Import Lucide icon and add to `ICON_REGISTRY` map |

**Frontend Node Rendering (1 file):**

| File | What to Add |
|------|-------------|
| `frontend/src/features/workbench/common/canvas/workflow-node/icon-registry.ts` | Add the element type to both maps: icon component, kebab icon name (the color comes from the plugin definition) |

**Backend Implementation (2 files):**

| File | What to Add |
|------|-------------|
| `backend/wavecore/plugins/my_plugin.py` | Plugin class inheriting `PluginBase` |
| `backend/wavecore/plugins/__init__.py` | Import and register the plugin |

The class also goes into the list `plugin_classes` in `backend/wavecore/api/app.py`. WAVE registers the plugins of this list when it starts.

Following categories are available for organizing plugins in the toolbox palette:

| Category | Use For |
|----------|---------|
| `network` | HTTP, Ping, Netcat |
| `remote` | SSH Session, SSH Tunnel, SFTP, Remote Execution |
| `database` | SQL, OpenSearch |
| `system` | Shell Script, Shell Exec, Python, file I/O, Log |
| `kubernetes` | The K8s verb family: Connect, then one kind-agnostic block per kubectl verb (Get, Events, Logs, Top, Apply, Delete, Scale, Rollout, Exec, Script, Copy) |
| `helm` | The Helm verbs: Install, Upgrade, Rollback, Uninstall, Test, Status |
| `data` | CSV, Excel, XML, JSON |
:::

## Describe the parameters

::: basics
List the parameters of your plugin. [Plugin parameters](02-plugin-parameters.md) tells what a parameter is and what you can say about it.

::: details
You list the parameters in the file with the settings and the outputs. [Plugin parameters](02-plugin-parameters.md) tells what a parameter is and how WAVE checks its value. Each parameter has these properties:

| Property | Needed | What it does |
|---|---|---|
| `name` | Yes | The name of the parameter. The server uses exactly the same name. |
| `label` | No | The name that the user sees. Without it, the user sees `name`. |
| `type` | Yes | One of the seven types below. |
| `required` | Yes | Whether the parameter must have a value. |
| `description` | No | The text of the tooltip on the info icon. Give one for every parameter. |
| `defaultValue` | No | The value that a run uses when the user sets none. A dropdown or a checkbox holds it from the start. |
| `minimum`, `maximum` | No | The limits of a number. |
| `enumValues` | No | The choices of a dropdown, for a string or a number. |
| `enumGroups` | No | Puts the choices in sections with headings. |
| `enumSearchable` | No | Makes the dropdown a list that the user can search. |
| `showWhen` | No | Shows the parameter only while another one has a certain value. For example, the body of an HTTP request shows only while 'Body Mode' is Text. |
| `requiredWhenAll` | No | Makes the parameter required only while every condition holds. |
| `requiredMessage` | No | Your own message for a required parameter that is empty. |
| `group` | No | The section of the window that holds the parameter. The user can collapse it. Parameters with no group are at the top. |
| `secret` | No | Marks the value as secret, as [Protect secrets](#protect-secrets) tells. |
| `noExpression` | No | Takes the `{x}` button away. |
| `orderedList` | No | Makes an array an ordered list. |
| `keyPolicy` | No | Sets rules for the keys of a map. |
| `fileReference` | No | Adds the 'Browse' button, for a string that names a file or a folder. |
| `fileReferenceArtifactsOnly` | No | Hides the Test Data tab when the user browses. |

The type decides what the user sees:

| Type | What the window shows |
|---|---|
| `string` | A text field, with an editor for longer text. With `enumValues`, a dropdown. |
| `integer` | A number field with no decimals. With `enumValues`, a dropdown. |
| `float` | A number field with decimals. With `enumValues`, a dropdown. |
| `boolean` | A checkbox |
| `map` | A field with an editor for pairs of a key and a value |
| `array` | A field with an editor for the entries of the array |
| `table` | A field for rows and columns, where each column has a type |

**Files and folders.** `fileReference` has four modes, and each parameter has one of them:

| Mode | What the user picks |
|---|---|
| `file` | A file that exists |
| `file-or-folder` | A file or a folder |
| `folder` | A folder. Files show in a muted color. |
| `save-as` | A place to write to: a folder and a name, or a file to replace |

'Browse' offers the Test Data of the Test and the Artifacts of the session. The user can also type a path under the open tab, and any other path goes in the field itself. Blocks can only read Test Data, so `save-as` never offers it. For a source file that the Block must also change, such as the source of a move, set `fileReferenceArtifactsOnly`.

The button is hidden in these cases:

- The field holds an expression.
- The canvas is read-only.
- The Block runs on the remote host, inside a Remote Execution. A Block that always runs on the WAVE host, such as Shell Script, keeps the button. It shows the badge `L`, as [Remote Execution](../../blocks/04-remote/04-remote-execution.md) tells.

On the remote host, most parameters refuse a path that starts with `testdata://` or `artifact://`. A few take one, because WAVE reads the file itself and sends it along. These are the files that HTTP sends, 'Script File' of Python, 'File' of Netcat, and 'SQL File' and 'Table' of SQL.

**Ordered lists.** With `orderedList`, an array is a list of rows, such as 'Arguments' of Shell Script. In its editor, each row has a value, its own expression button, its position, arrows to move it and a button to delete it. A button under the list adds a row. The plugin gets the rows from top to bottom, and an empty row counts as an entry.

**At least one of several.** To ask for at least one of several parameters, make the last one required only while all the others are empty. The user can also fill in more than one. The message for the whole set shows once, under the last one. For example, Shell Script and Shell Exec show `Set a pass pattern, a fail pattern or both` while 'Stop on pattern' is on and both patterns are empty. The server checks the same rule with the same message.

**Names of keys in a map.** With `keyPolicy`, a map can ask for keys that follow a pattern and do not start with certain prefixes. WAVE checks the pattern first, and the prefixes only when the pattern fits. Each rule has its own message. 'Input Variables' of Shell Script and Shell Exec shows these:

- `Invalid variable name: '{name}'`
- `Variable names may not start with WAVE_: '{name}'`

::: design
Each plugin defines its parameters using the `ControlParameter` interface:

```
ControlParameter {
  name: string           // Must match backend parameter name exactly
  label?: string         // Human-readable display label (falls back to name)
  type: string           // One of the 7 canonical types (see below)
  required: boolean      // Whether the parameter must have a value
  description?: string   // Tooltip text shown on info badge
  defaultValue?: unknown // Shown in gray while not set, filled in by the run; a dropdown or checkbox holds it from creation
  enumValues?: string[]  // Dropdown select options (for string type)
  enumGroups?: object[]  // Partitions enumValues into headed sections in the menu
  enumSearchable?: boolean // Renders the enum as a searchable picker, not a plain select
  showWhen?: object      // Conditional visibility rule
  requiredWhenAll?: object[] // Required only while EVERY listed condition matches
  group?: string         // Collapsible section name
  multiline?: boolean    // Opens text editor modal instead of single-line input
  fileReference?: 'file' | 'file-or-folder' | 'folder' | 'save-as' // Adds a Browse picker over the test's files and the session's artifacts (save-as = destinations, Artifacts only)
  fileReferenceArtifactsOnly?: boolean // Hides the Test Data tab (sources that must be writable)
}
```

A parameter can also have these properties: `minimum` and `maximum` are the limits of a number, `requiredMessage` is the message for a required parameter that is empty, `secret` marks the value as secret, `noExpression` takes the `{x}` button away, `orderedList` makes an array an ordered list, and `keyPolicy` sets rules for the keys of a map.

The choices in `enumValues` can also be numbers, for an integer or a float.

**Canonical Parameter Types (7 types):**

| Type | UI Rendering |
|------|-------------|
| `string` | One-line value field; its expand button opens the text editor. Add `enumValues` for dropdown select. |
| `integer` | Numeric input (no decimals) |
| `float` | Numeric input (allows decimals) |
| `boolean` | Checkbox |
| `map` | One-line value field; its expand button opens the map editor (key-value pairs) |
| `array` | One-line value field; its expand button opens the list editor |
| `table` | Tabular data (rows and columns with typed columns) |

**Conditional Visibility (`showWhen`):**

Parameters can be shown or hidden based on another parameter's value. Example from the HTTP plugin - the body field only appears while the Body Mode is Text:

```
showWhen: { field: 'body_mode', values: ['text'] }
```

**File References (`fileReference`):**

A string parameter whose value names a file or folder declares `fileReference` in one of four modes, fixed per field: `file` (pick an existing file), `file-or-folder` (pick either), `folder` (pick a folder; files are shown muted), or `save-as` (name a destination: a folder plus a name, or an existing file to replace). The row gains a Browse button that opens the file picker over the test's Test Data and the session's Artifacts; the picker's Reference line keeps the scheme of the tab in front and accepts a typed path under it; any other path is typed in the field itself. Save-as rows never offer Test Data, because test data is read-only to blocks; a source field that must also be writable (a Move source) sets `fileReferenceArtifactsOnly` to drop the Test Data tab. Browse is hidden in expression mode and on read-only canvases. Inside a Remote Execution body it is hidden only for a block that runs on the remote host, which refuses `testdata://` and `artifact://` paths at run time, except in the few file settings that WAVE reads itself and sends with the request; a block that runs on WAVE inside the body (the L badge), such as Shell Script or Shell Exec, keeps it, because its paths are WAVE paths.

**Ordered Lists (array parameters):**

An `array` parameter can be declared as an ordered list. It shows as a one-line list field whose expand button opens the list editor, and is edited there as rows: each row a value field with its own expression toggle and a position label, the up/down arrow pair the branch rows use (up disabled on the first row, down on the last) and a delete button, with an add button under the list ("+ Add argument" on Shell Script). Row order is the value's order - the backend receives the list top to bottom - and an empty row is still an entry. Shell Script's Arguments is the reference use.

**At Least One of a Set of Rows:**

At least one of a set of rows is expressed on the last row of the set: that row is required only while every other row of the set is empty (and, optionally, while a further condition holds), and it carries the one message for the whole set, so the message shows once, under that row. Any number of the rows may be set. Shell Script's and Shell Exec's Pass pattern and Fail pattern are the reference: while Stop on pattern is ticked, an empty pair reports "Set a pass pattern, a fail pattern or both". The backend validates the same rule with the same message.

**Map Key Rules:**

A map parameter can constrain its keys with a name pattern and with prefixes a key may not start with, each carrying its own message, and a key is checked against the pattern first and against the prefixes only once it passes. Shell Script's and Shell Exec's Input Variables are the reference: they use the shell identifier rule and refuse the WAVE_ prefix, with "Invalid variable name: '{name}'" and "Variable names may not start with WAVE_: '{name}'".

**Parameter Groups (`group`):**

Parameters with the same `group` string are rendered in a collapsible section. The HTTP plugin uses three groups: "Timeouts & Retries", "Security", and "Connection". Ungrouped parameters appear at the top of the config modal.
:::

## Values, expressions and templates

::: basics
Your code always gets a finished value. When the user gives an expression or a template, WAVE works it out before your plugin runs.

::: details
The value of a parameter is a literal, an expression or a template. [Plugin parameters](02-plugin-parameters.md#expressions-and-templates) tells the rules for each kind.

Your code gets a literal as the user typed it. For an expression, it gets the result, in the type of the parameter. For a template, it gets the finished text. Single braces, `{}`, stay as they are in a template, so JSON and YAML text is safe.

WAVE stores the kind with the Block. A parameter with no stored kind is a literal.

A parameter that shows or hides others, such as a TLS switch, takes only a literal. It has no `{x}` button, and a connection profile never stores it. While the switch is off, the parameters that depend on it are hidden.

::: design
An input parameter has up to three value modes: literal, expression, and, for a string parameter, template. The mode determines how the backend processes the parameter value before passing it to the plugin's execute method.

One exception is a parameter that shows or hides other rows, such as a TLS switch or a mode choice. It takes a literal value only and has no `{x}` toggle, the rows that depend on it are hidden while it is off, and a profile never stores it.

**Literal Mode (default)** - The parameter value is used as-is. No evaluation or substitution occurs.

**Expression Mode** - The entire parameter value is evaluated as a Python expression with safe builtins. The result must match the declared parameter type. In the config modal, each input parameter has a `{x}` toggle button that switches the field to an expression editor (CodeMirror) with variable autocomplete.

**Template Mode** - The parameter value is a string containing `{{expression}}` markers. Each marker is evaluated and replaced inline, producing a final string. Single braces `{}` are safe and will not trigger evaluation, making template mode compatible with JSON and YAML content. Template mode is available via a toggle in the "Edit value" sheet for single-line and multiline string parameters.

Expression and template modes are mutually exclusive per parameter. This constraint is enforced by the backend `BlockParameter` validator.

**Storage format** - Node configuration tracks which parameters use non-literal modes:

- `expressionFields: string[]` - parameter names in expression mode
- `templateFields: string[]` - parameter names in template mode

Parameters not listed in either array use literal mode.
:::

## Outputs

::: basics
An output is a result of your Block. The user binds it to a variable, and later Blocks can read it there.

::: details
Each output has these properties:

| Property | Needed | What it does |
|---|---|---|
| `name` | Yes | The name of the output. The server returns the value under the same name. |
| `label` | No | The name that the user sees. |
| `type` | Yes | The type of the value: one of the seven types of a parameter. |
| `description` | No | The text of the tooltip on the info icon. |
| `typeWhen` | No | Rules that change the type. The first rule with all its conditions met decides. |
| `showWhen` | No | Offers the output only while a parameter has a certain value. |
| `secret` | No | Ticks the 'Secret' checkbox of the output from the start. |

The outputs show in the section 'Output Variables' of the window. The user types the name of a variable, or presses `Ctrl+Space` for suggestions. The types must fit: an integer output binds only to an integer variable.

**A type that changes.** A result can be a map in one mode and plain text in another. Declare one output with type rules for it, not two outputs. When no rule fits, the output has its declared type. The suggestions then show only the variables that fit the type of the moment.

**Outputs that the user adds.** A plugin can let the user name more outputs, as the variable exports of Shell Script do:

- The output takes the type of the variable that it is bound to.
- When that variable does not exist yet, the user picks the type, which is String by default. WAVE creates the variable when the user saves the window. It holds null until the Block runs.
- The 'Secret' checkbox masks the value, as for every output.
- The name cannot be the name of a fixed output of the plugin, and cannot be in the list twice.
- When the run does not produce the output, the Block does not fail. The variable keeps its value, and a DEBUG line in the log says so.

::: design
Output parameters appear in the Output Variables section of the config modal. Each output shows a combobox where users type a variable name or press Ctrl+Space for autocomplete suggestions. Type compatibility is enforced via `OUTPUT_TYPE_COMPAT` - for example, an `integer` output can only bind to an `integer` variable.

Output parameters use the `ControlOutput` interface:

```
ControlOutput {
  name: string        // Output field name (matches backend return key)
  label?: string      // Human-readable display label
  type: string        // Variable type (string, integer, float, boolean, map, array)
  description?: string // Tooltip text for info badge
  typeWhen?: object[]  // Type rules: the first rule whose every condition matches wins
}
```

An output can also have the type `table`, and two more properties: `showWhen` offers the output only while a parameter has a certain value, and `secret` ticks its Secret checkbox from the start.

An output whose shape depends on how the block is configured declares type rules instead of a second output. The declared `type` is the answer when no rule matches, and each rule pairs a set of input conditions with the type the output takes while they all hold - so a result that is a parsed map in one mode and raw text in another stays one output, and the binding combobox filters variables against the type the current configuration produces.

Some outputs are not fixed by the plugin: the author declares them per block, by name. Shell Script's variable exports are the reference - each name the author adds becomes an output of that block. Such an output is bound like any other output through the same combobox, takes its type from the variable it is bound to rather than from the schema (when the binding names a variable that does not exist yet, the author picks the type, String by default, and the variable is created with that type when the sheet is saved, holding null until the block runs), and can be marked secret with the Secret checkbox on its row, like every output, so its value is masked. An author-declared name may not reuse the name of one of the plugin's fixed outputs and may not be listed more than once. A declared output the run never produces is not a failure: the variable it is bound to keeps the value it had, and a DEBUG line records it.
:::

## Changelog and documentation

::: basics
Write what is new in each version, what the plugin does and what each setting is for. Your users read this in the window of the Block.

::: details
Each version of a plugin has three texts:

| Text | Where it shows | What to write |
|---|---|---|
| Changelog | When the user clicks 'Changelog' in the window of the Block | One short line for each feature |
| Details | When the user clicks 'Details' in the window of the Block | Markdown with four parts: use cases, behavior, parameters and outputs |
| Descriptions of the parameters | In the tooltips of the info icons | What to enter, with an example |

In the details, name each parameter with its type and its default, and each output with a description.

Be exact, as these examples show:

| Text | Good | Bad |
|---|---|---|
| Changelog | `Retry with exponential backoff (Retry Count, Retry Delay, Backoff Factor)` | `Added retry support` |
| Description | `Full URL including scheme (e.g. https://api.example.com/v1/users)` | `Request URL` |

::: design
Each plugin version includes three documentation elements:

**Changelog** - An array of concise strings, one per feature. Shown in the changelog dialog when users click Changelog in the footer of the Block's window. Be specific and action-oriented:
- Good: "Retry with exponential backoff (Retry Count, Retry Delay, Backoff Factor)"
- Bad: "Added retry support"

**Details** - A markdown string shown in the details dialog. Structure with these sections:
- Use Cases: Bullet list of what the plugin is for
- Behavior: How the plugin works at runtime
- Parameters: Every parameter with name, type, and default
- Outputs: Every output with name and description

**Parameter Descriptions** - Shown in info badge tooltips. Be specific and include examples:
- Good: "Full URL including scheme (e.g. https://api.example.com/v1/users)"
- Bad: "Request URL"
:::

## Protect secrets

::: basics
Say which settings and outputs hold a secret, such as a password. WAVE then hides these values for you.

::: details
Your plugin only declares its secrets. WAVE masks them, encrypts them where it stores them, and lets a user reveal them. You can declare three things:

| What you declare | What WAVE does |
|---|---|
| A parameter that holds a password, a private key, a token or a passphrase | Encrypts a typed value, masks it in the window and shows how it is protected. An export follows the choice that the user makes for secrets. |
| Entries of a map output that hold credentials, such as sensitive HTTP headers | Masks only these entries and shows the rest of the map. The setting 'Mask specific fields' of the Block lists them. |
| An output that is a credential | Masks the output, and protects the variable that it is bound to. |

List only the entries that the protocol or the API defines as credentials. Never guess from a name or from the form of a value.

The user has no switch to make a parameter secret. You declare it, and the user gives a protected value or a secret variable.

**Logs.** Do not log the inputs or outputs of your plugin. WAVE writes one line with the masked inputs before the plugin runs, and one with the masked outputs after it. A line of your own can show a secret. Log only what helps to find a problem, such as the progress of a connection or a retry.

**Secrets that appear in a run.** Your plugin can get a credential while it runs, such as a token from a login or a cookie from a server. Register it with the secrets of the run at once, and WAVE protects it too.

[Masking and reveal](../../guide/07-secrets/01-masking-and-reveal.md) tells what the user sees.

::: design
Secret protection is provided by the execution engine, not by each plugin. A plugin contributes declarations; the engine does the masking, sealing, registration, and reveal controls. This keeps every plugin - and every future plugin - correct by construction.

**A plugin declares, it does not mask.** Three declarations cover every case:

- **Credential input fields.** Mark an input parameter the plugin knows carries a credential (a password, private key, token, passphrase) as secret in its schema. The engine then seals a literal typed into that field at rest, masks it write-only in the form, shows the protection-status indicator, and honors the per-export secret choice - with no plugin code. An input still has no user-facing secret toggle; the plugin declares the field, and the user chooses the carrier (a protected literal or a secret variable reference).
- **Credential-bearing sub-fields.** When the plugin emits a map whose entries include known credentials (an HTTP client's sensitive headers), declare that field catalog. The engine masks those entries individually inside the otherwise-viewable container and drives the per-block "Mask specific fields" control from the catalog. The catalog is exact protocol or API knowledge - never inference from names, shapes, or entropy.
- **Secret outputs.** Mark an output the plugin inherently produces as a credential as secret in its output schema. The engine masks it and protects the variable it binds to.

**A plugin does not log its own inputs or outputs.** The engine emits one masked inputs line before execution and one masked outputs line after, identically for every plugin. A plugin printing its own parameter or output values would bypass the declarations and leak - output values only exist after execution, while a plugin logs during it. Reserve plugin logging for genuine diagnostics (connection progress, retries, transport configuration). A plugin that acquires a credential mid-execution (a token from a login, a server-issued cookie) registers it with the run's secret registry the moment it is acquired, which also protects credentials no declaration covers yet.

The result: a plugin gets runtime masking, encryption at rest, the reveal controls, and the leak-canary coverage by declaring its credentials - and inherits every future refinement of the masking model without changing.
:::

## Test the plugin

::: basics
Write tests for the settings, for the code on the server and for the Block on the canvas.

::: details
| Tests | What they check |
|---|---|
| Settings and outputs | The registration, the order of the fields, types, defaults, groups and outputs. Also when a field shows or is required, the entry in the palette, and both lists of icons. |
| List of plugins | The number of plugins, in total and in each category, the order of the categories, and which plugins can run on a remote host. |
| Secret fields | The web app and the server list the same secret fields. |
| Server | The description of the plugin, the checks of its parameters, its run and its errors. |
| Browser | Dragging the Block to the canvas, its window, changes to parameters, and the binding of outputs. |

::: design
Every new plugin needs tests in these files:

**Frontend Unit Tests:**

| Test File | What to Verify |
|-----------|---------------|
| `frontend/tests/features/workbench/lib/node-parameters/plugins/<plugin-id>.test.ts` | Registration in the parameter maps, exact field order, types, defaults, conditional visibility/requiredness, groups, outputs, palette entry, and BOTH icon registries |
| `frontend/tests/features/workbench/lib/plugin-definitions.test.ts` | Total and per-category counts, category order, remotable list |
| `frontend/tests/features/workbench/lib/node-parameters/secret-mask-fields.test.ts` | Declared credential sub-field catalogs stay in parity with the backend |

**Backend Tests:**

| Test File | What to Verify |
|-----------|---------------|
| `backend/tests/plugins/my_plugin/test_my_plugin.py` | Metadata declaration, parameter validation, execution, error handling |

**E2E / Playwright Visual Tests:**

| Test File | What to Verify |
|-----------|---------------|
| `tests/e2e/visual/<area>/v-plugin-*.spec.ts` | Drag to canvas, config modal interaction, parameter editing, output bindings |
:::

## Rules to keep

::: basics
Use the same names and the same units in the web app and on the server. Describe every setting, and test everything.

::: details
1. **Same names**: Use exactly the same parameter names in the web app and on the server. With two different names, Save refuses the setting, and a run ignores it.
2. **Same units**: WAVE converts nothing. When the window shows seconds, the server must expect seconds.
3. **Release date**: Use the date of the release. The user sees it in the changelog.
4. **Descriptions**: Give every parameter a description. Without one, it has no info icon.
5. **Tests**: Cover every parameter, every output and every path of the code.
6. **No user interface of your own**: The description of the parameters covers all types, so you need no component for one plugin.

::: design
Lessons learned from the HTTP implementation:

1. **Parameter names must match backend exactly** - The frontend stores parameter values by name. If the frontend uses `retryCount` but the backend expects `retry_count`, Save refuses the setting, and a run ignores it.

2. **No unit conversion** - Values pass through as-is. If timeout is in seconds in the config modal, the backend must also expect seconds. Do not convert between units.

3. **Release dates must use the current year (2026)** - Outdated dates break time-based filters and cause confusing test failures.

4. **All parameters need non-empty descriptions** - Info badges render empty tooltips if descriptions are missing. Be specific and include examples.

5. **100% test coverage required** - Every parameter, output, and code path must be covered by tests. No exceptions.

6. **No plugin-specific UI components** - The schema-driven architecture handles all parameter types. If you think you need a custom component, the parameter schema likely supports your use case already.
:::

::: design
## The files of the HTTP plugin

The HTTP plugin (id: `http-client`) touches these files across the codebase:

**Frontend Definitions:**
- `frontend/src/features/workbench/lib/plugin-definitions.ts` - Plugin registry entry
- `frontend/src/features/workbench/lib/node-parameters/plugins/http-client.ts` - Input parameters + outputs + groups + secret mask fields
- `frontend/src/features/workbench/docs/plugins/http-client.md` - Version history with changelog and details
- `frontend/src/features/workbench/lib/icon-registry.ts` - Globe icon mapping

**Frontend Components:**
- `frontend/src/features/workbench/common/canvas/workflow-node/icon-registry.ts` - Canvas icon registry entries (two maps)

**Backend:**
- `backend/wavecore/plugins/http_client.py` - Plugin implementation
- `backend/wavecore/plugins/__init__.py` - Plugin registration

**Frontend Unit Tests:**
- `frontend/tests/features/workbench/lib/plugin-definitions.test.ts`
- `frontend/tests/features/workbench/lib/node-parameters/plugins/http-schema.test.ts`
- `frontend/tests/features/workbench/lib/control-metadata.test.ts`
- `frontend/tests/features/workbench/lib/icon-registry.test.ts`
- `frontend/tests/features/workbench/common/canvas/workflow-node.test.tsx`
- `frontend/tests/features/workbench/common/canvas/workflow-node-actions.test.tsx`
- `frontend/tests/features/workbench/common/canvas/workflow-node-disabled-skip.test.tsx`
- `frontend/tests/features/workbench/common/canvas/workflow-node-selection.test.tsx`

**Backend Tests:**
- `backend/tests/plugins/http/test_http_plugin.py`

**E2E / Playwright Tests:**
- `tests/e2e/visual/http/v-plugin-http-01.spec.ts`
- `tests/e2e/visual/http/v-plugin-http-01-profiles.spec.ts`
- `tests/e2e/functional/http/http-profile-binding/v-plugin-http-02.spec.ts`
- `tests/e2e/visual/http/v-plugin-http-03.spec.ts`
- `tests/e2e/visual/http/v-plugin-http-03-editors.spec.ts`
- `tests/e2e/visual/http/v-plugin-http-03-validation.spec.ts`
:::
