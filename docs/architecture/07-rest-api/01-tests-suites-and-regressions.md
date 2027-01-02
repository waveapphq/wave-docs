# Tests, Suites and Regressions API

::: basics
Use this API to work with Tests, Suites and Regressions from another program. For example, a script can create a Test, check it and put it into a Suite. To run them, use the [Runs and live updates API](03-runs-and-live-updates.md).

::: details
These endpoints create, read, change, check and delete the three things that you can run:

- A **Test** is a flow of Blocks. The API calls the flow a workflow, a Block a node, and a connection between two Blocks an edge.
- A **Suite** is an ordered list of Tests that run together.
- A **Regression** is an ordered list of Suites.

The [Runs and live updates API](03-runs-and-live-updates.md) runs them. [Functions](../../guide/08-functions/index.md) are the reusable Blocks of WAVE.

::: design
**REQ-5.2.4.3** Test workflow operations endpoints

Test workflow endpoints provide lifecycle operations for test entities enabling creation, modification, version control, workflow management, variable configuration, and validation. Tests are composable workflows built from blocks with sequential and parallel execution paths, control flow structures, and variable scoping, forming the executable units within suites and regressions.

**REQ-5.2.4.4** Test suite management endpoints

Suite management endpoints provide lifecycle operations for test suites enabling creation, modification, version control, test composition, ordering, and validation. Suites are organizational containers that group related tests into coherent execution units, supporting variable scoping inheritance and execution sequencing within the test hierarchy of Regression → Suite → Test → Block → Plugin.

Regression suite endpoints provide lifecycle operations for regressions - the top-level organizational containers in the WAVE hierarchy (Regression - Suite - Test - Block - Plugin). Regressions group related suites into coherent execution campaigns with variable scoping.

**REQ-5.2.4.2** Reusable block management endpoints

Functions provide this.
:::

## Create, change and delete

::: basics
Send a name and the content to create a Test, a Suite or a Regression. Each one has an ID. Use the ID to read, change or delete it.

::: details
| Item | What you send |
|---|---|
| Test | Name, description, workflow, variables and tags. |
| Suite | Name, description, the Tests in their order, variables and tags. |
| Regression | Name, description, the Suites in their order, variables and tags. |

Two items of the same kind cannot have the same name. One request can create, change or delete several Tests.

The controls, such as a loop, are nodes of the workflow too. The edges say in which order the Blocks run. You can read the workflow of a Test alone.

To change what a Suite or a Regression holds:

- **Suite**: Add a Test, and choose its position if you want. WAVE checks that the Test exists. When you remove a Test, WAVE closes the gap in the order. The list of its Tests shows the status and the time of the last run of each one.
- **Regression**: Send the list of Suites with the change of the Regression. Another endpoint gives you its Suites. Each one has its description, the status and the time of its last run, and when it was created and changed.

You can clone each of the three. The copy gets a new name. The copy of a Test also gets its own test data files, and the copy of a Suite or a Regression holds the same Tests or Suites. One request can clone or delete several Suites or Regressions.

When you delete a Test, WAVE takes it out of every Suite and deletes its test data too. When you delete a Suite, WAVE takes it out of every Regression.

WAVE refuses to delete an item that is running or paused. The answer is a conflict and lists the runs.

::: design
**REQ-5.2.4.3**

**Lifecycle Management**: The system supports full CRUD operations with versioning. Test creation establishes metadata including name, description, workflow definition, variable declarations, and associated metadata. Tests maintain workflow graphs consisting of nodes (blocks, control flow elements) and edges (execution paths). Retrieval supports individual access by identifier and bulk listing with filtering by suite association, tags, and text search. Deletion takes the test out of every suite that holds it, so no suite reference is left over, and it removes the test's test data with the test. It is refused with a conflict while the test is running or paused. Batch operations enable efficient multi-test create, update, and delete workflows.

**Workflow Structure**: Tests define execution graphs through workflow endpoints. The workflow consists of nodes representing execution points (start, end, blocks, fork/join for parallelism, conditionals, loops, try/catch/finalize for error handling) and edges representing execution flow with optional conditions. Workflow retrieval returns the complete graph structure suitable for visualization and execution planning. Workflow validation ensures structural integrity, reachability, and termination guarantees.

**Clone and History**: Clone operations create copies of existing tests with new names, supporting test derivation workflows; a clone receives a copy of the source's test data. History endpoints provide complete version audit trail with change descriptions. Restore operations create new versions from historical snapshots.

**REQ-5.2.4.4**

**Lifecycle Management**: The system supports full CRUD operations with versioning. Suite creation establishes metadata including name, description, test references with ordering, variable declarations, and associated metadata. Suites maintain ordered test lists preserving execution sequence. Retrieval supports individual access by identifier and bulk listing with filtering by search term. Deletion returns conflict only while a run of the suite is running or paused; a deleted suite is taken out of every regression that lists it, so no reference to it is left.

**Test Composition**: Suite-test association endpoints manage the relationship between suites and tests. Adding tests validates test existence before creating the association with optional ordering position. Removing tests preserves suite integrity by updating ordering indices for remaining tests. The test order is saved with the suite. The listing of a suite's tests carries each test's last status and last run, worked out as on the Tests list.

