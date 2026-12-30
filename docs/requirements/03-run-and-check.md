# 3.2 and 3.3 Run and check

This page tells what WAVE must do. The [Guide](../guide/01-what-is-wave.md) and the [Blocks](../blocks/01-about-blocks.md) tell what it does today.

## Ways to run a Test

::: basics
WAVE must run a Test from start to end, or in debug mode. In debug mode, you can pause the run, go on one step at a time and change the value of a variable. You must also be able to run one Block on its own.

::: details
For the steps, see [Debug a Test](../guide/09-run-and-debug/05-debug-a-test.md) and [Run one Block or part of a Test](../guide/09-run-and-debug/06-run-one-block.md).

::: details design
- REQ-3.2.1.1: Normal execution (run to completion)
- REQ-3.2.1.2: Debug mode with breakpoint support
- REQ-3.2.1.3: Step-by-step execution (step-over, step-into)
- REQ-3.2.1.4: Block re-execution during pause
- REQ-3.2.1.5: Ad-hoc block execution
- REQ-3.2.1.6: Runtime variable override during pause/stop (Workbench debug)
:::

## Control a run and handle errors

::: basics
You must be able to watch a run live, pause it and cancel it. A Test must be able to catch an error, try again and go on. Its cleanup must also run when the run ends in an error.

::: details
- To set a breakpoint, pause a run or skip a Block, see [Debug a Test](../guide/09-run-and-debug/05-debug-a-test.md).
- To follow the progress of a run, see [Watch a run](../guide/09-run-and-debug/04-watch-a-run.md).
- To catch an error and clean up, see [Try / Catch](../blocks/02-controls/06-try-catch.md).
- To send a request again after an error, see [HTTP](../blocks/03-network/01-http.md#errors-retries-and-redirects).

::: details design
- REQ-3.2.2.1: Set breakpoints before/during execution
- REQ-3.2.2.2: Skip blocks during runtime
- REQ-3.2.2.3: Pause/resume execution
- REQ-3.2.2.4: Cancel execution with cleanup
- REQ-3.2.2.5: Real-time progress monitoring
- REQ-3.2.2.15: Live flow visualization during execution
- REQ-3.2.2.16: Highlight currently executing blocks
- REQ-3.2.2.17: Real-time dashboard with metrics
- REQ-3.2.2.18: Live variable values display
- REQ-3.2.2.6: Try-catch error handling per block
- REQ-3.2.2.7: Configurable retry logic (count, delay, backoff)
- REQ-3.2.2.8: Retry on specific error conditions
- REQ-3.2.2.9: Continue execution after caught errors
- REQ-3.2.2.10: Finally/finalize blocks for guaranteed cleanup
- REQ-3.2.2.11: Finalize blocks execute on normal termination
- REQ-3.2.2.12: Finalize blocks execute on abnormal termination
- REQ-3.2.2.13: Test-level finalize blocks
- REQ-3.2.2.14: Block-level finalize blocks
:::

## Run branches at the same time

::: basics
One Test must be able to run several branches at the same time, and then go on from one place. The branches use the same variables. When a branch fails, the other branches stop.

::: details
The [Parallel](../blocks/02-controls/07-parallel.md) Block does this. A section in this list is one Parallel with all its branches.

::: details design
- REQ-3.2.3.1: Execute parallel branches within single test
- REQ-3.2.3.2: Synchronization point for branch convergence
- REQ-3.2.3.3: Branches share the test's live variables
- REQ-3.2.3.4: Atomic variable access under concurrent branches
- REQ-3.2.3.5: Nested parallel sections at any depth
- REQ-3.2.3.6: Configurable join mode (wait-for-all, first-to-finish)
- REQ-3.2.3.7: Optional time limit per branch and per section
- REQ-3.2.3.8: Branch failure ends the section and stops running siblings
- REQ-3.2.3.9: Debug pause parks the whole parallel section
:::

## Check a value

::: basics
A Test must be able to compare a text, look for a pattern, read a value from JSON and check a count. You choose whether the Test stops or goes on when a check fails.

::: details
To add a check to a Test, see [Assert](../blocks/02-controls/04-assert.md). To read a value from JSON, see [JSON](../blocks/09-data/03-json.md).

::: details design
- REQ-3.3.1.1: Exact string matching
- REQ-3.3.1.2: Regular expression patterns
- REQ-3.3.1.3: JSON path expressions
- REQ-3.3.1.4: Count-based validations (equal, less, greater)
- REQ-3.3.1.5: Configurable failure behavior (stop/continue)
:::

## Check logs

::: basics
A Test must be able to collect logs from Kubernetes pods and from OpenSearch, and to filter them by time.

::: details
To read logs from pods, see [Kubernetes](../blocks/07-kubernetes/02-read-from-a-cluster.md#read-logs). To read them from OpenSearch, see [OpenSearch](../blocks/05-databases/02-opensearch.md#get-documents-with-search).

::: details design
- REQ-3.3.2.1: Collect logs from pod containers
- REQ-3.3.2.2: Collect logs from OpenSearch with query filtering
- REQ-3.3.2.3: Filter logs by time range
- REQ-3.3.2.4: Multi-container log aggregation
- REQ-3.3.2.5: OpenSearch index pattern selection (wildcards, date math)
- REQ-3.3.2.6: OpenSearch field-based filtering and queries
:::

## Check data

::: basics
A Test must be able to check data in OpenSearch and in an SQL database, and responses in JSON or XML.

::: details
| What a Test checks | Blocks |
|---|---|
| JSON events in OpenSearch, found by their ID or by a search | [OpenSearch](../blocks/05-databases/02-opensearch.md) |
| Statistics from OpenSearch | OpenSearch |
| The state of an SQL database | [SQL](../blocks/05-databases/01-sql.md) |
| The fields and the structure of a JSON event | [JSON](../blocks/09-data/03-json.md) |
| The body of a response, in JSON or XML | [HTTP](../blocks/03-network/01-http.md), then JSON or [XML](../blocks/09-data/04-xml.md) |

::: design
- REQ-3.3.3.1: Retrieve JSON events from OpenSearch index patterns
- REQ-3.3.3.2: OpenSearch statistics validation
- REQ-3.3.3.3: SQL database state checks
- REQ-3.3.3.4: LDAP entry validation <!-- repo-only -->
- REQ-3.3.3.5: Response body validation (JSON/XML)
- REQ-3.3.3.6: Query OpenSearch documents by ID or search criteria
- REQ-3.3.3.7: Validate JSON event fields and structure
:::

## Check the network

::: basics
A Test must be able to check that it can reach a host, and a port on that host.

::: details
To check a host or a port, see [Ping](../blocks/03-network/02-ping.md) and [Netcat](../blocks/03-network/03-netcat.md).

::: details design
- REQ-3.3.4.1: Packet capture via SSH chain
- REQ-3.3.4.2: TLS verification in captures
- REQ-3.3.4.3: Port connectivity tests (nc -vz)
- REQ-3.3.4.4: Ping tests for reachability
- REQ-3.3.4.5: Packet filtering and analysis
:::

## Check Kubernetes

::: basics
A Test must be able to check the status of pods and the state of resources, find a container that restarted, and follow events.

::: details
To read the state of a cluster, its events and its logs, see [Read from a cluster](../blocks/07-kubernetes/02-read-from-a-cluster.md).

::: details design
- REQ-3.3.5.1: Pod status monitoring
- REQ-3.3.5.2: Container restart detection
- REQ-3.3.5.3: Resource state verification
- REQ-3.3.5.4: Event monitoring
- REQ-3.3.5.5: Namespace state comparison
:::
