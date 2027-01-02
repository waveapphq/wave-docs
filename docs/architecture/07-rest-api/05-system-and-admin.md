# System and admin API

::: basics
Use this API to check the health of WAVE, and to read the numbers that the Dashboard shows. In admin mode, you can also fill WAVE with data for an automated test, or clear it.

::: details
These endpoints do two kinds of work:

- **System**: The health checks and the Dashboard data show the state of WAVE.
- **Admin**: The admin endpoints change the stored data directly. Without them, you would need access to the files of WAVE, or a restart. Use them to prepare WAVE for automated tests, or to look for the cause of a problem.

The API calls a run an execution.

::: design
The Admin API provides controlled state manipulation capabilities for testing infrastructure and production debugging scenarios. These endpoints enable direct data store state changes, cache management, and execution control that would otherwise require file system access or service restarts.
:::

## Check the health of WAVE

::: basics
Ask WAVE if it responds, if it is ready for work, or how busy its host is. A monitoring system can ask this again and again.

::: details
There are three checks. Pick the one that fits your need:

| Check | Address | What it tells you | Goal for the time |
|---|---|---|---|
| Liveness | `/health` | WAVE responds, with HTTP 200. It looks at nothing else, so a short problem elsewhere does not matter. | Under 10 ms |
| Readiness | `/health/detailed` | WAVE can do its work. It gives the state of WAVE and of each component. | Under 100 ms |
| Detailed status | `/status` | The load of the WAVE host: the uptime, CPU, memory and disk. | Up to 500 ms |

Readiness looks at the free disk space and memory of the WAVE host:

| State | Meaning | Answer |
|---|---|---|
| Healthy | It works fully. | HTTP 200 |
| Degraded | It works, but with a problem or more slowly. More than 85 percent of the disk or the memory is in use. | HTTP 503 |
| Unhealthy | A critical failure stops it from working as it should. More than 95 percent of the disk or the memory is in use. | HTTP 503 |

One unhealthy component makes WAVE unhealthy. With no unhealthy component, one degraded component makes WAVE degraded.

The health endpoints need no admin mode. The liveness check also gives the version of WAVE. Use it to confirm an update or a rollback.

::: design
**REQ-5.2.4.11** System health and status endpoints

System health and status endpoints provide operational visibility into the WAVE backend service state, enabling monitoring systems and operational teams to assess health, detect degradation, and make deployment decisions based on real-time system state.

**Health Check Architecture**: The system exposes three endpoint levels for different operational needs. Liveness checks confirm basic service availability with minimal overhead, returning HTTP 200 for responsive processes without dependency validation to avoid false negatives during transient failures. Readiness checks validate full operational capability including storage accessibility, configuration validity, and resource availability, returning HTTP 200 when ready for traffic or HTTP 503 when dependencies fail or resources are insufficient. Detailed status endpoints expose component-level health with uptime, CPU, memory and disk for operational diagnostics.

**Health State Classification**: Components report health as healthy when fully operational, degraded when functional but experiencing issues or performance reduction, unhealthy when critical failures prevent normal operation, or unknown when assessment cannot complete. The overall service health aggregates component states with conservative evaluation where any unhealthy component renders the service unhealthy, and any degraded component without unhealthy components renders it degraded.

**Component Health Assessment**: Health checks evaluate storage accessibility for artifact directories and file system operations, configuration validity ensuring required parameters are present and values are valid, resource availability with disk space and memory thresholds, and application state confirming initialization completed without critical errors. Assessment runs asynchronously with non-blocking evaluation to prevent request queue buildup and configurable timeouts preventing hung checks from affecting service responsiveness.

The addresses are `/health` for liveness, `/health/detailed` for readiness and `/status` for the detailed status. Readiness is degraded when more than 85 percent of the disk or the memory is in use, and unhealthy above 95 percent. Both states answer HTTP 503.

**Performance and Caching**: Liveness checks target sub-10ms response optimized for high-frequency polling. Readiness checks target sub-100ms response balancing comprehensive validation with responsiveness. Detailed status allows up to 500ms for thorough assessment. Health check results are cached with configurable TTL to prevent excessive re-evaluation while maintaining freshness for operational decisions. Cache invalidation occurs on configuration changes or detected state transitions.

