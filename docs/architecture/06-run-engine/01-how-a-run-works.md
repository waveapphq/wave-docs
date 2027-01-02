# How a run works

::: basics
The run engine is the part of WAVE that runs a Test, a Suite or a Regression. It goes from the first Block to the last by itself, and you do nothing in between.

::: details
The run engine runs a Test, a Suite or a Regression from the start to the end, with no action from you. It always follows the same order. On the way it keeps the state of each part, its variables and its results, and it handles errors.

This page tells the normal run. To stop on the way and look around, see [Debug a Test](../../guide/09-run-and-debug/05-debug-a-test.md).

::: design
**REQ-3.2.1.1** Normal execution (run to completion)

The normal execution mode provides the foundational workflow execution capability where tests, suites, or regressions run from initiation to completion without manual intervention, following a deterministic flow through the hierarchical test structure while managing state, resources, and errors in a consistent and predictable manner.
:::

## The order of a run

::: basics
A Regression runs its Suites one after the other. A Suite runs its Tests one after the other, and a Test runs its Blocks in the order of the flow.

::: details
WAVE goes from the top level down to the single Block, and finishes each part before it starts the next one:

| Level | What it runs |
|---|---|
| Regression | Its Suites, one after the other. |
| Suite | Its Tests, one after the other. |
| Test | Its Blocks, in the order of the flow. |
| Block | Its plugin, with the settings of the Block. |

Each part starts, runs and closes. Only then does the level above it go on with the next part, or close itself.

To start such a run, see [Run Suites and Regressions](../../guide/09-run-and-debug/03-run-suites-and-regressions.md). [Branches](02-branches.md) tells which Block comes next when a Block has more than one way out.

::: design
**REQ-3.2.1.1**

**Execution Flow Pattern**: The execution engine traverses the hierarchical test structure in a depth-first manner, processing each level from top to bottom. A regression execution initiates all its contained suites sequentially, each suite execution initiates all its contained tests sequentially, each test execution processes its workflow blocks in the defined order, and each block execution invokes its plugin with the configured parameters. This hierarchical traversal ensures that execution flows naturally from broad organizational contexts down to individual execution units, maintaining the logical structure defined during test composition. The engine coordinates transitions between hierarchy levels, ensuring that each level completes its initialization, execution, and finalization phases before the parent level proceeds to the next sibling or completes its own execution.
:::

## States

::: basics
Each part of a run has a state, such as pending, running, passed or failed. The state tells you how far the run is and how it went.

::: details
| State | Meaning |
|---|---|
| Pending | WAVE made the part, but it has not started yet. |
| Running | The part runs now. Its state follows the progress of the parts in it. |
| Passed | The part ended with no failure, or a Try / Catch handled each failure in it. |
| Failed | An error kept the part from its normal end. WAVE keeps the details of the error for the report. |
| Skipped | The run left the part out, for example after a Halt. |
| Stopped | Someone stopped the run, or WAVE went down, while the part was running. |

