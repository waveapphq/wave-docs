# Variables, profiles and environments API

::: basics
Use this API to work with variables, connection profiles and environments from another program. A variable holds a value that Tests use. A connection profile holds the address and the credentials of another system. An environment, such as Staging, names a place where your Tests run.

::: details
These endpoints read and change three things that Tests share:

| Thing | What it holds |
|---|---|
| Variable | A value with a name and a type. WAVE keeps variables at four levels: system, Regression, Suite and Test. |
| Connection profile | The address and the credentials of another system, such as a database or an SSH server. Many Tests can use one profile. |
| Environment | The name of a place where you run Tests, such as Production, Staging, Development or QA. A profile can hold values for each environment. |

You pick an environment when you run a Test. To do the same work in the app, see [Variables](../../guide/06-variables/index.md), [Connection profiles](../../guide/12-connection-profiles.md) and [Environments](../../guide/09-run-and-debug/02-environments.md).

::: design
**REQ-5.2.4.7** Variable management endpoints

Variable management endpoints provide access to the variable system enabling scope-level storage, variable manipulation, expression evaluation, and runtime variable watching. Variables are stored independently at each level (system, regression, suite, test). Test-level variables are accessed by name in expressions. System, suite, and regression variables are accessed via namespace expressions at runtime. All variables support typed values, computed expressions, and secret masking.

**REQ-5.2.4.8** Connection profiles endpoints

Connection profile endpoints provide lifecycle operations for connection profiles enabling creation, modification, type discovery, and schema retrieval. Profiles encapsulate connection configuration for external systems including databases, SSH servers, HTTP services, Kubernetes clusters, and OpenSearch instances, providing reusable connection definitions across tests and regressions.

**REQ-4.7.10** Environment-specific configurations

Environments represent named configuration contexts that categorize deployment targets and enable organized management of connection profiles. Each environment (Production, Staging, Development, QA) serves as a logical grouping that profiles can reference, allowing users to select an execution context when running tests.
:::

## Levels of variables

::: basics
WAVE stores variables at four levels: system, Regression, Suite and Test. A Test reads its own variables by name, and the others with the level in front, such as `suite.region`.

::: details
| Level | Name in an expression |
|---|---|
| System | `system.var_name` |
| Regression | `regression.var_name` |
| Suite | `suite.var_name` |
| Test | `var_name` |

`GET /variables/scopes` returns these levels in this order. The API calls a level a scope. The levels are separate: no level takes a value from another one. [Variables](../../guide/06-variables/index.md) tells what each level is for.

Each variable has a name and a type. The type is `string`, `integer`, `float`, `boolean`, `array`, `map` or `table`, as [Value types](../../guide/06-variables/05-value-types.md) explains. A variable can also have these parts:

