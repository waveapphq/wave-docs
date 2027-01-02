# Secrets

::: basics
A secret is a value that nobody should read, such as a password, an API key or a token. A run uses the real value, but the Console, the logs and the reports show `********` in its place. A field that holds a stored secret shows dots.

::: details
A secret is a value that WAVE protects, such as a password, an API key or a token. WAVE does two things with it:

- It masks the value: the Console, the logs, the reports and the lists of variables show `********`. A field that holds a stored secret shows dots.
- It encrypts the value: WAVE never stores a secret as plain text.

A run always uses the real value. Masking changes only what you see.

[Masking and reveal](01-masking-and-reveal.md) tells how to show a secret when you need to see it. [The secret key](02-secret-key.md) tells how WAVE encrypts stored secrets, and what an export does with them.

::: design
**REQ-3.1.3.5** Secret variable masking in logs

The secret masking system protects sensitive information by replacing secret values with a masked representation in every observable output of a run, preventing credentials, API keys, tokens, and other confidential data from being exposed through logs, console streams, reports, execution artifacts, WebSocket messages, or debugger views, while execution itself always computes on real values.
:::

## What counts as a secret

::: basics
You mark a variable as secret, or a Block knows that one of its fields holds a credential. WAVE never guesses from a name or from what a value looks like.

::: details
A value is a secret only when a person or a Block says so. A variable with the name `password` is not a secret until you mark it.

