# 3.4 and 3.5 Plugins and Blocks

This page tells what WAVE must do. The [Guide](../guide/01-what-is-wave.md) and the [Blocks](../blocks/01-about-blocks.md) tell what it does today.

## Plugins that come with WAVE

::: basics
WAVE must come with plugins for the systems that a Test works with. They run scripts, work on remote hosts and in Kubernetes clusters, call web services, query databases and read files.

::: details
These Blocks do the jobs that the requirements name:

| Job | Block |
|---|---|
| Run a shell script or a shell command | [Shell Script and Shell Exec](../blocks/06-system/01-shell-script-and-shell-exec.md) |
| Run a Python script | [Python](../blocks/06-system/02-python.md) |
| Run commands on a remote host over SSH | [SSH sessions](../blocks/04-remote/01-ssh-sessions.md) |
| Copy files to and from a remote host | [SFTP](../blocks/04-remote/03-sftp.md) |
| Send HTTP and HTTPS requests | [HTTP](../blocks/03-network/01-http.md) |
| Check that a host or a port answers | [Ping](../blocks/03-network/02-ping.md) and [Netcat](../blocks/03-network/03-netcat.md) |
| Work with a cluster through the Kubernetes API | [Kubernetes](../blocks/07-kubernetes/index.md) |
| Work with an SQL database | [SQL](../blocks/05-databases/01-sql.md) |
| Query OpenSearch | [OpenSearch](../blocks/05-databases/02-opensearch.md) |
| Read, write, copy and move files | [File I/O](../blocks/06-system/03-file-io.md) |
| Read a CSV file into a table | [CSV](../blocks/09-data/01-csv.md) |
| Read an Excel file, `.xlsx` or `.xlsm` | [Excel](../blocks/09-data/02-excel.md) |
| Read JSON and query it with JSONPath | [JSON](../blocks/09-data/03-json.md) |
| Read XML and query it with XPath | [XML](../blocks/09-data/04-xml.md) |
| Set a variable | [Variable Setter](../blocks/02-controls/11-variable-setter.md) |
| Write a line to the run log, at a level that you choose | [Log](../blocks/06-system/04-log.md) |

