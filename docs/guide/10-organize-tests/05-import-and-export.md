# Import and export

::: basics
Export saves what you made in WAVE to a file. Import reads such a file and adds its content to WAVE.

Use them to keep a copy, to share your work, to put it under version control, or to move it to another WAVE.

::: details
An export writes your Tests and other items to files, and an import brings them back. Use them for these jobs:

- Keep a copy of your work.
- Put your work under version control.
- Move items from one WAVE to another.
- Share items with other people.

To save or move a whole workspace at once, use [Backup and restore](../14-settings/06-backup-and-restore.md).

::: design
**REQ-5.2.4.9** Import and export operations endpoints

Import and export endpoints enable portable serialization and deserialization of WAVE entities, supporting backup, version control integration, cross-environment migration, and workspace sharing. The system provides synchronous entity-specific export and import for granular control, and backup/restore ([Backup and restore](../14-settings/06-backup-and-restore.md)) as the workspace-level bulk operation.
:::

## What you can export and import

::: basics
You can export and import Tests, Suites, Regressions, Functions, connection profiles, environments and system variables. You can export a run, but not import it.

::: details
| What | What the file holds | Can you import it? | Choice for secret values |
|---|---|---|---|
| Test | The flow, the variables and the test data files | Yes | Yes |
| Suite | The list of its Tests, in order, and its variables | Yes | Yes |
| Regression | The list of its Suites, in order, and its variables | Yes | Yes |
| Function | The definition, with every version | Yes | Yes |
| Connection profile | The settings, with the values for each environment | Yes | Yes |
| Environment | Its name, description and tags | Yes | No, it has no secret fields. |
| System variables | All system variables together | Yes | Yes |
| Run | The record of the run | No | No, its secret values are always masked. |

A file names the other items that an item uses, but does not hold them. For example, the file of a Suite names its Tests, and each Test has a file of its own.

::: design
**REQ-5.2.4.9**

**Entity Operations**: Exports and imports cover tests (workflow structures, variables, control flow), suites (test references with ordering), regressions (suite collections, profile associations), functions (definitions with version history), profiles (connection configurations with sensitive fields masked), environments (metadata), executions (export only - append-only records are not importable), and system variables. Each import validates type-specific constraints: test cycle detection, suite/regression reference existence, function dependency satisfaction, profile configuration schemas, and variable type declarations.

**Executions**: Export only - executions are append-only records and are never imported. A single-execution export serializes the whole execution record or, via test selection, a per-test slice. A batch export accepts multiple execution identifiers and returns an individual file for one execution or a ZIP archive for two or more. Executions default to JSON format, reflecting their nature as runtime data rather than hand-edited definitions; YAML remains selectable. Execution variable snapshots are masked when they are written, so exported execution data is always masked and execution export takes no secrets handling choice.
:::

## Export to a file

::: basics
Pick a format, YAML or JSON, and download the file. When you export two or more items, you get one ZIP archive with a file for each.

