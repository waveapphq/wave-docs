# 6 and 7 Data and constraints

This page tells what WAVE must do. The [Guide](../guide/01-what-is-wave.md) and the [Blocks](../blocks/01-about-blocks.md) tell what it does today.

## Files that WAVE keeps

::: basics
WAVE must keep each Test as a YAML or JSON file. Every item must also hold data about itself, such as a name, a description and tags. Artifacts must have a folder structure of their own.

::: details
- For the folders and the files in them, see [Files and folders](../architecture/02-storage/01-files-and-folders.md).
- For the files of a run, see [Artifacts](../guide/11-results/03-artifacts.md).
- For the config file, see [Config file and data folder](../guide/14-settings/01-config-file-and-data-folder.md).

::: details design
- REQ-6.1.1: YAML/JSON test definitions
- REQ-6.1.2: Versioned component files
- REQ-6.1.3: Metadata in all entities
- REQ-6.1.4: Artifact directory structure
- REQ-6.1.5: Configuration file hierarchy
:::

## What describes an item

::: basics
WAVE must have a schema for plugins, Blocks, Tests, Suites and Regressions. A schema says which data an item of that kind holds.

::: details
[Data models](../architecture/02-storage/02-data-models.md) shows what each kind of item holds. [Plugin parameters](../architecture/04-plugins/02-plugin-parameters.md) does this for the settings of a plugin.

::: details design
- REQ-6.2.1: Plugin schema with parameters
- REQ-6.2.2: Block schema with dependencies
- REQ-6.2.3: Test workflow schema
- REQ-6.2.4: Suite organization schema
- REQ-6.2.5: Regression collection schema
:::

## Versions

::: basics
Items such as Tests and Functions must have version numbers, and you must be able to stay on one version. WAVE must check that versions fit together.

::: details
- For the versions of a Function, see [Publish a Function](../guide/08-functions/04-publish-and-versions.md).
- For what a Function depends on, see [Checks and dependencies](../guide/08-functions/06-checks-and-dependencies.md).
- For the versions of Tests, Suites and Regressions, see [Data models](../architecture/02-storage/02-data-models.md#versions).

::: details design
- REQ-6.3.1: Semantic versioning for components
- REQ-6.3.2: Version pinning capability
- REQ-6.3.3: Dependency resolution
- REQ-6.3.4: Version compatibility checks
:::

## Safe names and descriptions

::: basics
WAVE must make each name, description and tag safe. It does this when it shows the text, writes it to a log or uses it in a file path.

::: details
For the characters that the name of a Suite can have, see [Suites](../guide/10-organize-tests/02-suites.md#create-a-suite). For the other rules that protect WAVE, see [Security](../architecture/03-security.md).

::: details design
- REQ-6.4.1: Metadata field sanitization for security (test names, descriptions, tags, suite names, etc.)
  - Sanitize user input to prevent XSS attacks in UI
  - Sanitize for file system safety when names are used in paths
  - Sanitize for log injection prevention
  - No arbitrary character restrictions - sanitize on output, not input
:::

## Limits

::: basics
WAVE does one run at a time, for everybody who uses it. It has no user accounts, so it does not tell its users apart. It runs on Linux and needs network access.

::: details
WAVE has these limits:

- **Host**: WAVE needs a Linux host.
- **Network**: WAVE needs network access.
- **Users**: Several people can use one WAVE, but it does [one run at a time](../guide/09-run-and-debug/04-watch-a-run.md#one-run-at-a-time) for all of them. It has no user accounts, so it does not tell its users apart.
- **Storage**: WAVE stores its data in files.
- **Cluster**: WAVE puts no daemon set in your cluster.

::: design
- CON-7.1.1: No daemon sets in cluster
- CON-7.1.2: File-based storage initially
- CON-7.1.3: Single-user execution (no auth)
- CON-7.1.4: Linux host requirement
- CON-7.1.5: Network access requirements
:::

## What WAVE needs around it

::: basics
The WAVE host needs Python and Git, and Node.js to build the web app. You open WAVE in a modern browser.

::: details
The WAVE host needs these programs:

- Python 3.12 or later
- Node.js 22 LTS, to build the web app
- Git

You open WAVE in a modern browser. A Test also needs access to the systems that it works with:

- **Machines of the cluster**: SSH access. See [SSH sessions](../blocks/04-remote/01-ssh-sessions.md).
- **Kubernetes API**: The credentials for the API. See [Connect to a cluster](../blocks/07-kubernetes/01-connect-to-a-cluster.md).

For the exact versions, and for the steps to install WAVE, see [Config file and data folder](../guide/14-settings/01-config-file-and-data-folder.md#install-wave).

::: design
- ASM-7.2.1: SSH access to nodes available
- ASM-7.2.2: K8s API credentials configured
- ASM-7.2.3: Git installed on host
- ASM-7.2.4: Python 3.12+ available (latest stable)
- ASM-7.2.5: Node.js 22 LTS for frontend build
- ASM-7.2.6: Modern browser for GUI
- ASM-7.2.7: GUI served by backend API (single process)
:::

::: design
## Future considerations <!-- repo-only -->

- FUT-7.3.1: Database migration path
- FUT-7.3.3: Notification extensions (Teams, email, Slack)
- FUT-7.3.5: Advanced analytics
- FUT-7.3.7: Automated test execution in CI/CD
- FUT-7.3.8: Test failure blocks deployment
- FUT-7.3.9: Performance benchmarking and optimization
- FUT-7.3.10: Security vulnerability scanning
- FUT-7.3.11: State machine-based testing
- FUT-7.3.12: Event-driven test orchestration
- FUT-7.3.13: Message queue integration (Kafka, RabbitMQ)
- FUT-7.3.14: Test execution recording and replay
- FUT-7.3.15: Remote debugging capabilities
- FUT-7.3.16: Sub-test/nested test calling
- FUT-7.3.17: Advanced parallel patterns (fork/join)
- FUT-7.3.18: Container image execution environment for Shell Script and Python plugins
- FUT-7.3.21: Execution time estimation based on historical averages
- FUT-7.3.23: Jenkins/GitLab CI integration
- FUT-7.3.24: Grafana dashboards integration
- FUT-7.3.25: Prometheus metrics integration
:::
