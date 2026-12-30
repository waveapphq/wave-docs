# How WAVE is built

::: basics
WAVE has two parts. In the web app, you build Tests and watch them run. The server stores the Tests, runs them and talks to the systems that you test.

::: details
WAVE has a web app and a server, called the frontend and the backend. The web app is where people create, run and debug Tests. The server holds the API, the run engine, the plugins and the storage.

Five goals shape the design:

- **Modularity**: Plugins add new abilities.
- **Usability**: People build a Test on a canvas, without code.
- **Scalability**: Parts of a Test can run in parallel.
- **Reliability**: WAVE handles errors and recovers from them.
- **Maintainability**: Each layer has one job.

::: design
Five goals shape the design:

- **Modularity**: Plugin-based architecture for extensibility
- **Usability**: Visual workflow builder with no-code test creation
- **Scalability**: Support for parallel execution
- **Reliability**: Robust error handling and recovery mechanisms
- **Maintainability**: Clean separation of concerns with layered architecture
:::

## The layers

::: basics
WAVE has five layers: the web app, the API, the logic that runs and checks Tests, the plugins, and the storage. You work with the web app. The server holds the other four.

::: details
The web app is in the top layer, and the server holds the other four:

| Layer | What it does | What is in it |
|---|---|---|
| User interfaces | People and programs reach WAVE here. | The web app for test engineers, and clients of the REST API for external tools |
| API | Takes every request and sends live updates. | FastAPI and WebSocket |
| Business logic | Manages, runs and checks Tests, and makes reports. | Workflow engine, run engine, variable service, validation engine and reporting engine |
| Plugin system | Does the work of the Blocks. | Core, Kubernetes, network, data and script plugins |
| Storage | Keeps everything that WAVE saves. | Files, configuration and artifacts |