Suites and regressions can be cloned too, one or several in a request. The clone holds the same tests or suites. One request can also delete several suites or regressions.

**REQ-5.2.4.5** Regression suite operations endpoints

**CRUD Operations**: The system supports full CRUD operations with versioning. Regression creation establishes metadata including name, description, suite references with ordering, variable declarations, and tags. Retrieval supports individual access by identifier and bulk listing with filtering by search term. Deletion enforces dependency checking, returning conflict when regression contains active execution references.

**Suite Composition**: A regression holds an ordered list of suites. Membership and order are saved through the regression update, and a dedicated endpoint lists the regression's suites, each with its description, last status, last run, creation time and update time.
:::

## Versions

::: basics
WAVE keeps the versions of each Test, Suite and Regression. A change to the Blocks or the connections of a Test, or to the items in a Suite or a Regression, makes a new version.

::: details
Each version has a number in three parts, such as `1.2.0`. A change to the workflow of a Test, to the Tests of a Suite or to the Suites of a Regression makes a new version. So does every other `PUT` of the item. To change only the name, the description or the tags of a Test, use `PATCH /tests/{id}/metadata`, which makes no new version.

You can see all versions of an item, add a version and delete one. For a Test, the history also describes each change. You can read an older version of a Regression, with the Suites that it had then.

WAVE refuses to delete a version of a Regression that the record of a past run names.

::: design
**REQ-5.2.4.3**

**Version Control**: Every test maintains version history following semantic versioning enabling temporal tracking and rollback. Workflow modifications create new versions preserving historical snapshots. Version creation validates workflow integrity and block reference compatibility. Version operations include adding new versions, deleting versions with dependency analysis, viewing complete version history, and restoring to previous versions. Published test versions become immutable, ensuring stable references for suites.

**REQ-5.2.4.4**

**Version Control**: Every suite maintains version history following semantic versioning enabling temporal tracking and rollback. Test composition modifications create new versions preserving historical snapshots. Version creation validates test reference compatibility and ordering consistency. Version operations include listing all versions, retrieving specific versions, adding new versions, updating version metadata, and deleting versions with dependency analysis. Published suite versions become immutable, ensuring stable references for regressions.

**REQ-5.2.4.5**

**Version Control**: Every regression maintains version history following semantic versioning enabling temporal tracking and rollback. Suite composition modifications create new versions preserving historical snapshots. Version creation validates suite reference compatibility and ordering consistency. Version operations include listing, retrieving, adding, updating metadata, and deleting with dependency analysis. Published regression versions become immutable, ensuring stable references.

A `PUT` of a test, suite or regression always makes a new version. `PATCH /tests/{id}/metadata` changes only the name, the description and the tags of a test, with no new version.
:::

## Variables

::: basics
Tests, Suites and Regressions can each have variables. A Test can read the variables of its Suite and of its Regression.