Every level has a state, from the Regression down to the Block. WAVE uses the state to decide how to handle an error, when to clean up and what to report. [Stop a run](03-errors-and-recovery.md#stop-a-run) tells more about the last one.

::: details design
```mermaid
stateDiagram-v2
  accTitle: States of a part in a normal run
  [*] --> pending
  pending --> running: the part starts
  running --> passed: no unhandled failure
  running --> failed: an unhandled failure
  passed --> [*]
  failed --> [*]
```

::: design
**REQ-3.2.1.1**

**State Progression**: Each execution entity progresses through a well-defined state lifecycle that reflects its current phase of operation. Entities begin in a pending state after creation but before execution starts. Upon initiation, entities transition to a running state indicating active execution is in progress. During execution, internal state updates reflect progress through child entities or workflow steps. Upon successful completion of all defined operations, entities transition to a passed state indicating normal termination. If errors occur that prevent completion, entities transition to a failed state capturing error details for reporting. This state progression provides visibility into execution status at all hierarchy levels and enables the engine to make decisions about error handling, resource cleanup, and reporting based on current execution state.

A Test that the run leaves out, for example after a Halt with suite scope, ends as `skipped`. A run that ends early because of a Stop ends as `stopped`.
:::

## When a part is complete

::: basics
A part is complete when everything in it has ended. Complete does not mean passed: a Suite with a failed Test is complete too.

::: details
| Level | Complete when |
|---|---|
| Block | Its plugin returned a result or an error, WAVE stored the outputs, and the cleanup is done. |
| Test | Its Blocks ran in the order of the flow. |
| Suite | All its Tests ended, whether they passed or failed. |
| Regression | All its Suites ended. |

A part fails when something in it fails and no [Try / Catch](../../blocks/02-controls/06-try-catch.md) handles it. A part can also end as skipped or stopped, as [States](#states) tells.

::: design
**REQ-3.2.1.1**

**Completion Criteria**: An execution entity is considered complete when all its defined operations and child entities have finished processing and the entity has reached a terminal state. For blocks, completion means the plugin execution has returned either successfully or with an error, all return values have been captured and stored, and any cleanup operations have finished. For tests, completion means all workflow blocks have executed in sequence and variable scopes have been properly managed. For suites, completion means all contained tests have finished execution regardless of their individual outcomes. For regressions, completion means all contained suites have finished execution. Completion does not imply success - entities can complete in either a success state (all operations succeeded) or a failure state (one or more operations failed), and the execution engine distinguishes between these outcomes for reporting and error handling purposes.
:::

## When a Block fails

::: basics
When a Block fails, its Test ends as failed. The Suite goes on with the next Test. A Try / Catch can handle the error inside the Test, and a Halt can stop more than the Test.

::: details
By default, a failure ends only the Test that it is in:

| Level | What happens |
|---|---|
| Test | It ends and is marked as failed. WAVE keeps the details of the error for the report. |
| Suite | It goes on with the next Test. It is marked as failed, because a Test in it failed. |
| Regression | It goes on with the next Suite. |

So one failed Test does not stop the others, and you still see the failure at every level.

Two controls change this:

- A Try / Catch handles the failure inside the Test. The Test can recover, clean up or turn the error into another result, and then go on with the next Blocks.
- A [Halt](../../blocks/02-controls/10-halt.md) can stop more than the Test. With the scope `suite`, it ends the Suite, and WAVE marks the Tests left in it as skipped. With the scope `regression`, it ends the Regression, and WAVE marks the Tests of the Suites left in it as skipped.

Use a Halt when it makes no sense to go on. For example, the setup of the infrastructure failed, or a check of what the Tests need failed.

::: design
**REQ-3.2.1.1**

**Error Propagation**: When errors occur during execution, they propagate upward through the hierarchy following a consistent pattern that balances error visibility with execution continuity while providing configurable termination behavior. By default, plugin or block failures result in graceful termination of the containing test without cascading further up the hierarchy. The failed test is marked with a failed state, capturing error details for reporting, while the parent suite continues execution with the next test. The suite itself is marked as failed (containing at least one failed test) but the regression proceeds with subsequent suites. This default behavior ensures maximum test coverage by preventing individual test failures from halting entire test runs while maintaining clear failure visibility at all levels.

**Exception Handling and Recovery**: Plugin and block failures can be intercepted and handled through try-catch error handling constructs within the test workflow, allowing tests to implement custom recovery logic, perform cleanup operations, or transform errors into alternative outcomes. When a failure is caught and handled, the test can continue execution with subsequent blocks, effectively recovering from the error condition. Unhandled failures follow the default graceful termination behavior described above.

**Configurable Failure Propagation**: A Halt block with suite scope ends its parent suite, preventing execution of subsequent tests in that suite. A Halt block with regression scope ends its parent regression, preventing execution of subsequent suites. This enables critical test scenarios where certain failures indicate that continuing execution would be meaningless or harmful, such as infrastructure setup failures or prerequisite validation failures.
:::

## Variables and resources of a run

::: basics
Each part of a run has its own place for variables and results. When the part ends, WAVE closes what the part opened, such as a network connection.

::: details
When a part starts, WAVE makes a context for it. The context holds the variables, the state and the results of the part. It also links to the context of the level above, so the part can use the variables there.

| Phase | What happens |
|---|---|
| Start | WAVE makes the context, with room for variables and results. |
| Running | The part and the parts in it read and set variables, store results and read the state. Plugins open what they need, such as network connections, files and temporary storage. |
| End | WAVE takes the final results, clears the variables and frees the memory. |

Each level releases what it opened itself. The cleanup goes from the bottom up: a Block releases its resources before its Test does, and a Test before its Suite. The order is always the same, so nothing stays open.

::: design
**REQ-3.2.1.1**

**Resource Management**: The execution engine manages resources following a hierarchical ownership pattern where each execution level is responsible for acquiring, utilizing, and releasing its own resources while coordinating with child entities. At execution initiation, the engine allocates execution context structures containing variable scopes, state tracking, and result accumulators. During execution, plugins acquire external resources such as network connections, file handles, or temporary storage as needed for their operations. Child entities receive resource references from parent contexts where appropriate, such as variable contexts that enable variable access. At execution completion, the engine ensures proper resource cleanup following a bottom-up pattern where child entities release their resources before parent entities release theirs. This hierarchical resource management prevents resource leaks and ensures deterministic cleanup order.

**Execution Context Lifecycle**: The execution context represents the runtime environment available to executing entities and follows a well-defined lifecycle aligned with the entity's state progression. Context creation occurs during entity initialization and establishes the variable context with namespace objects, initializes result collection structures, and creates references to parent contexts for resource access. During the running state, the context remains accessible to the executing entity and its children, allowing variable lookups, result storage, and state queries. Context modifications during execution include variable assignments within the current scope, return value capture from child entities, and state updates reflecting execution progress. Upon reaching a terminal state, the context undergoes finalization where final results are extracted, variable scopes are marked for cleanup, and context references are released to enable memory reclamation. The context lifecycle ensures that execution state remains consistent and accessible throughout the entity's lifetime while preventing memory leaks through deterministic cleanup.
:::
