# Publish a Function

::: basics
A new Function is Local: it belongs to one Test. Publish it, and other Tests can use it too. A published version never changes, so those Tests always run the same Function.

::: details
A Function is Local until you publish it. A published Function that you use in a Test is a Shared Function. A Function moves from one kind to the other only when you ask for it. A Shared Function can also have a draft:

| Function | Badge on the Block | Where its content is | Can you change it? |
|---|---|---|---|
| Local Function | `L` | In the Test that holds it | Yes, like any other part of the Test. |
| Shared Function | `S` | In the library, for all Tests | No. You publish a new version. |
| Shared Function with a draft | `S` with a red asterisk | In your Test, until you publish the draft | Yes, in this Test only. |

Keep a Function Local while you still work on it. Publish it when other Tests need it.

::: details design
A Function moves between these states:

```mermaid
stateDiagram-v2
  accTitle: From a Local Function to published versions and back
  state "Local Function" as local
  state "Shared Function" as published
  state "Draft in one Test" as draft
  [*] --> local
  local --> published: publish
  published --> draft: edit
  draft --> published: publish a new version
  draft --> published: drop the changes
  published --> local: make local
```

::: design
Every Function exists in one of two lifecycle states. The state determines where the Function's definition is stored, whether it is mutable, and how Function Blocks reference it. The transitions between states are explicit user actions; a Function does not move between states implicitly.

**Local Functions.** A Local Function's definition is embedded inside the owning Test's storage as part of the Test's workflow data. It has no identity outside its Test: two Tests that each contain a Local Function with the same author-chosen name are unrelated entities. A Local Function is mutable; the author edits it the same way they edit any other part of the Test, with normal save semantics. Local Functions exist to support iterative composition: a workflow author can build behavior up out of plugins and controls, lift a repeating pattern into a Function, refine it in place, and decide later whether the Function is worth promoting to the shared library.

**Published Functions.** A Published Function's definition lives in the shared Functions library as one entry per Function, identified by a stable identifier. Each entry holds a sequence of one or more immutable versions, each tagged with a semver triple. A canvas instance references a published Function by `(identifier, version)`; resolving the instance for rendering or execution reads the definition for that specific version from the library. Immutability is per-version: the bytes that make up `ValidateUser v1.4.2` never change once the version is recorded, so any Function Block that pins to `v1.4.2` runs the same definition for the lifetime of that pin. New work on the same library entry produces a new version alongside the old, leaving prior versions intact.
:::

## Publish a Local Function

<img src="https://waveapp.dev/media/shot-publish.webp" alt="The window 'Publish Function' with its fields: Name, Version, Description, Tags, Changelog and Details" width="480">

::: basics
Click 'Publish to Library' in the `⋮` menu of the Function Block. Fill in the fields and click 'Publish'. Your Block then uses the published Function.

::: details
Open the `⋮` menu of the Function Block and click 'Publish to Library'. Then fill in the fields:

