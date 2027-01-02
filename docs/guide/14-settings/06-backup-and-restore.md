# Backup and restore

::: basics
A backup is one file with the parts of your WAVE that you select, such as your Tests, Suites and Functions. Use it to get your work back after a loss, or to move it to another WAVE.

You find it in 'Settings > Backup'.

::: details
A backup is one `.zip` archive with the parts of WAVE that you select. Use it to recover from a loss, or to move your work to another installation. It helps most when you work alone, without a shared repository.

A backup does not hold past runs with their reports and artifacts. It does not hold the settings in the [config file](01-config-file-and-data-folder.md) either.

To move items of one kind only, use [Import and export](../10-organize-tests/05-import-and-export.md).

The page 'Settings > Backup' has three sections:

| Section | What you do there |
|---|---|
| Create Backup | Make a backup now and download it. |
| Restore from Backup | Bring back what a backup holds. |
| Periodic Backup | Let WAVE make backups on a schedule. |

::: design
Backup and restore operations provide disaster recovery and migration of a whole WAVE. Unlike entity-level import/export, which operates on one entity type at a time, a backup is one archive holding the parts an administrator selects, with a manifest. Settings has one Backup item, whose page holds three sections - Create Backup, Restore from Backup and Periodic Backup (REQ-5.2.1.42).

A backup does not hold past runs with their reports and artifacts, nor the settings in the config file.

One page with three sections: Create Backup, Restore from Backup and Periodic Backup (SETTINGS-2).
:::

## Create a backup

::: basics
Under 'Create Backup', select what you want to keep. Then click 'Create & Download', and your browser downloads the backup.

Unless you choose otherwise, the backup does not hold your secret values.

::: details
1. Under 'Create Backup', select the parts to include.
2. Choose the format, the compression and what happens to secret values.
3. Click 'Create & Download'.

At first, no part is selected, and 'Create & Download' is off. Click 'Select all', or select each part on its own:

| Part | What the backup holds |
|---|---|
| Tests | Each Test with its version history and its own test data files. |
| Suites, Regressions | Each one with its version history. |
| Functions | Each Function with all its versions. |
| Environments, Profiles, System Variables | Each one. |
| SSH Hosts | The list of [trusted SSH hosts](02-trusted-ssh-hosts.md). |
| Additional Certificates | The [certificates](03-certificates.md) that you added in Settings. |

These settings say how WAVE writes the backup:

| Setting | Choices | At first |
|---|---|---|
| Format | YAML or JSON, for the files in the archive. | YAML |
| Compression | None (Stored), Deflate, Bzip2 or LZMA. | Deflate |
| Compression Level | From 1 to 9, for Deflate and Bzip2. | 6 |
| Secret values | 'Mask', 'Keep encrypted' or 'Decrypt'. | Mask |

