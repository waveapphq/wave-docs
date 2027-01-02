# Connection profiles

::: basics
A connection profile keeps the values that you need to connect to a system, such as a host, a port, a user name and a password. You set them once and use them in many Tests.

The profiles are on the page 'Profiles', under 'LIBRARY' in the [sidebar](04-find-your-way-around.md#use-the-sidebar).

::: details
A connection profile is a named set of parameters for one external system. For a database, these are values such as the host, the port, the user name and the password. The Blocks of your Tests read their connection values from it, so you do not type them again in each Test.

- A profile has a [type](#choose-a-type), such as `database` or `ssh`, which gives it its first parameters.
- Each parameter holds [one value for each environment](#set-values-for-each-environment).
- A Block uses the values of a profile in [expressions](#use-a-profile-in-a-block).

All profiles are on the page 'Profiles', under 'LIBRARY' in the [sidebar](04-find-your-way-around.md#use-the-sidebar).

::: design
**REQ-4.7.4** Profile management UI

The Profile Management interface enables users to create, configure, and maintain connection profiles that encapsulate reusable connection configurations for external systems. Profiles live in the LIBRARY section of navigation, providing a centralized repository for connection definitions used across tests and workflows.

**Route Configuration**: The Profiles page is accessible at `/profiles` in the LIBRARY section of navigation. The page follows standard navigation patterns with sidebar visibility and breadcrumb context.
:::

![The window of a database profile with its values for Staging and the password masked](pictures/connection-profile.webp)

## Find a profile

::: basics
The 'Profiles' page lists all profiles. Search by name, or filter by type and tags. Click the pencil icon in a row to change a profile.

::: details
The list shows these columns:

| Column | What it shows |
|---|---|
| Name | The name of the profile. You can sort by it and search in it. |
| Type | The type, such as `database`, `ssh` or `http`. You can filter by it. |
| Tags | The tags of the profile. You can filter by them. |
| Environments | How many environments have values. A warning sign shows when an environment has none. |
| Usage | How many Tests use the profile. |

The pencil icon in a row opens the profile. The `⋮` menu beside it has 'Export', 'Duplicate' and 'Delete'. To work with several profiles at once, click 'Mass Action', which has the same three. [Lists](10-organize-tests/01-lists.md) tells how to search, sort and select rows.

The buttons 'Import' and 'New Profile' are at the top of the page. See [Import and export](10-organize-tests/05-import-and-export.md).

A profile has no status, because a profile does not run.

::: design
**REQ-4.7.4**

**Profiles List Page**: The main entry point displays all profiles in a paginated table following the standard LIST pattern established by other entity management screens. The table presents essential profile information enabling users to identify, filter, and manage their connection configurations.

| Column | Content | Behavior |
|--------|---------|----------|
| Name | Profile display name | Sortable, searchable |
| Type | Profile type badge (database, ssh, http, etc.) | Filterable by type |
| Tags | Tag badges | Filterable |
| Environments | Count of environments with values, with a warning when an environment has none | Shows missing values |
| Usage | "N tests" count | Determines edit/delete constraints |
| Actions | Edit button + kebab menu | Duplicate, Delete in menu |

The page header contains the title "Profiles" and a "New Profile" button that opens the creation modal. Unlike execution entities (Tests, Suites, Regressions), profiles have no Status filter since they do not execute. Mass Action offers Export, Duplicate and Delete (PROFILE-5).

The menu of a row also has 'Export'.

| Element | Component | Customization |
|---------|-----------|---------------|
| Table | `table` | Name, Type, Tags, Environments, Usage, Actions columns |
| Type badge | `badge` | Profile type (database, ssh, http, etc.) |
| Tags | `badge` | Multiple tag badges per row |
| Usage | text | "N tests" count |
| Actions | `button` + `dropdown-menu` | Edit (pencil) + kebab (Duplicate, Delete) |
| Filters | `input`, `popover` + `command` | Search, Type dropdown, Tags multi-select |
:::

## Create a profile

::: basics
Click 'New Profile'. Type a name, choose a type, fill in the values, and click 'Create'.

::: details
1. On the 'Profiles' page, click 'New Profile'.
2. Type a name. You can add a description, and tags to find the profile later.
3. Choose the [type](#choose-a-type).
4. Choose an environment, and fill in the values of the parameters for it.
5. Click 'Create'.

To add a parameter, click 'Add' above the table. Each parameter is a row with these fields:

| Field | What it is |
|---|---|
| Name | The name that you use for the value in expressions. |
| Type | String, Integer, Float, Boolean, Array, Map or Table. See [Value types](06-variables/05-value-types.md). |
| Secret | A checkbox under the lock icon. See [Secret values](#secret-values). |
| Value | The value for the environment that you chose. |

The trash icon at the end of the row deletes the parameter.

**What you must fill in.** The profile needs a name, and so does each parameter. You can leave every value empty. A message under the field tells you about a missing name or a wrong value, such as a port out of range.

The name of a parameter starts with a letter or `_`, and holds only letters, digits and `_`. Two parameters of a profile cannot have the same name, and neither can two profiles.

**When you edit a profile**, the window has 'Save Changes' in place of 'Create', and 'Delete Profile' at the left.

On a low screen, the whole window scrolls. Scroll down to reach the buttons at the bottom.

'Create' and 'Save Changes' work only after you changed something. When you close the window with changes that you did not save, WAVE [asks first](05-workbench/05-block-window.md#close-a-window).

::: design
**REQ-4.7.4**

**Profile Create/Edit Modal**: The configuration modal provides a compact form layout approximately 460 pixels wide. The header displays "Create Profile" or "Edit Profile" with a close button. The body organizes configuration into metadata and configuration sections. The modal uses the shared blocking window (REQ-5.2.1.6 Shared Blocking Window in the design system): a form taller than its height limit scrolls inside it as a whole, the footer with it, so Save is reached by scrolling on a low screen. The Copy Values window uses the same shared window.

**Metadata Section**: The top section captures profile identity:
- Name and Description inputs displayed side-by-side
- Type selector (dropdown) for selecting profile type - only editable during creation, locked after save
- Tags input for categorization and filtering

**Modal Footer**: Create mode shows Cancel and Create buttons. Edit mode shows "Delete Profile" button (red, left side, disabled when Usage > 0), Cancel, and Save Changes buttons. The submit button stays disabled until something has changed in the form or in a value editor open from it, and closing the form with changes asks the shared unsaved-changes question first (see [Editing surfaces and the floating editors opened from them](05-workbench/05-block-window.md#save-and-errors)).

> The profile modal follows the same rows-and-note rule; a profile field is never required (K8SPROF-6), so the modal flags only its Name and a wrong value such as a port out of range.

Each parameter needs a name too. It starts with a letter or an underscore, holds only letters, digits and underscores, and is not the name of another parameter of the profile.

Two profiles cannot have the same name.

| Element | Component | Customization |
|---------|-----------|---------------|
| Container | `dialog` | ~460px width |
| Name/Description | `input` + `textarea` | Side-by-side layout |
| Type selector | `select` | Enabled on create, locked on edit |
| Tags | `TagsInput` (custom) | Multi-select with create-new |
| Config fields | Dynamic from schema | Type-specific form fields |
| Secret fields | `SecretInput` (custom) | Lock icon, masked, no visibility toggle: editing clears the stored value first |
| Footer (create) | `button` | Cancel + Create |
| Footer (edit) | `button` | Delete (red, left, disabled if usage > 0), Cancel, Save |
:::

## Choose a type

::: basics
The type gives the profile the parameters that fit the system. For a system that has no type here, use `custom` and add your own parameters.

::: details
The types are `database`, `ssh`, `http`, `kubernetes`, `opensearch` and `custom`.

- Each type but `custom` fills the table with its own parameters. Some have a starting value, which is the same in every environment. The others are blank.
- `custom` starts with an empty table, and you add every parameter. A new profile has this type until you choose another one.

::: details design
| Type | Its parameters | Starting values | Secret parameters |
|---|---|---|---|
| `database` | `host`, `port`, `database`, `username`, `password`, `verify_ssl`, `ca_cert`, `client_cert`, `client_key`, `driver_options` | `verify_ssl`: true, `driver_options`: an empty map | `password`, `client_key` |
| `ssh` | `host`, `port`, `username`, `password`, `private_key`, `passphrase`, `connect_timeout` | `port`: 22, `connect_timeout`: 30 | `password`, `private_key`, `passphrase` |
| `http` | `base_url`, `headers`, `auth_username`, `auth_password`, `auth_token`, `auth_key`, `auth_header_name`, `verify_ssl`, `ca_cert`, `client_cert`, `client_key`, `timeout` | `auth_header_name`: `X-API-Key`, `verify_ssl`: true, `timeout`: 30 | `auth_password`, `auth_token`, `auth_key`, `client_key` |
| `kubernetes` | `api_url`, `token`, `client_cert`, `client_key`, `ca_cert`, `verify_ssl`, `tls_server_name`, `namespace` | `verify_ssl`: true, `namespace`: `default` | `token`, `client_key` |
| `opensearch` | `url`, `username`, `password`, `api_key`, `bearer_token`, `verify_ssl`, `ca_cert`, `client_cert`, `client_key` | `verify_ssl`: true | `password`, `api_key`, `bearer_token`, `client_key` |

::: details
When you choose a type with its own parameters for a new profile, they replace the rows in the table. If you typed values already, WAVE asks first. 'Cancel' keeps the type, the rows and the values. When you choose `custom`, the rows stay.

You choose the type when you create the profile. A saved profile can change only to `custom`:

| What you change in a profile with a type | What happens |
|---|---|
| You add a parameter of your own. | The type stays. |
| You rename or delete a parameter of your own, or change its type. | The type stays. |
| You rename or delete a parameter that came with the type, or change its type. | WAVE asks 'Convert to Custom Type?'. |

Click 'Convert to Custom' to make the change. The profile becomes `custom` when you save it, and it keeps every value and every secret. Click 'Cancel' to drop the change and keep the type.

In an `ssh` or a `database` profile, the port is a number from 1 to 65535. For any other number, the field shows `port must be between 1 and 65535`, and you cannot save.

::: design
**REQ-4.7.4**

**Type Selection**: Profile type determines the configuration schema. Available types include database, SSH, HTTP, Kubernetes, OpenSearch, and custom. Each type provides a predefined schema with suggested fields. The custom type accepts arbitrary key-value configuration for systems not covered by predefined schemas. Creation opens on the custom type with an empty parameter list, so a profile can be named and created without first choosing a type. Choosing a different type during creation replaces the parameter rows with that type's fields; when the rows hold values the author entered, the change asks for confirmation first, and canceling leaves the type, the rows and the entered values exactly as they were. The Type selector is locked after creation; the one type change a saved profile takes is the conversion to custom below.

Choosing the custom type during creation keeps the parameter rows.

A typed profile holds its type's declared parameters plus any extra parameters the author adds. In create and in edit alike, adding an extra parameter, and renaming, retyping or deleting one, keeps the type with no dialog. Renaming, retyping or deleting a declared parameter opens the "Convert to Custom Type?" dialog, body `Renaming, retyping or deleting a {type} parameter converts this profile to the custom type. Its values and secret settings stay as they are.`, with Cancel and Convert to Custom. Cancel drops the change and keeps the type; Convert to Custom applies it and the Type reads custom, and Save stores the profile as custom with every value. A conversion changes no parameter, so a profile in use converts too. Each row's Secret box follows the type's schema for a declared parameter, checked and disabled while the profile is typed, and the stored value for an extra parameter; a converted profile keeps every declared secret parameter secret. An SSH profile's Port takes 1 to 65535: outside that range the field shows `port must be between 1 and 65535` under it and Save stays disabled.

The port of a database profile has the same limit.

**Configuration Section**: The core configuration displays type-specific fields based on the selected profile type. For predefined types, the form presents relevant fields (host, port, username, etc.) with appropriate input controls, each row opening on the starting value its type declares, in every environment, and blank where the type declares none. For custom type, an editable key-value table allows arbitrary parameters with columns for Name, Type (string, integer, float, boolean, array, map, table), secret indicator (lock icon), Value, and Actions.
:::

## Set values for each environment

::: basics
A profile can hold different values for each environment. For example, the host of your lab can differ from the host of your staging system. Choose the environment in the window of the profile, then fill in its values.

::: details
The list 'Environment:' in the window of the profile chooses the [environment](09-run-and-debug/02-environments.md) whose values you see and change. The parameters are the same in every environment. Only their values differ.

To fill an environment from another one:

1. Choose the environment that you want to fill.
2. Click 'Copy Values'.
3. Pick the environment to copy from. You can search by its name or its tags.
4. Click 'Apply' to copy its values.
5. Enter each secret value yourself, because WAVE does not copy a saved secret.

The window 'Copy Values From' sorts the environments into groups:

| Group | Which environments are in it |
|---|---|
| Recommended | The ones that share the most tags with the environment that you fill |
| Other | The other ones that have values |
| No Values | The ones with no values. You cannot pick them. |

A number beside an environment says how many of its tags match.

::: design
**REQ-4.7.4**

**Per-Environment Values and Copy Values**: Profile parameters store values per environment, allowing the same profile to have different configurations for different deployment targets. An environment selector dropdown enables switching between environments to view and edit their respective values. A "Copy Values" button opens a modal that enables copying parameter values from one environment to another. The copy values environment selector supports searching by both environment name and tags, enabling users to quickly locate source environments in large environment collections. The selector organizes environments into Recommended (highest tag overlap with the current environment), Other (remaining environments with values), and disabled entries (environments with no values set). Tag match counts display alongside each environment name to guide selection.

A saved secret is not copied with the other values. It has to be entered again for the environment.
:::

## Secret values

::: basics
Some parameters are [secret](07-secrets/index.md), such as a password. WAVE stores a secret value encrypted, and shows dots in its place.

::: details
A secret parameter has its box checked in the column with the lock icon. WAVE encrypts the value where it stores it, and masks it in logs. In the window of the profile, a saved secret shows as dots. To change it, click the field and confirm. WAVE clears the old value, and you type a new one.

- **Parameters that came with the type**: The type decides which ones are secret. Their box is checked and locked.
- **Parameters of your own**: Only a profile of the type `custom` keeps them secret. There you check the box yourself. When you clear the box of a saved secret, WAVE asks first. It then deletes the value in every environment.
- **Parameters of your own in another type**: You can check the box, but WAVE stores the value as plain text. For a secret of your own, first [change the profile to `custom`](#choose-a-type).
- **After a change to `custom`**: Every parameter that was secret stays secret.
- **A Boolean**: It cannot be secret, so its box is locked.

The API masks secret values too. Only a switch in Settings > General shows them: 'Reveal global, regression, and suite variables'. [Masking and reveal](07-secrets/01-masking-and-reveal.md) tells about these switches.

::: design
**REQ-4.7.4**

**Secret Handling**: Fields marked as secret in the type schema display masked values (dots) in the interface. The secret indicator (lock icon) identifies sensitive values that receive encryption at rest and masking in logs. Secret values are accepted during creation and update and masked in API responses - retrieval shows masked placeholders, unless a reveal flag in Settings > General is on.

A Boolean parameter cannot be secret.

Only a custom profile keeps an extra parameter secret. In a typed profile, its Secret box can be ticked, but the value is stored as plain text.

A click on the box of a saved secret asks to confirm, and then deletes its value in every environment.

The reveal flag for profiles is 'Reveal global, regression, and suite variables'.
:::

## Use a profile in a Block

::: basics
In the window of a Block, click 'Profiles' and add the profile. You can then use its values in the settings of the Block, such as `db.host`.

::: details
You add a profile to each Block that uses it. The profile gets a short name there, its alias.

1. Open the window of the Block and click 'Profiles' at the bottom.
2. Under 'Add Profile', search for the profile and click the plus sign beside it.
3. The profile moves to 'Bound Profiles' with a default alias. Type another alias if you want one.
4. Click 'Done'. 'Cancel' drops your changes.

When the Block has no profile, 'Bound Profiles' shows `No profiles bound`. Each of the two lists scrolls by itself. To see more rows of a long list, make the window larger.

The default alias is the name of the profile in small letters, with `_` in place of spaces. It leaves out every other character that is not a letter from a to z, a digit or `_`. For example, `Lab DB (east)` becomes `lab_db_east`.

'Done' is off while an alias is wrong, and a message under the alias says why. An alias follows the rules for the name of a variable. It cannot be the name of a variable that the Block can use, or the alias of another profile on the Block.

In an [expression](06-variables/07-expressions.md), write the alias, a dot and the name of the parameter. With the alias `db`, the parameter `host` is `db.host`.

To take a profile away from the Block, click the `×` in its row under 'Bound Profiles'. You cannot create a profile in this window. Create it on the 'Profiles' page.

::: design
### Profiles window decisions

| ID | Decision |
|----|----------|
| PROFILE-11 | "Profiles" button (`--color-primary`) in Element Config footer |
| PROFILE-12 | Sub-modal right of Element Config |
| PROFILE-13 | Header: drag handle + "Profiles" + close |
| PROFILE-14 | Header bar: `--color-border-default` outline |
| PROFILE-15 | "Add Profile" at top, then a divider, then "Bound Profiles"; both sections always show, the bound one with `No profiles bound` when it is empty. Each list scrolls by itself and grows and shrinks with the window, and a list shorter than its share leaves the room to the other; the search, both titles, the divider and the buttons stay in view at every size, and the smallest window still shows a row of each list |
| PROFILE-16 | Columns: Profile \| Alias (input) \| Actions (−) |
| PROFILE-17 | Alias input: `--color-bg-subtle` background |
| PROFILE-18 | Remove (−) in `--color-text-muted` |
| PROFILE-19 | "Add Profile" with search |
| PROFILE-20 | Available list: `--color-bg-subtle` container |
| PROFILE-21 | Single-line entries (name only) |
| PROFILE-22 | [+] (`--color-primary`) adds with default alias |
| PROFILE-23 | Dividers: `--color-border-subtle` |
| PROFILE-24 | Footer: "Done" (`--color-primary`) |
| PROFILE-25 | Bound profiles accessed as `alias.field` in expressions |
| PROFILE-26 | No "Create Profile" - use Profiles List |

The default alias is the name of the profile in lowercase, with an underscore for spaces. Every other character that is not a letter from a to z, a digit or an underscore is left out. 'Done' stays off while an alias breaks the name rules, matches a variable in scope or stands on two rows. 'Cancel' closes the window without a change.
:::

## Change or delete a profile in use

::: basics
When Tests use a profile, you can change its values and add parameters. You cannot delete the profile, and you cannot rename or delete the parameters that it has. To change them, duplicate the profile and edit the copy.

::: details
A profile is in use when at least one Test uses it. The rules then protect those Tests:

| In a profile in use | Can you do it? |
|---|---|
| Change a value | Yes |
| Add a parameter | Yes. You can edit and delete the new row until you save it. |
| Rename or delete a parameter, or change its type | No. These fields are locked. |
| Delete the profile | No. 'Delete' in the list is off, and its tooltip says why. 'Delete Profile' in the window is off too. |

The window of the profile shows a note: `In use by {N} tests: existing parameters are locked. Values can still be edited, and new parameters added.`

To change a locked part, use 'Duplicate'. No Test uses the copy, so you can change everything in it.

::: design
**REQ-4.7.4**

**Usage Constraints**: When a profile has non-zero usage count (referenced by tests), existing configuration fields become locked to prevent breaking changes. Users may still add new parameters. Delete action is blocked for profiles in use, with the menu item disabled and tooltip explaining the constraint. Duplicate action creates a new profile with Usage = 0, enabling full edit freedom on the copy.

In a profile in use, the existing rows stay locked (name, type and delete) while their values stay editable, and + Add stays enabled: an added row is editable and deletable until it is saved (PROFILE-8). The form's lock note reads `In use by {N} tests: existing parameters are locked. Values can still be edited, and new parameters added.`, with `test` for one.
:::

::: design
## Design decisions

### Profiles list decisions

| ID | Decision |
|----|----------|
| PROFILE-1 | Columns: Name, Type, Tags, Environments (count), Usage, Actions |
| PROFILE-2 | Environments shows count + ⚠️ warning if unset values |
| PROFILE-3 | Usage: "N tests" |
| PROFILE-4 | No Status filter (profiles don't execute) |
| PROFILE-5 | Mass Action dropdown: Export, Duplicate, separator, Delete (red) |
| PROFILE-6 | Edit (✎) instead of Run |
| PROFILE-7 | Kebab: Duplicate, Delete |
| PROFILE-8 | Usage > 0: existing fields locked, can add new |
| PROFILE-9 | Delete blocked when Usage > 0 |
| PROFILE-10 | Duplicate: Usage = 0, full edit freedom |

### Profile window decisions

| ID | Decision |
|----|----------|
| PROFILE-28 | Compact metadata: Name + Description side-by-side, Tags inline |
| PROFILE-29 | Width ~460px |
| PROFILE-30 | Title: "Create/Edit Profile" + × |
| PROFILE-31 | "Environment:" + scrollable dropdown |
| PROFILE-32 | "Copy Values" button |
| PROFILE-33 | "PARAMETERS" label |
| PROFILE-34 | "+ Add" blue, right-aligned |
| PROFILE-35 | Columns: Name \| Type \| 🔒 \| Value \| Actions |
| PROFILE-36 | Name: text input |
| PROFILE-37 | Type: WAVE types dropdown |
| PROFILE-38 | Secret: checkbox |
| PROFILE-39 | Value: per-environment |
| PROFILE-40 | Secret: masked (•••••), no reveal; editing clears the stored value first |
| PROFILE-41 | Delete (−) per row |
| PROFILE-42 | Empty: "No parameters yet" |
| PROFILE-43 | Copy popup: "Copy Values From" + × |
| PROFILE-44 | Search input: matches both environment name and tags |
| PROFILE-45 | "RECOMMENDED": sorted by tag overlap |
| PROFILE-46 | "(N tags match)" count |
| PROFILE-47 | Selected: `--color-primary` background |
| PROFILE-48 | "OTHER": remaining environments |
| PROFILE-49 | Cancel + Apply |
| PROFILE-50 | Popup near trigger |
| PROFILE-51 | Create: Cancel + Create |
| PROFILE-52 | Edit: "Delete Profile" (red, left) + Cancel + Save Changes |
| PROFILE-53 | Delete blocked when Usage > 0 |
| PROFILE-54 | Import button in profiles header, next to + New Profile button |
| PROFILE-55 | Create Profile, Edit Profile and Copy Values use the shared blocking window (WIN-1). On a low screen the Profile window scrolls inside as a whole, so Save is reached by scrolling |
:::