**Lifecycle Integration**: Services start in unhealthy state until initialization completes including configuration load, resource validation, and storage preparation. State transitions to ready when all components report healthy. Graceful shutdown transitions to not ready before stopping request processing. Health endpoints remain available throughout the lifecycle for monitoring continuity. Version information updates on deployment for tracking and rollback verification.

**Monitoring and Observability**: Structured health responses enable parsing by monitoring systems with standardized status indicators and component breakdowns. Alert threshold guidance helps operations teams configure degraded and unhealthy state notifications.
:::

## Read the Dashboard data

::: basics
One request gives you the numbers of the Dashboard: how many Tests, Suites and Regressions you have, what changed, and how recent runs went.

::: details
All the data comes in one answer, so every number is from the same moment. The [Dashboard](../../guide/10-organize-tests/04-dashboard.md) asks for it every 5 seconds.

| Part | What it holds |
|---|---|
| `metrics` | The number of Tests, Suites and Regressions. For runs, it has the time window in days, the total, and how many are running, passed and failed. |
| `recentActivity` | The Tests, Suites and Regressions that changed last. Each one has its ID, type, name and the time. |
| `recentExecutions` | The runs that started in the time window. Each one has its ID, environment, name, type, progress in percent, start time and status. |
| Metadata | The time of the answer, and a list named `errors`. |

The time window is 24 hours. WAVE keeps the answer for 5 seconds, so a number can be a few seconds old. The goal for an answer is under 200 ms.

| Problem | Answer |
|---|---|
| WAVE cannot reach its storage at all. | HTTP 503 |
| WAVE cannot read one part. | HTTP 200 with the other parts. The list `errors` tells what failed. |

An empty list means that there are no items. When WAVE could not read a list, its value is `null`. Look into `errors` before you use the numbers.

::: design
**REQ-5.2.1.43** Status Dashboard screen (system overview with entity counts, recent activity feed, running executions list)

The status dashboard endpoint provides an aggregated view of system state for the main navigation dashboard. It consolidates multiple data sources into a single response, eliminating multiple client requests and ensuring consistent point-in-time snapshots.

**Aggregation Architecture**: The endpoint aggregates four data sources: entity counts (tests, suites, regressions) retrieved without loading full entity data; execution statistics within a configurable time window (default 24 hours) with running, passed, and failed breakdowns; recent activity listing the most recently modified tests, suites and regressions; and running executions with progress percentages and current block information.

**Response Structure**: The response contains three main sections plus metadata. The metrics section provides entity counts as objects containing count properties and execution statistics including the time window in days, total count, and status breakdowns for running, passed, and failed executions. The recentActivity section lists recently modified entities with identifier, entity type, display name, status context string (formatted as "Type · ParentName" for frontend composition with relative timestamps), and ISO 8601 timestamp. The runningExecutions section lists active executions with identifier, environment name, entity name, entity type, progress percentage, start timestamp, and status. Response metadata includes generation timestamp and errors array for partial failure reporting. Empty state detection is derived client-side from zero entity counts.

**Performance and Caching**: The endpoint targets sub-200ms response using optimized count queries and indexed execution lookups. Results cache with short TTL (default 5 seconds) balancing freshness with performance. Cache invalidation occurs on entity or execution state changes.

**Real-time Integration**: The dashboard page polls this endpoint every 5 seconds.

**Error Handling**: Complete storage unavailability results in HTTP 503. Partial failures (e.g., one entity type unreadable) return HTTP 200 with available data; failed sections return null instead of empty values, and an errors array in response metadata describes what failed. This allows the frontend to distinguish "zero items" (empty array) from "failed to fetch" (null) and display appropriate messaging.
:::

## Allow admin mode

::: basics
Admin mode is off by default, because its requests can delete data. The person who starts WAVE must allow it first. Then you turn it on with a request.

::: details
Admin mode needs two steps, so nobody uses it by accident:

1. Allow it when you start WAVE, with the environment variable `WAVE_ADMIN_ALLOWED`. You cannot change this while WAVE runs.
2. [Turn it on](#turn-admin-mode-on-and-off) with a request while WAVE runs.

The variable allows admin mode with `true`, `1` or `yes`. The values `false`, `0` and `no` do not. Capital letters make no difference. Any other value counts as not allowed, and so does a variable that is not set.

These two steps give three states:

| State | What the admin endpoints do |
|---|---|
| Not allowed (the default) | Every one answers HTTP 404, as if it did not exist. The answer is the same whatever you send. WAVE logs the request, so the person who runs WAVE can see it. |
| Allowed, but off | You can turn admin mode on and off, and read its status. A request that changes data gets HTTP 403, and the message says to turn on admin mode first. |
| On | Every one works. |

So HTTP 404 means that this WAVE does not allow admin mode. HTTP 403 means that it is allowed, but off.

The requests that show or end your Workbench session need no second step. They work as soon as admin mode is allowed, so an automated test can clean up with them.

The log levels, the defaults of the Workbench and the masking of secrets are settings, not admin features. Their [endpoints](04-files-and-reports.md#configuration-and-settings) work the same whether or not admin mode is allowed.

::: design
**REQ-5.2.6.1** Admin mode toggle (startup flag to allow, API endpoint to activate/deactivate)

The admin mode toggle implements a two-layer security model that prevents accidental or unauthorized use of dangerous state manipulation operations. This design ensures admin capabilities are explicitly opted-in at deployment time and explicitly activated at runtime, providing defense in depth against misuse.

**Two-Layer Security Architecture**

The security model separates the ability to use admin features from their actual activation:

- Layer 1 (Deployment Gate): A startup configuration flag determines whether admin mode CAN ever be enabled for this deployment. This gate is controlled by operators during deployment and cannot be changed at runtime. When disabled, all admin endpoints return HTTP 404 Not Found as if the API does not exist, preventing capability enumeration by attackers.

- Layer 2 (Runtime Activation): When the deployment gate allows admin mode, runtime API endpoints control whether admin mode IS currently active. This enables activation for specific operations with explicit enable/disable lifecycle.

**Deployment Gate Configuration**

The deployment gate uses environment variable configuration following WAVE's standard configuration patterns. The admin allowed flag defaults to disabled, requiring explicit opt-in for any deployment where admin capabilities are needed. This prevents accidental exposure of admin endpoints in production deployments where the environment variable is not set.

Configuration follows the existing WAVE naming convention with the WAVE_ prefix. The value accepts standard boolean representations (true/false, 1/0, yes/no) with case-insensitive parsing. Invalid values are treated as disabled to fail safely.

The variable is `WAVE_ADMIN_ALLOWED`.

**Security State Matrix**

The system operates in one of three security states based on the combination of deployment gate and runtime activation:

- State 1 (Fully Disabled): When the deployment gate disallows admin mode, all admin endpoints return HTTP 404 Not Found as if the API does not exist. This conceals the existence of admin capabilities from potential attackers. This is the default state for production deployments. The answer is exactly that of an unknown address whatever the request holds - a valid body, values of the wrong type, broken JSON or no body - because the gate decides before the body is read.

- State 2 (Allowed but Inactive): When the deployment gate allows admin mode but admin is not currently activated, only the activation, deactivation and status endpoints are accessible. State manipulation endpoints return HTTP 403 Forbidden until admin mode is explicitly enabled.

- State 3 (Fully Active): When both the deployment gate allows admin mode and admin has been activated at runtime, all admin endpoints are accessible. This state enables full state manipulation capabilities.

**What Is Not an Admin Feature**

The log levels, the Workbench defaults and the secret masking controls are settings of this WAVE, not admin features. Their endpoints live under `/settings` and answer the same whether or not admin mode is allowed (see 4.11.4).

The endpoints that show or end the Workbench session need admin mode to be allowed, but not active.

Requests to state manipulation endpoints when admin is allowed but not enabled return HTTP 403 Forbidden with an error message indicating admin mode must be enabled first. This creates a clear distinction: HTTP 404 means admin is not available in this deployment, while HTTP 403 means admin is available but not currently activated.

Admin mode state integrates with the application configuration system but is stored separately from persistent configuration. The deployment gate is read from configuration at startup and cached. Runtime activation state is held in memory only.
:::

## Turn admin mode on and off

::: basics
Give a reason when you turn on admin mode. It stays on until you turn it off or WAVE restarts.

::: details
| Request | What you send | What you get |
|---|---|---|
| Turn on | The reason, in a JSON body | The time, the reason, and a list of what you can now do. |
| Turn off | Nothing | The time, and how long admin mode was on. |

- When admin mode is allowed, a request to turn it on with no reason, or an empty one, gets HTTP 400. WAVE logs the reason and shows it in the [status](#read-the-admin-status).
- When admin mode is already on, a new request changes the reason and the time.
- When admin mode is already off, a request to turn it off does nothing.
- After a restart, admin mode is off again, so turn it on again.
- When WAVE runs more than once, each running copy has its own admin mode.

::: design
**REQ-5.2.6.1**

**Runtime Activation Endpoints**

The activation endpoint enables admin mode for the current server instance. It requires a reason parameter documenting why admin mode is being enabled, supporting audit trail requirements. The reason is logged and included in the admin status response. Activation is idempotent; calling enable when already enabled updates the reason and refreshes the activation timestamp.

The deactivation endpoint disables admin mode, returning the system to the allowed-but-inactive state. All subsequent state manipulation requests are rejected until admin mode is re-enabled. Deactivation is also idempotent; calling disable when already disabled has no effect.

**Activation Lifecycle**

Admin mode activation is instance-scoped, meaning each server instance maintains its own activation state.

Activation persists for the lifetime of the server process. Server restart returns the system to the allowed-but-inactive state, requiring explicit re-activation. This ensures admin access is not accidentally preserved across deployments or restarts.

**Request and Response Patterns**

The enable endpoint accepts a JSON request body containing the reason for activation. The response confirms activation with the timestamp when admin mode was enabled and the provided reason. The response also indicates the full set of admin capabilities now available.

The disable endpoint requires no request body. The response confirms deactivation with the timestamp when admin mode was disabled and the duration for which admin mode was active.

Both endpoints return HTTP 404 Not Found when the deployment gate disallows admin mode, concealing the existence of admin capabilities. Server-side logging captures the blocked attempt for operator visibility, allowing debugging without exposing information to clients.

**Error Handling**

When the deployment gate allows admin mode, a missing or empty reason on an enable request returns HTTP 400 Bad Request with a clear error message. The reason requirement ensures audit trail completeness and prevents accidental activation without documentation.

**Integration with Application Lifecycle**

The admin activation state is exposed through the admin status endpoint for monitoring and operational visibility. Health check endpoints do not require admin mode and remain accessible regardless of admin state.
:::

## Read the admin status

::: basics
Ask if admin mode is allowed and on, since when, and why.

::: details
| Value | What it tells you |
|---|---|
| Allowed | If you can turn on admin mode. It stays the same until WAVE restarts. |
| Active | If admin mode is on now. |
| Time | When it was turned on, as an ISO 8601 time in UTC. It is null while admin mode is off. |
| Reason | Why it was turned on. It is null while admin mode is off. |

The status works while admin mode is off, so you can read it before you change anything. When admin mode is not allowed, the answer is HTTP 404.

A script or a CI/CD system can check the status before its tests. A monitoring system can warn you when admin mode is on for too long or when nobody expects it.

::: design
**REQ-5.2.6.2** Admin mode status endpoint (enabled state, activation time, reason)

The admin mode status endpoint provides visibility into current admin mode state for operators, monitoring systems, and automation tooling. This endpoint serves as the primary mechanism for querying whether admin capabilities are available and active.

**Status Information Model**: The response includes four fields: deployment gate status indicating whether admin mode can be enabled (static per server lifetime), activation status indicating whether admin mode is currently active (dynamic), activation timestamp in ISO 8601 UTC format for audit trail support, and activation reason documenting why admin mode was enabled. When inactive, timestamp and reason are null; when active, all fields are populated.

**Access Control**: The status endpoint follows the admin security model. When the deployment gate disallows admin mode, returns HTTP 404 Not Found concealing admin capabilities. When allowed, the endpoint is always accessible regardless of activation state, enabling operators to check availability before attempting operations.

**Operational Use Cases**: Supports pre-operation verification before state manipulation, monitoring and alerting for unexpected or prolonged admin sessions, audit and compliance through timestamp and reason accountability, and automation integration for CI/CD pipelines and testing frameworks to verify admin setup.
:::

## Reset the data

::: basics
A reset clears the Tests, the runs and other test data, so an automated test starts without old data. You must confirm it in the request, and you can choose what to clear.

::: details
A reset needs admin mode. Set `confirm` to `true` in the request, or the answer is HTTP 400.

You can send a `scope`, which is a list of the kinds of data to clear. Without a scope, WAVE clears its default set:

| Data | Name in `scope` | When a reset clears it |
|---|---|---|
| Tests, Suites and Regressions | `entities` | By default |
| All published [Functions](../../guide/08-functions/index.md), with all their versions | `functions` | By default |
| Test data files | `testdata` | By default |
| Runs in memory, with their records, variables and runtime state | `executions` | By default |
| Environments | `environments` | Only when you name it |
| Connection profiles | `profiles` | Only when you name it |
| History of [AI assistants](../../guide/13-ai-assistants/index.md) | `mcp` | Only when you name it |
| Network settings: the host key policy, the choice of public certificate authorities, the additional certificates and the proxy | `network` | Only when you name it |
| The list of [trusted SSH hosts](../../guide/14-settings/02-trusted-ssh-hosts.md) | `ssh-hosts` | Only when you name it |
| Plugins, the configuration and artifact files | None | Never |

When you clear only some kinds, the rest can point to things that are gone. For example, a run can refer to a Test that you deleted. This is on purpose, so you can test how such errors look.

A reset never closes the connection of an AI assistant.

The answer gives the number of cleared items for each kind of data, and the time in UTC. WAVE also clears its caches, such as the one of the Dashboard, and logs the reset. For test data files and network settings, the number is always 0.

A reset does not delete the files of the runs. After a restart of WAVE, the runs are in the list again.

| Answer | When you get it |
|---|---|
| HTTP 400 | The request has no confirmation, or the scope names an unknown kind of data. |
| HTTP 403 | Admin mode is allowed, but off. |
| HTTP 404 | Admin mode is not allowed. |
| HTTP 500 | The storage failed. WAVE stops there, and the answer says what it cleared before that. |

::: design
**REQ-5.2.6.3** State reset endpoint (clear all entities and executions)

The state reset endpoint clears all test data from the system, enabling clean-slate scenarios for E2E testing and development workflows. The operation maintains symmetry with bulk upsert capabilities: anything that can be injected can be cleared.

**Scope**: The reset clears all test data categories: entity definitions (tests, suites, regressions), the Functions library (every published Function with all its versions), test data files, and the execution state held in memory (records, variables and runtime state). System infrastructure is preserved: plugins, configuration, credential profiles and artifact files remain untouched.

**Runtime History**: The activity history the assistant integration accumulates in memory is clearable through the same endpoint, but only when named explicitly, so that routine test-data resets leave diagnostic history intact. Live assistant connections are never dropped by a reset: they are governed by the integration's own connect and disconnect lifecycle.

**Selective Reset**: An optional scope parameter accepts a list of categories to clear (e.g., only executions). When omitted, all test data categories are cleared, the Functions library included; the Functions library can also be named alone. Environments, credential profiles, assistant history, network settings (the host key policy, the public certificate authorities choice and the additional certificates) and the trusted SSH hosts list are cleared only when named. Selective reset enables testing error isolation scenarios but may leave WAVE in an inconsistent state (e.g., executions referencing deleted entities). This is intentional for testing edge cases and error handling paths.

The names in the scope are `entities`, `functions`, `testdata`, `executions`, `environments`, `profiles`, `mcp`, `network` and `ssh-hosts`. The scope `network` clears the proxy too.

The count of `testdata` and of `network` is always 0. A reset does not delete the files of the runs, so the runs are in the list again after a restart.

**Safety**: Beyond requiring active admin mode, the endpoint requires an explicit confirmation parameter set to true in the request body. Requests without confirmation return HTTP 400 Bad Request. This prevents accidental invocation through automation or operator error.

**Execution**: Each data category clears independently with failures isolated per category. The response includes item counts cleared per category and an ISO 8601 UTC timestamp. Partial success scenarios report what was cleared before any failure. All related caches (including dashboard cache) are invalidated after clearing.

**Error Handling**: Returns HTTP 404 when deployment gate disallows admin, HTTP 403 when admin not enabled, HTTP 400 for missing confirmation, and HTTP 500 for storage errors with partial results in the response body.

**Audit**: Reset operations are logged with timestamp, admin session details, and counts per category cleared.
:::

## Change many items at once

::: basics
Add, change or delete many Tests, runs or other items with one request. Use this to fill WAVE with data before an automated test.

::: details
These endpoints are for programs. They take effect at once. To bring in a file and decide what to do about conflicts, use [Import and export](../../guide/10-organize-tests/05-import-and-export.md) instead.

One request can mix these operations:

| Operation | What it does | When it fails |
|---|---|---|
| Add | Makes a new item. | The item exists already. |
| Modify | Changes only the parts that you send. | The item does not exist. |
| Replace | Makes the item, or replaces the one that exists. | It works in both cases. |
| Delete | Deletes the item. | The item does not exist. |

Each kind of item has its own endpoint:

| Item | Required | Optional |
|---|---|---|
| Run | ID, type, the Test, Suite or Regression that it ran, and status | Progress in percent, environment, times |
| Test | ID, name, version | Description, tags |
| Suite | ID, name, version | Its Tests |
| Regression | ID, name, version | Its Suites |
| Environment | ID, name | Description |
| Connection profile | ID, name | The settings of its type, such as database, SSH or HTTP |

WAVE does the operations in their order. When one fails, WAVE stops there. The operations before it stay, and the answer gives the position of the one that failed, counted from 0.

A request that fails gets HTTP 400, 403, 404 or 500, or HTTP 409 when an item exists already. The [environment](../../guide/09-run-and-debug/02-environments.md) 'Local' cannot be deleted or renamed, so such a request gets HTTP 409 too. After a request, WAVE clears its caches and writes a line to the log.

To put data on the Dashboard, add runs.

::: design
**REQ-5.2.6.4** Bulk entity operations (overview)

The bulk entity endpoints enable controlled data manipulation for E2E testing scenarios. Unlike the user-facing import feature which provides file-based import with conflict resolution UI, these admin endpoints are programmatic, immediate, and support the full range of CRUD operations.

**Operations**: Add (create, fails if exists), Modify (partial update, fails if not exists), Replace (upsert), Delete (fails if not exists). Mixed operations within a single request are supported.

**Common Behavior**: All bulk endpoints share consistent patterns for referential integrity validation, cache invalidation, error handling (404/403/400/500), and audit logging. Entity-specific details are documented in each sub-requirement below.

**Implementation Strategy**: Each entity type has a dedicated endpoint.

An add of an item that exists answers HTTP 409, and so does a delete or a rename of the environment 'Local'. The first operation that fails ends the request, and the operations before it stay. The answer gives its position, counted from 0.

**REQ-5.2.6.4.1** Bulk execution operations

Manages execution records - the primary mechanism for seeding dashboard test data. Required fields: identifier, entity type (test/suite/regression), source entity reference, and status. Supports optional progress percentage, environment, and timestamps for timeline visualizations.

**REQ-5.2.6.4.2** Bulk test operations

Manages test definitions - the atomic execution units containing validation logic and block sequences. Required fields: identifier, name, and version. Supports optional description and tags.

**REQ-5.2.6.4.3** Bulk suite operations

Manages test suites - containers that group related tests with shared configuration and execution order. Required fields: identifier, name, and version. Supports optional test references.

**REQ-5.2.6.4.4** Bulk regression operations

Manages regressions - top-level containers grouping suites for comprehensive validation cycles. Required fields: identifier, name, and version. Supports optional suite references.

**REQ-5.2.6.4.5** Bulk environment operations

Manages environment definitions - named configuration contexts that categorize connection profiles for deployment targets (Production, Staging, Development, QA). Required fields: identifier and name (unique). Supports optional description.

**REQ-5.2.6.4.6** Bulk profile operations

Manages connection profiles - configuration containers storing credentials and parameters for external systems. Required fields: identifier and name. Supports type-specific connection parameters (database, ssh, http, etc.).
:::