::: details
To export one item, pick 'Export' in the menu at the end of its row, `⋯` or `⋮`. A run has an 'Export' button in its row. To export several items, select them with ['Mass Action'](01-lists.md#act-on-one-row-or-on-several) first. [Environments](../14-settings/index.md#environments) and [system variables](../14-settings/index.md#system-variables) are in Settings.

The export window asks for the format, YAML or JSON. For an item that can hold secrets, it also asks what to do with the [secret values](#secret-values-in-the-file).

| What you export | What you get |
|---|---|
| One item | One file |
| Two or more items | A ZIP archive with one file for each item |
| A Test with test data | An archive with the Test and its files |
| Several Tests, some with test data | A ZIP archive that also holds the files of each Test |

- **File name**: It comes from the name of the item. WAVE leaves out characters that do not fit in a file name. When two items have the same name, the second file gets a number at its end.
- **Functions**: The archive lists a Function before the Functions that use it, so an import finds each one in time.
- **Runs**: You can export a whole run, or only some of its Tests. For a whole run, JSON is the default format, and you can pick YAML. See [Past runs](../11-results/01-past-runs.md) for what the file holds.

::: design
**REQ-5.2.4.9**

**Export Architecture**: Export operations serialize entities to YAML or JSON formats preserving complete definitions including metadata, configuration, and structural relationships. Each entity type has dedicated export endpoints under its own route prefix: a single-entity export returning a file download, and a batch export returning an individual file for one entity or a ZIP archive for two or more. All export responses carry appropriate content-type and content-disposition headers so browsers download with meaningful filenames. Dependencies are captured as reference identifiers rather than embedded content; multi-Function archives are ordered dependency-first so imports commit a dependency before its dependents.

**Export Flow**: Export operations accept format selection (YAML or JSON) and, on secret-carrying entity types, the secrets handling mode (mask by default). Single-entity exports return a file download with appropriate content-type and content-disposition headers. Multi-entity exports return an individual file when exporting one entity, or a ZIP archive containing all selected entities when exporting two or more. Exported filenames are sanitized from entity names, with duplicate names disambiguated by appending numeric suffixes.

Export is in the row of an item and in the Mass Action menu. It is also at the top of the page of a Suite, a Regression or a run. Import is at the top of a list. Environments and system variables have both in Settings.
:::

## Secret values in the file

::: basics
WAVE hides secret values in an exported file, unless you choose otherwise. A file with hidden values is safe to share.

::: details
Under 'Secret values', choose 'Mask' (the default), 'Keep encrypted' or 'Decrypt'. With 'Mask', the file has `********` in place of each secret value, so it is safe to share.

[Secrets in an export](../07-secrets/02-secret-key.md#secrets-in-an-export) tells what the file holds with each choice and when to use it.

::: design
**REQ-5.2.4.9**

**Security Considerations**: Every export of secret-carrying content takes an explicit secrets handling choice with three modes. Mask, the default, replaces each secret value with the canonical placeholder, producing a file that is safe to share. Keep encrypted emits the sealed envelopes unchanged, producing a file whose secrets open on any WAVE holding the same secret key and remain unreadable everywhere else. Decrypt writes real values in cleartext for deliberate migration; it requires the encryption key, fails cleanly with a conflict error when the key is missing or wrong or a ciphertext fails its integrity check, and the interface warns visibly before download. The chosen handling covers every secret carrier in the document, including credentials inside historical entity versions. Executions are the exception: their variable snapshots are masked when written, so exported execution data is always masked and execution export offers no choice. Imports bring every secret value back to the at-rest guarantee by the one rule of REQ-4.5.19 and check for path traversal attacks during archive extraction.
:::

## Import a file

::: basics
Open the page of that kind of item, such as 'Suites', and click 'Import'. Choose a file and click 'Validate'. WAVE checks the file and saves nothing yet.

You see what is ready, what needs a decision and what WAVE cannot import. Then click 'Import' in the window.

::: details
1. Open the list of that kind of item, such as 'Suites'. For environments and system variables, open their page in Settings.
2. Click 'Import' and choose a YAML, JSON or ZIP file.
3. Click 'Validate'. WAVE checks each item in the file and saves nothing.
4. Read the result of each item. For a name that is already in use, choose [what to do](#names-that-are-already-in-use).
5. Click 'Import'.

Each item shows one of these results:

| What you see | What it means | What the import does |
|---|---|---|
| A green check mark | The item has no problem. | WAVE imports it. |
| A field with a choice | Its name is already in use. | WAVE does what you choose. |
| 'Will auto-fix' | It has errors that WAVE can repair. | WAVE repairs the item and imports it. |
| 'Blocked' | It has an error that WAVE cannot repair. | WAVE does not import it. |

A blocked item stops the import of the whole file. Correct the item or take it out of the file. Then click 'Back' and choose the new file.

In two cases, WAVE leaves out the blocked item and imports the others:

- The item is a Function.
- The item is a system variable with no type. A system variable with a value or an expression that WAVE cannot accept still stops the import.

An amber line under the name of an item is a warning. A warning never stops an import. It can be about a secret value in the file:

| Secret value in the file | What WAVE stores | Where you see a warning |
|---|---|---|
| Masked, because the file comes from an export with 'Mask' | Nothing. A real secret that WAVE already has in the same place stays. | Suites, Regressions and connection profiles |
| Locked with the key of another WAVE | Nothing. | Every kind of item that can hold secrets |

The warning names the secret. For example: `Secret 'token' is encrypted by another WAVE instance and cannot be decrypted here; re-enter it after import`. The secret stays without a value until you enter one.

WAVE does not use the IDs and dates in the file. A new item gets a new ID and new dates. An item that you overwrite keeps the ID that it has in this WAVE, so the links to it still work. A Function and a restored backup keep their IDs.

::: design
**REQ-5.2.4.9**

**Import Architecture**: Import operations accept file uploads (YAML, JSON, or ZIP) containing serialized entity definitions, validating structure against schemas before persistence. Import follows a validate-then-apply two-step flow with per-entity conflict resolution (see [Names that are already in use](#names-that-are-already-in-use)).

**Import Flow**: Import follows a two-step process. First, a validation endpoint accepts a file upload (YAML, JSON, or ZIP) and returns per-entity validation results without persisting anything. Each entity receives a status classification: ok (ready to import), conflict (name matches existing entity), fixable (has auto-fixable errors), or fatal (has blocking errors that prevent import). Validation also attaches per-entity warnings that never block import, rendered by the review interface as amber sublabels: masked secret values (placeholders left by a masked export) and secret values locked with a different key, each named. Second, the actual import endpoint accepts the same file along with conflict resolution instructions per entity (rename, overwrite, or skip). A value locked with a different key is stored as null (REQ-4.5.19). Entities with fixable errors are automatically repaired during import. Entities with fatal errors are rejected.

**Identity Handling**: Imported entities always receive new UUIDs and fresh timestamps, regardless of any identifiers present in the source file. This prevents ID collisions and ensures imported entities are treated as new. System variables are identified by name rather than UUID; importing them merges into the existing collection per the chosen resolution. Two operations keep identity instead: a Function import ([Import and export Functions](../08-functions/07-import-and-export.md)) and a backup restore (REQ-5.2.4.9.5).

An item that the import overwrites keeps the ID that it has in this WAVE.

An item with a blocking error stops the import of the file. Two kinds do not: WAVE leaves out a blocked Function, or a system variable with no type, and imports the others. A system variable with a value or an expression that WAVE cannot accept stops the import.
:::

## Names that are already in use

::: basics
When WAVE already has an item with the same name, you choose: import it under a new name, replace the item that is there, or skip it.

::: details
You choose for each item on its own:

| Choice | What happens |
|---|---|
| 'Auto-rename' (the default) | WAVE adds a number to the name of the imported item: `(2)`, then the next number, until the name is free. |
| 'Overwrite' | The imported item replaces the one that is there. |
| 'Skip' | WAVE does not import the item. |

System variables offer only 'Overwrite' and 'Skip'. Expressions use a system variable by its name, so a new name would break them. The variables that you import join the ones that are already there.

For a Function, see [Import and export Functions](../08-functions/07-import-and-export.md).

::: design
**Conflict Resolution**: When an imported entity name matches an existing entity, the user chooses per-entity resolution. Rename appends a numeric suffix starting with "(2)", incrementing until a unique name is found. Overwrite replaces the existing entity. Skip omits the entity from import. Default resolution when unspecified is rename. Entity types whose names act as reference targets restrict the offered resolutions: system variables support only overwrite and skip, because renaming a variable on import would silently break every expression that references it.
:::

## What WAVE checks and repairs

::: basics
WAVE checks each item and repairs small errors by itself. For example, when an imported Suite names a Test that this WAVE does not have, WAVE takes that Test out of the Suite.

::: details
| Item | What stops its import | What WAVE repairs |
|---|---|---|
| Test | A serious error, such as a flow that goes in a circle, or a test data file with a bad path or name | Smaller errors |
| Suite | No name, or a [variable conflict](02-suites.md#suite-variables) | It removes each Test that this WAVE does not have. |
| Regression | No name, or a [variable conflict](03-regressions.md#regression-variables) with one of its Suites | It removes each Suite that this WAVE does not have. |
| Function | A Function that it uses is missing | - |
| Connection profile | No name | It sets a missing or unknown type to 'custom'. It removes the values of an environment that this WAVE does not have. |
| Environment | No name | - |
| System variable | No type, or a value or an expression that WAVE cannot accept | - |

The window shows 'Will auto-fix' for a repair, but does not list what WAVE changes. After the import, open the Suite, the Regression or the profile to see what it has.

More about each kind:

- **Links between items**: The file of a Suite or a Regression names its Tests or Suites by ID. WAVE links only the ones that it has with the same ID. To move items together with their links, use [Backup and restore](../14-settings/06-backup-and-restore.md), which keeps every ID.
- **Connection profiles**: The file names each environment by its name, so you can read it and use it in another WAVE.
- **Functions**: An imported Function keeps its older versions.
- **Test data**: You can import a Test as an archive with its files, or as a single file without them. WAVE never takes a test data file for a Test, also when it is a YAML or JSON file. When you overwrite a Test, it keeps only the test data files of the archive.

::: design
Each entity type extends the shared synchronous pattern with type-specific validation, export options, and import behavior.

**Tests**: Export supports the secrets handling choice. Import validation reuses the existing two-phase test validation system (fatal checks then fixable/warning checks) with context set to "import". Fixable errors are auto-corrected during import, with details of applied fixes included in the response. A test that has test data exports as an archive holding the document and the files, and the batch archive carries each test's files the same way. Import validation and import accept the archive as well as the bare document: the test data members are set aside before the documents are read, so a data file with a document-like extension is never taken for a test; the file entries are validated with the test data path and name rules, and a bad entry is fatal for that test; the preview reports the file count per test; and import writes the files under the imported test's identity, an overwritten test keeping only the archive's files.

**Environments**: No secret masking needed since environments do not contain secret fields. Validation checks for the required name field (missing name is fatal). Tags are normalized during import, with non-list values converted to an empty list as an auto-fix.

**Profiles**: Export supports the secrets handling choice, applied to credential fields across both the base configuration and the per-environment values. In exported profiles, environment_values keys (which are environment IDs internally) are replaced with environment names for human readability and portability. Import validation checks include: missing name (fatal), missing or invalid profile type (fixable - defaults to 'custom'), unresolvable environment names in environment_values (fixable - stripped with warning), and the secret-value warnings of [Import a file](#import-a-file). During import, environment names are resolved back to IDs.

**Suites**: Export supports the secrets handling choice for suite-level secret variables. Import validation checks include: missing name (fatal), unresolvable test IDs referenced in the suite's test list (fixable - stripped during import with warning), and the secret-value warnings of [Import a file](#import-a-file). An initial version entry (1.0.0) is created on import with "Imported suite" as the change description.

**Regressions**: Export supports the secrets handling choice for regression-level secret variables. Import validation checks include: missing name (fatal), unresolvable suite references (fixable - stripped during import with warning), and the secret-value warnings of [Import a file](#import-a-file). An initial version entry (1.0.0) is created on import.

**Functions**: Export serializes the complete definition together with its full version history, so an imported Function retains its published lineage, and supports the secrets handling choice applied to the definition and to every version in the history. Batch archives are ordered dependency-first so a Function is committed before any Function that depends on it. Detailed Function import/export design lives in [Import and export Functions](../08-functions/07-import-and-export.md).

A Suite is also blocked when one of its variables has the same name as a variable of another Suite that shares a Test with it, and a different type. A Regression is blocked when this happens with one of its Suites.

**System Variables**: Export and import are server-side operations under the variables route prefix. Export serializes the stored system-variable collection to YAML or JSON with the secrets handling choice applied; the default masks secret values. Import follows the shared validate-then-apply flow with per-variable classification: ok, conflict (a variable of the same name exists), or fatal (missing type declaration), plus the secret-value warnings of [Import a file](#import-a-file). Conflict resolutions are restricted to overwrite and skip.
:::

## When it does not work

::: basics
When WAVE cannot read a file, the window says so. One item that WAVE cannot import can stop the whole file. Correct it or take it out of the file, and try again.

::: details
| Problem | What you see |
|---|---|
| The item that you export does not exist anymore | A notice says that it was not found. |
| WAVE cannot read the file that you import | The window shows a message, such as `Invalid YAML: could not parse file`, and the import does not go on. |
| An item in the file has an error that WAVE cannot repair | The window shows 'Blocked' beside the item. |

A name that is already in use is not an error. WAVE asks you what to do with it.

WAVE also checks the paths in a ZIP archive, so a file in it cannot land outside its folder.

::: design
**REQ-5.2.4.9**

**Error Handling**: Invalid entity identifiers return not found with 404 status. Invalid or unsupported export formats return bad request with 400 status. Malformed files return bad request with parsing details. Schema violations return bad request with field-level errors. Import conflicts are surfaced through validation classification rather than hard failures, resolved per entity by the caller.
:::

::: design
## Direct answers and shared code

Tests, suites, regressions, functions, profiles, environments, executions, and system variables use synchronous endpoints under their respective route prefixes, returning results directly rather than using asynchronous job tracking. This approach fits the expected payload sizes and provides immediate feedback.

**Shared Infrastructure**: All synchronous import/export services reuse the shared `determine_import_item_status` function for consistent status classification (fatal, conflict, fixable, ok) and the shared `parse_file`/`parse_zip_file` utilities for YAML, JSON, and ZIP parsing.
:::

::: design
## Design decisions

| ID | Decision |
|----|----------|
| EXPORT-1 | Every secret-carrying export dialog (tests, suites, regressions, profiles, functions, system variables) offers a "Secret values" radio group: Mask (default) / Keep encrypted / Decrypt, each with a one-line muted description (Mask: "Replace secret values with ******** - safe to share"; Keep encrypted: "Values stay sealed - only this WAVE instance can read them"; Decrypt: "Write real values in plain text - for migrating to another instance") |
| EXPORT-2 | Selecting Decrypt reveals an amber inline warning under the radio group - "Secrets will be written in plain text. Handle the exported file securely." (backup wording: "Secrets will be written in plain text. Handle the backup file securely.") - and nothing else; there is no extra confirmation step |
| EXPORT-3 | Surfaces whose exports cannot contain live secrets show no Secret values control: executions (variable snapshots are masked at write) and environments (no secret fields) |
| EXPORT-4 | The backup Create and Periodic sections carry the identical Secret values radio group placed after the Compression Level slider, replacing the "Include credentials (secrets)" toggle and its red plain-text warning; the restore validation preview shows the recorded mode as "Secrets: Masked / Encrypted / Plain text" |
| EXPORT-5 | The shared import review step renders per-entity warnings as amber sublabels under the entity name (same pattern as conflict-reason sublabels); a file carrying secret envelopes sealed by another WAVE instance warns `Secret '<name>' is encrypted by another WAVE instance and cannot be decrypted here; re-enter it after import`; the value is stored as null and the secret is owed until a person enters it |
| EXPORT-6 | The API secrets mode is `mask` / `encrypted` / `plaintext` (default `mask`) - one parameter shared by every export endpoint and the backup manifest |
| EXPORT-7 | A masked placeholder (`********`) that an import or a restore brings in is stored as null and owed, like a value WAVE cannot open; it never replaces a real secret already stored at the same place, which is kept. A masked export still writes the placeholder |
:::