| What can be secret | Who says so |
|---|---|
| A variable of any level: system, Regression, Suite or Test | You, when you mark the variable. |
| A parameter of a [connection profile](../12-connection-profiles.md#secret-values) | The type of the profile. In a profile of the type `custom`, you mark the parameter. |
| A credential field of a Block, such as the password of an SSH session | The Block. |
| An output of a Block | The Block, for an output that always holds a credential. You can mark other outputs. |
| An [input or an output of a Function](../08-functions/01-inputs-and-outputs.md) | The author of the Function. |
| A value that a Block gets while it runs, such as a login token or a session cookie | The Block, as soon as it has the value. |

A field that is not a credential field has no secret mark of its own. When such a field needs a credential, use a secret variable in it. A field that a Block declares secret starts empty, with no default value.

**Secret input of a Function.** Inside the Function, WAVE masks whatever the Function Block passes in. It encrypts a value that you type in the Function Block. A plain variable that you pass in stays plain in your Test. A secret input has no default.

**Secret output of a Function.** The 'Secret' box of that output is already ticked in the Function Block, and you can clear it. A secret output can have a default, which WAVE encrypts and masks.

::: design
**REQ-3.1.3.5**

**Secret Designation Model**: A secret is anything the user or a plugin explicitly declares secret. There is no guessing: variable names, field names, and value shapes are never used to infer secrecy. Secrecy is a property of a variable or of a declared field: a plugin's input field is secret only when the plugin declares it a credential field (REQ-3.1.3.18), and a Function input is secret when its author marks it secret, so it acts as a block's secret field (REQ-3.1.2.9, SECUI-10). Any other input that needs a credential references a secret variable rather than holding a secret of its own. Designation happens through three explicit paths:

1. **Explicit variable flag**: Users mark a variable as secret when they author it. Secrecy is a property of the variable, like its type and its kind, and is set on every surface that authors a variable: the Variable Manager's variable window, in Add and in Edit (in Edit, turning it on for a saved plain variable asks to confirm and seals the value; turning it off for a saved secret asks to confirm and clears it, VMGR-109), the variable setter rows, an output binding, the suite, regression, and system variable editors, and profile parameters. The flag is independent of the variable's data type and scope; any variable at any hierarchy level (system, regression, suite, test) can be secret whether it holds a string, number, array, map, or table. A boolean can be secret only in the Variable Manager's variable window and as an output binding; the Secret box of every other surface is unavailable for it. A secret variable's literal is masked on read, sealed at rest, and replaced write-only: an authoring surface never shows the stored value, and editing opens an empty field. For an array or map the elements' declared types (REQ-3.1.3.19) are masked with the value, so a read names no key and counts no element.

2. **Plugin output declaration**: Plugin output definitions carry a secret designation for outputs that inherently produce credentials. When such an output is bound to a variable, that variable becomes secret for the run and its value is protected, without requiring the user to remember to flag it. A binding may also be marked secret by the user, making the bound variable secret even when the output itself is not declared secret.

3. **Plugin-internal registration**: A plugin that acquires a sensitive value in the middle of its execution (a token returned by a login call, a credential read from a platform secret store, a session cookie issued in a response) registers that value with the run's secret registry the moment it is acquired, before the value is used or logged. Plugins also register credential values that are embedded inside otherwise non-sensitive outputs (such as cookie headers within a response header map), so the containing output remains viewable while the credential bytes themselves are protected.
:::

## Make a variable secret

::: basics
Tick 'Mark as secret' in the window of the variable. In a table of variables, tick the box in the column 'Secret'. After you save, WAVE masks the value and keeps it encrypted.

::: details
In the window of a variable in the [Variable Manager](../06-variables/01-variable-manager.md), tick 'Mark as secret'. In these places, tick the box in the column 'Secret':

- the rows of a [Variable Setter](../../blocks/02-controls/11-variable-setter.md)
- the outputs table of a Block
- the variables of a Suite or a Regression, and the system variables

In a [connection profile](../12-connection-profiles.md#secret-values) of the type `custom`, a parameter has the same box, in the column with the lock.

You can do this for a new variable or for a saved one. For a saved plain variable in the Variable Manager, WAVE asks you to confirm when you save the window. It encrypts the value when you save the Test.

**Types.** A String, an Integer, a Float, an Array, a Map or a Table can be secret in all these places. For a Boolean, the box works only in the window of a variable and in the outputs table.

**When a Block makes a variable secret.** A ticked 'Secret' box in the outputs table or in a Variable Setter also makes the variable of that row secret. When you save such a Block and the variable exists as a plain one, WAVE asks first:

- The question is 'Make this variable secret?', or 'Make 3 variables secret?' for several. It names every variable that changes.
- 'Make secret and save' saves the Block. The variables stay secret from then on.
- 'Cancel' takes you back to the Block, and nothing is saved.

WAVE does not ask about a new variable that you type into a ticked row. It creates the variable as a secret.

::: design
**REQ-4.5.20** Warning before a Save makes a variable secret

A variable becomes secret on purpose, never as a side effect nobody saw. When saving a block would turn an existing plain variable into a secret - a ticked Secret box in its outputs table, including the row a secret Function output seeds (REQ-3.1.2.9), or a ticked Secret box on a Variable Setter row - WAVE first asks the person to confirm, naming every variable the save would change, one or many, in a scrolling list with no cap. Canceling returns to the block with nothing saved; confirming saves the block and makes each named variable secret, which it then stays (SECUI-4, SECUI-12). A new variable typed into a ticked Secret row is created secret with no question, because no plain value is being changed.

The window of a variable asks when the person saves the window, not at the tick. The value is encrypted when the Test is saved.
:::

## Change or remove a secret

::: basics
A field with a stored secret shows dots and a pencil icon. Click the field to replace the value: it becomes empty, and you type the new one. When you make a secret variable plain again, WAVE deletes its value.

::: details
**Replace the value.** A stored secret shows as dots, not as its value. Click the field with the dots and the pencil icon, and confirm. The field is then empty, and you type the new value.

**Make the variable plain again.** Clear the tick where you set it: in the window of the variable, in the variables of a Suite or a Regression, in the system variables or in the connection profile. WAVE asks you to confirm and deletes the value, so nobody gets to see it. Then enter the value again as plain text.

**Save something else.** A stored secret stays as it is when you change other things and save. This holds for Tests, Suites, Regressions, Functions, connection profiles and system variables.

**When WAVE refuses to save a Test.** WAVE never stores the mask as a value. When it holds no real value for a masked secret, it refuses to save. The message names the variable, the field or the row, so you can enter the value again.

**A secret that you did not save yet.** Other tabs that watch your work show the secret in the same way as a saved one. WAVE keeps the real value in memory for the tab that holds the session and goes on with the draft. When you [take over](../13-ai-assistants/03-work-in-the-same-test.md#take-over) the draft of a person or an AI assistant, you do not type its secrets again. A save and a run use the real values.

::: design
**REQ-3.1.3.5**

**Raw Values Inside the Engine**: The execution core always operates on real values. Variable resolution, expression evaluation, parameter resolution, assertions, and plugin execution receive unmasked data; a secret system variable resolves to its actual value when injected into a run, never to the mask placeholder. Masking is strictly a property of emission, applied to outbound copies. Masked representations never round-trip back into stored values or into execution state. The mask placeholder carries no authority to overwrite: when a definition is saved and a secret value arrives as the placeholder (the only thing an authoring surface ever holds for a stored secret), the stored secret is preserved unchanged rather than replaced, so editing anything else in the same definition can never destroy a saved secret. This guard applies at every save boundary that persists secret variables (tests, suites, regressions, system variables, functions, and profiles) and at the node-configuration boundary where a variable setter persists a secret literal. A test's save never stores the placeholder as a secret value, whichever way the test is saved, and the rule is the same for a secret variable, a declared credential field such as a password, and a secret Variable Setter row: a secret that arrives as the placeholder takes the real value the server kept for the unsaved draft, one a person typed or an assistant streamed, when the tab that holds the session continues that draft and saves it (REQ-5.2.7.17), and otherwise the value the test has stored; with neither, as for a secret the save would add, the save is refused and names the variable, field or row, so its value is entered again. A run of an unsaved draft is filled from the kept values in the same way, so it computes on the real value and never on the placeholder.

**Unsaved Secrets in the Live Session**: A secret typed in the Workbench and not yet saved reaches another tab in clear only while a reveal control is on for its kind of secret. The stream that mirrors the session carries every secret in the form a read of the saved test gives the browser, the placeholder or a sealed value, and the server keeps the real values in memory for whoever continues the draft (REQ-5.2.7.15, REQ-5.2.7.17).

> `secret-input.tsx`

Password/secret field with a pencil that replaces the value, a lock indicator and no visibility toggle. Used for sensitive profile configuration fields.

| Element | Component | Behavior |
|---------|-----------|----------|
| Container | `div` | Input wrapper |
| Lock icon | `Lock` (lucide) | Left side indicator |
| Pencil | `button` | Asks to confirm, then clears the value and opens an empty field |
| Masked | text | Always shows `••••••••` |

| Prop | Type | Purpose |
|------|------|---------|
| value | `string` | Input value |
| onChange | `(value: string) => void` | Change callback |
| disabled | `boolean` | Disable input |
| error | `string` | Error message |
| placeholder | `string` | Input placeholder |
:::

## Where WAVE hides secrets

::: basics
WAVE hides secrets in the Console, in the values of variables, and in the logs, reports and failure summaries that WAVE makes. The mask gives no hint, not even the length of the value.

::: details
WAVE masks a secret in all these places:

- the [Console](../09-run-and-debug/07-console.md), the stored logs and the terminal of WAVE
- the reports, failure summaries and error messages that WAVE makes
- the variable values that WAVE stores with a run
- the live values of variables, also while you debug a Test

The mask in a run is always `********`. It shows no first letters and no length.

**In a text**, WAVE replaces only the secret part. The rest of a log line stays readable.

**A secret array, map or table** shows as one `********`, with no keys and no number of items. An exact copy of it in a plain variable is masked in the same way.

**Input and output lines.** At the level DEBUG, the log gets one line with the settings of a Block before it runs. A second line after it holds the outputs. Both lines mask the secrets, and WAVE cuts long values.

The rules are the same in a normal run, at a breakpoint and in a run step by step.

::: design
**REQ-4.5.3** Secret masking in logs

Secret masking is a run-wide guarantee: values designated secret cannot appear in cleartext in any engine-produced output. Designation is always explicit (a variable flag, a plugin parameter or output declaration, a user marking on a plugin output, or a plugin registering an acquired credential); the system never infers secrecy from names or value shapes. Every observability channel is covered - execution logs, console streams, terminal output, HTML/JSON reports, execution artifacts and snapshots, failure summaries, WebSocket messages, and debugger views - through value scrubbing of outbound text plus structural masking of variable-shaped payloads, all rendering one canonical placeholder that reveals nothing of the protected value.

The engine itself always computes on real values; masking applies only to outbound copies, and masked representations never round-trip into stored values or execution state. Secret values are masked by default. Settings > General holds one reveal flag per surface (run output, test variables, shared variables and credential input fields), and the MCP reveal tool works only when its surface's flag is on and consent is given. The other two deliberate exposure paths are byte-transforming a value (a conscious user act) and the per-block unmask option declared in the test definition, whose exposure is therefore reviewable and versioned. Content a workflow deliberately writes as its function (user-instructed file output) is the user's product and is not rewritten; the masking guarantee governs what the engine says about a run, not what the run is instructed to produce. The full masking model is specified in the variable system design ([How masking works](#how-masking-works)).

**REQ-3.1.3.5**

**Mask Representation**: One canonical placeholder, eight asterisks, is used across every channel and surface; the masked field of a stored secret draws it as eight dots. The representation never reveals any fragment of the protected value: no leading characters, no partial hints, no length correlation in text, no keys, and no structural outline - a secret displays as the placeholder and nothing else. Non-content metadata (string length, collection size, designation source) remains available to inspection surfaces so users can diagnose credential problems (truncation, wrong encoding, empty values) without value or key exposure.

**Comprehensive Output Channel Coverage**: Masking intercepts every engine-produced observability path: execution log entries at their single construction point (which feeds the live console stream, the persisted run log, per-test log artifacts, report log and error sections, and failure summaries), the parallel terminal log sink, WebSocket variable-change pushes and watch updates, breakpoint and completion error texts, step-debugger variable views, execution variable snapshots persisted for later display, and report generation. Because log text is scrubbed at its construction point, everything derived from stored logs inherits masked content. A value that is laid out for display is masked before its width is measured, so no alignment can disclose a protected value's length. The bound on a log message is applied after the last masking step, so a bound can never sever a value out of a masker's reach.

**Uniform Plugin I/O Logging**: The engine, not each plugin, records what goes into and comes out of every plugin execution. At debug verbosity the execution harness emits one masked inputs line immediately before a plugin runs (the fully rendered parameter values) and one masked outputs line immediately after (the values available for binding) - identical in shape for every plugin, with no per-plugin masking code. Masking in these lines is declaration-driven: parameters declared secret, and outputs that are declared secret by the plugin or marked secret on the block, render only the placeholder. Inside map-shaped values, the entries named by the plugin's declared credential-field catalog are masked individually while the rest of the map stays readable - the catalog is exact protocol or API knowledge the plugin declares (authorization, cookies, API-key headers for an HTTP client), never inference from user data (REQ-3.1.3.16). The block's per-field reveal choices and its run-output masking control apply to these lines exactly as to every other emission. Long values are truncated for readability; truncation is a display bound, not a masking mechanism. Plugins do not print their own inputs or outputs: output values exist only after execution while a plugin logs during it, so plugin-side dumping would structurally bypass the declarations. Plugin logging is reserved for genuine diagnostics (connection progress, retries, transport configuration), and a plugin still registers credentials it acquires mid-execution the moment it acquires them, which also protects credentials no declaration covers yet, such as server-issued cookies in a response.

**Masking Consistency Across Execution Modes**: Masking behaves identically in normal runs, breakpoint debugging, and step execution. Debugger variable panels, paused-state inspection, and re-executed block output all present secret values masked, so interactive debugging cannot become an extraction channel. The only paths to a visible secret value are the deliberate ones: transforming the value into different bytes, declaring the unmask option on a node, or turning on a system-wide reveal control (REQ-3.1.3.17).
:::

## What WAVE does not hide

::: basics
When a Test turns a secret into another value, for example by encoding it, WAVE shows the new value. A file that a Block writes for you holds the real secret, also among the artifacts of a run. Check such a file before you share it.

::: details
| What | What you see |
|---|---|
| An exact copy of a secret in another variable | The copy is masked too, but the other variable is not a secret. |
| A new value made from a secret, such as an encoded one or a part of it | The new value in plain text. To hide it, mark its variable as secret. |
| One value with fewer than six characters from a secret array, map or table | The value in plain text inside log lines and other texts. The views of variables mask it. |
| A secret that is `true` or `false` | The value in plain text inside log lines and other texts. |
| A file that a Block writes because you told it to, such as a config file with a password | The real value in the file, also when you open or download it from the [artifacts](../11-results/03-artifacts.md) of a run. |

::: design
**REQ-3.1.3.5**

Designation never propagates through transformation. Copying a secret into another variable does not make that variable secret, and deriving a new value from a secret (encoding, slicing, concatenating into different bytes) produces an unprotected value. Byte-identical copies are still caught by value-based masking wherever they appear; deliberately transformed values are the user's explicit choice to expose.

**Scrub Floor for Very Short Values**: A secret that is itself a single value is scrubbed at any length. Single values inside a secret list, map or table whose textual form is shorter than a small floor (six characters) are excluded from text scrubbing, because replacing ubiquitous short strings (single digits, tiny numerals inside unrelated content) would corrupt the readability of every log line. Such values are still fully masked by structural masking in variable displays. Boolean values are never text-scrubbed; a boolean's two possible values carry no secrecy, and scrubbing them would only damage output.

**Masking Boundary - Observability vs. Deliberate Output**: Masking governs what the engine emits about a run. It does not govern content a workflow deliberately produces as its function: when a plugin writes file content on the user's explicit instruction (for example a configuration file that must contain a real password for the system under test), that content is the user's intentional product and is written as instructed. The distinction is intent: engine-originated descriptions of execution are always masked; user-instructed payload output is not.
:::

## Show a secret on purpose

::: basics
Sometimes you must see the real value, for example when a login fails. You can show the secrets of one Block, or change the settings for all of WAVE.

::: details
WAVE masks secrets until you choose to show them. [Masking and reveal](01-masking-and-reveal.md) explains each choice:

- For one Block, or for one credential field of it, open the 'Secrets' part of the Block's window.
- For all of WAVE, use the switches on the page 'Secret Masking' of Settings > General.

The choice for a Block is part of the Test, so it shows in its versions and exports. An amber sign on the Block and warnings in the run remind you.

When a Block prints a [table](../06-variables/06-tables.md#tables-in-the-log-and-in-reports) as text, the secrets in its cells stay masked, except in a field that you cleared in 'Mask specific fields'.

An [AI assistant](../13-ai-assistants/01-what-an-assistant-can-do.md#read-a-secret) can get a real value only while the switch for that kind of secret is on. It must ask you before it asks WAVE for one secret. While the switch is on, the lists that it reads show real values without a question.

::: design
**REQ-3.1.3.5**

**Per-Block Run-Output Masking Control**: Because WAVE is a testing framework, a user diagnosing a security system may legitimately need to see real values in a specific block's run output. Every plugin instance carries a run-output masking control - a three-way choice declared in the block's configuration: follow the system default, always reveal, or always mask. Follow-the-system-default inherits the system-wide run-output reveal setting (REQ-3.1.3.17); always-reveal and always-mask override that setting in either direction for this one block. Revealing bypasses value scrubbing and plugin protocol masking for the block's log lines and report entries, and the exposure applies wherever those lines flow (console, stored logs, reports, failure summaries); there is no pretense of a live-only reveal once the value has left the engine. Because every block defaults to inheritance, changing the system setting moves all inheriting blocks at once while per-block overrides stay the exceptions - a global reveal can still keep a chosen block masked, and a global mask can still reveal a chosen block, without touching any other node. The choice is part of the test definition, so the exposure is visible in review, versioning, and export. A block whose effective state is revealing is flagged on the canvas by an amber warning in the node's status area - occupying the same slot as, and superseded by, the red misconfiguration indicator - and a run that contains revealing blocks warns at run start, naming them, and again immediately before each such block executes. All other blocks' output in the same run remains masked according to their own effective state. A rendered table shows its at-rest form, so a block's own declared reveal shows that block's cells while a temporary system-wide reveal does not.

While a reveal switch is on, the lists that an assistant reads from that part of WAVE hold the real values, with no consent asked.
:::

::: design
## How masking works

**REQ-3.1.3.5**

**Per-Run Secret Registry**: Each run session maintains a registry of secret designations and secret values. The registry fills when secret-flagged variables load or lazily realize, when a secret-flagged variable is written during the run, when values resolve into secret-declared parameters, when secret-declared or user-marked outputs are produced, and when plugins register acquired values. The registry lives and dies with the run session; it is engine-internal state and is never itself serialized to any output.

**Two Masking Mechanisms**: Masking applies at the point where data leaves the engine for user-observable surfaces, through two complementary mechanisms. Value scrubbing replaces every occurrence of every registered secret value inside outbound text with the mask placeholder, regardless of how the value got there: a token interpolated into a composed header map, embedded mid-string in a log message, or echoed inside an error is scrubbed by exact byte match, while surrounding non-secret content stays readable. Container secrets register both their scalar leaves and the string forms of the container itself (and of every nested container), including the form WAVE prints it in, so printing a whole secret list, map or table as text renders one single placeholder rather than exposing its keys or items. Structural masking applies to variable-shaped payloads (variable displays, watch pushes, execution snapshots, report variable tables): variables flagged secret are fully opaque - the entire value collapses to the bare placeholder with no keys, no shape, and no element counts; unflagged entries whose value byte-matches a registered secret are masked as well. An unflagged list, map or table that is a byte-identical copy of a secret one, or of a container nested in one, collapses to the same bare placeholder as a whole, so its keys, column names and items stay hidden even when each is shorter than the scrub floor. Such a copy is masked, not secret: it carries no secret designation, and every surface shows it as the placeholder, never as a value of the wrong type. Any other list, map or table keeps its shape, and a table keeps its columns and rows while its names and cells are scrubbed. A value is a copy when its print form or its fill form matches that of a secret list, map or table, so a map copied with its number keys as text, or a table copied as its rows, still collapses. For recognizing copies the registry keeps only a fixed-size digest of each secret list, map or table and of each one nested in it, with its shape, never a second copy of its text, and the digests of a Function call's secret output leave with the call. A list's shape is its size and a fixed-size digest of how its first item starts, and a map's is its size and a fixed-size digest of its keys, so a short list or a map of a common size is digested only when it also starts like, or has the keys of, a secret one. Masking finds copies in one pass over a value: each list's, map's and table's digest is built from its items' digests on the way back up and compared with the registered ones, so no part of a value is encoded twice however deep it sits, and a value whose shape matches no secret container, inside none that could, is never digested. The comparison runs only when the run holds a secret list, map or table, so it adds no cost to a run whose secrets are all single values, and only within a fixed depth of a value; past that depth every text and single value is still scrubbed, however deep it sits. A secret nested deeper than that depth registers every leaf, at any depth, and no nesting depth exhausts registration or masking.

**Masking Performance**: The registry maintains the set of scrubbable value forms ordered for correct longest-first replacement, so scrubbing is a bounded number of plain substring replacements per outbound text, with no pattern compilation and no scanning of variables per output operation. Structural masking is applied only to variable-shaped payloads at their serialization points. Parallel branches share the run's registry; registration and lookup are simple set operations that do not contend.

## Design decisions

| ID | Decision |
|----|----------|
| SECUI-1 | Secret is a property of a variable, like its type and its kind (literal / expression / template). All three are chosen in the variable's window and stay editable there, in Add and in Edit, whichever value the window edits (VMGR-108). In Edit, turning Mark as secret on for a saved plain variable asks to confirm and seals the value; turning it off for a saved secret asks to confirm and clears the value, so the secret is never shown (VMGR-109). The watcher carries no secret toggle, and a secret variable's value stays write-only: it is replaced, never shown |
| SECUI-2 | Every variable-authoring surface carries a Secret control mirroring the Profile form: the Variable Manager variable window (checkbox), Variable Setter rows (column), plugin output bindings (column), suite and regression variable grids (column), and system variables. A secret row renders its value masked (bullet placeholder) and write-only - the stored value is never shown; editing opens an empty field and replaces - and the literal is sealed at rest |
| SECUI-3 | Variable Setter Secret column: a setter row authors a variable (name + type + value), so its Secret checkbox defines that variable secret and its literal value is sealed in the block configuration at rest (the same envelope as a secret variable or profile credential), masked on read, and unsealed only at run |
| SECUI-4 | Output Variables Secret column: binding a plugin output to a variable can mark that variable secret so its runtime value is masked. There is no literal to seal (the value is produced at run). A plugin output already declared secret pre-checks the column; the user can also check it for an otherwise non-secret output |
| SECUI-5 | Suite and regression variable grids use the write-only masked value treatment, never a password input that holds the value in the field, and carry the un-secure confirm-and-clear step, in line with the Profile form and Variable Manager |
| SECUI-6 | On the grid and profile surfaces where the Secret column is toggleable, un-securing a variable prompts a confirm-and-clear: the sealed value is dropped and must be re-entered in plain text. Securing an existing plaintext variable seals its current value going forward |
| SECUI-7 | A masked value never round-trips: saving a definition whose secret value is the placeholder preserves the existing sealed value instead of overwriting it. This save-path guard complements the run-path guard so an unrelated save can never destroy a stored secret. A test's save takes the value the server kept for the unsaved draft, one a person typed or an assistant streamed, before the stored one, and never stores the placeholder, for a secret variable, a credential field or a secret Variable Setter row alike: with neither value, the save is refused and names the variable, field or row, so the value is entered again |
| SECUI-9 | A single shared masked value cell is the one secret-value affordance on every authoring surface (variable manager, suite / regression / system grids, variable setter rows, output bindings, profile parameters): it shows the bullet placeholder, never the stored value, and its pencil opens the canonical write-only replace gate. Un-securing uses the canonical destructive confirmation. No surface implements its own secret dialog or password-input masking |
| SECUI-10 | A Function input parameter marked secret acts as a block's secret field: whatever the Function Block passes in - a literal, a plain variable or a secret variable - is masked inside the Function, and a literal typed into the Function Block is sealed at rest like a credential field's literal (SECFLD-1). The variable passed in is never promoted: a plain variable stays plain in the flow the Block sits in. A secret input has no default (VMGR-103) |
| SECUI-11 | A Function output parameter marked secret seeds Secret ticked on its row of the Function Block's outputs table, and the author may untick it. A new variable typed into a ticked row is created secret; an existing plain variable is promoted on Save (SECUI-12) and stays secret, as SECUI-4. The output may carry a default, sealed at rest and masked in the UI, the logs, MCP reads and exports |
| SECUI-12 | Save warning: when a block Save would promote an existing plain variable to secret - a Secret row in the outputs table or in a Variable Setter - a confirmation in the warning look of the shared confirmation dialog, with a red confirm, lists every such variable first. One variable: title "Make this variable secret?", body "Saving makes the plain variable `<name>` a secret. Its value is masked from then on. Making it plain again clears its value."; several: title "Make N variables secret?", body "Saving makes these plain variables secrets. Their values are masked from then on. Making them plain again clears their values." above a bordered mono list of every name that scrolls, with no cap. Buttons "Cancel" (back to the block, unsaved) and "Make secret and save". A new variable typed into a Secret row is created secret with no warning. |
| SECUI-13 | No block secret setting declares a default: a field a block declares secret starts empty, unlike a plain setting whose default the block supplies (for example the Helm Install Version) |
:::
