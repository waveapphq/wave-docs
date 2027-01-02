# Files and folders

::: basics
WAVE keeps everything in files: your Tests, connection profiles, runs and their results. You can open the file of a Test or a profile and read it.

::: details
WAVE stores its data in files. There are four kinds:

| Kind | What it holds |
|---|---|
| Configuration | The settings of WAVE, connection profiles and credentials, in YAML files |
| Tests and Functions | Tests, Suites and Regressions with a list of their versions, and the library of Functions with every version |
| Artifacts | One folder with a timestamp for each run, with its logs, captures and reports |
| Temporary files | Files that WAVE needs only while something runs, in a separate place |

::: design
The system uses a file-based storage approach:

- **Configuration Storage**: Application settings, connection profiles, and credentials stored in YAML format
- **Component Library**: Functions are the versioned library, and tests, suites and regressions keep a version history
- **Artifact Management**: Timestamped directories for execution artifacts including logs, captures, and reports
- **Temporary Storage**: Isolated space for runtime temporary files
:::

## File formats

::: basics
WAVE writes its files as YAML, which a person can read. When you import or export, you can use YAML or JSON.

::: details
WAVE stores each Test, Suite, Regression, connection profile and environment as YAML. [Import and export](../../guide/10-organize-tests/05-import-and-export.md) work with YAML and JSON. Every file is in UTF-8, whatever language settings the WAVE host has.

::: design
**REQ-6.1.1** YAML/JSON test definitions

Entities are stored as YAML at rest, and import and export take YAML or JSON. Every file the storage layer reads or writes is UTF-8, whatever the WAVE host's locale (REQ-4.6.9).
:::

## Versions and metadata

::: basics
WAVE stores facts about each item, such as its ID, its name and its tags. A Test, a Suite and a Regression also keep a list of their versions.

::: details
These are the facts that WAVE stores about an item:

| Fact | What it is |
|---|---|
| ID | A unique ID. It stays the same in every version of the item. |
| Name | The name that people read. |
| Version | A semantic version number. Environments and connection profiles have none. |
| Description | What the item is for and what it does. |
| Tags | Words that group items, for example by feature or by team. |
| Time of creation | When the item was first saved. |
| Time of the last update | When the item last changed. |

WAVE sets the two times itself, in UTC, and writes them in the ISO 8601 format with their time zone. A save, a load or an update keeps all these facts.

A plugin has an ID, a name, a version and a description too, and it names its author. Its category groups it: network, remote, database, system, Kubernetes, Helm or data.

