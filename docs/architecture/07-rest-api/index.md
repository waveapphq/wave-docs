# REST API

::: basics
The REST API lets another program do what you do in WAVE. For example, a script can start a run and read its result. A program sends a request to an address of WAVE and gets an answer. 'Settings' > 'WAVE Server' shows the address on the card 'Backend Server'.

::: details
The REST API gives a program access to all parts of WAVE. A script or a web page of your own can use it. The program sends an HTTP request to an endpoint, which is one address of the API, and gets an answer.

The address starts with that of the backend server. 'Settings' > 'WAVE Server' shows it on the card 'Backend Server'. Add the path of the endpoint, such as `/tests`.

The server also describes its API. [Read and try the API](#read-and-try-the-api) tells where.

::: design
The WAVE REST API provides comprehensive access to all system functionality through a well-organized, RESTful interface. The running server serves the complete API specification in OpenAPI format at `/openapi.json` and `/openapi.yaml`, with interactive views at `/docs` and `/redoc`.

Settings > WAVE Server shows the address of the server on the card Backend Server.
:::

## Find the right endpoint

::: basics
The endpoints are in groups, such as Tests, runs or reports. Each group works in the same way.

::: details
| Group | What you can do | More |
|---|---|---|
| Tests, Suites and Regressions | Create, change, order and check them, and work with their versions. | [Tests, Suites and Regressions API](01-tests-suites-and-regressions.md) |
| Functions | Create them, add versions, and run one on its own. | [Functions](../../guide/08-functions/index.md) |
| Executions | Start and stop a run, follow it, and read its logs and statistics. The API calls a run an execution. | [Runs and live updates API](03-runs-and-live-updates.md) |
| Debug | Set breakpoints, step through a Test and run a Block again. | [Runs and live updates API](03-runs-and-live-updates.md) |
| Variables | Manage variables, and evaluate and check expressions. | [Variables, profiles and environments API](02-variables-profiles-and-environments.md) |
| Profiles and environments | Manage connection profiles and the environments that they have values for. | [Variables, profiles and environments API](02-variables-profiles-and-environments.md) |
| Import and export | Move items between files and WAVE, with a check of each file. | [Import and export](../../guide/10-organize-tests/05-import-and-export.md) |
| Artifacts | List and download the files of a run. | [Files and reports API](04-files-and-reports.md) |
| Test data | List, upload and change the input files of a Test. | [Files and reports API](04-files-and-reports.md#read-test-data) |
| Reports | Make a report of a run. | [Files and reports API](04-files-and-reports.md#reports) |
| Health and status | Check the health of the server, read its version and its metrics, and get the summaries of the Dashboard. | [System and admin API](05-system-and-admin.md) |
| Admin | Reset the data or change many items at once, for automated tests. | [System and admin API](05-system-and-admin.md#allow-admin-mode) |
| Backup | Make a backup, restore one, and set the schedule. | [Backup and restore](../../guide/14-settings/06-backup-and-restore.md) |
| Log levels, Workbench defaults and masking of secrets | Read and change these settings of WAVE. | [Files and reports API](04-files-and-reports.md#configuration-and-settings) |
| Network and MCP server | Read and change these settings of WAVE. | [Settings](../../guide/14-settings/index.md) |

Every group uses the standard HTTP methods: GET, POST, PUT, PATCH and DELETE. The names of the addresses and the status codes follow the usual rules of REST.

::: design
The API is organized into the following functional groups:

**Foundation & Infrastructure**
- Health & Status: System health checks, version info, metrics, and dashboard summaries
- Configuration: System configuration management with key-value access

**Core Entity Management**
- Tests: Test workflow operations, versioning, variable management, and workflow validation
- Suites: Test suite management, versioning, and test ordering
- Regressions: Regression suite operations, versioning, and suite composition

**Execution & Monitoring**
- Executions: Execution control (start/stop), progress monitoring, logs, and statistics
- Debug: Interactive debugging with breakpoints, step-over/step-into, and block re-execution

**Supporting Services**
- Variables: Hierarchical variable management, expression evaluation, and validation
- Profiles: Connection profile management for target environments

**Data Operations**
- Import/Export: Workspace and entity import/export with validation
- Artifacts: Test artifact management and download
- Reports: Report generation from execution artifacts

Each API group provides consistent CRUD operations with standard HTTP methods (GET, POST, PUT, PATCH, DELETE) and follows RESTful conventions for resource naming and status codes.

The API also has groups for Functions, environments, the test data of a Test, admin tasks, backups, the network settings and the MCP server.
:::

## Read a list

::: basics
A long list comes in pages. Your request says which page you want and how many items it holds.

::: details
Two parameters choose the part of a list that you get:

| Parameter | What it does |
|---|---|
| `page` | The number of the page. The first one is 1. |
| `per_page` | How many items a page has, from 1 to 100. The default is 20 for most lists, and 50 for Functions and artifacts. |

The answer has the items in `data`. In `pagination`, it has the total number of items and the number of pages. Many lists also take a search text and tags.

To fill a menu in your own program, use a short list. `/environments/names` and `/suites/names` return every item at once, sorted by name. Each item has only its ID and its name, and an environment has its tags too.

::: design
Lists take `page` (from 1) and `per_page` (1 to 100). The default of `per_page` is 20, and 50 for Functions and artifacts. The answer holds the items in `data` and the totals in `pagination`. Many lists also take a search text and tags.

Entity list filters that populate dropdowns from **other entities** (e.g., filtering tests by suite) use dedicated lightweight `GET /{entity}/names` endpoints rather than the full paginated list endpoint. These return only the fields needed for selection UI (`id`, `name`), sorted by name, with no pagination overhead.

Established pattern: `GET /environments/names` → `[{id, name, tags}]` for environment dropdowns. Same pattern applies to suites.
:::

## Read and try the API

::: basics
Add `/docs` to the address from the card 'Backend Server', and open it in your browser. The page lists every endpoint. Click 'Try it out' to send a real request from there.

::: details
The server makes these pages and files from its own code, so they always match the endpoints that it has. Add the path to the address from the card 'Backend Server':

| Path | What you get |
|---|---|
| `/docs` | Swagger UI, an interactive page. 'Try it out' sends a real request and shows the answer. |
| `/redoc` | ReDoc, a page that is easier to read and to print. |
| `/openapi.json` | The whole description of the API in JSON, for tools. |
| `/openapi.yaml` | The same description in YAML. |

For each endpoint, the description tells you:

- The method, the path and what the endpoint does.
- Each parameter: where it goes, if it is required, its default value and its limits.
- The form of the request and of each answer, with examples of success and of errors.

The description follows the OpenAPI standard, version 3.0 or later. Other tools can use it to make client code, to test the API or to act as a stand-in for the server. You can also download it to read it offline.

Your browser loads parts of `/docs` and `/redoc` from the internet. Without a connection, these two pages stay empty.

::: design
**REQ-5.2.3.6** OpenAPI/Swagger documentation auto-generation

The OpenAPI documentation system provides machine-readable API specifications and interactive documentation that enables client developers, API consumers, and testing tools to understand and interact with the WAVE REST API. It leverages FastAPI's built-in OpenAPI schema generation capabilities to automatically produce comprehensive, accurate, and always up-to-date API documentation.

**Documentation Architecture**
- Automatic OpenAPI 3.0+ schema generation from FastAPI route definitions
- Interactive Swagger UI for human-readable API exploration and testing
- Alternative ReDoc interface for clean, print-friendly API reference
- JSON/YAML schema export endpoints for programmatic access and code generation
- Schema validation ensuring documentation accuracy matches implementation

**Documentation Access Patterns**
- Swagger UI served at standard path for interactive exploration
- ReDoc interface at alternative path for clean reading experience
- OpenAPI JSON available programmatically for tooling integration
- OpenAPI YAML for configuration management and version control

**Interactive Documentation Features**
- Swagger UI at dedicated path for browser-based API exploration
- "Try it out" functionality allowing live API calls from documentation interface
- Request/response examples with syntax highlighting
- Response visualization with formatted JSON and status code highlighting

The browser loads parts of `/docs` and `/redoc` from the internet, so both pages stay empty without it.

**API Specification Coverage**
- Complete endpoint catalog with HTTP methods, paths, and operation identifiers
- Request parameter documentation including path, query, header, and cookie parameters
- Request body schemas with validation rules and example payloads
- Response schemas for all status codes with success and error examples
- Type definitions for all data models with field descriptions and constraints

**Endpoint Metadata**
- Endpoint grouping by functional tags for logical organization
- Human-readable summaries and detailed descriptions for each operation
- Operation identifiers for stable client code generation
- External documentation links for complex operations requiring additional context

**Request Documentation**
- Parameter location specification (path, query, header, cookie)
- Required vs optional parameter distinction
- Default values for optional parameters
- Parameter validation constraints (min/max, pattern, enum)
- Example values demonstrating proper parameter usage
- Content type negotiation for request bodies

**Response Documentation**
- Status code semantics with clear explanations of success, client error, and server error conditions
- Response body schemas for each status code
- Content type specifications for response formats
- Header documentation for metadata and pagination
- Example responses for common scenarios and error cases
- Response model reuse across similar endpoints

**Type System Integration**
- Pydantic model integration for automatic schema extraction from Python types
- Field-level validation rules including required fields, formats, and constraints
- Enum definitions for constrained value sets
- Nested object structures with recursive schema generation
- Array and dictionary types with item schema specifications
- Union types for polymorphic request/response handling

**Schema Export and Integration**
- JSON schema endpoint exposing complete OpenAPI specification
- YAML schema endpoint for human-readable specification format
- Schema versioning aligned with API version for compatibility tracking
- Client code generation support through standardized OpenAPI format
- Integration with API testing tools and mock servers
- Documentation download capability for offline reference

**Documentation Quality**
- Description completeness requirements for all endpoints and models
- Example value requirements demonstrating realistic API usage
- Tag consistency enforcing logical endpoint grouping
- Schema validation preventing documentation drift from implementation
- Automated tests verifying documentation accuracy against live endpoints

**Development and Maintenance**
- Automatic documentation updates when route definitions change
- No manual schema maintenance reducing documentation drift risk
- Inline documentation through Python docstrings and field descriptions
- Type hint enforcement ensuring accurate schema generation
- Validation during development preventing incomplete documentation deployment

**Production Considerations**
- Performance optimization through schema caching
- Example data sanitization preventing sensitive information exposure
- External documentation embedding for operational guides

**Compliance and Standards**
- OpenAPI 3.0+ specification compliance for tool compatibility
- JSON Schema Draft 7+ adherence for validation consistency
- HTTP status code semantics following RFC 7231 standards
- Content type handling per RFC 6838 media type specifications

The OpenAPI documentation system ensures that WAVE's REST API is self-documenting, discoverable, and easy to integrate with through comprehensive, accurate, and always-current machine-readable specifications and human-friendly interactive interfaces.
:::

## Read an error

::: basics
When a request fails, the answer has a code and a message that say why. Nearly all errors have the same form, so your program can read them in one way.

::: details
An error is JSON with these parts:

| Part | What it holds |
|---|---|
| Success flag | Says that the request failed. |
| Error | A code for your program, a message for people, and sometimes more details. |
| Metadata | The time, the version of WAVE and the ID of the request. |

Two kinds of answers have another form:

- A 422 from the save or the check of a Test has no metadata.
- A 405, and a 404 for a path that the API does not have, hold only a short text in `detail`.

The HTTP status tells the kind of error:

| Status | Meaning |
|---|---|
| 400 | The request is not valid. The details name each wrong field and the reason. |
| 403 | The request needs admin mode, and admin mode is not active. |
| 404 | The item does not exist. The answer names its type and its ID. |
| 405 | The endpoint exists, but it does not support this method. |
| 409 | The request does not fit the state of the item, or the item exists already. The answer names the item. |
| 412 | Someone changed the item after you read it. |
| 422 | WAVE understands the request but cannot accept its content, such as a Test with errors. |
| 500 | Something failed inside WAVE. |

To keep two programs from overwriting each other, read an item before you change it. The answer has the header `ETag`. Send its value back in the header `If-Match` of your change. When the item changed in between, WAVE refuses with 412 and changes nothing. Without `If-Match`, WAVE does not check. This works when you update or delete a Test, a Suite, a Regression, a connection profile or an environment.

In production, an error 500 has only a general message, and no answer holds a stack trace. In development mode, the answer holds the details and the stack trace.

WAVE also writes the error to its own log, but no file content and no secret value from the request. For an error of its own, such as an item that does not exist, the log has only the message and no stack trace. When you import a file that WAVE cannot read, the answer quotes the broken line. The log names only the number of the line.

::: design
**REQ-5.2.3.4** Global error handling middleware with standardized error responses

The global error handling middleware provides consistent, structured error responses across all API endpoints. It intercepts exceptions and HTTP errors throughout the request lifecycle, transforming them into standardized JSON responses that clients can reliably parse and present to users.

**Error Handling Architecture**
- Middleware layer intercepting all unhandled exceptions in the request pipeline
- Exception-to-HTTP status code mapping for common error categories
- Automatic error response formatting matching the standardized schema
- Request context preservation for error tracking and debugging
- Every response that error handling produces passes through request logging, so a failed request is logged like any other

**Error Response Structure**
- Standardized JSON envelope with success flag, error details, and metadata
- Error detail object containing error code, human-readable message, and optional context
- Response metadata including timestamp, API version, and unique request identifier
- The identifier is the request's one identifier: the same value is in the response headers and in every log line of that request
- Consistent schema across all error conditions for predictable client handling
- Type-safe error codes enabling programmatic error classification

**Exception Categorization**
- Validation errors: HTTP 400 with detailed field-level validation failures
- Authorization errors: HTTP 403 when admin mode is not active
- Resource not found: HTTP 404 with resource type and identifier context
- Method not allowed: HTTP 405 for unsupported HTTP methods on valid endpoints
- Conflict errors: HTTP 409 for state conflicts and duplicate resources
- Internal server errors: HTTP 500 with sanitized error details for production safety

**Error Context and Details**
- Field-level validation error details for client-side form feedback
- Resource identifiers for not found and conflict errors
- Stack trace inclusion in development environments for debugging
- Stack trace sanitization in production to prevent information leakage
- Request ID correlation for support requests

**Production Safety**
- Sensitive information filtering from error messages and stack traces
- Generic error messages for internal server errors in production
- Detailed error information exposure only in development mode
- Error context in the server log for operational debugging, without file content or secret values from the request (REQ-6.4.1)
- A log text of its own for an import file that cannot be read: the answer quotes the broken line to the person who sent the file, and the log names only the line number
- WAVE's own errors logged by their message, with no traceback

**Integration Points**
- Centralized exception handling for all FastAPI routes and dependencies
- Custom exception classes with automatic status code mapping
- Validation error transformation from Pydantic models
- Third-party library exception wrapping for consistent error presentation

**Operational Monitoring**
- Request ID generation for each request

The global error handling middleware ensures that all API errors, whether from validation, business logic, or infrastructure failures, are presented to clients in a consistent, informative, and production-safe format.

Two more statuses are in use. HTTP 422 refuses content with errors, such as a test that cannot be saved. HTTP 412 refuses a change when its `If-Match` header no longer matches the `ETag` that a read of the item returned. An update or a delete of a test, suite, regression, profile or environment checks the header.

Two kinds of answers have another form. A 422 from the save or the check of a test has no metadata. A 405, and a 404 for a path that the API does not have, hold only a short text in `detail`.
:::

## Find a request in the log

::: basics
Each request has its own ID. When a request fails, use the ID to find its lines in the log of the server.

::: details
WAVE gives each request one ID. It is in the header `X-Request-ID` of the answer and in the metadata of an error. In the log, the first eight characters of the ID stand in brackets before every line about the request. Give the ID to the person who looks after WAVE when you ask for help.

'WAVE Log Level' decides how much you find:

| Level | What the log keeps about a request |
|---|---|
| `INFO` | The time, the method, the path with its query, the status code and the time that the request took. |
| `DEBUG` | Also the headers of the request and of the answer, and both bodies when they are JSON. |

WAVE hides authentication headers and tokens, and masks passwords and other credentials in a body. It cuts a long body at a limit.

[Logging](../06-run-engine/04-logging.md#set-the-log-level) tells how to change the level.

::: design
**REQ-5.2.3.5** Request/response logging middleware

The request/response logging middleware provides comprehensive audit trail capabilities by capturing all HTTP traffic flowing through the API. It enables operational visibility, security monitoring, performance analysis, and compliance tracking by logging request details, response characteristics, and execution metrics.

**Logging Architecture**
- Middleware layer capturing all incoming requests and outgoing responses
- Cross-origin handling wraps request logging, which wraps error handling
- One identifier per request, made once and shared by request logging and error handling
- Integration with application logging system for unified log management

**Request Logging**
- HTTP method and full request path with query parameters
- Request headers with configurable filtering for sensitive data
- Client information including IP address and user agent
- Request body logging for non-GET requests with size limits
- Request timestamp with high-precision timing for performance analysis
- Correlation ID assignment for request lifecycle tracking

**Response Logging**
- HTTP status code and response reason phrase
- Response headers with sensitive data filtering
- Response body logging with configurable size limits
- Response timestamp and total request duration
- Error details for non-2xx responses, with a stack trace only for an unexpected error
- Performance metrics including processing time breakdown

**Sensitive Data Handling**
- Automatic filtering of authentication headers and tokens
- Password and credential masking in request/response bodies

**Performance Considerations**
- Request/response body size limits to prevent memory exhaustion

**Filtering and Configuration**
- One level for WAVE's own log and one for what runs write, both set in the config file and changed in Settings (REQ-4.7.18)

**Correlation and Tracing**
- One identifier per request, made once and shared by request logging and error handling
- Error correlation across multiple log entries

The request/response logging middleware provides the foundation for operational visibility, enabling teams to investigate issues while protecting sensitive data and maintaining system performance.

Headers and bodies are logged at the level `DEBUG` only, and a body only when it is JSON. Each log line shows the first eight characters of the identifier. The response carries the whole identifier in the header `X-Request-ID`.
:::

## Call the API from another website

::: basics
A browser lets a web page call the API only when WAVE allows the address of that page. Add the address to the list of allowed origins.

::: details
A web page that comes from another address than WAVE is a cross-origin caller. WAVE allows only the origins on its list. This mechanism is called CORS.

- The list is in the security part of the [config file](../../guide/14-settings/01-config-file-and-data-folder.md#what-the-config-file-holds). With an empty list, no such page can call the API.
- The environment variable `WAVE_SECURITY_CORS_ORIGINS` replaces the list in the file. Put commas between the origins.
- To allow all origins of one form, set a pattern in `WAVE_SECURITY_CORS_ORIGIN_REGEX`.

WAVE reads these settings when it starts.

A page from an allowed origin can use the methods GET, POST, PUT, PATCH and DELETE, and it can send credentials. Before some requests, the browser sends a preflight request to ask if the call is allowed. WAVE answers it by itself.

::: design
**REQ-5.2.3.3** CORS middleware for cross-origin requests

The CORS (Cross-Origin Resource Sharing) middleware enables the React frontend to communicate with the FastAPI backend across different origins during development and deployment. It provides secure cross-origin access control while maintaining security boundaries.

**CORS Architecture**
- Middleware layer integrated into the FastAPI application stack
- Configuration-driven origin allowlist
- Preflight request handling for complex cross-origin operations
- Credential support

**Allowed Origins Management**
- Origins configured via application configuration system
- Environment variable override capability (WAVE_SECURITY_CORS_ORIGINS)
- Explicit origin list for production deployments
- Configuration file specification for deployment-specific origins

**Request Handling**
- Automatic preflight (OPTIONS) request responses
- Header injection for allowed origins, methods, and credentials
- Method allowlist covering standard REST operations (GET, POST, PUT, DELETE, PATCH)
- Header allowlist for content negotiation

**Configuration Integration**
- CORS origins stored in security configuration section
- One origin list per WAVE, kept in its config file (REQ-4.7.15)
- Validation of origin format and protocol during configuration load

The CORS middleware ensures that the React frontend can communicate with the backend API while maintaining appropriate security boundaries.

The list starts empty, and then no browser origin is allowed. `WAVE_SECURITY_CORS_ORIGINS` takes several origins with commas between them. `WAVE_SECURITY_CORS_ORIGIN_REGEX` holds a pattern for further origins. All of them are read when WAVE starts.
:::

## Configure the server

::: basics
The server reads its settings from one config file. For some settings, such as 'WAVE Log Level', an environment variable can replace the value in the file.

::: details
WAVE takes a setting from the first of these places that has it:

1. The environment variable of the setting. Some settings have one, and its name starts with `WAVE_`.
2. The config file, in YAML. Each WAVE has one, in its installation folder or at the place that an environment variable names.
3. The default value.

The settings cover the storage of data, the two [log levels](../06-run-engine/04-logging.md#set-the-log-level), and security, such as the allowed origins. WAVE turns the text of an environment variable into a yes or no value, or a list, when the setting needs one.

WAVE checks a change before it applies it, so a wrong value cannot take effect. When you save a page in 'Settings', WAVE writes the change to the config file.

[Config file and data folder](../../guide/14-settings/01-config-file-and-data-folder.md) tells how to find and change the file.

::: design
**REQ-5.2.3.2** Application configuration management

The configuration management system provides centralized control over application settings and environment-specific parameters. It enables environment variable integration.

**Configuration Architecture**
- Centralized configuration object managing all application settings
- Hierarchical configuration structure supporting nested settings groups
- Type-safe configuration with validation at load time
- Default values overridden by the configuration file, then by environment variables

**Configuration Sources**
- Environment variables for deployment-specific settings (port, host, log level)
- One configuration file for structured application settings (YAML), written back when an admin saves a settings page (REQ-4.7.16)
- Computed configuration values derived from multiple sources

**Key Configuration Categories**
- Server settings: API host, port, timeout configurations
- Storage settings: artifacts directory path, file storage locations, backup paths
- Logging settings: WAVE log level, run log level, format
- Integration settings: external service endpoints, timeouts, retry policies
- Security settings: CORS origins, credential storage paths, encryption parameters

**Configuration Access Patterns**
- Read-only access for most application components via configuration service
- Configuration validation before applying changes to prevent invalid states

**Environment Integration**
- Automatic environment variable detection and parsing
- Standard naming convention for environment variables (WAVE_* prefix)
- Type coercion for environment variable values (string to int, bool, list)
- One configuration file per WAVE, found in its installation folder or named by an environment variable (REQ-4.7.15)

**Runtime Management**
- API endpoints for reading current configuration state

The configuration system ensures consistent behavior across installations while allowing deployment-specific customization through environment variables and configuration files.
:::

## Start and stop the server

::: basics
At its start, the server checks its settings and opens its storage. When you stop it, it closes its connections and cleans up.

::: details
One server handles all requests of the API:

| Phase | What the server does |
|---|---|
| Start | Checks the configuration and gets the storage ready. |
| Work | Sends each request to the endpoint that handles it. |
| Stop | Closes its connections and cleans up. |

The server is an ASGI application, the standard for Python web servers. It can run under uvicorn, hypercorn, or gunicorn with uvicorn workers. For work on WAVE itself, a development mode loads the code again after each change.

::: design
**REQ-5.2.3.1** FastAPI application instance with ASGI server support

The application instance serves as the central entry point for the WAVE backend service. It provides:

**Application Instance**
- Singleton application object managing the entire REST API lifecycle
- ASGI-compatible interface enabling deployment with production servers (uvicorn, hypercorn, gunicorn with uvicorn workers)
- Lifecycle event handlers for initialization and shutdown operations
- Centralized router registration for all API endpoint groups

**Server Support**
- Development mode with auto-reload for rapid iteration
- Graceful shutdown handling with cleanup operations

**Application Lifecycle**
- Startup phase: initialize system resources, validate configuration, prepare storage connections
- Request handling: dispatch to appropriate routers and middleware
- Shutdown phase: cleanup resources, close connections, finalize pending operations

The application instance integrates all middleware layers, router modules, and configuration management into a cohesive service ready for ASGI server deployment.
:::