| Field | What to enter |
|---|---|
| Name | Up to 32 characters: letters, digits, spaces and punctuation. |
| Version | A [version number](#version-numbers). It starts at `1.0.0`, and you can type another one. |
| Description | What the Function does. |
| Tags | Words to find it by. The field starts empty. |
| Changelog | What is new in this version. It starts as `Initial release - <YYYY-MM-DD>`, with the date of today. |
| Details | Longer documentation, if you want it. The field starts empty. |

'Publish' is off while the Changelog is blank.

After you click 'Publish', the window closes and a notice confirms it. The Function is now in the [library](05-function-library.md). The badge of your Block changes from `L` to `S`, and the Block uses the version that you published. If the Test had unsaved changes, save it to keep the Shared Function on the canvas.

If WAVE refuses the publish, [Errors when you publish](06-checks-and-dependencies.md#errors-when-you-publish) tells what you see.

The name must be free in the library: no two published Functions have the same name. `Login` and `login` count as the same. Local Functions in different Tests can share a name, and they have nothing to do with each other.

::: design
**The publish transition (from Local).** Promoting a Local Function to the library is an explicit user action initiated from the Local Function's authoring context. The transition copies the Local Function's definition into the shared library as a new entry (a fresh identifier, the author-chosen name, a first version that starts at `1.0.0` and that the author can change). The original Local Function in the owning Test is replaced with a Published Function instance pinned to that version of the new entry.

When the Test has unsaved changes, the replacement is an unsaved canvas edit too, and the author saves the Test to keep it.

**Naming and uniqueness.** Local Function names are scoped to their owning Test: a Test may not contain two Local Functions with the same name, but two different Tests may each have a Local Function called by the same name without conflict. Published Function names are scoped to the shared library: a library may not contain two entries with the same name. Version identifiers are scoped to the entry: a library entry may not contain two versions with the same semver triple, but two different entries may each have a version called `1.0.0` without conflict.
:::

## Edit a published Function

::: basics
Click 'Edit' in the `⋮` menu of the Function Block. WAVE makes a draft, a copy that you can change. Other Tests do not see it.

::: details
Click 'Edit' in the `⋮` menu of the Function Block. When the Function is open on the canvas, click 'Edit Function' in the toolbar. The Function is then in edit mode: the Block has a draft, a copy that you can change. You can edit any version, also an old one. WAVE copies the version of the Block into the draft and marks the `S` badge with a red asterisk. Point to the asterisk to see which version the draft comes from.

The draft belongs to this Block only. In it, you can change the Blocks, the inputs and the outputs. You change the description, the tags, the Changelog and the Details when you publish. You cannot change the name in the library.

- **Runs**: Your Test runs the draft for as long as the draft is there.
- **Other Tests**: They keep the published version and do not see the draft.
- **Save**: A new draft is an unsaved change of the Test. Save the Test to keep it. If you discard the changes or close the Test before that, the draft is gone. A saved draft stays until you publish it or drop it.
- **Inside a Local Function**: When the Block is inside a Local Function, WAVE does not save the Test while the draft is there. Publish the draft or drop it first. See [Errors when you publish](06-checks-and-dependencies.md#errors-when-you-publish).

End the draft in one of two ways. Both are in the `⋮` menu of the Block, and in the toolbar while the Function is open:

- 'Publish' makes a new version of the Function from the draft.
- 'Drop changes' deletes the draft, after WAVE asks you. The Block goes back to the version that the draft came from.

::: design
**Edit-mode draft.** A canvas instance that references a Published Function may enter edit mode, which switches that instance into a per-Test mutable draft sitting on top of the published reference. The draft is a deep copy of the source version's definition, embedded in the Test the same way a Local Function would be, but tagged with an upstream link to its `(identifier, version)` source. While the draft is active the Function Block on the canvas is visually marked, and the author can modify the body, the input and output declarations, the description, the tags, and the per-version Changelog and Details. Entering edit mode is itself an unsaved canvas edit: the draft lives in the in-memory workflow and is persisted into the Test only when the author saves the Test, so discarding the Test's unsaved changes (or closing without saving) returns the instance to a plain published reference and drops the draft. Once the Test is saved, the draft persists across subsequent Test saves and is what the execution engine runs as long as the instance remains in edit mode. The author resolves the draft in one of two ways: publish it (which records a new version of the source library entry per the chosen semver target) or drop the changes (which discards the draft contents and returns the instance to a normal published reference at the original source version). Publishing does not save the owning Test: the only persisted effect is the new immutable library version, and the instance's resulting version pin is an ordinary unsaved canvas edit the author saves whenever they choose. Other instances of the same `(identifier, version)` in other Tests are unaffected by a draft in any one Test.

WAVE asks for a confirmation before it drops a draft.

A Test with a draft inside a Local Function cannot be saved until that draft is published or dropped.
:::

## Publish a new version

::: basics
Click 'Publish' in the `⋮` menu of a Block that has a draft. Pick a version number and write what changed. Then choose whether your Block uses the new version or keeps the old one.

::: details
1. Click 'Publish' in the `⋮` menu of the Block. The window shows the Function and the version that the draft comes from.
2. Pick the new number in the Version list. The list starts on the number that WAVE suggests for your changes. [Version numbers](#version-numbers) tells which ones you can use.
3. Check the description, the tags and the Details. They start with the text of the version that the draft comes from. Your changes go only into the new version.
4. Write the Changelog. 'Publish' is off until you do.
5. Click 'Publish'. WAVE asks 'Publish a new version?' and shows the old and the new number.
6. Choose what your Block uses:

| Choice | New version in the library | Your Block |
|---|---|---|
| 'Publish and set New' | Yes | Uses the new version. |
| 'Publish and keep Old' | Yes | Goes back to the version that the draft came from. |
| 'Cancel' | No | Keeps the draft. |

When you publish, the draft ends. Other Tests stay on the version that they use.

WAVE does not save your Test when you publish a draft. Save the Test to keep the new version on your Block.

You cannot undo a publish: the version stays in the library. Undo only puts your Block back on its earlier version, without the draft. The whole edit of the draft counts as one step then. See [Undo in a Function](../05-workbench/08-undo-and-redo.md#undo-in-a-function).

You can also edit and publish a Function that you [opened from the library](02-use-a-function.md#open-a-function-from-the-library). There is no Block to choose for, so the last question has only 'Cancel' and 'Publish'. The canvas then shows the new version.

::: design
**REQ-3.1.2.2** Version control for Functions with metadata

Every Published Function in the shared library is a versioned artifact. The library records a sequence of one or more immutable versions for each entry, each carrying its own metadata snapshot. Workflow authors compose Tests against specific versions, publish new versions through bounded transitions, and recover gracefully when a referenced version is no longer available.

**The publish transition (from edit-mode draft).** Publishing a draft records a new version of its source library entry. The new version is computed from the semver target the author chose (patch, minor, or major) and must be strictly greater than the latest version of its own major line: publishing always advances that line, so a target at or below its latest is rejected. This rules out a pre-release of an already-released version (for example `2.0.0-dev1` once `2.0.0` exists, since a pre-release precedes its release). Library metadata (description, tags, changelog, details) is recorded on the new version from the draft while prior versions retain their own metadata untouched. The author confirms the publish through a final choice with two outcomes: re-pin this instance to the newly published version, or leave this instance on its source version. Both outcomes record the same new library version and exit the draft; they differ only in which version this one instance ends up pinned to. Publishing never saves the owning Test - the only persisted effect is the library version write, and the instance's version-pin change persists only when the author next saves the Test. In the canvas undo history the whole edit session collapses into a single version-pin-flip step on a clean reference: every in-body edit made while drafting is removed from the history and replaced by one entry describing the version change. Undoing it reverts the instance to its prior pinned version (the draft is not reachable afterward); redoing re-pins to the published version. The published library version is permanent and is never removed by undo.

**Publish-as-major-of-existing.** A new major version of an existing library entry is created from an edit-mode draft. The name is locked to the existing entry, the version auto-bumps to the next major (e.g. `1.4.2` -> `2.0.0`), the changelog is required, and description and tags pre-fill from the source version's metadata (editable so the new major can re-describe the entry). The publish dialog opened from edit mode has no library-Function picker, since the source is always known from the edit-mode context; the source is shown as a locked context chip at the top of the dialog.
:::

## Version numbers

::: basics
A version number has three parts, such as `1.4.2`. Pick a patch for a change inside the Function, a minor version for an addition, and a major version for anything bigger. WAVE turns off a choice that is too small.

::: details
A version number has the form `major.minor.patch`, such as `1.4.2`. It can have up to 32 characters. The Version list offers the next number of each kind. What you changed since the version that the draft comes from decides which ones you can pick:

| Version | Color | What it can change |
|---|---|---|
| Patch | Green | The Blocks inside, the description, the Changelog and the Details. Inputs and outputs stay as they are. |
| Minor | Amber | Also new optional inputs and new outputs. A required input can become optional. The default, the kind and the secret setting of an input or output can change, and so can the allowed values of an input. |
| Major | Red | Everything but the name. A new required input, an input or output that you remove, and a new type for one of them all need a major version. |

WAVE checks the draft all the time. A choice that is too small for your changes is gray, with an `i` icon. Point to the icon to see what stands in the way. When only a major version is possible, the list has a red outline.

These rules hold for every new number:

- It must be higher than the latest version with the same major number. When `2.0.1` exists, you cannot publish `2.0.0`.
- Each major number goes on by itself. You can publish `1.0.1` when `2.0.0` is there.
- A patch or a minor version counts from the latest version with that major number. If you edit `2.0.1` and `2.0.2` exists, the next patch is `2.0.3`.
- A pre-release, such as `2.0.0-dev1`, comes before its release. You cannot publish it after `2.0.0`.

To use a number of your own, type it under 'Custom version' in the list, and click the check mark beside it. It can have a pre-release part or build metadata. If WAVE cannot take the number, the field turns red and says why.

The field 'Custom version' takes only a number above the latest version of the whole Function. To add a version to an older major number, pick the patch or the minor version from the list.

The version with the highest number is the latest one. Build metadata does not count in the order.

::: design
**REQ-3.1.2.2**

**Version model.** Each library entry is keyed by a stable identifier and holds an ordered set of versions, each tagged with a semver triple `X.Y.Z` (and optional pre-release / build metadata). A version is the unit of immutability: once a version is recorded in the library, its body, input contract, output contract, description, tags, changelog, and details cannot change. Versions are ordered by semver precedence, under which a normal release outranks its own pre-releases and build metadata is ignored. Versions are organized into major lines: every published version must be greater than the latest version of its own major line, so each major line advances monotonically and independently and multiple major lines coexist (a `1.x` line can still gain a `1.0.1` after a `2.0.0` exists, but a `2.0.0` cannot be recorded once `2.0.1` exists). Back-fill is constrained only by the target version, never by which version was used as the editing source. The version with the highest precedence across all lines is designated the latest; older versions, including the heads of lower major lines, remain readable and addressable. Versions are first-class citizens of the storage layer, not derived from snapshots of a "current" definition. A version string is bounded to a fixed maximum length, shared with the platform's other identifier-shaped fields, so it renders cleanly in the version pills and dropdowns across the UI; an over-length version is rejected at validation with the same strictness as malformed semver.

The maximum length of a version is 32 characters.

**Semver targets and edit-mode validators.** Edit-mode publishing produces a new version of the source library entry, bumped per a semver target the author selects. The target is one of patch, minor, or major, and the platform enforces what each level may change relative to the source version. Patch permits body and metadata changes only (no input or output mutations, no tag additions or removals). Minor additionally permits backward-compatible expansions: adding optional inputs, relaxing an existing input from required to optional, adding outputs, adding tags. Changing a kept parameter's default, kind or secret flag, or an enum input's allowed values, changes the contract a Function Block sees, so publish suggests a minor version for such a draft, never a patch. Changing an enum input's type is an input type change, which only a major version may carry. Major permits anything except the entry's name, which is locked across the lifetime of the library entry. The validator runs continuously during drafting so the available bump targets reflect the current draft state; a draft that violates patch and minor rules can only be published as major. Any version of the entry can be opened and edited - the opened version seeds the draft and supplies the contract the patch/minor/major compatibility rules are enforced against. The patch and minor bump targets are computed by advancing the latest version of the source's major line (so editing `2.0.1` while the `2.x` head is `2.0.2` targets `2.0.3`), never the source itself; a patch or minor therefore stays within the source's major line. The author may also type a custom semver string (to attach pre-release or build metadata, for example), which is validated against the same compatibility rules and, like every published version, must be greater than the latest version of its major line.

A number typed under 'Custom version' counts only after a click on the check mark beside the field.
:::

## What a version keeps

::: basics
Each version has its own description, tags, Changelog and Details. They stay as they were when you published it.

::: details
A version keeps its Blocks, inputs and outputs, and the texts about it. Nothing in it changes after you publish it.

| Text | What it is for | Required? |
|---|---|---|
| Description | What this version does. The library shows it. | No |
| Tags | Words to filter by in the library. | No |
| Changelog | What changed since the version before. | Yes |
| Details | Long documentation. | No |

A Function that comes from an import or a restore can have a version with a blank Changelog.

When you pick another version for a Block, its window shows the texts of that version.

::: design
**REQ-3.1.2.2**

**Per-version metadata.** Description, tags, changelog, and details are recorded per version. Description and tags describe what the version does (used to fill the library card surface); changelog explains what changed since the prior version; details is long-form documentation. Changelog is required on every publish, the first publish of a Local Function included, where it starts as "Initial release - <YYYY-MM-DD>"; the server refuses a publish from the canvas whose changelog is blank, with "Changelog is required". Details is never required and starts empty on a first publish. Importing Functions and restoring a library carry stored history, so they accept a version whose changelog is blank. Switching the selected version on a published instance updates the metadata the configuration surface shows. The same library entry may carry a different description on `v1.0.0` than on `v2.0.0` because the entry's purpose may have evolved across major versions.
:::

## The version that a Block uses

::: basics
A Function Block stays on its version when somebody publishes a newer one. To change it, open the Block and pick another version.

::: details
A new Function Block gets the latest version that the library has at that moment. It stays on that version, also after somebody publishes a newer one.

To change the version, open the window of the Block, pick another one in the Version list and click 'Save'. Every version in the library stays ready for use, also old ones. While the Block has a draft, the list is off. Publish the draft or drop it first.

The Block does not hold a copy of the Function. WAVE reads the version from the library each time it shows or runs the Block. A Local Function and a draft are different: the Test holds their whole content.

::: design
**REQ-3.1.2.2**

**Version pinning.** A canvas instance that references a Published Function pins to a specific `(identifier, version)`. The pin is recorded in the Test's workflow data and persists across saves. New publications do not auto-upgrade existing instances: an instance pinned to `v1.4.2` continues to invoke `v1.4.2` even after `v1.5.0` is published, until the author switches the pin. Default pinning behavior when an instance is first created from a library reference is the latest version available at instantiation time.

While the Block has a draft, the Version list in its window is off.

**Why versioning makes edit-while-in-use safe.** Editing a reusable component while other consumers depend on it raises a familiar question: do consumers see the edit immediately, do they keep the old definition, or does the platform enforce a versioning model? WAVE enforces versioning. Each published version is immutable, so a consumer pinned to a specific version never sees a surprise edit. An author's edit produces a new version alongside the old; consumers continue to invoke the version they pinned to and adopt a newer version as a deliberate, explicit action (switching the version pin on their instance). Edit mode bounds the edit blast radius further: the in-progress changes live as a per-Test draft and are invisible to consumers outside that Test until the draft is published as a new version in the library.

**Identity and references.** A canvas instance referencing a Published Function carries the library identifier, the pinned version, and the Function Block's own fields and output bindings; it does not carry a copy of the definition. Resolution for rendering or execution reads the definition from `(identifier, version)` in the library when the Block is drawn or run. An edit-mode draft additionally carries the embedded draft definition plus the upstream link tag. Local Function instances carry the full definition inline. The reference styles are visually distinguishable on the canvas through the lifecycle badge (local versus shared) and through a draft mark on the badge corner when an edit-mode draft is active.
:::

## Fix a missing version

::: basics
When the version of a Block is no longer in the library, the Block shows a red triangle and the Test cannot run. Open the Block and pick another version.

::: details
When somebody [deletes](05-function-library.md#delete-a-function-or-a-version) the version that a Block uses, WAVE does not save or run the Test. It never takes another version by itself.

The Block shows a red triangle before its `S` badge. Point to the triangle to see which version is missing. The window of the Block says `Version v1.4.2 is not available in the library. Pick an available version from the dropdown.`

To fix it:

1. Open the window of the Block. The Version list shows the missing number crossed out, with the word 'Missing'.
2. Pick another version. The list holds only versions that exist, each with its date. The latest one has the sign 'latest'.
3. Click 'Save'.

This is the only way to fix the Block. 'Edit' and 'Make Local…' are off, because there is nothing left to copy.

When somebody deleted the whole Function, the Block shows no red triangle, but WAVE does not save or run the Test. The [list of problems](../05-workbench/10-check-a-test.md#fix-the-problems) then says `This Function is no longer in the library.`

The window of the Block says the same, and no version is left to pick. Put another Block in its place, or [import](07-import-and-export.md) the Function again from a file that you exported before.

::: design
**REQ-3.1.2.2**

**Missing-version validation.** When a Test references a Published Function at a `(identifier, version)` where the version no longer exists in the library, the platform surfaces a distinct validation error (separate from "identifier not found") and blocks Run, Validate, and Save in the canonical validation pipeline. The Function Block on the canvas carries a missing-version alert; the configuration surface for that instance shows the pinned-but-absent version in strikethrough, lists the available versions, and offers a single recovery action: switch the pin to an available version. Detach is not a viable recovery for missing-version since detach requires the source definition to copy and the source definition is exactly what is gone.

'Edit' is disabled too when the pinned version is missing.

When the whole Function is gone from the library, the window of the Block says so and no version is left to pick: the author replaces the Block, or imports the Function again from an earlier export.
:::

## Make a Function Local again

::: basics
Click 'Make Local…' in the `⋮` menu of the Block to get a copy that belongs to your Test. The library stays as it is.

::: details
Use 'Make Local…' to take a Function in a new direction, away from the library. To improve the Function for everybody, [edit it](#edit-a-published-function) and publish a new version.

1. Open the `⋮` menu of the Function Block, or right-click the Block. 'Make Local…' is at the top, near 'Open'. A Block with a draft does not have it: publish or drop the draft first.
2. WAVE asks first. Click 'Make Local'.

WAVE copies the version that the Block uses into your Test. The badge changes from `S` to `L`. From then on, the copy and the library go separate ways:

- New versions in the library do not reach your copy.
- Your changes do not reach the library.
- The Function in the library and all its versions stay as they are.

'Cancel' changes nothing. `Esc` and a click outside do not close the window. If WAVE cannot make the copy, the window stays open and shows the error.

To use the published Function again, drag it from the library onto the canvas.

::: design
**The detach transition.** The inverse operation is the detach (also called "make local"). When an author wishes to fork a Published Function entirely out of the library context, they detach it: WAVE deep-copies the resolved version's definition out of the library and embeds the copy inline as a Local Function in the owning Test. The detached copy is fully editable and has no upstream link; the library entry and all its versions are unaffected. Detach is the path for "I want to take this Function in a fundamentally different direction without polluting the library entry"; edit mode is the path for "I want to evolve this library entry to its next version".

A Published Function instance on a canvas can be converted back into a Local instance via the "Make Local" affordance (kebab on the block and right-click context menu, top of the menu as a lifecycle group with "Open"). This operation deep-copies the published library entry's definition into the Test's storage as the block's inline content. The source library entry is not modified. The local copy has no upstream link - subsequent updates to the published Function do not flow into it; conversely, edits to the local copy do not propagate back. To re-attach, the user drops the Function from the library modal again.

The action opens a confirmation dialog (not a silent fork) so the consequence is explicit. On confirm the workflow block atomically swaps from Shared to Local: `functionLifecycle` becomes `local`, the `functionId` reference is cleared, and the deep-copied definition lands as `localDefinition`. The canvas block visual swaps `S` → `L`; a toast confirms.

A Function Block in edit mode has no 'Make Local…' entry: its menu holds 'Publish' and 'Drop changes' in place of 'Edit' and 'Make Local…'.
:::

::: design
## Design decisions

### Publish, versions and local copies

| ID | Decision |
|----|----------|
| CANVAS-219 | Publishing an edit-mode draft opens a three-option confirmation modal after the publish dialog (the dialog collects version / changelog / details per FN-VER-3..8; its Publish button opens this modal and never publishes in one shot). Footer-row layout: upload icon + "Publish a new version?" title + a mono version-transition line `<Function> · vA.B.C -> vX.Y.Z` (source muted, target in accent), a body paragraph ("permanently records vX.Y.Z in the library; can't be undone; doesn't affect other Tests; choose what happens to this instance"), a note box, then a single-row footer of three actions: `Cancel` (ghost) / `Publish and keep Old` (secondary) / `Publish and set New` (primary). |
| CANVAS-220 | Outcome semantics: "Publish and set New" re-pins this instance to the newly published version; "Publish and keep Old" switches this instance back to the source version; BOTH publish the new version to the library and exit edit mode. The note box copy is: "Set New moves this instance to vX.Y.Z. Keep Old switches back to vA.B.C. Either option publishes <new> and exits edit mode." |
| CANVAS-221 | Publishing never saves the Test. The modal carries no save-status line and is identical in draft-canvas and saved-Test contexts. The resulting version-pin change is a normal unsaved canvas edit the user saves whenever they choose. |
| CANVAS-222 | Publishing collapses the edit session in the undo history: every history entry that was an edit inside the published Function's body is removed from the stack, and a single "<Function> version changed (vA.B.C -> vX.Y.Z)" entry is appended at the tip. Unrelated edits keep their relative order. Undo from the tip reverts the instance to the prior pinned version as a clean published reference (the draft is not reachable); redo re-pins to the published version. Undo/redo only move the pin and never un-publish the library version. |
| FN-LC-1 | Function display name accepts any printable keyboard character (letters, digits, spaces, punctuation), capped at 32 characters. Uniqueness against the library is checked case-insensitively. The canonical identifier is a UUID assigned by the backend and never shown in the publish dialog UI. |
| FN-LC-2 | Version is a semver string. The publish-dialog Version field starts at `1.0.0` and takes any valid semver; Edit-mode publishing picks the version from a bump-target dropdown (FN-VER-4). |
| FN-LC-3 | Description, Tags, Changelog, and Details are first-class library-entry fields. Description pre-fills from the local Function's description. Tags blank on first publish (Local Functions don't carry tags). Changelog is required on every publish, the initial release included: its label carries the red `*` marker and Publish is disabled while it is blank (FN-VER-7); on a first publish it pre-fills "Initial release - <YYYY-MM-DD>". Details has no required state and starts empty on a first publish. |
| FN-LC-4 | The publish dialog footer carries a left-aligned plain-text note describing the outcome ("A new library Function will be created.") next to the Cancel + Publish actions. No banner, no top sub-description. |
| FN-LC-5 | On publish confirm: dialog closes, the Function Block on the canvas it sits in swaps from the L (local) badge to the S (shared) badge, and a toast confirms the publish. No multi-step confirmation screen. |
| FN-LC-15 | "Make Local" and the restored "Open" entry sit at the top of the Published-Function kebab as a lifecycle group, separated from the run / debug / clipboard / state / delete groups by a divider. The same two entries appear in the right-click context menu in the same order. "Make Local" carries a trailing ellipsis to signal it opens a confirmation dialog. Local Functions do NOT carry a "Make Local" entry (already local). |
| FN-LC-16 | "Make Local" opens a confirmation dialog (not a silent fork). Body: one-paragraph prose naming the Function (monospace pill) and stating the loss of upstream link, plus an amber callout reinforcing "library entry not modified". Footer: Cancel + Make Local (primary blue). On confirm: backend deep-copies the published definition into the Test's storage as local content; canvas block visual swaps S→L; a toast confirms. |
| FN-LC-17 | The Make Local confirmation dialog is reused for both the kebab trigger and the right-click context menu trigger (single component, single state). Closing via Cancel is a no-op; Escape and a click outside do not close the dialog. Closing via Make Local triggers the detach service call and closes the dialog only on success; on failure the dialog stays open and surfaces the inline error returned by the service. |
| FN-VER-1 | Edit-mode draft on a Published Function instance is marked by a small red SVG asterisk overlaid on the existing S badge, with the asterisk's visible center sitting on the badge's top-right corner. The S badge stays indigo. Asterisk: `#DC2626` light / `#F87171` dark, 14×14 wrapper centered via `transform: translate(50%, -50%)`, 3-layer drop-shadow halo (white in light, ink in dark). SVG path preferred over text `*` because text asterisks are top-heavy in their line box and cannot reliably center-align with the corner. |
| FN-VER-2 | Hovering the asterisk opens a shadcn-style tooltip titled "Edit-mode draft" with a body that explains the source version and points the user at the kebab-Publish and kebab-Drop changes affordances. Tooltip does NOT appear on the S badge itself (which keeps its existing "Shared Function" tooltip); appears only on the asterisk hit region. |
| FN-VER-3 | The publish modal opened from edit mode is a variant of the publish-to-library dialog. Locked target context chip at the top of the body (`<Function> · from edit mode · source vX.Y.Z`), read-only, indigo S-badge palette. No library-Function picker - source is always known from edit-mode context. No mode toggle: each entry point opens its own purpose-built dialog (Local "Publish to Library" → the regular publish-to-library dialog; edit-mode Publish → this modal). |
| FN-VER-4 | Version field in the edit-mode publish modal is a smart dropdown (NOT a free input). Trigger shows the auto-derived bump target with a color-coded bump chip - green PATCH, amber MINOR, red MAJOR. Trigger gains a red outline + faint red ring when the only valid target is MAJOR. Dropdown lists all three bump options plus a Custom section with a free-text input that accepts arbitrary semver including pre-release / build metadata. |
| FN-VER-5 | Bump options the current draft makes invalid are visually disabled in the dropdown and carry a trailing `(i)` info icon. Hovering `(i)` opens an inline tooltip explaining what specifically blocks that target. Tooltip positions below the dropdown row (not to the right) so it stays within modal bounds. Only one tooltip visible at a time at runtime. |
| FN-VER-6 | Custom-typed version in the Version field's Custom input is validated immediately against the same rule set as the dropdown options. Invalid typed version → red border + faint red ring on the input plus a plain-language inline error identifying the offending bump level and the reason. Publish disabled until the typed version becomes valid or the user picks an enabled dropdown option. |
| FN-VER-7 | Changelog is mandatory on edit-mode publish. Label carries a red `*` marker. Publish button visibly disabled (grayed, not just `aria-disabled`) until a non-empty Changelog entry exists, as on every publish (FN-LC-3). Every edit-mode publish creates a NEW version, and "what changed" is mandatory context for library consumers. Details carries no marker and never disables Publish. |
| FN-VER-8 | Description, Tags, and Details in the edit-mode publish modal pre-fill from the source version's metadata and remain editable. Details specifically becomes a full textarea here. Description and Tags are per-version, so editing during publish establishes the new version's values without altering the source version's record. |
| FN-VER-9 | When a Test references a Published Function at a version that no longer exists in the library, the backend surfaces a distinct validation error code (`missing_function_version`, distinct from `missing_function_id`). Run / Validate / Save all blocked at the canonical pipeline level. No silent fallback to latest. |
| FN-VER-10 | Canvas-block visualization for missing-version: reuse the existing red-triangle validation alert (`node-validation-alert.tsx`) in the status-bar left, immediately before the S badge. Tooltip identifies the missing version and points to the config modal as recovery ("Pins vX.Y.Z, not in library. Open config to pick another version."). |
| FN-VER-11 | Non-edit-mode Published config modal on a missing-version instance: destructive banner at top ("Version vX.Y.Z is not available in the library. Pick an available version from the dropdown."), red-bordered Version trigger with strikethrough + destructive "Missing" chip, dropdown lists ONLY available versions (no "Currently pinned" section - missing is already surfaced in trigger + banner). Per-row order: version, date, optional `latest` chip. Make Local kebab entry disabled when source version is missing (no source definition to copy). Single recovery: pick a valid version + Save. |

### Publish from an open Function

| ID | Decision |
|----|----------|
| VIEW-6 | Publish button in the drilled-in edit-mode chrome = primary blue, rightmost in the edit cluster (after Drop changes, before the splitter), Upload icon; added unconditionally to the shared chrome |
| VIEW-7 | Library-View publish = single-outcome confirm (Cancel + Publish); the View switches to the newly published version. In-Test publish keeps the three-option re-pin dialog |
| VIEW-9 | No-backports is per-major: a published target must exceed the latest of the same major line; edit-publish stays in the source's major (patch/minor); any version is editable (source is never gated) |
:::