The choice under 'Secret values' covers every secret in the backup, such as the credentials of profiles and the secret variables. With 'Mask', the backup holds no secret value, so a restore into an empty WAVE cannot bring one back. [The secret key](../07-secrets/02-secret-key.md#secrets-in-an-export) explains when to use the other two.

::: design
**REQ-5.2.4.9.2** Backup contents and restore order

A backup holds what the administrator selects, each part a choice of its own:

| Group | Part | What the archive holds |
|---|---|---|
| Shared work | Tests | Each test document with its version history and the test's own test data files |
| Shared work | Suites, Regressions | Each document with its version history |
| Shared work | Functions | Each Function's export document with its full version history |
| Shared work | Environments, System Variables, Profiles | Each document; profile credentials and secret variables follow the secrets handling |
| Shared work | SSH Hosts, Additional Certificates | The trusted SSH hosts list (REQ-4.5.14) and the Additional Certificates (REQ-4.5.16) |

The administrator chooses the inner format (YAML or JSON), the compression (Stored, Deflate, Bzip2 or LZMA, with a level for the two that take one) and the secrets handling (mask, keep encrypted or decrypt, applied to every secret carrier in the archive).

On the page, Create Backup starts with no part selected, and Select all picks every part. It starts with the format YAML, Deflate at level 6 and masked secrets. A backup with masked secrets holds no secret value, so a restore into an empty WAVE cannot bring one back.
:::

## Restore a backup

::: basics
Under 'Restore from Backup', choose the backup file. WAVE first shows what the restore will do, and changes nothing yet. Select the parts that you want, then click the 'Restore' button.

A restore has no undo.

::: details
1. Under 'Restore from Backup', click the box to choose a `.zip` backup, or drop the file on it.
2. Read the [preview](#read-the-preview).
3. Select the parts to restore. At first, every part of the backup is selected.
4. When the preview shows conflicts, choose 'Skip', 'Overwrite' or 'Rename'. 'Skip' is chosen at first. See [When an item is already here](#when-an-item-is-already-here).
5. When the preview shows fixable items, turn on 'Auto-repair fixable entities' to let WAVE repair them.
6. Click the 'Restore' button.

With 'Overwrite', WAVE asks first when a selected part has a conflict: `Overwrite conflicting entities?`. Click 'Overwrite' to start the restore. 'Cancel' keeps the preview and all your choices.

WAVE restores the parts in a fixed order, so that each item finds the items it uses:

1. System variables
2. Environments
3. Profiles
4. Functions
5. Tests
6. Suites
7. Regressions
8. SSH hosts
9. Additional Certificates

Secret values in the backup follow the same rule as in every import. See [The secret key](../07-secrets/02-secret-key.md#secrets-on-import-and-restore).

### After the restore

The result has one line for each part, with the number of items that are `imported`, `skipped` and `failed`. Open a line to see the name of each skipped or failed item, with the reason. A part with a failed item is open from the start.

The preview then loads again, also after a restore that failed. It shows your WAVE as it is now. After a restore that completes, all its rows are closed.

A restore has no undo. When one item fails, the items that WAVE restored before it stay.

### How long WAVE keeps the file

Your browser sends the backup file to WAVE once. When you change a choice, it sends only the choice. WAVE keeps the file in a private place, outside the data folder.

WAVE deletes the file in these cases:

- You clear the file, choose another one or leave the page.
- Nothing has used the file for 30 minutes.
- WAVE stops.

When you change a choice or restore after WAVE deleted the file, the page sends the file again by itself. You see no error.

::: design
**REQ-5.2.4.9.2**

Restore follows a validate-then-apply pattern. Uploading an archive shows a preview: the backup's details and, per part, the total, ok, conflict, fixable and fatal counts and, by name with the reason, every conflict and every fatal entry (REQ-5.2.4.9.6). The administrator selects the parts to restore - every part present is selected - chooses one conflict resolution (skip, overwrite or rename) and optionally auto-repair. Restore applies parts in dependency order: system variables, environments, profiles, Functions, tests, suites, regressions, SSH hosts and Additional Certificates. Fatal entries are always skipped, counted and named. Test data files are written under the restored test's identity, an overwritten test keeping only the archive's files.

Skip is chosen at first, and auto-repair is off.

**REQ-5.2.4.9.6** A restore never stops halfway

**One upload**: The administrator's browser sends the archive once. The server keeps it in private temporary storage of its own, outside the data folder, and answers with a reference; every later preview and the restore send that reference with the selections and never the archive again, so changing a selection costs no new upload. The kept archive is dropped when the administrator clears the file, picks another one or leaves the page, when it has not been used for thirty minutes, and when the server stops. When the server no longer knows a reference, the page sends the archive again on its own and repeats the request, and the administrator sees no error. A client that restores in one call sends the archive with the request itself, and nothing is kept.

**No transaction across entries**: A restore is not atomic across entries and has no undo: entries restored before a failing one stay restored.
:::

## Read the preview

::: basics
The preview shows a table with one row for each part of the backup. It counts what WAVE can restore, what is already here, and what WAVE cannot restore. Open a row to see the names and the reasons.

::: details
The preview shows the details of the backup and a table with one row for each part. The restore does exactly what the preview shows.

| Column | What it counts |
|---|---|
| Total | All items of the part. |
| OK | Items that WAVE can restore as they are. |
| Conflicts | Items that are already in your WAVE, by identifier or by name. |
| Fixable | Profiles without a type. WAVE gives them the type `custom` when you turn on 'Auto-repair fixable entities', and leaves them out when you do not. |
| Errors | Items that WAVE cannot restore. It always leaves them out. |

Click the name of a part to list its conflicts and errors, each with its name and the reason. Errors come first. A part with an error is open from the start, and a part opens when a new preview gives it its first error. A part with nothing to list does not open.

The preview changes when you select other parts, choose another way to handle conflicts, or turn auto-repair on or off. You cannot click 'Restore' while the new preview loads. The choices for conflicts and auto-repair stay on the page until you clear the file.

Two rules hold for a part that you do not select:

- Its row still shows how the part would restore.
- The selected parts do not count on its items. A Test that needs a Function from it shows an error when your WAVE does not have that Function.

::: design
**REQ-5.2.4.9.6**

**One plan**: From the archive, the selected parts, the conflict resolution and the auto-repair choice the system computes one restore plan: for every entry whether it is new, a conflict, fixable or fatal, where it lands and why. The preview shows that plan and the restore applies the same plan, so what the administrator saw is what happens. The preview is computed again whenever a selection changes. A part that is not selected is still shown as it would restore, and selected parts never count on entries of a part that is not selected.

Only a profile without a type is fixable. Auto-repair gives it the type `custom`.
:::

## When an item is already here

::: basics
An item of the backup can already be in your WAVE. Then choose one of three ways: skip it, overwrite the item here, or add it beside the item here.

::: details
An item is a conflict when your WAVE has an item with the same identifier. It is also a conflict when another item of the same type has the same name. WAVE compares names in the same way as when you create an item.

An item that this restore wrote earlier counts as here too. Two items of one backup never overwrite each other.

You make one choice for all conflicts of a restore:

| Choice | What WAVE does | What the restored items that use it point at |
|---|---|---|
| Skip | Writes nothing. The item here stays as it is. | The item here. |
| Overwrite | Writes the content of the backup over the item here. The item here keeps its identifier. | The overwritten item. |
| Rename | Adds the item of the backup beside the one here. It keeps its name when that name is free. Otherwise, it gets the next free name with a number. It also keeps its identifier when that is free, and gets a new one when it is not. | The renamed copy. |

Some items have rules of their own:

- **Functions**: 'Overwrite' joins the versions of both. A version that only your WAVE has stays. An import of a Function works the same way: see [Import and export Functions](../08-functions/07-import-and-export.md).
- **Tests**: After 'Overwrite', the Test has only the test data files of the backup. WAVE never replaces a Test that is running or paused.
- **Profiles**: 'Overwrite' also works for a profile that is in use.
- **System variables**: WAVE takes them all as one item, which is a conflict when this WAVE has any system variable. 'Skip' then leaves out all the variables of the backup. 'Overwrite' and 'Rename' both add them, and replace each one here that has the same name.
- **SSH hosts**: WAVE knows them by host, port and key type. Only 'Overwrite' replaces the key of a host that is here.
- **Additional Certificates**: WAVE knows them by fingerprint. It always skips one that is here.
- **The environment `Local`**: Your choice changes nothing for it. When its description and tags are the same in both, WAVE skips it. When they differ, your `Local` gets those of the backup, and the result counts it as imported. A restore never makes a second `Local`.

The identifier of an item can match one item here, and its name another one. WAVE then takes the item with the same identifier. It refuses an 'Overwrite' that would give this item a name that another item has.

::: design
**REQ-5.2.4.9.5** Restored items keep their identity

**Conflicts**: An entry conflicts when the installation already holds an item with the same identifier or, failing that, another item of the same type with the same name. Names are compared the way each type compares them when an item is created, and items written earlier in the same restore count as present. The administrator makes one choice for every conflict of the restore:

| Resolution | What is written | Identity | What later parts point at |
|---|---|---|---|
| Skip | Nothing | The item here is untouched | The item here |
| Overwrite | The backup's whole content over the item here: the item with the same identifier, else the one with the same name | The item here keeps its identifier | The overwritten item |
| Rename | The backup's item beside the one here, under its own name when that name is free, otherwise under the next free numbered name | Its own identifier when that is free, otherwise a new one | The renamed copy |

When the identifier and the name of an entry point at two different items here, the item with the same identifier is the target, and an overwrite that would give it a name another item holds is refused.

An overwritten Function merges versions as a Function import does ([Import and export Functions](../08-functions/07-import-and-export.md)), so versions held only by the installation survive. An overwritten test keeps only the archive's test data files.

**Parts without identifiers**: System variables are identified by name, trusted SSH hosts by host, port and key type, and Additional Certificates by fingerprint. They keep their own conflict rules, and the rename choice never renames them.

System variables are one entry of a restore, a conflict as soon as this WAVE has any system variable. Skip leaves out all the variables of the backup. Overwrite and Rename both add them, and replace each one here that has the same name. For an SSH host that is here, only Overwrite replaces its key. An Additional Certificate that is here is always skipped.

**REQ-4.7.10** Built-in Local Environment

**In a Restore**: The backup's Local, matched by its fixed identifier or by the name `Local`, meets this WAVE's Local the same way whatever conflict choice the person picked (Skip, Overwrite or Rename). When its description and tags equal this WAVE's Local, it is skipped and the result lists it as skipped with `Already in this WAVE`. When its description or tags differ, this WAVE's Local takes the backup's description and tags, keeps its identifier, name and creation time, and the result counts it as imported, as an overwritten item. A restore never makes a copy of Local such as `Local (2)`, and never changes Local's identifier or name.
:::

## What a restored item keeps

::: basics
Each item comes back as it was, with its history and its links. A Suite still points at its Tests, and a Test at its Functions.

::: details
A backup that you restore into an empty WAVE gives back the same work, except for [secret values](#create-a-backup) that the backup masks. These things come back with a Test, a Suite, a Regression, a Function, an environment or a profile:

- Its identifier, name, description and tags.
- Its version, its version history and its dates. A Function keeps every version.
- Its links to other items.

WAVE keeps each link right, also when an item gets a new identifier in the restore:

| Item | What it points at |
|---|---|
| Test or Function | The Functions and the profiles that its Blocks use. |
| Profile | The environments that it holds values for. |
| Suite | Its Tests. |
| Regression | Its Suites, also in its version history. |

::: design
**REQ-5.2.4.9.5** Restored items keep their identity

A restore brings each item back as itself. Tests, suites, regressions, environments, profiles and Functions keep the identifier they had when the backup was made, with their name, description, tags, version, version history and timestamps, and a Function keeps every version. Items point at each other by identifier - a test at the Functions and profiles it uses, a suite at its tests, a regression at its suites, a profile at the environments it holds values for - so keeping identity is what keeps every link of a restored workspace intact. A backup restored onto an empty installation gives back the same workspace.

**Links follow**: Parts are applied in dependency order, and each part records where every one of its entries landed. Every later part is rewritten through that record before it is checked and written: Function references anywhere in a test workflow or a Function body, including local Function bodies and edit-mode drafts; the profile bindings of blocks; the environments a profile holds values for; the tests of a suite; the suites of a regression and of its version history. A test's data files are written under the identity the test ended with.
:::

## What WAVE cannot restore

::: basics
Some items cannot come back, for example a Test that uses a missing Function. WAVE leaves out only that item, tells you the reason, and goes on with the next one.

::: details
WAVE restores each item on its own. When one fails, WAVE goes on with the next item and the next part. A new item that fails leaves nothing behind.

An item must pass the checks of its own first save. A Test needs every Function that it uses, in the version that it uses. A Function needs the Functions that it uses, and they must not use each other in a circle. A Regression needs its Suites.

The preview writes `Cannot be restored.` before the reason, and the result writes `Not restored.` there.

In these reasons, `{type}` is the kind of the item, such as Test or Suite.

| Reason | What it means |
|---|---|
| `Has no name` | The item has no name. |
| `Has no type` | The item has no type, and auto-repair was off. Only the result shows this reason. |
| `Holds no variables` | The system variables in the backup hold no variable. |
| `Uses Function "{name}", which is not in the backup or in this WAVE` | A Function that the item uses is missing. The name is the one on the canvas. Without such a name, the reason starts with `Uses a Function`. |
| `Uses Function "{name}" {version}, which is not in the backup or in this WAVE` | The version of the Function that the item uses is missing. |
| `Uses a Suite that is not in the backup or in this WAVE` | A Suite of the Regression is missing. |
| `Circular Function reference: A -> B -> A` | The Functions use each other in a circle. |
| `The Test here is running` | The restore would overwrite a Test that is running or paused. |
| `The backup holds another {type} with this name` | Two items of the backup have one name. The reason can also say `with this ID`. |
| `Several {type}s here have this name` | More than one item in your WAVE has the name. |
| `Another {type} here has this name` | 'Overwrite' would give the item a name that another item has. |
| `Block "{Block name}": {message}` | A Block fails a check of the save. The message says what is wrong. It stands alone when it is not about one Block. |
| `Unreadable key` | WAVE cannot read the key of the SSH host. |
| `Not a valid certificate` | The entry is not a valid certificate. |
| `Cannot be read` | WAVE cannot read a file in the archive. The list shows the name of that file. |
| `Could not be written: {error}` | The item failed while WAVE wrote it. |

A reason that says only `in this WAVE` can mean that the backup has the missing Function or Suite. It will not be in your WAVE after this restore, for example because you did not select its part. The result always says only `in this WAVE`.

Conflicts and skipped items show one of two reasons:

| Reason | What it means |
|---|---|
| `Already in this WAVE` | The same item is here, with the same identifier. System variables, SSH hosts and certificates that are here also show it. |
| `Name already in use` | Another item here has the name. |

::: design
**REQ-5.2.4.9.6**

**Isolation**: Each entry is applied on its own. An entry that fails, at its checks or while it is written, is reported as fatal and the restore continues with the next entry and the next part; the response always carries the result of every selected part. A new entry that fails leaves nothing behind.

**REQ-5.2.4.9.5**

**What may be written**: An entry is restored only when the rules of its own first save hold after the planned restore: a test passes its save validation, which includes that every Function it uses is present in the pinned version; a Function's references resolve and form no cycle; a regression's suites exist. Guards that protect an item against in-place edits do not apply to a restore, so a profile in use can be overwritten. A test that is running or paused is never replaced. Entries of one archive never overwrite each other. An entry that fails any of these is fatal (REQ-5.2.4.9.6).

**REQ-5.2.4.9.6**

**Named entries**: The preview lists, per part, every conflict and every fatal entry by name with its reason, fatal entries first. The result lists, per part, every skipped entry and every entry that could not be restored, by name with its reason. Each reason is one of a fixed set of plain statements about the entry: that it is already here, that its name is in use, that another entry of the backup or several items here share its name or identifier, that it has no name, that it has no type, that it holds no variables, that the name it would take belongs to another item here, that it uses something that is neither in the backup nor in the installation, that it is part of a circular Function reference, that the item here is running, that it fails its own save rules, that its host key cannot be read, that it is not a valid certificate, or that it could not be written. An archive member that cannot be read is a fatal entry of its part, named by its file name in the archive. On the page, the line of an entry that cannot be restored states that outcome before the reason.
:::

## Back up on a schedule

::: basics
Under 'Periodic Backup', WAVE can make backups by itself. Turn it on, say when and where, and click 'Save'.

::: details
Turn on 'Enable periodic backups', fill in the settings, and click 'Save'. A change has no effect before you save it. 'Cancel' and 'Save' are on the line of the heading 'Periodic Backup', and work as on every page of [Settings](index.md).

| Setting | What it does | At first |
|---|---|---|
| Cron Expression | Says when WAVE makes a backup, in UTC. It has five fields: minute, hour, day, month and weekday. For example, `0 2 * * *` means each day at 02:00. The page checks the expression and shows it in words. It is required. | Empty |
| Parts | The parts to include, as in [Create a backup](#create-a-backup). | All parts |
| Format, Compression, Compression Level, Secret values | The same choices as in [Create a backup](#create-a-backup). | The same as there |
| Max Backups to Keep | How many backups stay in the folder, 1 or more. WAVE deletes the oldest one first. | 5 |
| Save Directory | The folder for the backups. | `~/wave-backups` |

`~` is the home folder of the account that WAVE runs under. A relative path starts there too. WAVE refuses the data folder and every folder inside it.

The name of a backup holds its date and time in UTC, such as `wave-backup-20260301-020000.zip`. WAVE counts every file with a name of the form `wave-backup-*.zip` in the folder, and deletes the first ones by name. So do not keep other backups there, such as one that you downloaded from this page.

While the schedule is on, the section shows when the last run was and how it ended. 'Next Run' shows the time of the next backup twice, in UTC and in the time zone of your browser:

```
Next Run   2026-03-01 02:00 (UTC)
           2026-03-01 04:00 (Europe/Bucharest)
```

When you turn the schedule off and save, WAVE forgets all the other settings of the section. When you turn it on again, you start from the defaults. The record of the last run stays.

The schedule belongs to this WAVE alone, and a backup does not hold it. WAVE keeps it in its config file, together with the time and the result of the last run. When WAVE cannot write that record, the backup is still made, and the server log says that the result was not recorded.

::: design
**Periodic Backup**: A schedule creates backups automatically. Its configuration - the cron expression, evaluated in UTC (validated, with a human-readable translation), the parts to include, the format, compression, the secrets handling, the number of backups to keep (the oldest is deleted first) and the save folder - is stored in the installation's config file and changes only when the administrator saves the Periodic Backup section (REQ-4.7.20). A scheduled backup is written under a temporary name and renamed when complete, so the folder never shows a partial backup. The schedule state shows whether it is on, the last run's outcome and the next run time, sent as a UTC instant, which the page shows in UTC and in the browser's time zone (REQ-4.7.20).

- **REQ-5.2.4.9.3** Backup protection
- **REQ-5.2.4.9.4** Config file backup and restore
- **REQ-4.7.20** Periodic backup schedule

The periodic backup schedule is one of this WAVE's own settings and lives in its config file (REQ-4.7.17). A backup serves the case where one person works without a shared repository, so the schedule and the archives it writes stay with this WAVE. The save folder defaults to wave-backups in the home folder of the account WAVE runs under; a folder that starts with the home marker or is given as a relative path starts at that home folder, and a folder that is the data folder or inside it is refused, so backups never land in the shared work they protect.

The Periodic Backup section of Settings > Backup has Cancel and Save like every settings page (REQ-4.7.16). Turning the schedule off and saving discards every other value, because the page hides them (REQ-4.7.16), so turning it back on starts from the defaults; the record of the last run stays. After each scheduled run WAVE records the time and the result in the config file; when that record cannot be written, the backup itself still completes and the server log says the result was not recorded.

While the schedule is on, the section shows the label `Next Run` once, followed by the next run time as `{YYYY-MM-DD HH:MM} (UTC)`, and under it, aligned with the UTC time, the same instant in the browser's own time zone as `{YYYY-MM-DD HH:MM} ({IANA zone})`, for example `(Europe/Bucharest)`; both zone parts are in the muted text color. A browser in UTC shows the same time on the second line, with its own zone name. The times carry no seconds and no raw offset, whichever UTC form the server sends.

The Cron Expression has five fields: minute, hour, day, month and weekday, such as `0 2 * * *`, and is required. At first, the schedule includes all parts, keeps 5 backups (1 or more), and has the format YAML, Deflate at level 6 and masked secrets.

A scheduled backup has the name `wave-backup-{YYYYMMDD}-{HHMMSS}.zip`, in UTC. The limit counts every file `wave-backup-*.zip` in the save folder, and WAVE deletes the first ones by name. The file of Create Backup is `wave-backup-{YYYY-MM-DD}.zip`, so it counts too when it is in the save folder.
:::

::: design
## The page and its API

**Backup API**: A dedicated route prefix holds the operations: creating a backup (returns the archive as a download), keeping an uploaded archive for the restore in progress and dropping it again, validating an archive (returns the preview), restoring from an archive (applies it with conflict resolution) and reading and saving the periodic schedule.

**Reuse of Import/Export Infrastructure**: Backup reuses the per-entity serialization and validation of the entity-level import/export services, including the Function export document with its full version history and the dependency-first Function commit. Each part within the archive goes through the same classification (ok, conflict, fixable, fatal) established for entity imports, and every secret value restored follows the one import rule (REQ-4.5.19).

| Element | Component | Customization |
|---------|-----------|---------------|
| Part selector | `checkbox` | BACKUP-1 |
| Format | `select` | YAML / JSON |
| Compression method | `select` | None (Stored) / Deflate / Bzip2 / LZMA |
| Compression level | `slider` | 1-9 |
| Secret values | `radio-group` | EXPORT-4 |
| Create button | `button` | "Create & Download" |
| Upload zone | `button` with the shared file drop behavior | Click or drop a .zip backup |
| Part summary | `table` | BACKUP-2, BACKUP-3, BACKUP-9 |
| Auto-repair toggle | `switch` | "Auto-repair fixable entities" |
| Conflict resolution | `radio-group` | Skip / Overwrite / Rename |
| Overwrite confirmation | Shared confirmation dialog | BACKUP-8 |
| Periodic Backup actions | `button` pair | Cancel and Save on the heading line (SETTINGS-21) |

## Design decisions

| ID | Decision |
|----|----------|
| BACKUP-1 | The part list of Create Backup and Periodic Backup shows only parts a backup holds, each a working checkbox, none disabled, in three columns: Tests, Environments, Profiles / Suites, Regressions, Functions / System Variables, SSH Hosts, Additional Certificates |
| BACKUP-2 | In the restore preview a part with conflicts or fatal entries opens to list them. The chevron sits inside the Type cell, before the part name, and the chevron and the part name form one button; a part without entries leaves the chevron's place empty, so the names line up. A part starts open when it has a fatal entry, and opens when a new preview gives it its first fatal entry; a part the administrator opened or closed keeps that choice until the file is cleared, a restore completes or a new preview changes whether the part has a fatal entry. Every row closes when a restore completes. The open rows belong to the uploaded file and end with it; they are not a layout choice kept for the browser session |
| BACKUP-3 | An entry line is a status icon, the item name and the reason in muted text; fatal entries first; the list is as high as six one-line entries, then it scrolls inside its border, and a long name or reason wraps. The status icons use the status color tokens (success for OK, warning for a conflict, info for fixable, destructive for fatal, muted for skipped) and come from one icon set shared by the table header and the entry list |
| BACKUP-4 | The restore result keeps one line per part and opens the same way to list skipped and fatal entries; a part with a fatal entry starts open |
| BACKUP-5 | The preview follows the ticked parts, the conflict choice and auto-repair, and is read again when a restore ends, whether it completed or failed, so it shows this WAVE as it is after the restore; Restore is disabled while a newer preview loads. The conflict choice and the auto-repair switch, once shown for an uploaded file, stay shown until the file is cleared. The backup file is sent to the server once: a change of a ticked part, of the conflict choice or of auto-repair, a Restore, and the preview read after a restore send the choices only |
| BACKUP-6 | Reasons are a closed set, shown word for word. A conflict that is skipped reads `Already in this WAVE` (same ID; also System Variables, an SSH host or a certificate that is here) or `Name already in use` (same name, other item). A fatal entry reads one of: `Has no name`; `Uses Function "<name on the canvas>", which is not in the backup or in this WAVE` when the Function is in neither, and `Uses Function "<name on the canvas>", which is not in this WAVE` when it is in the backup but will not be here after this restore, and always in the result (`Uses a Function that is not ...` when the item has no name on the canvas); `Uses Function "<Function name>" <version>, which is not in the backup or in this WAVE`, with the result and the in-the-backup-but-not-here variant ending `..., which is not in this WAVE`; `Uses a Suite that is not in the backup or in this WAVE` when the Suite is in neither, and `Uses a Suite that is not in this WAVE` when it is in the backup but will not be here after this restore, and always in the result; `The <Type> here is running` (Type = Test); `The backup holds another <Type> with this name` or `The backup holds another <Type> with this ID`; `Several <Type>s here have this name`; `Circular Function reference: A -> B -> A` (Function names joined by ` -> `, with no angle brackets); `Could not be written: <error text>`; `Block "<block name>": <message>` for any other save-validation finding of a Test or Function with a block, and `<message>` alone when it names no block; `Has no type` (in the result, with auto-repair off); `Holds no variables` (a System Variables document without variables); `Another <Type> here has this name` (Overwrite when the name belongs to a different item than the target); `Unreadable key` (an SSH host entry); `Not a valid certificate`; `Cannot be read` (an archive member that cannot be parsed; the entry is named by its file name in the archive). `<Type>` is the singular the app uses: Test, Suite, Regression, Environment, Profile, Function |
| BACKUP-7 | Preview rows and result lines list the parts in the part list's order |
| BACKUP-8 | Restore asks before it overwrites. When the conflict choice is Overwrite and a ticked part has a conflict, the Restore button opens the shared confirmation dialog in its overwrite look: title `Overwrite conflicting entities?`, body `The ones in this WAVE get the backup's content. This cannot be undone.`, buttons `Cancel` and `Overwrite`. Overwrite starts the restore; Cancel closes the dialog and leaves the preview and every choice as they were. With Skip, with Rename, and with Overwrite when no ticked part has a conflict, Restore starts without asking. The dialog follows the preview on screen, which a restore renews (BACKUP-5), so a second Restore asks about the entities the first one wrote |
| BACKUP-9 | The page words an entry that cannot be restored the same way everywhere. The preview column for them is `Errors`. The result counts them as `N failed`, beside `imported` and `skipped`. Their entry line states the outcome before the reason: `Cannot be restored. <reason>` in the preview and `Not restored. <reason>` in the result. Conflict lines and skipped lines show the reason alone |
:::