The SQL Block never reads connection settings from the WAVE host. WAVE also refuses a driver option that works against the 'TLS' settings of the Block. For these rules, see [Driver options](../blocks/05-databases/01-sql.md#driver-options).

::: design
- REQ-3.4.1.1: Shell script execution
- REQ-3.4.1.2: Python script execution
- REQ-3.4.1.3: SSH remote execution
- REQ-3.4.1.4: HTTP/HTTPS client operations
- REQ-3.4.1.5: Kubernetes API operations
- REQ-3.4.1.6: SQL database operations
- REQ-3.4.1.7: LDAP operations with TLS <!-- repo-only -->
- REQ-3.4.1.8: SFTP file transfers
- REQ-3.4.1.9: Network tools (ping, nc)
- REQ-3.4.1.10: File I/O operations (read/write/copy/move)
- REQ-3.4.1.11: XML processing with XPath support
- REQ-3.4.1.12: CSV parser plugin (read and parse to table)
- REQ-3.4.1.13: Excel parser plugin (XLSX/XLS support)
- REQ-3.4.1.14: Variable setter control
- REQ-3.4.1.15: OpenSearch operations (query, index, bulk)
- REQ-3.4.1.16: JSON parser plugin (read, parse, query with JSONPath)
- REQ-3.4.1.17: Log plugin (write messages to execution log with configurable level)
- REQ-3.4.1.18: Shell command execution
- REQ-3.4.1.19: The SQL block's drivers never read configuration from the WAVE host. An Oracle TNS alias, a directory (LDAP) address and a configuration provider address are refused (Host, Port and Service name, or a full connect descriptor, are used instead); a Driver option that turns TLS off or on against the TLS row, or changes the certificate or name check the TLS rows set, is refused before anything connects on every database, and an Oracle address or protocol given in Driver options must agree with the TLS row; Oracle sessions use the database's own time zone; every database that accepts a program name receives "WAVE"; SQLite runs on WAVE's own bundled SQLite, the same version on every WAVE host and remote host.
:::

## Write a plugin

::: basics
A developer must be able to add a plugin. It defines its own fields and checks, and has a version, help text and an icon.

::: details
| To learn about | Read |
|---|---|
| Adding a plugin | [Write a plugin](../architecture/04-plugins/03-write-a-plugin.md) |
| The fields of a plugin | [Plugin parameters](../architecture/04-plugins/02-plugin-parameters.md) |
| Versions and registration | [Plugin system](../architecture/04-plugins/01-plugin-system.md) |
| Trying out one Block | [Run one Block or part of a Test](../guide/09-run-and-debug/06-run-one-block.md) |
| The Blocks that use the proxy | [Proxy](../guide/14-settings/04-proxy.md#what-uses-the-proxy) |

::: details design
- REQ-3.4.2.1: Plugin creation interface
- REQ-3.4.2.2: Plugin parameter definition
- REQ-3.4.2.3: Plugin validation logic
- REQ-3.4.2.4: Plugin versioning
- REQ-3.4.2.5: Plugin documentation
- REQ-3.4.2.6: Plugin log level filtering
- REQ-3.4.2.7: Plugin runtime UI with console for logs
- REQ-3.4.2.8: Interactive plugin testing interface
- REQ-3.4.2.9: Optional log level override per plugin instance
- REQ-3.4.2.10: Every plugin declares how it relates to the Proxy setting: it uses the proxy, it does not use it, or it makes no web requests. A plugin that states nothing makes no web requests. Settings > Network > Proxy lists the blocks by this declaration.

### Icons

- REQ-3.4.4.1: Plugin definitions with icon name field for UI rendering
- REQ-3.4.4.2: Icon names from predefined set (Lucide icon library) via centralized icon registry

### Plugins of your own

- REQ-3.4.4.3: Custom plugin registration at application startup
- REQ-3.4.4.4: Custom plugins available via discovery API
:::

## Files, variables and the proxy

::: basics
A Block must be able to read the test data of a Test, save files with the run, and put data into a table variable. The HTTP Block uses the proxy that you set for WAVE, unless you turn that off.

::: details
| Subject | Rule |
|---|---|
| Files that a Block saves | A Block can store files with the [artifacts](../guide/11-results/03-artifacts.md) of the Test. |
| Files that a Block reads | A Block can read the files in [Test Data](../guide/11-results/04-test-data.md). |
| Data from a file | A Block can store the data that it read as a [table](../guide/06-variables/06-tables.md) variable. |
| Variables | A Block sets a variable in the flow that it runs in: the Test, or the Function that holds the Block. |
| Relative paths | A [relative path](../guide/11-results/04-test-data.md#where-a-relative-path-starts) starts at the home folder of the account that the Block runs as. For some Blocks, it starts at the 'Working Directory' of the Block. |
| Empty 'Working Directory' | Shell Script, Shell Exec and Python start in the temp folder of the machine that the Block runs on. |
| Proxy of the HTTP Block | The Block follows the [Proxy](../guide/14-settings/04-proxy.md) setting, unless you set its [proxy choice](../blocks/03-network/01-http.md#proxy-tunnels-and-remote-hosts) to 'Off'. On a remote host, it uses the proxy settings of that host. |
| Type of a file that the HTTP Block sends | 'Auto' takes the [content type](../blocks/03-network/01-http.md#request-body) from a list in WAVE, the same on every WAVE host. A type that you set yourself wins. |

::: design
- REQ-3.4.3.1: Store files in test artifacts directory
- REQ-3.4.3.2: Read test data files from configured paths
- REQ-3.4.3.3: Store parsed data as table variables
- REQ-3.4.3.4: Multiple endpoints for connectivity plugins
- REQ-3.4.3.5: Round-robin failover for endpoints
- REQ-3.4.3.6: Blacklist unreachable endpoints temporarily
- REQ-3.4.3.7: Configurable blacklist duration (default 60s)
- REQ-3.4.3.8: Set variables during execution in the scope of the flow the block runs in: the Test, or the Function that holds it
- REQ-3.4.3.9: The HTTP block's proxy choice is WAVE setting (the default: follows the Proxy setting) or Off (a direct connection). On a remote host the block uses that host's own proxy settings and the choice is not offered.
- REQ-3.4.3.10: The HTTP block's Auto content type for a file body or a multipart file part comes from WAVE's own file-type table, the same on every WAVE host; an explicit content type overrides it.
- REQ-3.4.3.11: A Shell Script, Shell Exec or Python block whose Working Directory is empty starts in the temp folder Python reports on the machine the block runs on.
- REQ-3.4.3.12: Every relative path a block takes starts at the home folder of the account the block runs as, or at the block's Working Directory where its design says so.
:::

## How controls are built

::: basics
Controls are the Blocks that steer the flow, such as a loop. They are separate from plugins, and each type has its own version.

::: details
To see how WAVE defines and runs its controls, read [Controls](../architecture/05-controls.md). In the lists below, a container control is a control with branches, such as If / Else or Parallel.

::: details design
### What a control holds

- REQ-3.5.0.1: Controls as distinct entity type separate from plugins and blocks
- REQ-3.5.0.2: Control data model with id, version, name, description, category
- REQ-3.5.0.3: Control parameter schema definition (inputs for configuration)
- REQ-3.5.0.4: Control metadata for core controls (id, name, category, iconName)

### Versions of a control

- REQ-3.5.0.5: Independent semantic versioning per control type
- REQ-3.5.0.6: Test/Block models support control references (controlId + controlVersion)
- REQ-3.5.0.7: Multiple control versions available simultaneously

### Branches and loops of a control

- REQ-3.5.0.8: Structure metadata for visual rendering (branching, looping, sequential)
- REQ-3.5.0.9: Branch definitions for container controls (if/else branches, parallel branches)

### Registration of a control

- REQ-3.5.0.10: Control base class with metadata declaration
- REQ-3.5.0.11: Control registry for runtime version lookup
- REQ-3.5.0.12: Control registration at application startup
:::

## Steer the flow

::: basics
A Test must be able to choose between branches, check a condition, repeat Blocks in a loop and stop itself. During the run, you see which branch the flow took.

::: details
| To learn about | Read |
|---|---|
| Choosing between two or more branches | [If / Else](../blocks/02-controls/02-if-else.md) and [Switch](../blocks/02-controls/03-switch.md) |
| Writing a condition | [Conditions](../blocks/02-controls/01-conditions.md) |
| Checking a value and choosing what a failure does | [Assert](../blocks/02-controls/04-assert.md) |
| Repeating Blocks, and leaving a loop early | [Loops](../blocks/02-controls/05-loops.md) |
| Slowing down a loop | [Delay](../blocks/02-controls/09-delay.md), as a Block inside the loop |
| Stopping a Test, a Suite or a Regression | [Halt](../blocks/02-controls/10-halt.md) |

::: details design
- REQ-3.5.1.1: Conditional execution block (if/else)
- REQ-3.5.1.2: Break out of the chosen enclosing loop each time the flow reaches the block; a condition comes from placing the block in a branch
- REQ-3.5.1.3: Continue with the next iteration of the chosen enclosing loop each time the flow reaches the block; a condition comes from placing the block in a branch
- REQ-3.5.1.4: Halt block (stop test/suite/regression execution)
- REQ-3.5.1.5: Custom condition evaluation (expression-based)
- REQ-3.5.1.6: Visual conditional branching (if/elseif/else)
- REQ-3.5.1.7: Multiple elseif branches support
- REQ-3.5.1.8: Display branches as parallel flows in UI
- REQ-3.5.1.9: Highlight executed branch during runtime
- REQ-3.5.1.10: Merge point after conditional branches
- REQ-3.5.1.11: Assertion block with success/failure branches
- REQ-3.5.1.12: Success branch logs and continues
- REQ-3.5.1.13: Failure branch logs with a configurable outcome: warn and continue, or fail the current scope (a single-output assertion stops the flow; a split assertion continues on the failure branch)
- REQ-3.5.1.14: Halt scope configuration (test/suite/regression level)
- REQ-3.5.1.15: For loop with counter variable
- REQ-3.5.1.16: ForEach loop over collections
- REQ-3.5.1.17: While loop with condition
- REQ-3.5.1.18: Loop break and continue support
- REQ-3.5.1.19: Optional rate limiting in loops
- REQ-3.5.1.20: Switch/Case multi-branch decisions
:::

## Manage Kubernetes resources

::: basics
A Test must be able to create, read, change and delete ConfigMaps and Secrets, and to manage Deployments.

::: details
To read resources, see [Read from a cluster](../blocks/07-kubernetes/02-read-from-a-cluster.md). To create, change or delete them, see [Change a cluster](../blocks/07-kubernetes/03-change-a-cluster.md). In this list, CRUD means create, read, update and delete.

::: details design
- REQ-3.5.2.1: ConfigMap CRUD operations
- REQ-3.5.2.2: Secret CRUD operations
- REQ-3.5.2.3: Deployment management
- REQ-3.5.2.4: Namespace backup/restore
- REQ-3.5.2.5: Resource state comparison
:::

## Work with Helm charts

::: basics
A Test must be able to install a Helm chart, test it, upgrade it, see its status and go back to an earlier version.

::: details
To set up these Blocks, see [Helm](../blocks/08-helm.md). In this list, a rollback takes a chart back to an earlier version.

::: details design
- REQ-3.5.3.1: Chart installation
- REQ-3.5.3.2: Chart testing
- REQ-3.5.3.3: Chart upgrade
- REQ-3.5.3.4: Status monitoring
- REQ-3.5.3.5: Rollback capability
- REQ-3.5.3.6: Helm runs with a clean environment: the session's cluster settings, WAVE's own per-call folders and, when it is on, the proxy from Settings; nothing else from the WAVE host. Registry logins stored on the WAVE host are ignored; a private chart is pulled with the block's own Username and Password, OCI registries included.
:::

## Wait and repeat a check

::: basics
A Test must be able to wait for a set time. It must also be able to wait until a condition is true or the time runs out.

::: details
For a pause, see [Delay](../blocks/02-controls/09-delay.md). To wait for a condition, see [Wait Until](../blocks/02-controls/08-wait-until.md). In this list, to poll is to check again and again.

::: details design
- REQ-3.5.4.1: Configurable delay blocks
- REQ-3.5.4.2: Optional jitter for delays
- REQ-3.5.4.3: Wait until condition with timeout
- REQ-3.5.4.4: Poll-based condition checking
:::

## Use tables of data

::: basics
A Test must be able to take its data from a file and run the same Blocks for each row.

::: details
| To learn about | Read |
|---|---|
| Table variables | [Tables](../guide/06-variables/06-tables.md) |
| Reading a CSV file into a table | [CSV](../blocks/09-data/01-csv.md) |
| Reading data from JSON | [JSON](../blocks/09-data/03-json.md) |
| Running Blocks once for each row | [Loops](../blocks/02-controls/05-loops.md) |
| Files that belong to a Test | [Test Data and file paths](../guide/11-results/04-test-data.md) |

::: details design
- REQ-3.5.5.1: Data table support (CSV, JSON)
- REQ-3.5.5.2: Loop over data rows
- REQ-3.5.5.3: External file data sources
- REQ-3.5.5.4: Data-driven test iteration
:::