Tests, Suites and Regressions keep a list of their versions beside the current file. [Data models](02-data-models.md#versions) tells how each kind of item gets its version.

::: design
**REQ-6.1.2** Versioned component files

Tests, suites and regressions each keep a list of their versions beside their current record. Functions are versioned as described in REQ-3.1.2.2.

**REQ-6.1.3** Metadata in all entities

All components within the system include comprehensive metadata to support traceability, attribution, discovery, and lifecycle management throughout the component's existence.

**Identity and Versioning**: Every component includes fundamental identification metadata consisting of a unique identifier, human-readable name, and semantic version number. These three fields form the core identity of a component and enable unambiguous references throughout the system. The unique identifier follows a naming convention (typically kebab-case) and remains stable across versions of the same component.

**Descriptive Metadata**: Components include a description field providing human-readable explanation of purpose and behavior. Author attribution identifies the creator or maintainer of the component. Tags provide a flexible categorization mechanism for discovery and organization, allowing components to be grouped by features, use cases, or organizational structure without rigid hierarchical constraints.

**Temporal Metadata**: The system automatically tracks component lifecycle timestamps. Creation timestamp records when the component version was first saved to the system. Update timestamp reflects the most recent modification, enabling detection of staleness and supporting cache invalidation strategies. These timestamps use UTC timezone to ensure consistency across distributed teams and systems.

**Type-Specific Metadata**: Different component types include additional metadata relevant to their function. Plugins declare category classification (network, remote, database, system, kubernetes, helm, data) for organizational grouping.

**Metadata Preservation**: The storage layer guarantees metadata preservation across serialization formats (YAML/JSON) and storage operations (save/load/update). Datetime fields are serialized to ISO 8601 format maintaining timezone information. Optional metadata fields serialize as null rather than being omitted, providing explicit indication of absence versus default values. This ensures metadata integrity.
:::

## Folders for Tests, profiles and runs

::: basics
WAVE keeps its files in one place, the data folder. Each kind of item has a folder there, and each item has a folder in it with its ID as the name.

::: details
The [config file](../../guide/14-settings/01-config-file-and-data-folder.md) names the data folder, shown here as `{base}`. Each kind of item has a folder there, and each item has a folder in it with its ID as the name.

::: design
API entities (tests, environments, profiles, executions) use a caching storage pattern that combines file-based persistence with in-memory caching for performance.

**REQ-6.1.6** API entity file storage

API entities persist to file-based YAML storage enabling data survival across server restarts while maintaining fast access through in-memory caching.

**Storage Directory Structure**: Each entity type has a dedicated storage directory under the configurable base path. Within each type directory, individual entities are stored in subdirectories identified by their unique ID. This structure enables efficient entity enumeration, individual entity access, and clean deletion operations. An ID names a subdirectory only when it is one plain path segment: not empty, not `.` or `..`, and holding no slash, backslash or NUL character. Any other ID names no stored entity, however it arrives: a read reports not found and a write is refused. The same rule holds for a test's Test Data folder and for a plugin ID, and a Function version names a file only when it is a valid semantic version.

::: details design
```
{base}/
├── api_tests/{id}/test.yaml
├── api_tests/{id}/last_run.yaml
├── api_environments/{id}/environment.yaml
├── api_profiles/{id}/profile.yaml
├── api_executions/{id}/execution.yaml
└── ...
```

::: design
The data folder also holds `api_suites/{id}/suite.yaml`, `api_regressions/{id}/regression.yaml`, `functions/{id}/`, `system_variables.yaml`, `network/`, `artifacts/` and `testdata/`. The list of versions of a Test, a Suite or a Regression is the file `versions.yaml` in its folder, and the folder of a Function has one file for each version.

::: details
The data folder also holds:

| Path in `{base}` | What it holds |
|---|---|
| `api_suites/{id}/suite.yaml` | A Suite |
| `api_regressions/{id}/regression.yaml` | A Regression |
| `functions/{id}/` | A published Function, with one file for each version |
| `system_variables.yaml` | The system variables |
| `network/` | The trusted SSH hosts and your own certificates |
| `artifacts/` | The [artifacts](#artifacts) of the runs |
| `testdata/` | The [Test Data](#test-data) of the Tests |

The list of versions of a Test, a Suite or a Regression is the file `versions.yaml` in its folder.

An ID must be one plain folder name. These are not allowed:

- an empty ID
- `.` or `..`
- an ID with a slash, a backslash or a NUL character

When you read an item with such an ID, WAVE answers that it is not found. When you write one, WAVE refuses. The same rule holds for the Test Data folder of a Test and for the ID of a plugin. A version of a Function names a file only when it is a valid semantic version.
:::

## Last result of a Test

::: basics
WAVE keeps in a small file how the last run of a Test in the Workbench ended. So the list of Tests still shows it after a restart.

::: details
The file is `last_run.yaml`, in the folder of the Test. It holds the ID of the session, the status, the start time and the end time of the run. It holds no name, value or secret. WAVE writes it when a run starts and again when it ends. This holds for a run in the Workbench, a part of a Test included, and for each Test in a run of a Suite or a Regression.

A run that a restart cut off gets the status `stopped`, with the time when WAVE started again as its end.

| What you do | What happens to the file |
|---|---|
| Save the Test | Nothing. The file changes neither the Test nor its version or its update time. |
| Delete the Test | It goes with the folder. |
| Duplicate the Test, or import it as a new one | The new Test has no file and shows 'Never Run'. |
| Import or restore over the Test | The file stays, so the Test keeps its last result. |
| Export the Test, or make a backup | The file is not in it. |

::: design
**REQ-6.1.6** Last result of a Test

A run in the Workbench leaves no execution record, and neither does a single test of a suite or regression run on its own. The verdict of a test's last such run is kept as `last_run.yaml` beside `test.yaml`, so a row that has ever run keeps its status and time over a restart (LIST-7, LIST-29).

| Field | Content |
|-------|---------|
| `session_id` | The session of the run |
| `status` | `running`, `passed`, `failed`, `stopped` or `skipped` |
| `started_at`, `ended_at` | The times of the run; `ended_at` is null while it runs |

**Written**: At the start and at the end of a run, a run whose session is cleared included, and only when the folder holds `test.yaml`, so a run never brings back a deleted test. A tracked run of one test is not written here, because it has its own record. A Function opened on its own has no file. A failed write is logged and never stops a run.

**Read**: Once at startup, after the tests. A file that still says `running` is a run the restart cut off: it becomes `stopped`, with that start's time as its end. An unreadable file is skipped with a log line. The Tests list, the Suite page and `list_tests` show the newer of this result and the test's latest execution.

**Not part of the test**: The file never changes the test, its version or its update time. It is in no export and no backup, a duplicate has none, an import or a restore over a test keeps the file that is there, and a delete removes it with the folder.
:::

## When files change outside WAVE

::: basics
You can add or remove files yourself, for example when you restore a backup. The lists of Tests, environments and profiles show the change the next time you open them.

::: details
The files are the record. WAVE also keeps a copy of Tests, environments, connection profiles and runs in memory, so that reads are fast. It fills this copy when it starts, or when something first reads the items. Each create, update and delete in WAVE changes the file and the copy together.

Files can also change without WAVE, for example through a branch checkout, a restored backup or an edit by hand. Then this happens:

| What changed | What WAVE does |
|---|---|
| Someone added a Test, an environment or a profile | The next list shows it. |
| Someone removed a Test, an environment or a profile | The next list no longer shows it. |
| The file of an item is gone, and you open the item | WAVE answers that it is not found and drops the item from memory. |
| Someone edited the file of an environment or a profile that WAVE has in memory | WAVE goes on with the copy in memory. It reads the file again only after the next start. |
| Someone edited the file of a Test | You see the change when you open the Test. The list of Tests shows it after the next start. |
| Someone added, removed or edited a Suite or a Regression | You see the change the next time you open the item or its list. |
| Someone removed the folder of a run | The run stays in the list until something reads it. WAVE then answers that it is not found, and the list is right again. |
| The file of a Test, an environment, a profile or a run is damaged | WAVE writes a warning to its log and leaves this item out. All other items still work. |

The list of runs works differently, because there can be very many runs. A check of every folder would take far longer than the list itself.

::: design
**REQ-6.1.6**

**Caching Strategy**: The service layer maintains an in-memory cache of all entities for fast read operations. The cache is lazily populated on first access by scanning the storage directory and loading all entity files. An entity that is cached and still present on disk is served from the cache without re-reading its file. Write operations update both cache and disk to maintain consistency.

WAVE reads the file of a test again each time someone opens the test, so an edit by hand shows there at once. The list of tests shows it after the next start. Suites and regressions are not kept in memory: each list and each read takes them from their files.

**Cache Lifecycle**: The cache starts empty when the service initializes. On first read operation, the system scans the storage directory, loads all entity files, and populates the cache. The storage directory is the record and the cache follows it: for tests, environments and profiles, every listing operation reconciles the cache against the directory, dropping cached entries whose record file is gone and loading record files the cache does not yet hold. This keeps listings true when files are added or removed by something other than the product, such as a branch checkout, a restored backup or a hand edit. Reading a single entity whose record file has disappeared reports not found and drops that cache entry.

**Execution Listing Exception**: Executions are the one entity type whose listing is not reconciled against the directory. Execution records accumulate without bound, scanning that directory costs far more than the listing itself, and a cached execution record is deliberately ahead of its file while the run is in progress. An execution directory removed outside the product stays listed until something reads that execution, which reports not found and drops it, after which the listing is correct.

**Persistence Operations**: Entity creation writes a new YAML file and updates the cache. Entity updates modify the existing YAML file and update the cache entry. Entity deletion removes the YAML file (and its parent directory) and removes the cache entry. All operations through the product keep cache and disk synchronized, and changes made directly to the storage directory are picked up by the reconcile described above.

**Error Recovery**: If an entity file becomes corrupted or unreadable, the system logs a warning and excludes that entity from the cache. This prevents one corrupted file from blocking access to all entities. Administrative tools can identify and repair or remove corrupted entity files.
:::

## Connection profiles and environments

::: basics
Each connection profile is one file, and so is each environment. WAVE encrypts the secrets in a profile, so the file shows no password in plain text.

::: details
The file of a [connection profile](../../guide/12-connection-profiles.md) holds:

- its ID, its name and its type
- its values
- the values that each environment sets in place of them
- its tags and its times

You can read this file and edit it by hand. Secret values, such as passwords, API keys, private keys and tokens, are not in plain text there, because WAVE [encrypts](../../guide/07-secrets/02-secret-key.md) them.

The file does not hold the number of Tests that use the profile. WAVE counts them each time it shows the profile, so the number is always right.

The file of an [environment](../../guide/14-settings/index.md#environments) holds its ID, its name, its description, its tags and its times. When you delete an environment, WAVE deletes the file and removes the values of this environment from every profile.

::: design
**REQ-6.1.7** Profile persistence

Connection profiles require persistent storage to preserve configuration across server restarts and enable consistent profile references from tests and workflows.

**Profile Storage Format**: Each profile is stored as a single YAML file containing all profile data including identity fields (id, name, type), configuration values, environment-specific overrides, tags, and timestamps. The YAML format provides human-readable storage enabling manual inspection and editing when needed.

**Secret Field Storage**: Profile configurations may contain secret fields (passwords, API keys, private keys, tokens). Their values are sealed at rest rather than stored as plaintext in the file (REQ-4.5.1).

**Environment Values Structure**: Profiles support environment-specific configuration through an environment values map. Each environment can have its own set of configuration values that override the profile's default configuration when executing in that environment. This structure persists as nested maps within the profile YAML file.

**Usage Tracking**: Profile usage counts (number of tests/workflows referencing the profile) are computed dynamically at retrieval time rather than stored. This avoids stale counts when referencing entities change and ensures accurate usage information without cross-entity update coordination.

**REQ-6.1.1** YAML/JSON test definitions (Environment Application)

Environments follow the file-based storage pattern established for other WAVE entities, using YAML serialization for human readability and consistency with the broader storage architecture.

**Directory Structure**: Environments are stored under the data directory following the established entity storage pattern. Each environment has a dedicated subdirectory named by its identifier containing an `environment.yaml` file (e.g., `api_environments/{uuid}/environment.yaml`). This structure maintains consistency with other API entities (tests, suites, regressions).

**File Format**: Environment files contain the complete entity state serialized as YAML including identifier, name, description, creation timestamp, and update timestamp. Timestamps use ISO 8601 format in UTC timezone for consistency with other entities.

**Storage Operations**: The storage layer provides standard CRUD operations for environments following the established patterns in the file storage module. Create operations generate new identifiers and persist the entity. Read operations load and deserialize from the file system. Update operations modify entity state and update the modification timestamp. Delete operations remove the file and the environment's values from every profile.

**Cache Integration**: Environment data integrates with the application cache layer for performance optimization. Cache invalidation occurs on create, update, and delete operations.
:::

## Files of a run

::: basics
WAVE saves each run on the page 'Executions' while it goes on, so past runs are still there after a restart. A run that was going on when WAVE stopped shows as stopped.

::: details
A tracked run has several files, so WAVE can read its state without its logs. It loads the logs only when someone asks for them.

::: design
**REQ-6.1.8** Execution persistence

Execution records require persistent storage to preserve state, logs and variables across server restarts, enabling history viewing and recovery from unexpected termination.

**Multi-File Storage Structure**: Unlike single-file entities, executions use a multi-file structure separating core state from logs and variables. This enables independent access to each data category without loading the entire execution state.

::: details design
```
{base}/api_executions/{execution_id}/
├── execution.yaml          # Core state: id, entity_type, entity_id, status, timestamps
├── composition.yaml        # Suite and test tree, written once
├── runs.yaml               # One entry per dispatched test
├── status.yaml             # One entry per test state transition
├── logs.yaml               # Regression and suite log entries, and a reference to each test's log
├── logs/<run_id>.yaml      # Per-test log entries
├── snapshots/<run_id>.yaml # Per-test terminal snapshot
└── variables.yaml          # End-of-run variables (secrets masked), test executions only
```

::: details
In `variables.yaml`, secret values are masked.

**Restart.** WAVE writes each change of state at once, so the state survives a restart. A run that a restart cut short is marked as stopped and never goes on by itself. [Errors and recovery](../06-run-engine/03-errors-and-recovery.md#after-a-restart-of-wave) tells more.

**Delete.** You can delete a run when it is not running or paused. The delete removes all its files, its artifacts too.

::: design
**Caching Strategy**: Core execution metadata is cached for fast status queries and list operations. Log data loads on-demand only when requested, avoiding memory overhead for large execution histories.

**Orphan Recovery**: On server startup, the storage layer scans for executions in running or paused states. These orphaned executions are marked stopped with recovery logged, ensuring accurate final states rather than perpetually running entries. Orphan recovery never auto-resumes.

**Persistence Operations**: State transitions persist immediately after validation, ensuring state machine consistency survives restarts. Deletion removes all associated files and is only permitted for terminal states (passed, failed, stopped).
:::

## Artifacts

::: basics
An artifact is a file that a run produces, such as a log, a screenshot or a report. Each run has its own folder for them, and the name of the folder starts with the date and time.

::: details
When a run starts, WAVE makes one folder for its artifacts. All these folders are in one place, the artifact root. It is `{base}/artifacts` until you [set another place](../../guide/11-results/03-artifacts.md#where-the-files-are). The name of a folder has two parts, `YYYYMMDD-HHMMSS-{execution_id}`:

- The time comes first, in UTC, so the folders sort by date.
- The ID of the run comes next. It is unique, so two runs that start at almost the same time still get two folders.

A run of a Suite or a Regression has one folder for all its Tests.

Every file in the folder is an artifact. WAVE keeps no list of them anywhere else, so you can move a folder to another place and it is still complete. A Test can make subfolders for each type of file, for example screenshots and reports. When the run is done, WAVE writes the log of each Test to `logs/<suite>/<test>.log`.

**Clean up.** Because the time is in the name, a script of your own can delete old folders. For example, it can keep the runs of Tests for 30 days and the runs of Regressions for 90 days.

**Workbench.** A run in the [Workbench](../../guide/05-workbench/index.md) that is not a tracked run gets a temporary folder under the artifact root. The folder belongs to the Test or the Function that is open in the Workbench:

- A new run of the whole Test replaces it.
- A run of [one part of the Test](../../guide/09-run-and-debug/06-run-one-block.md) keeps the files. They move to the session of that run.
- A [reset](../../guide/09-run-and-debug/01-run-a-test.md#buttons-during-and-after-a-run) deletes it. When you clear 'Files' in the window 'Reset Session?', the files stay, and the next run takes them over.
- WAVE deletes it when you close the Test or the Function, or open another one.
- WAVE deletes all such folders when it stops and when it starts, because no session outlives a restart.

::: design
**REQ-6.1.4** Artifact directory structure

The system creates dedicated directory structures for each test execution to store all artifacts generated during workflow execution, including logs, screenshots, data captures, and reports. All artifact directories live under a single configurable artifact root (see REQ-3.7.1.4).

**Timestamped Directory Naming**: Each execution receives a unique artifact directory combining UTC timestamp and execution identifier (format: `YYYYMMDD-HHMMSS-{execution_id}`). The timestamp prefix enables chronological sorting and browsing, while the execution ID ensures uniqueness and provides a stable reference for artifact retrieval even when executions occur in rapid succession. The directory name is recorded on the execution record at creation, giving every execution a direct, scan-free path to its artifacts. One execution record owns exactly one artifact directory: suite and regression executions share their single directory across all child test runs.

**Automatic Directory Creation**: The system creates the execution's artifact directory when the execution begins. Directory creation is idempotent (safe to call multiple times) and creates parent directories as needed. This eliminates manual directory management and ensures artifacts always have a consistent storage location regardless of execution environment.

**Self-Describing Layout**: An artifact is anything inside the execution's artifact directory. The directory's contents are the complete source of artifact metadata - there is no external index, manifest, or database to keep consistent. This makes every execution directory independently relocatable.

**Artifact Organization**: Within each execution directory, the system supports flexible artifact organization. Subdirectories can be created for different artifact types (logs, screenshots, data-captures, reports) based on workflow needs. This hierarchical organization facilitates efficient artifact discovery and enables different cleanup policies for different artifact types (e.g., retain reports longer than debug logs). Execution logs follow a fixed convention: on completion each test's captured log stream is written under `logs/<suite>/<test>`, so per-test execution traces are first-class, browsable artifacts alongside reports and plugin outputs.

**Artifact Retention and Cleanup**: The timestamped naming convention supports automated retention policies based on execution age. Organizations can implement cleanup scripts that delete artifact directories older than a specified threshold (e.g., 30 days for standard tests, 90 days for regression tests). The timestamp-based naming enables efficient chronological queries without parsing directory contents.

**Cross-Execution References**: Artifacts from one execution may reference artifacts from related executions (e.g., baseline comparison tests). The stable execution ID portion of the directory name provides a reliable reference mechanism. The storage layer ensures execution IDs are unique across the system lifecycle through UUID or similar generation strategies.

**Workbench Session Artifact Area**: Interactive workbench runs (Test and Function workflows) that are not tracked executions resolve their artifacts into a temporary per-session directory inside a dedicated sessions area under the same artifact root. The session directory follows the workbench session's state semantics: it belongs to the Test or Function open in the Workbench, transfers to the successor session when run state is inherited or when a reset keeps the files, is dropped when a reset clears the files, when a new full run replaces them and when the Test or Function is closed, and is swept at shutdown and at backend startup since sessions do not survive a restart.
:::

## Test Data

::: basics
Each Test can have its own folder for the files that it reads. These files stay until you delete them or the Test.

::: details
Test Data is next to the artifacts, not among them. Each Test has the folder `testdata/<test id>/`, and its Blocks read the files with a path that starts with `testdata://`.

- WAVE makes the folder at the first upload.
- A copy of a Test gets a copy of the folder.
- When you delete the Test, WAVE deletes the folder.
- The files have no write permission, so only the Test Data actions of WAVE change them.
- A cleanup of artifacts never touches them.

[Test Data and file paths](../../guide/11-results/04-test-data.md) tells how to use these files.

::: design
**REQ-6.1.4**

**Per-Test Test Data Zone**: Beside the artifacts area, the storage base holds a test data zone with one folder per test, `testdata/<test id>/`. It is the home of the files a test reads through the testdata:// scheme: created on the test's first upload, removed with the test, copied when the test is cloned. Files inside are stored without write permission, so nothing but WAVE's own test data operations changes them. Artifact retention and cleanup never touch this zone: its contents are inputs owned by the test, not outputs owned by a run.
:::