::: details
A variable can have a fixed value or an expression, and it can be a secret. The API masks the value of a secret. [Read and change variables](02-variables-profiles-and-environments.md#read-and-change-variables) lists the endpoints for each level, and what WAVE checks.

| Variable of | How a Test reads it |
|---|---|
| A Suite | `suite.deploy_env` |
| A Regression | `regression.release_version` |

When you read a Test, the answer also describes the variables of the Suites that hold it, and of the Regressions that hold those Suites.

When a Regression and one of its Suites have a variable of the same name, both must have the same type. WAVE checks this when you create, change or import a Regression. If the types differ, WAVE saves nothing. The error names the variable, both types and the ID of the Suite.

::: design
**REQ-5.2.4.3**

**Variable Management**: Test-level variables define the variable scope for execution. Variable endpoints support retrieving current variable declarations and updating variable definitions. Variables support hierarchical scoping from regression through suite to test level with override capability. Variable updates validate type consistency and expression syntax for computed variables. Secret variables receive special handling with masking indicators.

**REQ-5.2.4.4**

**Variable Management**: Suite-level variables provide configuration values accessed via namespace expressions (e.g., `suite.deploy_env`) in test workflows. Variable support includes declaration of typed variables, expression-based computed variables, and secret variables with masking indicators. Variable binding validation ensures type consistency at suite boundaries.

Regression-level variables provide campaign-wide configuration values accessed via namespace expressions (e.g., `regression.release_version`) in test workflows. Variable support includes typed variables, expression-based computed variables, and secret variables with masking indicators.

**Collision Detection**: When regression variables are created or modified, the system validates that same-named variables across all referenced suites maintain consistent types. Collisions are detected before persistence - validation runs against the proposed state, not the saved state. This follows the same validation pattern established for suites.

**Validation Entry Points**: Three paths trigger collision validation: (1) regression create, (2) regression update - the primary UI path for all modifications including variable edits and suite membership changes, and (3) regression import. All three validate before persisting to avoid rollback scenarios.

**Error Response**: Collision errors return structured details including the conflicting variable name, the type declared in the regression, the conflicting type in the suite, and the suite identifier. This enables the frontend to display actionable error messages with resolution options.

**Pre-merged Variables in Test Detail**: The test detail endpoint returns regression variables - pre-merged variable metadata from all regressions containing the test's parent suites. This eliminates the need for multiple frontend requests to resolve regression-level variable context, following the same optimization applied to suite variables.
:::

## Find and filter

::: basics
Get a list of Tests, Suites or Regressions, and search it by text. Tags help you to group items that belong together.

::: details
Each list comes [in pages](index.md#read-a-list). The search looks in names and descriptions. You can also filter each list by tags and by how the last run ended, and the list of Tests by their Suites. An item matches when it has at least one of the tags.

For the last run, pick from running, passed, failed, stopped, skipped and never run. The list of Regressions refuses any other value, and the message names the valid ones.

| List | What each entry also shows |
|---|---|
| Tests | Its variables and the Suites that hold it. |
| Suites | The number of Tests, the variables and the version. |
| Regressions | The number of Suites, the variables and the version. |

For a menu in your own program, two kinds of short list come without pages, from A to Z:

- **Tags**: Each tag in use, once. Tests, Suites and Regressions each have a list. It is empty when no tag is in use.
- **Names of Suites**: The ID and the name of every Suite.

To get the past runs of a Test, filter the [list of runs](03-runs-and-live-updates.md#past-runs-and-statistics) by this Test.

A client can keep the lists, the tags, the names of Suites and one Regression for 60 seconds. It can keep the latest version of a Suite or a Regression for 60 seconds, and an older one for 1 hour.

::: design
**REQ-5.2.4.3**

**Discovery and Filtering**: List operations support page-based pagination for consistent navigation. Filtering includes suite association selection, tag-based grouping, and text search across names and descriptions. Responses include essential metadata enabling quick capability assessment including workflow summary and variable counts.

**REQ-5.2.4.4**

**Discovery and Filtering**: List operations support page-based pagination for consistent navigation. Filtering includes text search across names and descriptions. Responses include essential metadata enabling quick capability assessment including test counts, variable declarations, and version information.

**REQ-5.2.4.5**

**Discovery and Filtering**: List operations support page-based pagination. Filtering includes text search across names and descriptions, and the last status: running, passed, failed, stopped, skipped or never run, the same six values as for tests and suites; any other value is refused with a message that names the valid ones. A regression whose last run ended skipped reports skipped. Responses include essential metadata including suite counts, variable declarations, and version information.

All three lists also filter by tags. An item matches when it has at least one of the tags. An entry for a test holds its variables and the suites that hold it.

**REQ-9.5.3.1** Test tags aggregation endpoint

Tests support categorization through tags stored within the test metadata. Tags enable organization and filtering of tests by category, feature area, or any user-defined grouping.

**Tags Discovery**: A dedicated endpoint returns all unique tags across all tests, sorted alphabetically. This supports filter dropdowns in the UI enabling tag-based test filtering. The endpoint returns an array of tag strings representing the complete set of tags in use across the test collection.

**Caching**: Tags responses cache briefly with automatic invalidation when test entities are created, updated, or deleted. The cache supports efficient repeated queries for filter dropdown population without re-scanning the entire test collection.

**Response Format**: The endpoint returns a success indicator and the tags array. Empty collections return an empty array, not an error.

**REQ-9.5.3.2** Suite tags aggregation endpoint

Suites support categorization through tags enabling organization by test category, feature area, or any user-defined grouping.

**Tags Discovery**: A dedicated endpoint returns all unique tags across all suites, sorted alphabetically. This supports filter dropdowns in the UI enabling tag-based suite filtering. The endpoint returns an array of tag strings representing the complete set of tags in use across the suite collection.

**Caching**: Tags responses cache briefly with automatic invalidation when suite entities are created, updated, or deleted. The cache supports efficient repeated queries for filter dropdown population without re-scanning the entire suite collection.

**Response Format**: The endpoint returns a success indicator and the tags array. Empty collections return an empty array, not an error.

**REQ-9.5.3.3** Regression tags aggregation endpoint

Regressions support categorization through tags enabling organization by release cycle, environment target, or any user-defined grouping. A dedicated endpoint returns all unique tags across all regressions, sorted alphabetically, supporting filter dropdowns in the UI. Empty collections return an empty array, not an error.

**REQ-9.5.3.5** Suite names for dropdown population

A dedicated lightweight endpoint supports suite selection UI components, specifically the Suites filter dropdown on the Tests list page.

**Purpose**: When users filter tests by suite, the UI only needs suite identifiers and display names - not full entity details like descriptions, test counts, status, or timestamps. The names endpoint provides this minimal data set efficiently, following the same pattern as `GET /environments/names`.

**Response Characteristics**: The endpoint returns all suites without pagination, sorted alphabetically by name. Each entry contains only the identifier and name fields. This contrasts with the full list endpoint which returns paginated results with complete entity details.

**No Pagination**: Unlike the standard list endpoint, the names endpoint returns all suites in a single response. Suite collections are expected to remain manageable, making full collection retrieval appropriate for dropdown population.

**Caching**: Responses cache briefly (60 seconds) with automatic invalidation on suite create, update, or delete operations.

**Use Cases**: The endpoint serves the Suites filter dropdown on the Tests list page.

**REQ-5.2.4.3**

**Execution History**: A test's past runs come from the execution listing filtered to the test (see [Runs and live updates API](03-runs-and-live-updates.md)), enabling trend analysis and regression detection.

**Caching and Performance**: A directory cache mirrors the test storage, and tag and list responses carry a 60-second cache lifetime.

**REQ-5.2.4.4**

**Caching and Performance**: Tag, name and list responses carry a 60-second cache lifetime. A version's response carries 60 seconds for the latest version and one hour for a historical one.

**Caching and Performance**: Tag, list and single regression responses carry a 60-second cache lifetime. A version's response carries 60 seconds for the latest version and one hour for a historical one.
:::

## Check a Test

::: basics
Ask WAVE to check a Test before you run it. The answer lists each problem and the Block that has it. The check changes nothing.

::: details
Send `POST /tests/{id}/validate?context={context}` to check a saved Test. This changes nothing. The context says how strict the check is:

| Context | Use it when | A required setting is missing, or an output goes to a variable of the wrong type |
|---|---|---|
| `load` (the default) | You open a Test in an editor. | A warning |
| `import` | You take a Test in from another source. | An error |
| `run` | You are about to run the Test. | An error |

You can send a workflow and variables that you did not save yet. WAVE then checks these in place of the saved ones. Without variables, it uses the saved ones.

To check a workflow that belongs to no Test, send its nodes and edges to `POST /workflows/validate`. This check looks only at the structure, such as a circle or a Block that no run can reach.

The answer to a check of a Test has three parts: `fatal`, `errors` and `warnings`. When WAVE finds no error, the status is 200 and the parts are in `data`. When it finds one, the status is 422 and they are in the first entry of `error.details`. A fatal problem stops the check, for example when the workflow is missing or runs in a circle. Otherwise you get all problems in one answer.

Each problem has these fields:

| Field | What it holds |
|---|---|
| `path` | The place in the JSON of the Test. |
| `node_id`, `node_label` | The ID and the name of the Block. |
| `element_type` | The type of the plugin or the control. |
| `code` | A code for your program. |
| `message` | A text for people. |
| `severity` | Error or warning. |
| `fix_action` | How WAVE can repair the problem, or `null` when it cannot. |

WAVE also checks a Suite or a Regression before it saves it. Each Test or Suite in it must exist and be there once.

::: design
**REQ-5.2.4.3**

**Validation**: Context-aware validation verifies structural integrity through a two-phase architecture with three validation contexts. The persistence path (create and update) runs validation through a single unified pipeline so both endpoints behave identically.

**Validation Endpoint** (`POST /tests/{id}/validate?context={context}`): The `context` query parameter determines severity classification. Three contexts are accepted by this endpoint: `load` (opening a test in the editor), `import` (importing from external source), and `run` (pre-execution check). On `load` context, required-parameter and output-binding-type errors become warnings (allowing the editor to open despite incomplete configuration); on `import` and `run` contexts, the same errors are blocking. The endpoint is read-only and returns the structured `{fatal, errors, warnings}` shape: 200 on clean validation, 422 with the same shape on failure. The request may carry an unsaved workflow and its variables; the endpoint then validates that body under the stored test's identity, with the stored variables when none are sent - the same body a run of an edited canvas executes. A fourth context, `save`, exists at the service layer for the persistence pipeline described below; it is not exposed on this endpoint because clients perform save through `POST /tests` or `PUT /tests/{id}` directly, and the pipeline runs validation internally as part of those requests.

**Two-Phase Validation**: Phase 1 checks for fatal structural errors (missing workflow, invalid node array, cycle detection) and fails fast - these are unrecoverable without manual intervention. Phase 2 collects all fixable errors and warnings across the entire workflow, providing comprehensive feedback in a single response.

**Error Structure**: Each validation error includes: `path` (JSON path to the problematic element), `node_id` (affected workflow node), `node_label` (human-readable node name), `element_type` (plugin or control type), `code` (machine-readable error code), `message` (human-readable description), `severity` (error or warning), and `fix_action` (description of the automatic fix available, or null for non-fixable errors).

**Standalone Workflow Validation** (`POST /workflows/validate`): Accepts a raw workflow payload (nodes and edges) and validates structural integrity without requiring a persisted test entity. Supports the same context parameter and returns the same error structure.

The default context is `load`. The three parts are in `data` when the status is 200, and in the first entry of `error.details` when it is 422.

**REQ-5.2.4.4**

**Validation**: Pre-save validation verifies structural integrity including test reference validation (existence verification for all referenced tests), ordering consistency (no gaps or duplicates in sequence), variable binding completeness, and naming uniqueness. Validation returns detailed errors and warnings, operating idempotently without side effects.

**Validation Strategy**: Pre-save validation verifies structural integrity including suite reference existence, ordering consistency (no gaps or duplicates), variable collision detection (see [Variables](#variables)), and naming uniqueness. Validation returns detailed errors and warnings, operating idempotently without side effects.
:::

### Error codes

::: details
| Group | What is wrong | Codes |
|---|---|---|
| Structure | The workflow is missing, has no valid list of nodes, or runs in a circle. These are fatal. | `MISSING_WORKFLOW`, `INVALID_NODES`, `CYCLE_DETECTED` |
| Identity of a node | A node has no ID or the ID of another node, or its type is missing, unknown or wrong. | `MISSING_NODE_ID`, `DUPLICATE_NODE_ID`, `INVALID_NODE_TYPE`, `MISSING_BLOCK_TYPE`, `UNKNOWN_BLOCK_TYPE`, `NODE_TYPE_MISMATCH` |
| Look of a node | The position, the name or the version is missing or not valid, or the description has more than 64 characters. | `INVALID_POSITION`, `MISSING_POSITION`, `MISSING_LABEL`, `INVALID_VERSION`, `DESCRIPTION_TOO_LONG` |
| Edges | An edge leads nowhere or back to its own node, is one too many, has a wrong type, or joins two paths of a Try / Catch. | `DANGLING_EDGE`, `SELF_LOOP_EDGE`, `MULTIPLE_EDGES`, `STALE_TARGET_HANDLE`, `INVALID_EDGE_TYPE`, `CROSS_SCOPE_EDGE` |
| ID of an edge | Two edges of one workflow have the same ID. | `DUPLICATE_EDGE_ID` |
| Required settings | A required setting is missing or empty. | `REQUIRED_PARAM_MISSING`, `REQUIRED_PARAM_EMPTY` |
| Settings | A Block has a setting that it does not know, or a value of the wrong type or outside its limits. | `UNKNOWN_SETTING`, `INVALID_SETTING_TYPE`, `INVALID_ENUM_VALUE`, `SETTING_BELOW_MINIMUM`, `SETTING_ABOVE_MAXIMUM`, `INVALID_SETTING_VALUE` |
| Entries | A key of a map or an entry of an array breaks the naming rule of its setting. Or the types of the entries do not match the value. | `INVALID_NAME`, `INVALID_ELEMENT_TYPES` |
| Keys of a map | Two keys are the same, or WAVE sets the key itself, such as the HTTP header `Content-Length`. | `MAP_KEY_DUPLICATE`, `MAP_KEY_BLOCKED` |
| TLS | The lowest TLS version is above the highest, or a cipher suite is unknown or does not fit the versions. | `TLS_VERSION_ORDER`, `TLS_CIPHER_UNKNOWN`, `TLS_CIPHER_OUT_OF_RANGE` |
| Multipart body | A part of the body is wrong. | `INVALID_MULTIPART_PART` |
| Secrets | You sent the mask `********` for a secret that WAVE does not have yet. | `MASKED_SECRET_VALUE` |
| Structure of a control | A control breaks its rules, such as a Switch with no case or a Parallel with fewer than two lanes. | `INVALID_CONTROL_STRUCTURE` |
| Break and Continue | The Block is outside a loop, or names a loop that does not hold it. | `BREAK_OUTSIDE_LOOP` |
| Assert and Halt | An item of an Assert has no ID, or a Halt outside a Function would stop the Function. | `MISSING_ASSERTION_ID`, `HALT_FUNCTION_SCOPE_OUTSIDE_FUNCTION` |
| Conditions | A condition has an unknown type or operator, or a value is both an expression and a template. | `INVALID_CONDITION` |
| Templates | A template stands where the value is not text. | `TEMPLATE_NOT_STRING` |
| Expressions | An expression or a template would change data. Make the change with a [Variable Setter](../../blocks/02-controls/11-variable-setter.md). | `EXPRESSION_CHANGES_DATA` |
| Output bindings | An output goes to a variable of another type. | `INVALID_OUTPUT_BINDING_TYPE` |
| Variables | A variable is not valid or not declared, or cannot be written by a Block. Or it has a reserved name, such as `system`, or the name of a profile alias. | `INVALID_VARIABLE`, `INVALID_VARIABLE_TYPE`, `RESERVED_VARIABLE_NAME`, `UNDECLARED_VARIABLE`, `ALIAS_NAME_CONFLICT`, `SETTER_TARGETS_NAMESPACE_VARIABLE`, `BINDING_TARGETS_NAMESPACE_VARIABLE` |
| Numbers | A setting, a variable, a condition or a column index breaks the rule for numbers. | `SETTING_TOO_MANY_DIGITS`, `INVALID_VARIABLE_VALUE`, `INVALID_COMPARE_VALUE`, `INVALID_COLUMN_INDEX` |
| Definition of a Function | The name is missing or too long, or an input or output is there twice or has no type. | `FUNCTION_NAME_REQUIRED`, `FUNCTION_NAME_TOO_LONG`, `DUPLICATE_INPUT_NAME`, `DUPLICATE_OUTPUT_NAME`, `INPUT_TYPE_MISSING`, `OUTPUT_TYPE_MISSING` |
| Use of a Function (warnings) | The Function has no Blocks, no Block reads an input, or no Block writes an output. | `EMPTY_FUNCTION_BODY`, `INPUT_HAS_NO_READER`, `OUTPUT_HAS_NO_PRODUCER` |
| Blocks in a Function | A Block names an unknown Block type, Function or version, or cannot be reached. A Try has no catch path. A Function holds itself, or holds a published Function that is still in edit mode. | `UNKNOWN_PLUGIN`, `MISSING_FUNCTION_ID`, `MISSING_FUNCTION_VERSION`, `TRY_WITHOUT_CATCH`, `NODE_UNREACHABLE`, `SELF_REFERENTIAL_FUNCTION`, `EDIT_MODE_DRAFT_IN_BODY` |
| Variables in a Function | A Block writes an input or reads a variable that the Function does not have, or expressions need each other in a circle. | `INPUT_WRITE_FORBIDDEN`, `EXTERNAL_SCOPE_READ_FORBIDDEN`, `UNRESOLVED_VARIABLE_REFERENCE`, `EXPRESSION_CYCLE` |

::: design
**REQ-5.2.4.3**

**Error Code Taxonomy**:

| Category | Error Codes | Description |
|----------|-------------|-------------|
| Structural | MISSING_WORKFLOW, INVALID_NODES, CYCLE_DETECTED | Fatal graph-level issues |
| Node identity | MISSING_NODE_ID, INVALID_NODE_TYPE, MISSING_BLOCK_TYPE, UNKNOWN_BLOCK_TYPE, NODE_TYPE_MISMATCH | Node metadata integrity |
| Node presentation | INVALID_POSITION, MISSING_POSITION, MISSING_LABEL, INVALID_VERSION | Visual and version metadata |
| Edge/graph | DANGLING_EDGE, SELF_LOOP_EDGE, MULTIPLE_EDGES, STALE_TARGET_HANDLE, INVALID_EDGE_TYPE, CROSS_SCOPE_EDGE | Graph topology issues |
| Parameters | REQUIRED_PARAM_MISSING, REQUIRED_PARAM_EMPTY | User-actionable; context-sensitive severity |
| Settings | UNKNOWN_SETTING, INVALID_SETTING_TYPE, INVALID_ENUM_VALUE, SETTING_BELOW_MINIMUM, SETTING_ABOVE_MAXIMUM, INVALID_SETTING_VALUE | User-actionable; a Block holds a setting it does not declare (or a condition item, branch or lane a key its shape does not have), a value not of the setting's type, a value outside the setting's allowed values, a number below its minimum or above its maximum, a null on a setting with a default, a setting marked both an expression and a template, or a value its control refuses, such as a For step of 0 or a Parallel lane time limit that is not a whole positive number |
| Entries | INVALID_NAME, INVALID_ELEMENT_TYPES | User-actionable; a map key or list item breaks the naming rule its setting declares, or an element-type record does not match its array or map value or names a type outside the six (REQ-3.1.3.19) |
| Control structure | INVALID_CONTROL_STRUCTURE | User-actionable; a control breaks its structure rules: an If/Else whose if branch is not first, whose else is not last or whose else holds conditions, a Switch with no case, more than one default or a default that is not last, a repeated branch or lane identity, or a Parallel with fewer than two lanes |
| Loop signals | BREAK_OUTSIDE_LOOP | User-actionable; a Break or Continue sits in no loop body, or aims at a loop whose body does not hold it |
| Conditions | INVALID_CONDITION | User-actionable; a condition row names an unknown item type, value type or operator, a filter row names an operator its column type does not offer, or a compare value or filter item is marked both an expression and a template |
| Templates | TEMPLATE_NOT_STRING | User-actionable; a template stands where the value is not text: a Variable Setter row on a variable that is not a string, a Setter entry whose element type is not string, or a compare value compared as a number |
| Function definitions | FUNCTION_NAME_REQUIRED, FUNCTION_NAME_TOO_LONG, DUPLICATE_INPUT_NAME, DUPLICATE_OUTPUT_NAME, INPUT_TYPE_MISSING, OUTPUT_TYPE_MISSING, EMPTY_FUNCTION_BODY, INPUT_HAS_NO_READER, OUTPUT_HAS_NO_PRODUCER | A Function the test holds has no name or one that is too long, or declares an input or output twice or without a type; the warnings name a Function with no Blocks, an input no Block reads and an output no Block writes |
| Function bodies | UNKNOWN_PLUGIN, MISSING_FUNCTION_ID, MISSING_FUNCTION_VERSION, INPUT_WRITE_FORBIDDEN, EXTERNAL_SCOPE_READ_FORBIDDEN, UNRESOLVED_VARIABLE_REFERENCE, EXPRESSION_CYCLE, TRY_WITHOUT_CATCH, NODE_UNREACHABLE | A Block in a Function's body names an unknown block kind, an unknown Function or a pinned version the library no longer holds, writes one of the Function's read-only inputs, or reads a variable outside the Function's own scope or one the Function does not declare; the Function's computed declarations form a cycle; a Try has no catch path; a Block cannot be reached from the start |
| Output bindings | INVALID_OUTPUT_BINDING_TYPE | User-actionable; type-incompatible binding to an existing variable |
| Variables | INVALID_VARIABLE, INVALID_VARIABLE_TYPE, UNDECLARED_VARIABLE, SETTER_TARGETS_NAMESPACE_VARIABLE, BINDING_TARGETS_NAMESPACE_VARIABLE | Variable integrity |
| Numbers | SETTING_TOO_MANY_DIGITS, INVALID_VARIABLE_VALUE, INVALID_COMPARE_VALUE, INVALID_COLUMN_INDEX | User-actionable; a Block setting, a variable value or default, a condition's compare-to value or a table column index breaks the one number rule (REQ-3.1.3.14) |
| Expressions | EXPRESSION_CHANGES_DATA | User-actionable; a field, template marker or variable expression would change data instead of only reading it. No automatic fix: the author rewrites the text and makes the change with a Variable Setter Block |
| Edge identity | DUPLICATE_EDGE_ID | User-actionable; two edges of one workflow, the test's own or a Function's, carry the same identifier. The finding names the identifier once. No automatic fix, and nothing else is repaired first, because the repairs find edges by their identifier: the test save, the Function save, the import, the Fix Endpoint and a run refuse the workflow as sent |

The check of a test returns these codes too:

- DUPLICATE_NODE_ID: two nodes have the same identifier.
- DESCRIPTION_TOO_LONG: the description of a Block has more than 64 characters. A save cuts it.
- MAP_KEY_DUPLICATE and MAP_KEY_BLOCKED: a key of a map setting is there twice, or is one that WAVE sets itself.
- ALIAS_NAME_CONFLICT: a variable has the same name as the alias of a profile in the test.
- TLS_VERSION_ORDER, TLS_CIPHER_UNKNOWN and TLS_CIPHER_OUT_OF_RANGE: the TLS versions or the cipher suites of a Block do not fit together.
- INVALID_MULTIPART_PART: a part of a multipart body is wrong.
- MASKED_SECRET_VALUE: a save holds the mask `********` for a secret that has no stored value.
- MISSING_ASSERTION_ID: an item of an Assert has no identifier. A save adds one.
- HALT_FUNCTION_SCOPE_OUTSIDE_FUNCTION: a Halt that stops its Function is in no Function.
- RESERVED_VARIABLE_NAME: a variable has the name `suite`, `regression` or `system`.
- SELF_REFERENTIAL_FUNCTION: a Function holds itself, directly or through another Function.
- EDIT_MODE_DRAFT_IN_BODY: a published Function inside another Function is still in edit mode. The `run` context does not report it.
:::

## Save and repair a Test

::: basics
When you save a Test, WAVE repairs small faults in its structure, such as a connection that leads nowhere. It tells you what it removed. When a problem needs you, WAVE saves nothing and says what is wrong.

::: details
`POST /tests` creates a Test, and `PUT /tests/{id}` changes one. Both work in the same way:

::: details design
```mermaid
flowchart TD
  accTitle: What WAVE does when you save a Test
  send[Create or update] --> check[Validate]
  check --> fix[Apply automatic fixes]
  fix --> again[Validate again]
  again -->|no error left| save[Save, with a list of repairs]
  again -->|errors left| refuse[Reject with status 422]
```

::: details
WAVE refuses the save when an error is left that it cannot repair. Examples are a required setting with no value, a variable that is not declared, or an output that goes to a variable of the wrong type. The status is 422, and `error.details` lists each problem with the fields that a check gives.

After a save, the answer holds the saved Test and a list of repairs. Each entry names a Block or a connection that WAVE removed, and the reason. For a connection inside a Function, it also names the Function Blocks around it. Read the list, because a later check does not show what was removed. It is empty when WAVE removed nothing. A request with several Tests gives one list for each Test.

`POST /tests/{id}/fix` repairs a saved Test. It saves the result and gives you the Test and the warnings that are left. It makes these repairs:

- It cuts a description of more than 64 characters to 64. A save does this too.
- It declares a variable that is used but not declared. The type comes from its use, and the value is null.
- When the uses of such a variable need different types, it does not declare it. It removes the output bindings that write to it.
- It gives an ID to a node or an item of an Assert that has none.
- It removes nodes that are not valid.
- It sets a missing position, and makes a missing name from the type of the Block.
- It removes edges that lead nowhere or back to their own node, and edges that are there twice.
- It removes edges that join two paths of a Try / Catch.
- It corrects a variable name that is not valid, also where Blocks use it.
- It turns a variable type that is not valid into `string`.

It cannot fill in a required setting or correct an output to a variable of the wrong type. These stay as warnings, and WAVE saves the rest.

WAVE repairs nothing when the Test has a fatal error, or when two edges have the same ID. For a repeated ID, the answer names it.

::: design
**REQ-5.2.4.3**

**Unified Persistence Pipeline**: Test creation (`POST /tests`) and test update (`PUT /tests/{id}`) share a single internal pipeline rather than independent inline checks. The pipeline validates the incoming workflow under save semantics, applies automatic fixes for the structural class of errors (auto-fixable graph and reference issues), re-validates, and rejects the request only when user-actionable errors remain. The user-actionable set comprises required-parameter errors (`REQUIRED_PARAM_MISSING`, `REQUIRED_PARAM_EMPTY`), the output-binding-type mismatch error (`INVALID_OUTPUT_BINDING_TYPE`), every other error that a save does not fix on its own, such as an undeclared variable or an error marked User-actionable in [Error codes](#error-codes), and any fatal structural error that survived auto-fix. On rejection, the response is 422 with the same structured error envelope used by the validation endpoint. A request with broken edges or missing node identifiers reaches storage in a structurally clean form, and a request that lacks required information is rejected with explicit feedback.

**Repair Reporting**: Automatic repair is not silent. When the pipeline removes a block or a connection to reach a structurally clean graph, the create and update responses carry a repair record alongside the saved test - each entry naming what was removed and why. A batch create or update carries the repair record of each test it saved under that test's identifier. A connection removed inside a Function body the test holds also names the Function Blocks that hold it, outermost first. A clean submission carries an empty list. Validating the saved test afterwards reports no errors, because the stored copy is already clean; the repair record is the only account of what the submission lost, so it travels with the response that performed the removal. The same record reaches recipe authoring over the assistant interface, where the author never sees the canvas and would otherwise have no way to learn that part of the submitted flow did not survive.

**Fix Endpoint** (`POST /tests/{id}/fix`): Validates the test, applies automatic fixes for the structural class of errors, saves the corrected test, and returns the fixed test data along with any post-fix warnings. Fix actions include: generating UUIDs for missing IDs, removing invalid nodes, setting default positions, generating labels from element type, filtering dangling/self-loop/duplicate edges, correcting invalid variable names (with reference updates), converting invalid variable types to string, and auto-creating undeclared variables with inferred types, holding null. User-actionable errors (`REQUIRED_PARAM_MISSING`, `REQUIRED_PARAM_EMPTY`, `INVALID_OUTPUT_BINDING_TYPE`) are not auto-fixed and surface in the post-fix warnings; the endpoint persists the structurally cleaned test even when these warnings remain, producing the valid-but-incomplete state that subsequent loads render with persistent alert cues. Refuses to fix fatal errors (returns error response). Refuses a test whose edges repeat an identifier, at any depth, without repairing anything: the response names the repeated identifier the way a refused save does, and the stored test is left as it was.

The Fix Endpoint also cuts a description of more than 64 characters to 64, gives missing identifiers to the items of an Assert, and removes connections that join two paths of a Try / Catch. When the uses of an undeclared variable need different types, it does not declare the variable. It removes the output bindings that write to it.
:::

## Import and export Regressions

::: basics
Export a Regression to a file to take it to another WAVE. The file names its Suites but does not hold them, so bring the Suites over first.

::: details
An export writes the name, the description, the variables, the tags and the list of Suites in their order. The file is YAML or JSON, and several Regressions give a ZIP archive. You choose if the file holds secret values masked (the default), encrypted or as real values.

The file holds only the IDs of the Suites. When a Suite does not exist on the other WAVE, the import takes it out of the list and warns you.

An import has two steps:

1. Send the file to be checked. WAVE saves nothing and tells you which Regressions it can import, and which names are already in use.
2. Send the file to be imported, with your choice for each name in use: skip it, overwrite the Regression here, or create a new one.

[Import and export](../../guide/10-organize-tests/05-import-and-export.md) tells about every kind of item.

::: design
**REQ-5.2.1.37** Regression import and export operations

Regression import/export enables portability across WAVE instances, following the same architectural pattern as suite import/export.

**Export**: Regression export serializes the definition including metadata, suite references (with ordering and version pinning), variable declarations, and tags. Export supports YAML and JSON formats with a choice for secret values: masked (the default), kept encrypted or decrypted. Suite references are exported as identifiers - the actual suite definitions are not bundled (suites must exist independently on the target instance). Single regression export produces a flat file; batch export produces a ZIP archive.

**Import**: Regression import validates the incoming definition before persisting. Validation includes name uniqueness checking, suite reference resolution (a referenced suite that does not exist is taken out of the list, with a warning), variable collision validation (see [Variables](#variables)), and structural integrity checks. When naming conflicts arise, the import system supports conflict resolution strategies: skip, update (overwrite), or create as new. Import operates as a two-phase process - a dry-run validation endpoint returns importability status and conflicts, followed by the actual import endpoint that accepts conflict resolution decisions.
:::

## Errors

::: basics
When WAVE refuses a request, the answer says why. For example, the name is already in use, or the ID does not exist.

::: details
| Status | When you get it |
|---|---|
| 400 | The request has a wrong form. Or a Suite or a Regression lists an item that does not exist, or one item twice. |
| 404 | No Test, Suite or Regression has this ID. |
| 409 | The name is already in use, or the item that you want to delete is running or paused. |
| 409 | Variables with the same name have different types. |
| 422 | The Test that you save or check has errors. |
| 500 | Something failed inside WAVE. |

[Read an error](index.md#read-an-error) tells what an error holds, and how to keep two people from overwriting each other.

::: design
**REQ-5.2.4.3**

**Error Handling**: Operations enforce consistency through validation and transactional semantics. Naming conflicts return conflict status, deletion of a test that is running or paused returns conflict with the identifiers of the runs, missing entities return not found, malformed requests return bad request with validation details, workflow validation failures return detailed graph analysis, and internal errors return server error with correlation identifiers. Optimistic concurrency control prevents conflicting modifications.

**REQ-5.2.4.4**

**Error Handling**: Operations enforce consistency through validation and transactional semantics. Naming conflicts return conflict status, deletion while a run of the suite is running or paused returns conflict with the executions that block it, missing entities return not found, malformed requests return bad request with validation details, test reference validation failures return detailed test identifiers, ordering validation failures return index analysis, and internal errors return server error with correlation identifiers. Optimistic concurrency control prevents conflicting modifications.

**Error Handling**: Operations enforce consistency through validation and transactional semantics. Naming conflicts return conflict status. Deletion with active execution references returns conflict with references. Missing entities return not found. Malformed requests return bad request with validation details. Suite reference and ordering validation failures return detailed diagnostics. Internal errors return server error with correlation identifiers. Optimistic concurrency control prevents conflicting modifications.

The statuses are 400 for a malformed request and for a test or suite in the list that does not exist or is there twice, 404 for a missing entity, 409 for a taken name, for a delete during a run and for variables of one name with different types, 422 for a test with errors, and 500 for an internal error.
:::
