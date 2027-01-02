# Import and export Functions

::: basics
Export a Function to a file, and import the file into another WAVE. You can also keep the file in version control, such as Git, to see how the Function changes.

::: details
An export writes a Function to a file. An import reads the file and puts the Function into the [Function library](05-function-library.md). Use them for these jobs:

- Move Functions from one WAVE to another.
- Keep Functions in version control and compare their versions.
- Move a set of Functions that belong together.

Both are on the page ['Functions'](05-function-library.md#the-page-functions). They work as for the other items in WAVE, and [Import and export](../10-organize-tests/05-import-and-export.md) shows the steps. This page tells what is special about Functions.

::: design
Functions move between WAVE installations and into version control through import and export. The format is structured and self-contained: an exported Function carries its full definition, declared dependency list, and metadata, so an importing installation has everything required to reason about the Function before deciding to accept it.

**REQ-3.1.2.5** Import and export Functions as files

Export produces a serialized representation of a Function definition that round-trips through import without loss. Import validates the incoming definition before it lands in the library and offers explicit conflict resolution when an incoming Function collides with an existing entry. Batch operations cover the realistic case of moving sets of related Functions together; dependency ordering is preserved so the platform processes prerequisites before consumers.
:::

## Export Functions

::: basics
You can export one Function, or several at once. One Function gives one file. Several Functions give one ZIP archive.

::: details
| You export | What you get |
|---|---|
| One Function | One file with that Function. |
| Several Functions | One ZIP archive with a file for each of them. It keeps the order in which they need each other. |

An export of one Function does not bring the other Functions that it uses. The file only names them, so the import can check that they are there. To move them all, export them together.

::: design
**REQ-3.1.2.5**

**Single-Function export.** Exporting a single Function produces one document containing that Function. Function dependencies referenced by the exported Function are not bundled by default; the export carries only the dependency declarations (identifiers and metadata) so an importing installation can verify presence at import time.

**Batch export.** Exporting a set of Functions produces a single archive document containing each Function plus enough metadata to order them for import. The set is selected by enumerating Function identifiers. The batch format preserves the dependency relationship so the import side can process prerequisites first.

The archive is a ZIP file with one YAML or JSON file for each Function.
:::

## What the file holds

::: basics
The file is YAML or JSON, and both hold the same. Secret values are hidden unless you choose to include them.

::: details
The file holds:

- the ID and the name of the Function
- every version of the Function
- the inputs and outputs, the Blocks and the flow between them
- the Functions that it uses, by their IDs
- the times when it was created and last changed

You can change a file from YAML to JSON and back, and nothing is lost.

By default, the file does not show secret values. You can choose to include them, as [Secrets in an export](../07-secrets/02-secret-key.md#secrets-in-an-export) tells. For an import, see [Secrets on import and restore](../07-secrets/02-secret-key.md#secrets-on-import-and-restore). The same rules hold for the older versions of the Function in the file.

::: design
**REQ-3.1.2.5**

**Export format.** A Function exports as a serializable document containing the Function's identity, name, input contract, output contract, internal subgraph, declared plugin and Function dependencies, and creation and update timestamps. The format supports both YAML and JSON; both representations carry the same information and convert between each other without semantic loss. Sensitive content such as embedded secret values is masked or stripped on export by default; the author chooses whether to include sensitive values explicitly when the export is intended to be paired with a secret store. Secret values in an imported Function, its version history included, follow the one import rule (REQ-4.5.19).

A file that WAVE exports holds every version of the Function.
:::

## Checks at the import

::: basics
WAVE checks each Function in the file before it imports it. A Function with an error does not get into the library.

::: details
WAVE checks each Function in the file before it saves anything. These are some of the [checks](06-checks-and-dependencies.md) of a save:

- The Function has a name, and its inputs and outputs are complete.
- The Functions that it uses exist, in the library or in the file.
- It does not lead back to itself through other Functions.

WAVE does not import a Function with an error, and the import window shows 'Blocked' next to it. The other Functions of the file still import. A warning does not stop the import.

::: design
**REQ-3.1.2.5**

**Import validation.** Every incoming Function is validated before it is admitted to the library, using the same rules described under [composition-time validation](06-checks-and-dependencies.md): required fields, reference existence, field completeness, type compatibility, variable scope discipline, and the no-cycle constraint on the Published-Function dependency graph. An import that violates any blocking rule is rejected; the user receives a finding list identifying which Function(s) failed and why. Imports with warnings only are accepted with the warnings recorded against the imported entries.

The import window shows 'Blocked' next to each Function that it cannot import.
:::

## When the Function is already there

::: basics
The library can already have a Function with the same name or the same ID. WAVE then asks you what to do. It never replaces a Function unless you choose that.

::: details
The import window tells what is already in use: 'Name already in use', 'ID already in library' or 'Name and ID already in library'. Then you choose for each Function:

| Choice | What happens |
|---|---|
| 'Auto-rename' (the default) | WAVE imports the Function under a new name. The Function in the library stays as it is. |
| 'Overwrite' | The Function from the file replaces the one in the library. [Versions](#import-a-file-again) that are only in the library stay. |
| 'Skip' | WAVE leaves out the Function from the file. The one in the library stays as it is. |

A Function in the library changes only when you choose 'Overwrite'.

These rules hold for the ID of a Function:

- An imported Function keeps its ID when the library has no Function with that ID. So you can tell that it is the same Function in both places.
- With 'Auto-rename', the Function gets a new ID only when its own ID is already in use.
- The name and the ID can belong to two different Functions in the library. 'Overwrite' then acts on the one with the same ID. WAVE refuses it when that Function would get a name that another one already has.

::: design
**REQ-3.1.2.5**

**Conflict resolution.** When an incoming Function collides with an existing Published Function in the library - on its name, on its identifier, or on both - the import surface offers three resolutions: skip (leave the existing entry unchanged and discard the incoming definition), replace (overwrite the existing entry with the incoming definition), or rename (admit the incoming definition under a new name, keeping its identifier when no library entry holds it and giving it a fresh identifier otherwise). The surface indicates which axis collided so the user understands why a given entry needs a decision. Each conflict is resolved individually; a batch import that contains multiple conflicts presents the conflicts grouped so the user can apply a uniform resolution or pick per entry. No conflict is resolved silently, and a colliding identifier is never reused without an explicit replace, so an incoming definition can never overwrite or rename an existing entry it was not meant to touch; the user always sees the choice presented, and the non-destructive rename is the default. When an incoming Function's identifier and name collide with two different library entries, the entry with the same identifier is the one a replace acts on, and a replace that would give it a name another entry holds is refused.

The import window names the conflict under the Function: 'Name already in use', 'ID already in library' or 'Name and ID already in library'.

**Metadata preservation.** Imported Functions retain their original identifiers when imported into an installation that does not already have an entry with that identifier; in this case the imported Function is recognizable as the same entity across installations, which is useful for moving definitions between environments. On rename-resolution the imported entry keeps its identifier when no library entry holds it and receives a fresh identifier otherwise, so it never impersonates an existing entry.
:::

## Missing Functions and plugins

::: basics
A Function can need another Function or a plugin. If the other Function is missing, WAVE does not import yours. If only a plugin is missing, WAVE imports it, but it cannot run yet.

::: details
WAVE imports the Functions of an archive in the right order: first the ones that others use, then the ones that use them.

| What is missing | What happens |
|---|---|
| A Function that is not in the archive and not in the library | WAVE refuses each Function that needs it. The other Functions of the archive still import. |
| A plugin that this WAVE does not have | WAVE imports the Function. It cannot run until this WAVE has the plugin. |

A missing version of a Function counts like a missing Function.

::: design
**REQ-3.1.2.5**

**Dependency ordering on batch import.** When a batch contains multiple Functions with declared Function-to-Function dependencies, the import path processes Functions in topological order so prerequisites land before consumers. If the batch is incomplete (a referenced Function is neither present in the batch nor already in the library), the affected consumers are rejected with a dependency-resolution error that names the missing Function: by the name it carries on the canvas, or by its library name and version when that version is the one missing; a placed Function with no name is reported without one. The unaffected entries in the batch still import successfully.

**Plugin dependency surface on import.** Plugin dependencies are validated against the importing installation's plugin registry. A Function whose plugin dependencies are not all satisfied by the importing installation is imported with a non-blocking warning (because the missing plugins are an installation-level concern, not a Function-definition flaw); the warning lists the missing plugin identifiers so the operator can install them before the Function is executed.
:::

## Import a file again

::: basics
You can import a file that you exported from the same WAVE. With 'Overwrite', the versions in the file are again as they were when you exported them.

::: details
An export followed at once by an import with 'Overwrite' changes nothing in the library. No part of the Function is lost or filled in with a default. So when you compare two exports in version control, you see how the Function changed.

'Overwrite' never deletes older versions. After the import, the Function has the versions that it had before and the versions from the file. A file that you wrote by hand with one version does not remove the others. A file with the full version history brings back the Function exactly.

::: design
**REQ-3.1.2.5**

**Round-trip integrity.** A Function exported and immediately re-imported into the same installation under the replace resolution leaves the library in a state semantically identical to its pre-export state. The export format includes all data required to reconstitute the Function; nothing is reconstructed lossily from defaults. This property is the basis on which version control integration relies, because diffs over Function exports are meaningful representations of the Function's evolution. Replace resolution preserves any existing version history the incoming document omits: after a replace, the entry's available versions are the union of those it already held and those the import carries, so a hand-authored single-version document can never silently truncate a multi-version library entry. A full-history export re-imported under replace therefore reproduces the entry exactly.
:::