The code of the web app has [layers of its own](08-web-app/index.md#layers-of-the-code).

::: design
```
┌──────────────────────────────────────────────────────────────────┐
│                          User Interfaces                         │
├────────────────────────────────┬─────────────────────────────────┤
│            Web GUI             │         REST API Client         │
│       (Test Engineering)       │         (External Tools)        │
└───────────────┬────────────────┴────────────────┬────────────────┘
                │                                 │
                ↓                                 ↓
┌─────────────────────────────────────────────────────────────────┐
│                      API Gateway Layer                          │
│                    (FastAPI + WebSocket)                        │
└─────────────────────────────────────────────────────────────────┘
         │
         ↓
┌────────────────────────────────────────────────────────────────┐
│                      Business Logic Layer                      │
├─────────────┬──────────────┬─────────────┬─────────────────────┤
│  Workflow   │   Execution  │  Validation │    Reporting        │
│  Manager    │    Engine    │   Engine    │    Engine           │
└─────────────┴──────────────┴─────────────┴─────────────────────┘
         │
         ↓
┌───────────────────────────────────────────────────────────────┐
│                        Plugin System                          │
├────────────┬────────────┬────────────┬────────────┬───────────┤
│    Core    │    K8s     │  Network   │    Data    │   Script  │
│  Plugins   │  Plugins   │  Plugins   │  Plugins   │  Plugins  │
└────────────┴────────────┴────────────┴────────────┴───────────┘
         │
         ↓
┌────────────────────────────────────────────────────────────────┐
│                      Storage Layer                             │
├─────────────────────┬─────────────────────┬────────────────────┤
│         File        │        Config       │     Artifacts      │
│       Storage       │        Store        │       Store        │
└─────────────────────┴─────────────────────┴────────────────────┘
```
:::

## The path of a request

::: basics
The web app sends your request to the API. The API passes the work on, and a plugin talks to the system that you test. Live updates come back to the web app.

::: details
A request goes through the layers in order. The API also sends live updates over WebSocket. The business logic reads and writes the YAML and JSON files. The plugins connect to the external systems, such as Kubernetes, a remote host over SSH or a database.

```mermaid
flowchart LR
  accTitle: The path of a request through WAVE
  user[User] --> gui[Web app]
  gui --> api[API]
  api --> logic[Business logic]
  logic --> plugins[Plugin system]
  plugins --> systems[External systems]
  api --> updates[WebSocket updates]
  logic --> storage[Storage]
```

::: design
```
User → GUI → API Gateway → Business Logic → Plugin System → External Systems
                  ↓                ↓              ↓
             WebSocket      Storage Layer      K8s/SSH/DB
              Updates         (YAML/JSON)      Connections
```
:::

## Where WAVE runs

::: basics
WAVE runs on one Linux machine. From there, it reaches the systems that you test over the network.

::: details
WAVE runs on a Linux host as two servers:

- The backend server handles the API and the live connections. It listens on port 8000 by default.
- The frontend server gives the web app to the browser.

[WAVE Server and browser sessions](../guide/14-settings/07-wave-server-and-sessions.md) tells how to see the addresses of both.

WAVE needs these things from its host:

- the data folder that the [config file](../guide/14-settings/01-config-file-and-data-folder.md) names
- network access to the systems under test, such as the Kubernetes API, SSH, HTTP and HTTPS
- process management

From this host, WAVE connects to systems such as a Kubernetes cluster, a remote host over SSH and an OpenSearch cluster.

::: design
```
┌─────────────────────────────────────────────────────────────────┐
│                        Linux Host System                        │
├─────────────────────────────────────────────────────────────────┤
│  ┌────────────────────────────────────────────────────────┐     │
│  │            WAVE Application (Single Process)           │     │
│  │  ┌──────────────────┐                                  │     │
│  │  │  FastAPI Server  │                                  │     │
│  │  │   (Port 8000)    │                                  │     │
│  │  └──────────────────┘                                  │     │
│  └────────────────────────────────────────────────────────┘     │
│                               │                                 │
│  ┌────────────────────────────┼────────────────────────────┐    │
│  │                     System Resources                    │    │
│  │  • Data folder named in the config file                 │    │
│  │  • Network Access (K8s API, SSH, HTTP/S)                │    │
│  │  • Process Management                                   │    │
│  └─────────────────────────────────────────────────────────┘    │
└─────────────────────────────────────────────────────────────────┘
                               │
               ┌───────────────┼────────────────┐
               │               │                │
        ┌──────▼──────┐ ┌──────▼──────┐ ┌───────▼──────┐
        │ Kubernetes  │ │   Node SSH  │ │  OpenSearch  │
        │   Cluster   │ │   Access    │ │   Cluster    │
        └─────────────┘ └─────────────┘ └──────────────┘
```
:::

## The web app

::: basics
You build a Test from Blocks on a canvas, run it, debug it and read its results.

::: details
The web app is a single-page application, and it is the main place to work with Tests:

| Area | What you do there |
|---|---|
| Tests | Drag Blocks onto a canvas and fill in their settings. |
| Runs | Watch a run live, debug it, set breakpoints and watch variables. |
| Editors | Edit YAML, JSON and XML. The editor formats the text and checks its syntax. |
| Results | Read HTML reports, look through artifacts and see the results of your Tests. |

[Web app](08-web-app/index.md) tells how the web app is built.

::: design
The Web GUI is the **primary interface for test engineering** and is built as a single-page application with comprehensive test creation and management capabilities:

- **Workflow Management**: Visual workflow canvas using React Flow for drag-and-drop test composition and parameter configuration - this is where all test creation happens
- **Execution Monitoring**: Real-time execution visualization, debug controls, variable watching, and breakpoint management
- **Configuration Editors**: Multi-format editors for YAML/JSON/XML with syntax validation
- **Reporting & Analytics**: HTML report viewer, artifact browser, and test result analytics

**Frontend**: React with React Flow
- Visual workflow designer with expandable/collapsible blocks
- Block development interface with plugin console
- Logstash pipeline editor with syntax validation
- YAML/JSON/XML editors with validation and formatters
- XSD validation support for XML
- Test execution monitoring with live flow view
- Artifact viewer
:::

## The server

::: basics
The web app and other programs use the server through one API. An API is the set of requests that a program can send.

::: details
The server offers a REST API and WebSocket connections:

| Part of the API | What it is for |
|---|---|
| Workflow management | Create, read, change and delete Tests, Suites and Regressions. |
| Execution control | Start, debug and follow runs. |
| Validation | Check Tests, and workflows that belong to no Test. |
| Reporting | Make reports and artifacts, and collect results. |
| WebSocket | Send live updates about runs, variables and debugging. |

[REST API](07-rest-api/index.md) tells about each one. Behind the API, these parts do the work:

| Part | What it does |
|---|---|
| Workflow engine | Manages the Blocks of a Test, Blocks inside other Blocks, dependencies and versions. |
| Run engine | Runs a Test, keeps the state of the run, and handles breakpoints and parallel branches. [How a run works](06-run-engine/01-how-a-run-works.md) tells more. |
| Variable service | Manages the scopes of variables, computed variables and the watching of variables. |
| Validation engine | Checks that a Test is valid. |
| Reporting engine | Makes reports and puts results together. |
| Plugin system | Checks parameters, takes the values that plugins return, and handles errors. |

[Create, change and delete](07-rest-api/01-tests-suites-and-regressions.md#create-change-and-delete) tells when WAVE refuses to delete a Test, a Suite or a Regression. The past runs of a deleted item stay, each with its own copy of the workflow.

WAVE keeps in memory which Suites hold a Test and which Regressions hold a Suite, so a list never shows an old name.

Two more endpoints work on the active session of the Workbench. They need [admin mode to be allowed](07-rest-api/05-system-and-admin.md#allow-admin-mode).

- One reads the ID and the status of the session.
- The other ends the session, also when the browser that opened it is closed. It stops the run and clears the session, so the next one starts fresh. Automated tests use it to clean up.

::: design
The backend provides a RESTful API with WebSocket support, organized into the following logical components:

- **Workflow Management API**: CRUD operations for workflows and test suites
- **Execution Control API**: Test execution orchestration, debugging, and real-time monitoring
- **Validation API**: Workflow and recipe validation
- **Reporting API**: Artifact generation, report creation, and result aggregation
- **WebSocket Layer**: Real-time execution updates, variable monitoring, and debug events

**Backend**: Python/FastAPI
- Plugin system: Shell Script, Python, SQL, LDAP, K8s API, SSH, HTTP clients, SFTP, Network tools (ping, nc) <!-- repo-only -->
- Logstash pipeline syntax validation
- Config management (JSON/YAML syntax validation)
- Async execution for parallel operations
- WebSocket for real-time UI updates

**Workflow Engine**
- Manages workflow composition and dependencies
- Validates workflow integrity
- Manages version control
- Handles block nesting and hierarchy

**Execution Engine**
- Orchestrates test execution flow
- Manages execution state and context
- Handles breakpoints and debugging
- Coordinates parallel execution

**Variable Manager**
- Implements hierarchical scoping
- Manages variable inheritance
- Handles computed variables
- Provides variable watching

**Plugin System**
- Parameter validation
- Return value management
- Error handling and retry logic

**Entity Lifecycle Services**
- CRUD orchestration for tests, suites, and regressions
- Active-execution guard on delete: rejects with `Conflict` when any tracked execution referencing the entity is in a non-terminal state (running or paused), returning the blocking identifiers so the caller can route the user to stop them. For a test, the guard also counts a running or paused suite or regression execution that carries the test, and a workbench session running or paused on it
- Cascade on successful delete: removes the deleted child from every parent that references it (test removed from suites, suite removed from regressions) so no dangling parent-to-child references remain
- Executions are never mutated by entity lifecycle operations. Historical execution records carry their own immutable workflow and name snapshots, keeping the Historical Test Canvas and stored execution metadata valid after the source entity is gone

**Entity Relations Index**
- In-memory reverse-lookup index for parent-child relationships: test -> suites, suite -> regressions
- Provides membership queries consumed by list decoration, validation, and the delete cascade
- Updated in-band on every parent mutation (add, remove, delete, rename); rebuilt lazily on first access after process start
- Rename hooks refresh cached child-visible names so list decoration never renders stale identifiers

**Workbench Administration**
- Administrative inspection and teardown of the active Workbench session: a read endpoint returns the current session's identity and status, a delete endpoint terminates it
- Terminates the underlying task (if any), purges session state, and clears the user-active-session mapping so subsequent operations start fresh
- Serves operational cleanup needs, primarily automated test teardown, without requiring the owning browser client to be alive

Both endpoints answer only when WAVE allows admin mode.
:::

## The Blocks that come with WAVE

::: basics
WAVE has Blocks for common jobs: to control the flow, to wait, to work with data, and to run scripts. Others work with databases, remote hosts, Kubernetes, Helm and the network.

::: details
The table gives the main jobs of each group of Blocks:

| Group | What the Blocks do |
|---|---|
| Flow | Choose a branch, repeat Blocks, run branches at the same time, handle an error, and stop a run |
| Values | Check that values are what you expect, and give values to variables |
| Timing | Wait for a set time, or until a condition is true |
| Network | Send HTTP requests, ping a host, and check a port |
| Remote hosts | Run commands and scripts over SSH, forward ports, move files over SFTP, and run other Blocks on a remote host |
| Databases | Run SQL statements, and read data and logs from OpenSearch |
| System | Run shell scripts and Python code, work with files, and write to the run log |
| Kubernetes | Read and change the objects of a cluster, such as ConfigMaps, Secrets and Deployments. Read logs, and run commands and copy files in containers. |
| Helm | Install, upgrade, roll back, uninstall and test a release, and read its status |
| Data | Turn CSV text and Excel files into tables and back, and take values out of XML and JSON |

[About Blocks](../blocks/01-about-blocks.md) lists every Block. [Write a plugin](04-plugins/03-write-a-plugin.md#what-you-add) shows the plugins of each category. [Plugin system](04-plugins/01-plugin-system.md) tells how a plugin works.

::: design
**Default Blocks** (out-of-the-box):
- Control flow blocks (loops, conditionals, switch/case)
- Timing blocks (delays with jitter, wait conditions)
- Data management blocks (data tables, iterators)
- Kubernetes resource management (ConfigMaps, Secrets, Deployments)
- Namespace state backup and restore
- Helm chart lifecycle operations (install, test, update, wait, rollback)
- Network connectivity validation (ping, port checks)
- Statistics collection and validation from various sources
- Log collection from pods and OpenSearch

Other Blocks run branches at the same time, handle errors, stop a run, check values and set variables. Others run commands and scripts over SSH, forward ports, move files over SFTP, run Blocks on a remote host and run SQL statements. There are also Blocks to run shell scripts and Python code, to work with files, to write to the run log, and to read CSV, Excel, XML and JSON. The Kubernetes Blocks also run commands and copy files in containers, and the Helm Blocks also uninstall a release and read its status.
:::

## Storage and credentials

::: basics
WAVE saves everything in files. A connection profile holds what a Test needs to reach a system.

::: details
- **Files**: WAVE stores your Tests as YAML files, and it can export them as YAML or JSON. It also keeps when each one was made and changed, and its versions. [Files and folders](02-storage/01-files-and-folders.md) shows where each file is.
- **Connection profiles**: A [connection profile](../guide/12-connection-profiles.md) holds what a Test needs to reach a system. Its settings can differ for each environment.
- **Kubernetes Secrets**: WAVE can also take credentials from the Secrets of a cluster. [Kubernetes](../blocks/07-kubernetes/index.md) tells more.

[Security](03-security.md) tells how WAVE protects credentials.

::: design
**Storage**: File-based (migration path to database)
- YAML/JSON for test definitions
- Versioned components with dependency management
- Metadata tracking (author, timestamps, versions)

**Security & Configuration**
- K8s secrets integration for credentials
- Custom credential processing (decode/decrypt)
- Connection profiles with failover endpoints
- Template library for common configurations
- Environment-specific settings
- Credential caching with eager loading
:::

## Technology

::: basics
The server is written in Python, and the web app in TypeScript with React.

::: details
| Part | Technology |
|---|---|
| Server | Python 3.12 or later, FastAPI, Pydantic and AsyncIO |
| Web app | React 19 and TypeScript, with React Flow for the canvas, Zustand for state and CodeMirror for the editors |
| Live updates | WebSocket |
| Storage | YAML and JSON files |
| Tests of WAVE itself | Pytest, Vitest and Playwright |
| Build | Poetry, Vite and Podman |
| Monitoring | A log of WAVE's own, as [Logging](06-run-engine/04-logging.md) tells |

The unit tests of WAVE must cover 100% of the lines and the branches of the code. There are also integration tests and end-to-end tests, and tools that check the quality and the style of the code. Coverage reports come as HTML and JSON. [Testing](09-testing.md) tells how the end-to-end tests work with real servers.

::: design
- Python 3.12+/FastAPI backend for performance and ecosystem compatibility
- React 19 with React Flow for modern visual workflow capabilities
- File-based storage
- Plugin architecture for extensible functionality
- WebSocket for real-time execution monitoring

- **React 19**: Latest features for concurrent rendering
- **React Flow**: Visual workflow builder
- **Zustand**: Lightweight state management
- **TypeScript**: Type safety and IDE support
- **Vite**: Fast build tooling
- **CodeMirror**: Code editing capabilities

- **Backend**: Python 3.12+, FastAPI, Pydantic, AsyncIO
- **Frontend**: React 19, TypeScript, React Flow, Zustand
- **Storage**: YAML/JSON files
- **Testing**: Pytest, Vitest, Playwright
- **Build**: Poetry, Vite, Podman
- **Monitoring**: Custom logging

**Quality Assurance**
- Unit tests with 100% code coverage requirement
- Integration and end-to-end testing
- Code quality metrics and linting
- Coverage reports in HTML/JSON formats
:::
