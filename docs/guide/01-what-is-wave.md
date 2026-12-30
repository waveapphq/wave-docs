# What is WAVE

::: basics
WAVE automates the tests of backend systems: their services, databases, servers and Kubernetes clusters. You build a Test from Blocks on a canvas, run it, and see what works and what fails. You do not have to write code.

::: details
WAVE is an open source tool that automates the tests of distributed systems. The name stands for Workflow Automation and Validation Engine. You build a Test from Blocks on a canvas, run it, watch each Block work, and read the result.

WAVE fits systems with many parts, such as services that process events in Kubernetes. One Test can follow the data from one end of such a system to the other.

::: design
WAVE is a dual-interface automation and testing framework that enables teams to design, execute, and analyze complex workflows and integration tests for distributed systems, with comprehensive support for Kubernetes-based event processing pipelines.

This High Level Design (HLD) document describes the architecture, components, and technical implementation strategy for WAVE (Workflow Automation and Validation Engine) - a comprehensive test automation framework for distributed systems. WAVE provides a testing solution with visual workflow design and powerful automation capabilities, particularly well-suited for validating event processing pipelines in Kubernetes environments.
:::

![A Test on the canvas of the Workbench, with the Tools Palette on the left, the Variable Manager on the right and the Console below](https://waveapp.dev/media/workflow-poster.webp)

## Where to start

| You want to | Read |
|---|---|
| Install WAVE | [Quick Start](https://github.com/waveapphq/wave#quick-start), in the README of WAVE |
| Build your first Test | [Create a Test](03-create-a-test.md) |
| See what a Block can do | [About Blocks](../blocks/01-about-blocks.md) |
| Find out why a Test fails | [Debug a Test](09-run-and-debug/05-debug-a-test.md) |
| Let an AI assistant build Tests | [AI assistants](13-ai-assistants/index.md) |
| Start runs from your own tools | [REST API](../architecture/07-rest-api/index.md) |
| Work on WAVE itself | [How WAVE is built](../architecture/01-overview.md) and the [requirements](../requirements/01-scope.md) |

Each page of these docs has up to three levels. 'Basics' says what a thing is and what it is for. 'Details' gives each setting, limit and message. 'Design' holds the full design that WAVE is built from. The slider at the foot of the page switches between them.

## What you can check

::: basics
One Test can check many parts of a system: the answer of an API, the records in a database, the logs of a service, and the state of the pods in a cluster.

::: details
A Test can check the things that matter in a distributed system:

- The data moves from one end of the system to the other, through Logstash and your services, to OpenSearch.
- The system behaves well under different patterns of traffic, both push and pull.
- The systems around it, such as SQL databases and HTTP services, work with it.
- The connections are secure, with a check of the TLS certificates.
- The pods are healthy.
- Your services change the data, and add to it, in the right way.

These Blocks read what a Test checks:

| What a Test reads | Block |
|---|---|
| The answer of an HTTP service | [HTTP](../blocks/03-network/01-http.md) |
| The state of a database | [SQL](../blocks/05-databases/01-sql.md) |
| Logs, records and statistics in OpenSearch | [OpenSearch](../blocks/05-databases/02-opensearch.md) |
| The status of pods, and the logs of their containers | [Kubernetes](../blocks/07-kubernetes/02-read-from-a-cluster.md) |

Your checks can ask for an exact match, a regular expression, a value at a JSON path, or a count. See [Assert](../blocks/02-controls/04-assert.md) and [JSON](../blocks/09-data/03-json.md).

::: design
Testing complex distributed systems, particularly event processing pipelines in Kubernetes environments, requires validating:
- End-to-end data flow through Logstash, processing services, and OpenSearch
- System behavior under various traffic patterns (push/pull)
- External system interactions (LDAP, SQL, HTTP) <!-- repo-only -->
- Network security (TLS verification)
- System stability (pod health)
- Data transformations and enrichment

**Validation Coverage**
- Log collection from multiple pod containers and OpenSearch
- OpenSearch record and statistics verification
- Database state validation (SQL, LDAP) <!-- repo-only -->
- Network packet capture and analysis
- Kubernetes pod status monitoring
- Logstash pipeline syntax validation
- Custom assertions (exact match, regex, JSON path, count-based)
:::

## What a Test is made of

::: basics
A Test is a flow of Blocks, and each Block does one thing. You drag Blocks onto the canvas and connect them. Suites and Regressions group your Tests.

::: details
These are the parts that you meet in WAVE:

| Part | What it is | Where you find it |
|---|---|---|
| [Block](../blocks/01-about-blocks.md) | One item on the canvas: a plugin, a control or a Function. Each Block has its own settings. | On the canvas of the [Workbench](05-workbench/index.md) |
| Plugin | A Block that does one job, such as an SQL query or a shell script. | 'Plugins' in the [Tools Palette](05-workbench/02-tools-palette.md) |
| Control | A Block that steers the flow, such as a loop or a condition. | 'Controls' in the Tools Palette |
| [Function](08-functions/index.md) | A flow of Blocks that you can use again, with its own inputs and outputs. | 'Functions' in the sidebar, or 'Function Lib' in the Tools Palette |
| [Variable](06-variables/index.md) | A value with a name. Blocks read and write variables while the Test runs. | The Variable Manager, on the right of the canvas |
| [Connection profile](12-connection-profiles.md) | The values for a connection, such as a host and a user, to use in many Tests. | 'Profiles' in the sidebar |
| [Suite](10-organize-tests/02-suites.md) | A group of related Tests. | 'Suites' in the sidebar |
| [Regression](10-organize-tests/03-regressions.md) | A group of Suites. | 'Regressions' in the sidebar |
| [Artifact](11-results/03-artifacts.md) | A file that a run makes. | 'Artifacts' in the sidebar |

Each Block has a version, and a Test keeps the version that you picked.

The Blocks of a Test run one after another, or [at the same time](../blocks/02-controls/07-parallel.md). A Test can also take its data from a file, such as a [CSV](../blocks/09-data/01-csv.md) or an [Excel](../blocks/09-data/02-excel.md) file.

::: design
**Test Composition**
- Visual drag-and-drop workflow builder (GUI) and CLI execution
- Reusable parameterized blocks for common operations
- Sequential and parallel action execution within tests
- Advanced flow control (loops, conditionals, data-driven testing)
- Hierarchical variable system with runtime computation

**Test Organization**

```
Regression (version controlled)
└── Test Suite (version controlled)
    └── Test (composable workflow)
        └── Block (parameterized, reusable)
            └── Plugin (core executors)
            └── Shell scripts
            └── Python code
```

- **Block**: One step on a canvas: a plugin, a control or a Function
- **Function**: Reusable flow of Blocks with its own inputs and outputs
- **Plugin**: Executor providing specific functionality
- **Workflow**: Composed sequence of blocks
- **Suite**: Collection of related tests
- **Regression**: Collection of suites
- **Profile**: Connection configuration set
- **Artifact**: Execution output/result file

A person finds the parts in these places: plugins and controls in the Tools Palette, variables in the Variable Manager, and Functions, Profiles, Suites, Regressions and Artifacts on the pages of the sidebar with these names. The button Function Lib in the palette opens the published Functions too.
:::

## Run a Test and see the result

::: basics
Watch the Test on the canvas while it runs. To find the cause of a problem, stop the run at a Block and go on step by step. After the run, read its report.

::: details
- **Watch**: The canvas shows each Block as it starts and ends. See [Watch a run](09-run-and-debug/04-watch-a-run.md).
- **Debug**: Set a breakpoint to stop the run at a Block, and then go on step by step. See [Debug a Test](09-run-and-debug/05-debug-a-test.md).
- **Handle errors**: A Test can catch an error and go on. See [Try / Catch](../blocks/02-controls/06-try-catch.md).
- **Look back**: WAVE keeps the results of runs, so you can study one later. See [Past runs](11-results/01-past-runs.md).
- **Report**: WAVE makes an HTML report of a run. See [Reports](11-results/02-reports.md).

::: design
**Execution & Reporting**
- Real-time progress monitoring with interactive debugging
- Live flow visualization during execution
- Breakpoint support and step-by-step execution
- Comprehensive error handling and recovery
- JSON-based artifacts for history and analysis
- HTML report generation from artifacts
- User attribution via git config
:::

## Why teams use it

::: basics
One Test can check many systems together, and the parts of a Test can be used again. People who do not write code can build Tests too.

::: details
WAVE solves problems that teams often have when they test a large system:

| Problem | What WAVE gives you |
|---|---|
| Nothing runs the checks of all the systems together. | One Test that can check all of them. |
| The parts of a test cannot be used again. | Blocks and Functions that you can use in many Tests. |
| Only developers can design tests. | A canvas on which other people can design a Test too. |
| The files that a test makes are hard to collect. | WAVE collects the files that each run makes. |
| Many tests are hard to keep in order. | Suites and Regressions that group the Tests. |

People with different skills work together. Developers write plugins, power users build Functions, and others put Tests together from them.

::: design
Current testing approaches lack:
- Unified orchestration across multiple validation points
- Reusable test components
- Visual test design for non-developers
- Comprehensive artifact collection
- Test organization at scale

1. **Non-invasive testing** - No in-cluster modifications required
2. **Multi-skill accessibility** - Power users create blocks, developers create plugins, others assemble tests
3. **Comprehensive validation** - From packets to application logs in one test
4. **Version control** - Pin specific versions of all components
5. **Extensible** - Extension architecture for future capabilities (e.g. Teams, state DB, user auth) <!-- repo-only -->
6. **Interactive debugging** - Full debugger-like control during test execution
7. **High reliability** - Connectivity failover and endpoint blacklisting
8. **Data-driven** - CSV/Excel parsing for test automation
:::

## What WAVE needs

::: basics
WAVE runs on a Linux machine, which these docs call the WAVE host. To test a cluster, the WAVE host must reach it over the network. WAVE installs nothing permanent in the cluster.

::: details
WAVE runs on any Linux host. These docs call that machine the WAVE host. To test a system in Kubernetes, the WAVE host needs this access:

- **The ingress**: Network access to the point where traffic enters the cluster, such as an nginx service.
- **The Kubernetes API**: Access to the API of the cluster.
- **The nodes**: SSH access to the master and worker nodes, to capture network packets there.

You do not have to change the cluster for WAVE. WAVE puts no daemon sets and no other permanent resources in it.

::: design
- Runs from any Linux host with:
  - Network access to ingress (e.g. nginx service)
  - Kubernetes API access
  - SSH access to master/worker nodes (for packet capture)
- No daemon sets or permanent cluster resources
- Optional future: notification integrations (Teams, email) <!-- repo-only -->
:::
