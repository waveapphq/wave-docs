# Masking and reveal

::: basics
WAVE masks every secret. In the Console, logs, reports and lists you see `********`. A field that holds a stored secret shows dots. This page tells how to show a secret when you need it, and how WAVE protects a password that you type into a Block.

::: details
Masking is on everywhere until you turn it off. In the Console, logs, reports and lists, a secret shows as `********`. A field that holds a stored secret shows dots. [Secrets](index.md) tells what WAVE masks, and where. You can turn masking off for a part of WAVE, for one Block or for one field:

| What to show | Where you choose it |
|---|---|
| All secrets in one part of WAVE | [The settings of WAVE](#show-secrets-in-all-of-wave) |
| All secrets in the run output of one Block | ['Masking in run logs & reports' in the Block's window](#show-the-secrets-of-one-block) |
| One credential field in the run output of one Block | ['Mask specific fields' in the Block's window](#show-the-secrets-of-one-block) |

::: design
**REQ-3.1.3.17** System-wide secret reveal controls

Masking is on by default across every observable surface, and the deployment exposes a small set of system-wide reveal controls that govern where secrets may be shown, each off by default so that the secure state requires no configuration. The controls are scoped by where a secret can be seen rather than one blunt switch: one governs run output (logs, console, reports, execution history); one governs a test's variable values in the workbench, covering the Variable Manager panel and its watchers together; one governs the global, regression, and suite variable editors; and one governs plugin credential input fields (REQ-3.1.3.18). The two variable controls are cut by scope - a test's own variables versus the shared variables inherited from higher levels - so revealing what you are building need not reveal the shared library, and vice versa. Turning a control on reveals secrets in that surface across the whole deployment. The run-output control additionally serves as the default that every block's per-block run-output masking control inherits and may override (REQ-3.1.3.5), so a block's effective run-output state is the resolution of its own choice against this system default.
:::

## Show secrets in all of WAVE

::: basics
Open the page 'Secret Masking' in Settings > General. Its four switches show secrets, each in one part of WAVE. All four are off at first. A switch that is on shows the secrets to everybody who uses this WAVE.

::: details
The switches are on the page 'Secret Masking' of Settings > General. Each one is off by default:

| Switch | Where it shows secrets when it is on |
|---|---|
| 'Reveal secrets in run output' | The lines of a run in the [Console](../09-run-and-debug/07-console.md). A Block can make [its own choice](#show-the-secrets-of-one-block). |
| 'Reveal test variables' | The variables of a Test in the [Variable Manager](../06-variables/01-variable-manager.md) and in the [inspect windows](../06-variables/03-inspect-a-variable.md). Also the secret local variables of a [Function](../08-functions/index.md), and the secret defaults of its outputs. |
| 'Reveal global, regression, and suite variables' | The [system variables](../14-settings/index.md#system-variables), and the variables of Regressions and Suites. Also the stored secrets in the window of a [connection profile](../12-connection-profiles.md). |
| 'Unmask plugin credential input fields' | The stored value of a credential field in the window of a Block. |

A switch that is on shows the amber word 'Revealing'. It shows the secrets to everybody who uses this WAVE.

A change starts to work when you save the page. It then works in all places at once, and it stays after a restart of WAVE.

When WAVE does not answer while the app starts, a switch that is on starts to work when the connection is back. You need no reload.

The switches never unlock what WAVE stores, so stored secrets stay encrypted. An export does not follow the switches either. Each export has [its own choice for secrets](02-secret-key.md#secrets-in-an-export).

::: design
**REQ-3.1.3.17**

These controls govern runtime masking only. Export handling keeps its own independent per-export secret choice (keep encrypted, decrypt, or strip to the placeholder), and encryption at rest is unaffected - revealing a surface never decrypts stored data. When run-output masking is revealed system-wide, the run-start and per-block reveal warnings fall silent, because every block is already exposing its values and the warnings would only add noise.

The switch 'Reveal test variables' also shows the secret local variables of a Function and the secret defaults of its outputs.

The switch 'Reveal global, regression, and suite variables' also shows the stored secret values in the window of a connection profile.

The controls are this WAVE's own settings, kept in its config file (REQ-4.7.17), and change only when the admin saves the Secret Masking page of Settings > General (REQ-4.7.16); a saved change applies to every surface at once and survives a restart.

The app reads the controls when it starts. When that read fails, because WAVE does not answer, the app reads them again each time its connection to WAVE comes back, until a read succeeds, with one read in flight at a time; a reveal the admin turned on then applies without a page reload.
:::

## Show the secrets of one Block

::: basics
Open the Block and then its part 'Secrets'. Pick 'Always reveal' to see the real values of this Block in the Console during a run. Some Blocks, such as HTTP, also have a list. There you can show one field, such as a cookie, and keep the others hidden.

::: details
The 'Secrets' part is the last one under the input settings, and it is closed at first. Every plugin Block has it. Controls and Function Blocks do not.

**All secrets of the Block.** 'Masking in run logs & reports' has three choices:

| Choice | What it does |
|---|---|
| 'Use system setting' (the default) | The Block follows the switch 'Reveal secrets in run output'. |
| 'Always reveal' | The lines of the Block in the Console show its secrets, also when the switch is off. |
| 'Always mask' | The lines of the Block hide its secrets, also when the switch is on. |

**One credential field.** 'Mask specific fields' lists the credential fields that the Block knows. The Blocks HTTP, SQL, OpenSearch and SSH Session Open have this list. You cannot add a field of your own. All fields are ticked, so they are masked. Clear one to show the field in the lines of this Block: in the Console, the stored logs and the reports. The other fields stay masked, and the other Blocks still mask the value.

A cleared field shows these values:

- a value from a plain variable, or from an expression that uses no secret
- a header that an HTTP Block sends or gets, such as a cookie from the response

These values stay masked, also when you clear their field:

- a value that you typed into a credential field
- the value of a secret variable
- a secret of a [connection profile](../12-connection-profiles.md#secret-values)

For the [HTTP](../../blocks/03-network/01-http.md) Block, the list holds these headers: `Authorization`, `Proxy-Authorization`, `Cookie`, `Set-Cookie`, `X-Api-Key`, `X-Auth-Token`, `X-CSRF-Token` and `X-XSRF-Token`. When a response has a masked header, you still see the other headers. To hide all the headers, mark the output variable as [secret](index.md).

The list is gray and locked while the Block shows all its secrets, because it has no effect then.

**What reminds you.** With 'Always reveal', while the switch 'Reveal secrets in run output' is off, you see these signs:

- An amber triangle on the Block on the canvas. Point at it to read what it means. When the Block also has a setup error, the red triangle shows in its place until you fix the error.
- The amber word 'Revealing' on the 'Secrets' part.
- A WARN line at the start of the run, with the names of all such Blocks, also those inside Functions.
- A WARN line right before each such Block runs.

While the switch is on, there is no triangle and no WARN line. The word 'Revealing' then also shows on the 'Secrets' part of each Block that follows the switch.

Your choices are part of the Test. They show in its versions and go into its exports.

::: design
**REQ-3.1.3.16** Per-block protocol-field masking control

The fields a plugin masks by protocol knowledge are not a hidden, all-or-nothing behavior. Each such plugin exposes the exact set of fields it treats as credential-bearing as a per-block control, so the masking is visible and adjustable where the block is configured. The control lists every declared credential field of that plugin, each masked by default, and a user diagnosing one field on one block can reveal that single field for that block without affecting any other field or any other block.

The Blocks HTTP, SQL, OpenSearch and SSH Session Open have the list 'Mask specific fields'.

Revealing a field is a value-level exemption scoped to the block: the field is neither masked in the engine's logging of that block's inputs and outputs nor registered with the run's secret registry, so the field's value is visible wherever that block's output flows, while every still-masked field stays protected. Because masking operates on the field's value, a still-masked field is hidden even inside an otherwise-viewable container the block emits: a response header map renders its structure and its non-credential entries in the clear while a masked credential header shows only the placeholder. This is independent of, and composes with, marking a whole bound output variable secret, which collapses the entire variable rather than a single field.

A cleared field shows a value from a plain variable or from an expression that uses no secret, and a header that an HTTP Block sends or gets. A value typed into a credential field, the value of a secret variable and a secret of a connection profile stay masked, also when the field is cleared in 'Mask specific fields'.

The reveal set is part of the block's configuration, so an exposure is reviewable, versioned, and exported alongside the rest of the definition, exactly like the per-block run-output masking control. The field catalog is exactly what the plugin declares from its own protocol or API knowledge; there is no pattern, shape, or entropy inference and no user-authored field or expression - the plugin declares the catalog and the user only chooses, within it, which fields to reveal. When the block's run output is revealed in full - by its own always-reveal choice or by the inherited system default - the per-field control has no further effect and is inactive, since every field is already exposed.
:::

## Type a credential into a Block

::: basics
Some fields hold a credential, such as the password of an SSH session. Type the value, or use a secret variable. When you save the Test, WAVE encrypts a typed value and hides it.

::: details
A Block knows which of its fields hold a credential, such as the password, the private key and the passphrase of an SSH session. You mark nothing yourself. An input of a Function that its author marked as secret works in the same way.

You can fill such a field in two ways:

- **Type the value.** While you type, the value is visible and you can edit it. An amber line under the field says so: `Secret value stays visible until you save the test.` In a library Function, the line names the Function. When you save, WAVE encrypts the value and masks the field.
- **Use a variable.** A [secret variable](index.md) protects the value. A plain variable does not: WAVE stores and shows its value as plain text.

After the save, the field hides the value. Only the switch 'Unmask plugin credential input fields' shows it again. To replace the value, edit the field and confirm. WAVE clears the old value, and you type a new one.

A run uses the real value, and WAVE masks it in the output of the run.

**A field with several credentials.** Some credential fields hold a map, which is a list of names with a value for each. WAVE encrypts each value. The masked field shows no names and no number of entries. When you edit it, WAVE asks you to confirm, and then clears the whole map.

To see a stored map, turn on 'Unmask plugin credential input fields' before you open the Test. When you turn it on while the field is open, the fields with one value show it, but the map stays masked.

::: design
**REQ-3.1.3.18** Declared credential input fields

A plugin's input fields carry no user-facing secret toggle; a Function input is the one input an author marks secret, and it then acts as a declared credential field (REQ-3.1.2.9, SECUI-10). A plugin knows from its protocol or API which of its own input fields carry credentials - an SSH session's password, private key, and passphrase; a database profile's password. Those declared credential fields are protected by default wherever a value is entered directly, without introducing a second class of secret carrier: a credential field references either a protected literal it seals itself or a secret variable, and both routes are protected end to end.

A literal typed into a declared credential field is sealed at rest in the block's configuration, in the same encryption envelope used for a secret variable, a variable-setter literal, and a profile credential. A value still being typed, before the definition is saved, stays visible and editable; once saved it is sealed, and the field becomes masked and write-only, with editing clearing it for re-entry - the same drop-to-replace flow as a profile credential. A stored credential is read back in the clear only through its own deliberate system unmask control for plugin credential input fields (REQ-3.1.3.17); while that control is off the field stays masked. The sealed literal is unsealed at run time, so the connection receives real bytes while every observable surface stays masked, and it honors the per-export secret choice (keep encrypted, decrypt, or strip) exactly as a setter literal does. When the field instead holds an expression, protection follows the referenced variable: a reference to a secret variable is protected, and a reference to a non-secret variable is not - its value is stored and displayed in the clear, which the field signals so the choice is visible rather than silent.

A declared credential field that carries a map of values is sealed value by value rather than as one opaque blob: every value takes its own encryption envelope while the keys stay readable at rest, so the stored definition keeps the map's shape and its type. Its protected state hides more than a single-value field's does - the field shows neither the keys nor how many entries there are - and confirming an edit clears the whole map for re-entry rather than one entry. The system unmask control for plugin credential input fields (REQ-3.1.3.17) reaches a stored map only when the definition is loaded with the control already on; turning the control on while the field is open lifts the single-value fields beside it and leaves the map protected.

While a literal typed into a declared credential field is still visible, the field says so: a line under it states that the typed secret stays visible until the Test (or, in a library Function view, the Function) is saved.
:::

## Check if a credential is protected

::: basics
Look at the sign in the field. A lock means that the value is protected. An amber triangle means that WAVE shows the value as plain text.

::: details
A credential field has a sign in it. For a value that you typed, the sign is a lock at the left. For an expression, the lock or the triangle is at the right. Point at the sign to read what it means.

| Sign | What it means |
|---|---|
| Gray lock | The value is protected. WAVE encrypts the value that you typed, or the field uses a secret variable. |
| Amber triangle | The field uses a variable that is not a secret, or an expression with fixed text in it. WAVE stores and shows that value as plain text. |

The triangle never stops you from saving or running the Test. To protect the value, [mark the variable as secret](index.md#make-a-variable-secret). In place of fixed text in an expression, use a secret variable.

::: design
**REQ-3.1.3.18**

Each declared credential field carries a single status indicator: a protected state when its value is a sealed literal or references a secret variable, and an unprotected state when it references a non-secret variable. The indicator states the protection status on inspection; the unprotected signal is informational and never blocks saving or running. The treatment is entirely declaration-driven - a plugin gains sealing, the masked write-only field, and the status indicator by declaring which of its fields are credential-bearing, with no per-plugin masking behavior of its own - so every plugin that declares credential fields inherits identical protection. This composes with the runtime masking every plugin already receives (REQ-3.1.3.5): the field's value is registered and scrubbed from run output regardless of which carrier holds it.

A typed or stored value has its lock at the left inside the field. Only an expression has its sign at the right.

The amber triangle also shows for an expression that holds fixed text, because WAVE stores and shows that text as it is.
:::

::: design
## Design decisions

### Masking in one Block

| ID | Decision |
|----|----------|
| SECMASK-1 | A plugin that knows, from its protocol or API, which of its own fields carry credentials exposes a per-block Secret masking control: a collapsible section placed last in the block's Input Parameters, styled identically to the block's other parameter-group collapsibles (for the HTTP client: Timeouts & Retries, TLS / Certificates, Connection) and collapsed by default. Expanded, it lists each declared credential-bearing field as a checkbox, checked (masked) by default. The HTTP client's fields are its known sensitive headers (Authorization, Proxy-Authorization, Cookie, Set-Cookie, X-Api-Key, X-Auth-Token, X-CSRF-Token, X-XSRF-Token) |
| SECMASK-2 | Checked (the default) masks the field; unchecking reveals that field's value for this block - the block neither masks it in its own protocol logging nor registers its value with the run's secret registry, so the value is visible wherever this block's output flows (console, stored logs, reports, output). The checklist state lives in the block configuration, so the exposure is reviewable, versioned, and exported, exactly like the per-block unmask option |
| SECMASK-3 | Field masking operates at the value level and composes with, but is independent of, the whole-variable Output Secret column (SECUI-4). A checked field's credential bytes are scrubbed everywhere they appear - including inside an otherwise-viewable container output such as a response headers map, where the map's structure and non-sensitive values stay readable while the masked field renders as the placeholder. Marking the bound output variable secret is the separate control that collapses the entire variable to one placeholder |
| SECMASK-4 | The field catalog is exactly what the plugin declares from domain knowledge; there is no pattern, shape, or entropy matching, no user-added fields, and no custom expressions. WAVE never infers secrecy - the plugin declares the catalog, and the user only checks or unchecks within it |

### Reveal controls

| ID | Decision |
|----|----------|
| SECREV-1 | The per-block Secret masking collapsible (SECMASK) is titled "Secrets" and rendered on every plugin block - not only credential-declaring plugins, and never on controls or Functions. It is the single home for a block's secret controls: the run-output masking selector, plus the "Mask specific fields" list when the plugin declares a credential catalog. Collapsed by default. |
| SECREV-2 | A block's run-output masking (logs and reports) is a tri-state selector - "Use system setting" (default, inherit), "Always reveal", "Always mask". "Use system setting" follows the system run-output reveal setting; the two overrides win over the system in either direction. This mirrors WAVE's variable inherit-with-override model, so a global reveal or mask carries the default while individual blocks remain the only exceptions - flipping the system setting never requires editing existing tests. |
| SECREV-3 | The credential-field list (SECMASK) is titled "Mask specific fields" - checked (the default) masks a field, unchecking reveals it. The whole list is disabled (grayed, non-interactive, with a hint) whenever the block's effective run output is revealed, whether from the system toggle or the block's own "Always reveal", because per-field masking has no effect once the block reveals everything. |
| SECREV-4 | A block whose effective run-output state is revealing shows an amber warning triangle in the exact block status-bar slot the red misconfiguration triangle uses. Red and amber are mutually exclusive and red wins; amber returns when the config error clears (the badge shows only when the block has no validation issues). Hover tooltip: the block shows secret values in cleartext in run logs and reports. The collapsed "Secrets" row carries an equivalent amber "Revealing" pill. |
| SECREV-5 | A run containing revealing block(s) emits a WARN at run start naming them, and a WARN immediately before each revealing block executes. Both are suppressed when run-output masking is revealed system-wide (the warnings would be redundant). The run-start scan includes blocks nested in Function bodies. |
| SECREV-6 | The Secret Masking page of Settings > General holds four system-wide reveal switches, each off by default (masked) and revealing one surface when on: "Reveal secrets in run output" (logs, console, reports, execution history - blocks can override per SECREV-2), "Reveal test variables" (a test's variable values in the workbench Variable Manager panel and its watchers), "Reveal global, regression, and suite variables" (the global, regression, and suite variable editors), and "Unmask plugin credential input fields" (the stored value of a plugin credential input field in the block config). An on switch carries an amber "Revealing" cue. |
| SECREV-7 | The reveal-toggles govern runtime masking surfaces only. Exports keep their own per-export secret choice (keep encrypted / decrypt / strip) and encryption at rest is untouched - stored secrets stay encrypted; the settings section states both carve-outs. The toggles do not affect import decrypt-failure warnings. |

### Credential fields

| ID | Decision |
|----|----------|
| SECFLD-1 | A plugin's declared credential input fields (declared from protocol / domain knowledge, e.g. SSH Session Open's password, private key, and passphrase) are secure-by-default: a literal typed into one is sealed at rest in the block configuration - the same envelope as a secret variable, setter literal, or profile credential - masked on read, write-only after save (editing first clears the value for retype, the profile drop-to-replace flow), and unsealed only at run. While a literal typed into a credential field is not yet stored protected, the amber line `Secret value stays visible until you save the test.` (in a library Function view: `... until you save the Function.`) shows under the field |
| SECFLD-2 | Each declared credential field carries one status icon slot at the right inside its value input: a muted lock when the value is protected (a sealed literal, or an expression referencing a secret variable), an amber alert triangle when an expression references a non-secret variable (its value is stored and displayed unprotected). The icon's hover tooltip states the protection status; the alert is informative and never blocks saving or running |
| SECFLD-3 | Exported tests honor the per-export secret choice (mask / keep encrypted / decrypt) for sealed credential literals exactly as for setter-block literals, and foreign-envelope handling on import applies to them equally |
| SECFLD-4 | The treatment is declaration-driven and automatic: any plugin declaring credential fields gets sealing, the masked write-only field, and the status icons with no per-plugin UI code. A block setting has no user-facing secret toggle - the plugin declares which fields are credentials, and the user chooses the carrier (protected literal or variable reference); a Function input marked secret gets the same treatment (SECUI-10) |
:::