- **A value**: A variable that you create without a value holds null. The answer then has no value field.
- **An expression**: WAVE stores the expression and works out its value when a run reads the variable.
- **A secret mark**: WAVE masks the value, as [Secret values](#secret-values) tells.

::: design
**REQ-5.2.4.7**

**Scope Discovery**: The system exposes available variable storage levels through a dedicated endpoint returning the ordered list: system, regression, suite, and test. Scope discovery enables clients to understand where variables can be stored and managed. These are storage categories, not an inheritance hierarchy - no level inherits from or resolves against another.

**Variable Storage**: Each level (system, regression, suite, test) independently stores variables with name, type, and value. System variables provide configuration available to all tests via `system.var_name` namespace expressions. Regression variables establish campaign-wide values accessed via `regression.var_name`. Suite variables customize for functional areas accessed via `suite.var_name`. Test variables specify scenario parameters and are accessed directly by name. System variables are managed through a dedicated settings interface with full CRUD, export, and import capabilities.

**Type System**: Variables support primitive types (string, integer, float, boolean), collection types (array), maps (key-value dictionaries), and tables (two-dimensional matrices). Special modifiers include secret indicators and computed expressions. Type information accompanies variable metadata enabling appropriate handling. Computed variables store expressions rather than literal values, with evaluation occurring at access time within execution context.

**Variable Storage Model**: Each variable is a named entry with a type field and, where the author supplied one, a value field (or an expression flag with the expression as value for computed variables). A variable declared without a value carries no value field at all, rather than an invented default; a variable always holds a value, so one declared with no value holds null, and the creation editors preset the type's default (see REQ-3.1.3.20). There are no external references.

**Variable Value Unwrapping**: During execution, structured variable entries (type + value) are unwrapped to extract the raw value before passing to plugin executors. This applies uniformly across test, suite, and regression execution contexts.
:::

## Read and change variables

::: basics
You can read all variables of a level and replace them. For a Test, you can also change only some of them. WAVE checks your change before it saves it.

::: details
Each level has its own endpoints:

| Level | Read | Change |
|---|---|---|
| System | `GET /variables/system` | `POST /variables/system` replaces them all. |
| Regression | `GET /regressions/{id}` | `PUT /regressions/{id}` with `variables` replaces them all. |
| Suite | `GET /suites/{id}/variables` | `PUT /suites/{id}/variables` replaces them all. |
| Test | `GET /tests/{id}/variables` | `PATCH /tests/{id}/variables` replaces them all. With `"merge": true`, it changes only the variables that you send, and the others stay as they are. |

A read returns each variable with its name and type, its value if it has one, and says if it is secret or computed.

The system variables have more endpoints:

- **Delete**: Removes one variable by its name, or all of them.
- **Export**: Writes them to JSON or YAML. Secret values are masked (the default), encrypted or real.
- **Import**: Reads them from JSON or YAML, and keeps the variables that the file does not name. A check before the import lists each wrong expression as an error.

WAVE checks a change before it saves it. It refuses these:

- An expression that is not valid. Every endpoint in the table makes this check. So do an import of system variables, Suites or Regressions and the tools of an [AI assistant](../../guide/13-ai-assistants/index.md).
- A system variable with a name that is not valid or a type that does not exist.
- System variables with expressions that refer to each other in a circle.
- A change with `"merge": true` that gives a variable another type. To change a type, replace the whole collection and send a value that fits the new type. WAVE converts nothing.

::: design
**REQ-5.2.4.7**

**Variable Retrieval**: Entity-specific variable retrieval accepts scope and entity identifier, returning all variables defined at that scope level. Responses include variable metadata such as type information, secret indicators, and computed expression status. Retrieved variables reflect the declared state at the specific scope. Each variable includes a name and a type, and a value where one was given.

**Variable Modification**: Three modification patterns support different use cases. Setting variables replaces the entire variable collection for an entity, useful for bulk configuration or reset operations. Updating variables performs merge semantics, adding or modifying specified variables while preserving unmentioned ones. Deleting variables removes individual named variables from an entity's scope. All modification operations validate variable names, types, and expression syntax before applying changes, and reject any change that would introduce a circular reference between computed variables.

**Variable Identity and Mutation**: A variable's identity is bound to its name within a scope. Renaming a variable - changing its name without changing other fields - preserves value, type, secret flag, and any associated expression unchanged; the rename is a pure identity change at the storage layer. Type changes are accepted when the whole collection is set, while an update that gives a variable another type is refused as a type mismatch. A type change constitutes a redefinition of the variable's data shape: clients that drive a type change supply a value compatible with the new type, and the system replaces the prior value rather than attempting cross-type coercion. The frontend variable editor surfaces this redefinition as an explicit user action so the loss of the prior value is intentional rather than incidental.

The variables of a saved test are read and changed at `/tests/{id}/variables`, where `"merge": true` keeps the variables that the request leaves out. The variables of a saved suite are at `/suites/{id}/variables`. Those of a regression come and go with the regression itself.

**System Variable Endpoints**: System variables have dedicated endpoints for retrieval, bulk replacement, individual and bulk deletion. Responses use the same structure as entity-scoped variables. Import and export support JSON and YAML formats with a choice for secret values: masked (the default), kept encrypted or decrypted.

An import adds to the stored variables and keeps the ones that the file does not name.

**Expression Check on Every Save**: Every path that saves variables refuses a malformed expression with the check recipes use: the system variable save and import (import validation lists it as an error), the entity variable set and update, the Test variable update, Suite and Regression create and update and their variable updates, and the MCP tools update_variables, create_suite, update_suite, create_regression and update_regression. The MCP tools check before saving, save nothing and return an error finding, code `INVALID_EXPRESSION`, step `variables.<name>`, problem `Expression is not valid: <message>`. A Suite, Regression or System variable dialog whose save is refused shows the error through its save error.

**Caching and Performance**: Variable metadata caches with invalidation on modification operations. Watch registrations maintain efficient polling with minimal overhead.
:::

## Expressions and live values

::: basics
Send an expression to see its result or to check it. You can also read the live values of the variables in the Workbench.

::: details
An expression can use variables, arithmetic and logical operators, and built-in functions. [Expressions](../../guide/06-variables/07-expressions.md) tells what you can write.

| Request | What it does |
|---|---|
| `POST /variables/evaluate` | Works out an expression and returns the result. |
| `POST /variables/validate-expression` | Checks an expression without running it. It reports a wrong form and variables that do not exist. |

Send the variables that the expression needs as `variables` in `context`. WAVE uses them for this one answer and does not save them. The check finds variables that do not exist only when you send the ones that do.

The result is the same as in a run. A null result comes back as null. An expression that fails gives the same message as in a run.

The read of a Workbench session lists the variable scopes of the session in `variable_scopes`: the Test, and each Function that the session holds. Another read gives the variables of one scope. Each variable has its value, masked when it is a secret, and two more fields:

- `given` is true when a run, a Block or an edit of the 'Current' value gave the variable a value.
- `currentEdit` holds the kind and the source of an expression or a template that you typed as the 'Current' value. It is empty when there is none, or when WAVE has already worked it out.

These fields bring back the live values and your edits after you reload the Workbench.

::: design
**REQ-5.2.4.7**

**Expression Evaluation**: The expression evaluation endpoint processes variable expressions with optional context, returning computed results. Expression syntax supports direct variable references for test-level variables and namespace-prefixed references for system, suite, and regression variables, along with arithmetic and logical operators and built-in functions. Context objects provide additional variables for evaluation without persisting them. Evaluation resolves namespace references against the appropriate level's variables when entity context is provided. Evaluation uses the evaluator a run uses, so a preview and a run agree: a null result is returned as null, and an expression a run would refuse, or one that fails, fails here with the run's message instead of echoing its text.

**Expression Validation**: Syntax validation enables pre-flight checking of expressions without execution. Validation returns structural correctness, identifies undefined variable references when context is provided, and reports type compatibility warnings. Validation operates without side effects, suitable for real-time editor feedback.

**Variable Watching**: Debug-oriented watch functionality registers interest in specific variables, returning a watch identifier for subsequent polling. Watch registration accepts variable paths with optional namespace qualifiers. Watched value retrieval returns current values for all registered variables in a watch session. Watch unregistration releases resources when debugging completes. Watch functionality integrates with execution context for real-time debugging scenarios described in [execution control endpoints](03-runs-and-live-updates.md).

**Live Session Variables**: The Workbench session read lists the variable scopes the session holds, in `variable_scopes`: the Test scope, and each Function instance path in the form the per-scope variables read takes. The per-scope variables read of a session gives each variable two fields beside its masked value: `given`, true when the session gave the variable a value, by a run, a Block or a Current edit; and `currentEdit`, the kind (expression or template) and source of a Current expression or template edit not yet evaluated, and empty otherwise. Session recovery reads every scope with these fields, so a page reload brings back live values and Current edits (REQ-3.2.1.6).

**Watch List Persistence**: The list of variables a user chooses to watch persists in frontend localStorage as part of the Workbench draft state. This enables watch lists to survive page refreshes while being cleared when the user closes or switches tests. The backend watch registry remains in-memory and ephemeral, serving only as a WebSocket subscription mechanism for real-time value updates. On page reload, the frontend restores the watch list from localStorage and re-registers with the backend for WebSocket notifications.

The endpoints are `POST /variables/evaluate` and `POST /variables/validate-expression`. Both take the variables of the expression as `variables` in `context`.
:::

## Secret values

::: basics
You can send a password or another secret to WAVE, but an answer shows only a mask. A setting in WAVE can show secrets.

::: details
You can send a secret when you create or change a variable or a profile. WAVE masks it in the answers of the API, in the log and in error messages. This is true for a variable that you mark as secret, and for a secret field of a profile. The secret fields of a profile are its passwords, API keys, private keys and tokens. WAVE always stores such a field encrypted, also when your request does not mark it as secret.

You can send back what you read. When a stored secret comes back as the mask `********`, WAVE keeps the secret that it has.

Two things can show a secret:

- The settings for each place in 'Settings' > 'General', as [Masking and reveal](../../guide/07-secrets/01-masking-and-reveal.md) tells.
- The tool of an AI assistant that reveals a secret. It needs the setting for its place, and your clear consent.

A variable whose expression reads a secret is not secret by itself, so WAVE does not mask its result. A read of system, Suite or Regression variables marks it with `contains_secret: true`. When an assistant saves one, WAVE saves it and returns the warning `SECRET_DERIVED_VALUE`. Mark the variable as secret, or keep it out of the log.

::: design
**REQ-5.2.4.7**

**Secret Handling**: Variables marked as secrets receive special treatment throughout the system. Secret values are masked by default in API responses, log output, and error messages; the per-surface reveal flags in Settings > General and the MCP reveal tool, which needs its surface's flag on and explicit consent, are the deliberate exceptions. Secret indicators propagate through computed expressions: an expression variable that reads a secret carries `contains_secret: true` on every read (the variable endpoints, and the MCP variable list, Suite and Regression reads), and an MCP organize write that saves one returns the `SECRET_DERIVED_VALUE` warning recipes give, `Expression for '<name>' reads secret '<secret>'; a derived value is not masked`, with the fix `Mark '<name>' secret: true, or avoid logging it`. The save is not refused, and the indicator does not mark the variable secret (REQ-3.1.3.13). Modification operations accept secret values for storage but subsequent retrieval returns masked placeholders.

**REQ-5.2.4.8**

**Secret Handling**: Credential fields within profile configurations receive special treatment throughout the system. Passwords, API keys, private keys, and tokens are marked as secret fields in type schemas. Secret values are accepted during creation and update and are masked by default in API responses: retrieval operations return masked placeholders indicating secret presence without exposing values. The reveal flags in Settings > General are the deliberate exception. A declared secret parameter of a typed profile is always stored sealed and returned masked, whatever secret flag the request's value wrapper carries, so no client can store it in the clear. Converting a typed profile to custom keeps every declared secret parameter secret: each becomes a custom parameter marked secret.

A request that sends the mask `********` for a stored secret keeps the stored value.
:::

## Profile types

::: basics
Each profile has a type, such as Database, SSH or HTTP. The type decides which fields the profile has. Use Custom for any other system.

::: details
[Choose a type](../../guide/12-connection-profiles.md#choose-a-type) lists the name and the starting value of each field.

| Type | What the profile holds |
|---|---|
| Database | Host, port, database, username, password, certificates, the check of the server certificate, and driver options. |
| SSH | Host, port, username, and a password or a key. |
| HTTP | Base URL, default headers, credentials, certificates and a request timeout. |
| Kubernetes | URL of the API server, a token or a client certificate with its key, the CA certificate, a server name for the certificate check, and a namespace. |
| OpenSearch | One cluster URL with the host and the port in it, username, password, API key, bearer token, certificates, and the check of the server certificate. |
| Custom | The parameters that you choose. |

A profile says where a system is, how WAVE trusts it and who WAVE is to it. What changes from request to request belongs on the Block:

- For a database, set the database type, TLS, the timeouts and the limits for rows and batches on the Block.
- For OpenSearch, set the index pattern, the time range and the timeouts on the Block.

More rules for the fields of a profile:

- The port of an SSH or Database profile is from 1 to 65535. WAVE refuses any other port with `must be between 1 and 65535`.
- [SFTP](../../blocks/04-remote/03-sftp.md) uses an SSH session, so an SSH profile covers it too.
- In a Kubernetes profile, the check of the server certificate starts as on, and the namespace starts as `default`. Use one profile for each cluster or namespace. WAVE reads no kubeconfig file during a run.

One endpoint lists the types with a description of each. Another returns the schema of one type: its required and optional fields, with their starting values. A program can build a form from it, and check a profile before it sends it.

::: design
**REQ-5.2.4.8**

**Type Discovery**: Type listing endpoints expose available profile types enabling dynamic client configuration. Type discovery returns the complete enumeration of supported types with descriptions. Schema retrieval for specific types returns JSON Schema definitions describing required and optional configuration fields, enabling client-side form generation and pre-submission validation. Each field carries its declared starting value where the schema declares one, so a client can open a new profile on the value the type is meant to start at rather than on a blank.

**Configuration Structure**: Profile configurations follow type-specific schemas while sharing common patterns. All profiles support optional description fields for documentation. Connection-oriented profiles name their target by host and port, or by one URL where the plugin takes one, plus a timeout where the type keeps one. Authentication-aware profiles support multiple credential types including passwords, API keys, certificates, and token-based schemes.

**Failover Configuration**: The database profile names one endpoint and carries no failover list (SQL-14).

**REQ-4.7.3** Connection profiles (database, SSH, HTTP)

**Profile Types**: The system supports predefined profile types covering common integration targets:

- **Database**: Configures a relational database target under the SQL block's own names - host, port, database, username, password, the TLS trust material (verify_ssl, ca_cert, client_cert, client_key) and driver_options; the database type, the TLS toggle, the timeouts and the row and batch bounds are picked on the block, never stored on the profile
- **SSH**: Defines remote shell access with host, port (1 to 65535, refused outside that range with `must be between 1 and 65535` at `config.port`, as the database port is), username, and key or password authentication; it is also how the SFTP block connects, since that block rides a session SSH Session Open opened with this profile
- **HTTP**: Establishes a base URL with default headers, credentials, TLS trust and client identity, and a request timeout
- **Kubernetes**: Configures cluster access with a service account token or client certificate (see REQ-4.7.7)
- **OpenSearch**: Configures a search cluster target under the OpenSearch block's own names - one cluster URL, username, password, API key, bearer token and the TLS trust material (verify_ssl, ca_cert, client_cert, client_key); there is no host and port pair, since the URL carries both, and the index pattern, the time range and the timeouts are picked on the block, never stored on the profile
- **Custom**: Provides an extensible escape hatch for systems not covered by predefined types, accepting arbitrary configuration objects validated at runtime

**REQ-4.7.5** Profile fields based on plugin requirements

**Type Fidelity**: A profile type's fields mirror the plugin that type exists for, under that plugin's own names. They carry what describes the target - where it is, how it is trusted, and who WAVE is to it - and never per-request tuning, which belongs on the block that makes the request.

**No SFTP Type**: There is no `sftp` profile type. The SFTP block has no connection rows of its own: it names an SSH session, and the `ssh` profile bound on SSH Session Open carries the connection (SFTP-1).

**REQ-4.7.7** Kubernetes cluster profiles with namespace

Kubernetes profiles carry exactly what the K8s Connect block consumes: the API server URL, a bearer token or a client certificate and key, the server CA certificate, a server certificate check that starts on, an override for the server name the certificate is matched against, and a default namespace that starts at "default". Token and client key are secret fields with the standard write-only treatment. The profile stores explicit fields, never the kubeconfig itself, so nothing at runtime parses kubeconfig files or reads them from the backend host. Multiple profiles target multiple clusters or namespaces; blocks receive the values through the standard profile binding and expression surface.
:::

## Manage profiles

::: basics
Create, change, copy, delete and find profiles. WAVE does not delete a profile that a Test uses.
:::

### Create and change a profile

::: details
| Operation | Rules |
|---|---|
| Create | Send a name, a type and the fields of the type. A description and tags are optional. The name must be unique. |
| Read | Read one profile by its ID, or the whole list. |
| Update | Change the fields, or turn the profile into a Custom one. |
| Duplicate | Copies a profile. Send a new name, or WAVE adds `(Copy)` to the old one. When that name is taken too, WAVE refuses the copy. No Test uses the copy yet, so you can change all of it. |
| Delete | Works only when nothing uses the profile. |

WAVE checks each field of a type, in the base values and in the values of every environment. You can add parameters of your own to a profile. WAVE checks such a parameter only against the type of value that you give it.

While a Test uses a profile, you can add parameters to it, but you cannot remove or rename one, or change its type.

The type can change only to Custom. This keeps every parameter, so you can do it while a Test uses the profile. Secret fields stay secret.

::: design
**REQ-5.2.4.8**

**Lifecycle Management**: The system supports full CRUD operations for profiles. Profile creation establishes metadata including name, type, and type-specific configuration. Each profile type defines its own configuration schema covering connection parameters, authentication credentials, and behavioral options. A typed profile (database, ssh, http, kubernetes, opensearch) holds its type's declared parameters and may also hold extra parameters of the author's own: a declared parameter keeps its type's checks (value type and bounds), and an extra parameter is checked only against its own declared value type. Creation checks the base configuration and every environment's values against the type, whichever of them the request carries, so a bad value is refused wherever it sits. A profile's type changes only from a typed type to custom, through the update endpoint and the MCP update tool alike; the conversion changes no parameter, so it is allowed on a profile in use, and an update that sends the profile's current type is no change. An update of a profile in use may add parameters but never removes or renames one. Retrieval supports individual access by identifier and bulk listing. Deletion enforces usage checking to prevent orphaned references in connectivity plugins, returning conflict status when profiles are in active use.

An update also cannot change the type of a parameter of a profile in use: `Cannot change parameter type of a profile in use by {usage} test(s)`.

**Caching and Performance**: Profile metadata caches with invalidation on modification operations. Type schemas cache with extended TTLs as schema definitions change infrequently.

**REQ-4.7.4** Profile management UI support

**Profile Duplication**: The duplicate endpoint creates a copy of an existing profile with a new unique name. Duplication resets usage count to zero, enabling full edit freedom on the copy. The default copied name appends a counter suffix (e.g., "Profile Name (Copy)"). Custom names can be provided in the request body.
:::

### Find a profile

::: details
The list of profiles comes [in pages](index.md#read-a-list). These parameters of the request are all optional:

| Parameter | What it does | Default |
|---|---|---|
| `page` | The number of the page. The first one is 1. | 1 |
| `per_page` | Profiles on a page, from 1 to 100. | 20 |
| `sort_by` | Sorts by `name` or `type`. | `name` |
| `sort_order` | Sets the order: `asc` or `desc`. | `asc` |
| `search` | Finds text in the name. Capital letters make no difference. | |
| `type` | Keeps the profiles of one type, such as `ssh`. | |
| `tags` | Keeps the profiles that have at least one of these tags. | |

When you use several filters, a profile must match all of them. WAVE sorts the whole list before it cuts it into pages. The answer also gives the total number of profiles, the current page, the number of profiles on a page and the number of pages.

A tag is a short text such as `staging` or `critical`. WAVE removes spaces at its start and end, and refuses an empty tag. `/profiles/tags` returns every tag in use once, in alphabetical order.

::: design
**REQ-4.7.4**

Profile listing endpoints support pagination, sorting, and filtering to enable efficient UI presentation and navigation.

**Pagination**: List endpoints accept pagination parameters enabling efficient retrieval of large profile collections. The `page` parameter specifies the 1-based page number (default 1). The `per_page` parameter controls results per page (1-100, default 20). Response includes pagination metadata with total count, current page, items per page, and total pages enabling client-side pagination controls.

**Sorting**: The `sort_by` parameter accepts field names for result ordering (name, type). The `sort_order` parameter specifies direction (asc, desc, default asc). Sorting applies before pagination ensuring consistent result ordering across pages.

With no `sort_by`, the profiles come sorted by name.

**Filtering**: Multiple filter parameters enable narrowing results:

- **search**: Case-insensitive text search matching profile names
- **type**: Filter by profile type (database, ssh, http, etc.)
- **tags**: Filter by tags using OR logic (a profile matches when it has any of the specified tags), the one tag rule of every tag filter in WAVE (LIST-30)

Filter parameters combine with AND logic. Empty or omitted filters return all matching profiles.

**Tags Support**: Profiles support categorization through tags - an optional list of string labels. Tags enable organization and filtering of profiles (e.g., "production", "staging", "database", "critical"). The `/profiles/tags` endpoint returns all unique tags across all profiles, sorted alphabetically, enabling tag autocomplete and filter suggestions in the UI.

Tag validation enforces:
- Tags must be strings
- Empty strings and whitespace-only tags are rejected
- Leading/trailing whitespace is trimmed
- Duplicate tags are preserved as provided
:::

## Environments

::: basics
Create, change and delete environments. When you delete one, WAVE also removes its values from every profile.

::: details
An environment has an ID and a name that no other environment has. Its tags are words such as `production` or `us-east`.

| Operation | What it does |
|---|---|
| Create | Needs a name. A description and tags are optional. Returns the new environment with its ID and times. |
| List | Returns the environments [in pages](index.md#read-a-list), sorted by name or by usage. Each one has its ID, name, description and the number of profiles that use it. |
| Read | Returns one environment with all its details and the number of profiles that use it. |
| Update | Changes the name, the description or the tags. |
| Duplicate | Makes a copy and adds `(Copy)` to its name. The values in the profiles stay with the first one. |
| Delete | Removes the environment, and its values from every profile. The API does not ask first, so let your program ask the person. |
| List names | Returns the ID, name and tags of every environment in one answer, in alphabetical order. Use it for a menu. |
| List tags | Returns every tag in use once, in alphabetical order. The list is empty when there are no tags. |

A client can keep the names and the tags for up to 60 seconds. The app does not: it reads the names again each time a list of environments opens.

::: design
**REQ-4.7.10**

**Entity Identity**: Each environment has a unique identifier (UUID), a human-readable name that must be unique across all environments, and an optional description field for documentation purposes. The name serves as the primary display identifier in UI components such as environment selectors.

**Profile Association**: Environments serve as organizational containers for connection profiles. A profile holds `environment_values` keyed by environment, so each environment can have values in multiple profiles. This association enables environment-scoped profile discovery and filtering.

**Usage Tracking**: The system maintains a count of associated profiles for each environment.

Lifecycle operations for environments enable creation, retrieval, modification, and deletion through a consistent REST API following patterns established by other entity endpoints.

**Create Environment**: Accepts name (required, must be unique) and description (optional). Returns the created environment with generated identifier and timestamps. Returns HTTP 400 for validation failures and HTTP 409 for a duplicate name.

**List Environments**: Returns all environments with pagination support, always including Local (REQ-4.7.10 Built-in Local Environment). Supports sorting by name or usage. Returns environment summaries including identifier, name, description, and profile count.

**Get Environment**: Retrieves a single environment by identifier. Returns HTTP 404 if not found. Response includes full entity details and associated profile count.

**Update Environment**: Modifies environment name, description and/or tags. Name changes validate uniqueness. Returns HTTP 400 for validation failures, HTTP 404 if not found, and HTTP 409 with `Local is built in and cannot be renamed` when the request changes Local's name.

**Delete Environment**: Removes an environment by identifier and removes that environment's values from every profile; callers confirm first. Returns HTTP 404 if not found. Local is never removed: a single, bulk or admin bulk delete that includes it returns HTTP 409 with `Local is built in and cannot be deleted` and changes nothing.

Creation also takes tags. A duplicate endpoint makes a copy of an environment, with `(Copy)` after its name. The values that profiles hold for the first one are not copied.

**REQ-4.7.10** Environment selection for execution context

A dedicated lightweight endpoint supports environment selection UI components across the application (workbench, test/suite/regression execution dialogs, profile management).

**Purpose**: When users select an environment for test execution, the UI only needs environment identifiers and display names - not full entity details like descriptions, usage counts, or timestamps. The names endpoint provides this minimal data set efficiently.

**Response Characteristics**: The endpoint returns all environments without pagination, sorted alphabetically by name. Each entry contains only the identifier, name, and tags fields. This contrasts with the full list endpoint which returns paginated results with complete entity details.

**No Pagination**: Unlike the standard list endpoint, the names endpoint returns all environments in a single response. Environment collections are expected to remain small (typically under 100 entries), making full collection retrieval appropriate for dropdown population.

**Tags Inclusion**: Tags are included in the response, so a selector can show them without another API call.

**Caching**: Responses cache briefly (60 seconds) with automatic invalidation on environment create, update, or delete operations. This balances responsiveness to changes with efficient repeated queries for selector population.

**Use Cases**: The endpoint serves components that need environment selection including the workbench environment selector, test/suite/regression run dialogs, and profile management forms. These components call the names endpoint rather than the full list endpoint with pagination parameters, and call it again each time the window or menu that holds the list opens, past any cached answer. The list they have shows until the answer comes, and a failed read keeps it.

**REQ-9.5.3.4** Environment tags aggregation endpoint

Environments support categorization through tags enabling organization by deployment stage, region, or any user-defined grouping (e.g., "production", "staging", "development", "us-east", "eu-west").

**Tags Discovery**: A dedicated endpoint returns all unique tags across all environments, sorted alphabetically. This supports filter dropdowns in the UI enabling tag-based environment filtering. The endpoint returns an array of tag strings representing the complete set of tags in use across the environment collection.

**Caching**: Tags responses cache briefly with automatic invalidation when environment entities are created, updated, or deleted. The cache supports efficient repeated queries for filter dropdown population without re-scanning the entire environment collection.

**Response Format**: The endpoint returns a success indicator and the tags array. Empty collections return an empty array, not an error.
:::

## The Local environment

::: basics
Every WAVE has the environment `Local`, so you can run a Test on a new WAVE at once. You cannot delete or rename it.

::: details
A run always has an environment to use. `Local` is there from the first start of WAVE, and also after a reset of the environments or a restore. It starts with no description and no tags. You can change both, but not its name.

- Its ID is the same on every WAVE: `00000000-0000-0000-0000-000000000001`.
- WAVE refuses to delete it, alone or together with other environments. Nothing in the request is then deleted.
- An assistant sees it in the list of environments like any other one.
- A backup from another WAVE never adds a second `Local`. The preview of a [restore](../../guide/14-settings/06-backup-and-restore.md#when-an-item-is-already-here) shows it as a conflict with the reason `Already in this WAVE`.

::: design
**REQ-4.7.10** Built-in Local Environment

Every WAVE has an environment named `Local`, so a run always has an environment to use, from the first start of a fresh install on. A person who has never opened Settings can pick Local in any environment picker and run a test.

**Fixed Identity**: Local has the same identifier on every WAVE, `00000000-0000-0000-0000-000000000001`. A backup made on another WAVE therefore lists Local once in the restore preview, matched by its fixed identifier: it counts as a conflict with the reason `Already in this WAVE`, never as a second Local or a name clash.

**Always Present**: Every read of the environment store makes sure Local exists before it answers. Local is there on a fresh install, after an admin reset of environments and after a restore, with no window in which a run finds no environment. When it is created it has no description and no tags.

**What Can Change**: Local's name is locked; its description and tags stay editable like those of any environment.

**What Is Refused**: Local cannot be deleted or renamed. A single delete, a bulk delete and an admin bulk delete that include Local are refused with HTTP 409 and `Local is built in and cannot be deleted`; an update that changes Local's name is refused with HTTP 409 and `Local is built in and cannot be renamed`. Local stays as it was.

**For Assistants**: The MCP environment list shows Local as a plain row, with no field that marks it as built in.
:::

## Errors

::: basics
When WAVE refuses a request, the answer says why. For example, an expression is not valid, or a Test still uses the profile.

::: details
For variables:

| Answer | When you get it |
|---|---|
| 400 | The name of a system variable is not valid. The answer gives the rule for names. |
| 400 | A change with `"merge": true` gives a variable another type. The answer names the expected type and the type that you sent. |
| 400 | An expression is not valid: `Variable '<name>': Expression is not valid: <message>`. |
| 404 | The Test, the Suite, the Regression or the system variable does not exist. |

For profiles:

| Answer | When you get it |
|---|---|
| 400 | The type of the profile does not exist. The answer lists the valid ones. |
| 400 | A field is wrong: `Configuration validation failed at '{path}': {reason}`. |
| 400 | You change the type to one that is not Custom: `A profile's type can change only to custom`. |
| 404 | No profile has this ID. |
| 409 | Another profile has the name. |
| 409 | You remove or rename a parameter while Tests use the profile: `Cannot remove or rename parameters of a profile in use by {usage} test(s)`. |
| 409 | You change the type of a parameter while Tests use the profile: `Cannot change parameter type of a profile in use by {usage} test(s)`. |
| 409 | You delete a profile that is in use. The answer names the Tests that use it. |

For environments:

| Answer | When you get it |
|---|---|
| 400 | A value that you send is not valid. |
| 404 | No environment has this ID. |
| 409 | Another environment has the name. |
| 409 | You delete `Local`: `Local is built in and cannot be deleted`. |
| 409 | You rename `Local`: `Local is built in and cannot be renamed`. |

An assistant gets an error with the code `INVALID_EXPRESSION` for a wrong expression, and WAVE saves nothing. In the app, the window of the variable shows the error.

::: design
**REQ-5.2.4.7**

**Error Handling**: Consistent error responses for: invalid scope (400 with valid scopes), missing entity (404), invalid variable name (400 with naming constraints), malformed expression (400 `Variable '<name>': Expression is not valid: <message>`, where `<message>` is the syntax message recipe validation gives), type mismatch (400 with expected/actual types), missing watch registration (404). Individual system variable deletion returns 404 when the variable does not exist.

**REQ-5.2.4.8**

**Error Handling**: Operations enforce validation through consistent error responses. Invalid profile types return bad request with valid type enumeration. Missing profiles return not found with identifier context. Configuration validation failures return bad request with schema violation details including field paths and constraint descriptions, as `Configuration validation failed at '{path}': {reason}`. A type change to anything but custom returns bad request with `A profile's type can change only to custom`. Removing or renaming a parameter of a profile in use returns conflict with `Cannot remove or rename parameters of a profile in use by {usage} test(s)`. Deletion of in-use profiles returns conflict with referencing entity information. Creating, duplicating or renaming a profile onto a name another profile holds returns conflict.
:::
