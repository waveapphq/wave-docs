# Data models

::: basics
A data model says which parts a stored item has. A Test is made of Blocks. A Suite is a list of Tests, and a Regression is a list of Suites.

::: details
WAVE has a data model for each kind of item. The items build on each other:

| Item | What it is made of |
|---|---|
| Plugin | A piece of work with its own parameters and outputs. A Block uses it. |
| Test | Blocks, the connections between them, and variables |
| Suite | An ordered list of Tests, and variables |
| Regression | An ordered list of Suites, and variables |

[Files and folders](01-files-and-folders.md) tells where WAVE stores each item, and which facts every item has, such as its times and tags.

::: design
The system defines structured data models for all major entities representing the hierarchical composition of tests from executable plugins up through release validation suites.
:::

## Plugin

::: basics
A plugin tells WAVE which parameters it takes and what it gives back. WAVE uses this to draw the fields of the Block and to check what you type in them.

::: details
Each plugin has a unique ID, a name, a semantic version and a category. The category is network, remote, database, system, Kubernetes, Helm or data. It groups the plugins, so they are easier to find.

A plugin declares each of its parameters with these parts:

- a name and a description
- a type: String, Integer, Float, Boolean, Array, Map or Table
- whether you must give a value, and the default of an optional parameter that you leave out
- rules for the value, such as a pattern or a range, each with its error message

WAVE makes the fields of the Block from this declaration. It also checks the values [before the plugin does any work](../04-plugins/01-plugin-system.md#checks-before-the-work-starts). [Plugin parameters](../04-plugins/02-plugin-parameters.md) tells about each part.

A plugin also says what type it returns: one of the types above, or null when it returns nothing. So WAVE can check the type of the variable that takes the result.

::: design
**REQ-6.2.1** Plugin schema with parameters

Plugins define executable components with strongly-typed parameter schemas that declare their interface and enable automated validation before execution.

**Plugin Identity and Classification**: Each plugin declares a unique identifier, descriptive name, semantic version, and category classification. Categories (network, remote, database, system, kubernetes, helm, data) facilitate plugin discovery and organizational grouping. The identity fields enable unambiguous plugin references across the system and support version pinning in block definitions.

**Parameter Schema Declaration**: Plugins declare their input parameters as structured schemas including parameter name, data type (string, integer, float, boolean, array, map, table), required/optional status, default values, and human-readable descriptions. Data types support primitives (string, integer, float, boolean), collections (array), maps (key-value dictionaries), and tables (two-dimensional matrices). This declarative approach enables the GUI to automatically generate parameter input forms and provides runtime validation before plugin execution, catching configuration errors early.

**Validation Rules**: Plugins can specify validation rules for parameters including pattern matching, value ranges, custom validation logic, and error messages. These rules are evaluated before execution, providing immediate feedback to users when parameters don't meet requirements. Validation occurs at both save-time (when configuring blocks) and runtime (before plugin execution), ensuring data integrity throughout the test lifecycle.

**Return Type Specification**: Plugins declare their return type to inform consumers what data structure will be produced. Return types can be primitives (string, integer, float, boolean), collections (arrays), maps (key-value structures), tables (two-dimensional matrices), or null for plugins with no return value. This metadata enables variable type checking and helps workflow authors understand plugin outputs when composing workflows.

**Parameter Flexibility**: The parameter system supports both required and optional parameters with default values. Optional parameters can be omitted from block configurations, falling back to plugin-defined defaults. This reduces configuration verbosity for common cases while maintaining flexibility for advanced use cases. Parameter descriptions guide users in understanding the purpose and expected format of each input.
:::

## Test

::: basics
A Test holds its Blocks, the connections between them, and its variables. Its Blocks can run one after another or at the same time.

::: details
Each Test has a unique ID, a name, a semantic version and a list of its versions. It holds its Blocks and the connections between them as a graph.

Blocks run one after another, or at the same time in the branches of a [Parallel](../../blocks/02-controls/07-parallel.md). Each branch holds its own Blocks, and all branches share the variables of the Test. The join mode says when the Test goes on: when every branch is done, or as soon as the first one is.

::: design
- **REQ-6.2.2** Block schema with dependencies
- **REQ-6.2.3** Test schema

Tests represent composable sequences that orchestrate block execution in both sequential and parallel patterns, enabling complex end-to-end validation scenarios through structured composition. When a test executes, it creates an execution workflow - the runtime sequence of blocks and plugins that run from start to completion.

**Test Identity and Versioning**: Each test declares unique identification (id, name, version) following semantic versioning conventions. Tests are first-class versioned components that keep a list of their versions.

**Block Composition**: A test holds its workflow as a graph of Blocks and the connections between them.

**Parallel Execution Branches**: Tests support parallel execution through branch definitions that specify which blocks execute concurrently and how their completion is synchronized. Each parallel branch holds the blocks participating in that branch, and the join mode releases the section when every branch has finished or as soon as the first one does. Parallel branches enable concurrent operations (e.g., simultaneous load generation and monitoring) and share the test's live variables (REQ-3.2.3.3).
:::

## Suite

::: basics
A Suite is a list of Tests that belong together, for example all Tests of one feature. The same Test can be in many Suites.

::: details
Each Suite has a unique ID, a name and a semantic version. It can also have a description and tags. Use tags to group Suites by feature, priority, kind of Test or team. A CI/CD pipeline can pick Suites by their tags, because the [API](../07-rest-api/01-tests-suites-and-regressions.md#find-and-filter) filters them.

A Suite holds an ordered list of the IDs of its Tests, and its Tests run in this order. A Suite can hold any number of Tests.

A Suite does not own its Tests, so several Suites can use the same Test without a copy. For example, they can share a Test that prepares the system, or a small Suite can hold a few Tests of a larger one.

::: design
**REQ-6.2.4** Suite organization schema

Suites represent collections of related tests organized for specific testing objectives, enabling logical grouping of tests by feature area, subsystem, or validation scenario. When a suite executes, it creates an execution workflow - the runtime sequence of tests, blocks, and plugins that run from start to completion.

**Suite Identity and Purpose**: Each suite declares unique identification (id, name, version) following semantic versioning. Suites serve as organizational containers grouping related tests that validate a specific feature area, component, or functional requirement.

**Test Aggregation**: Suites aggregate tests through an ordered list of test identifiers. The ordered sequence of test references defines the default execution workflow when the suite runs sequentially.

**Organizational Metadata**: Suites include descriptive metadata (description, author, tags) supporting discovery and documentation. Tags enable flexible categorization by feature area, priority, test type, or team ownership without rigid hierarchical constraints. This metadata-driven organization supports dynamic test suite selection in CI/CD pipelines and facilitates maintenance responsibility tracking.

**Suite Composition Flexibility**: Suites can reference any number of tests in any order, enabling both comprehensive validation suites that test entire subsystems and focused suites that validate specific scenarios. Tests are independent entities that can be referenced by multiple suites (many-to-many relationship). This enables shared prep/teardown tests across suites and mini-suites that reference subsets of a larger suite's tests without duplication.
:::

## Regression

::: basics
A Regression groups Suites to check a whole release. It runs them one after another and tells you if everything passed.

::: details
Each Regression has a unique ID, a name and a semantic version. Its version often matches the version of the product that it checks. A release is ready when its Regression passes.

A Regression holds an ordered list of the IDs of its Suites. The list names no versions, so a run uses what each Suite holds at that moment.

A run goes through all the Suites in order and puts their results together into one result, passed or failed. When a Suite fails, the other Suites still run, so you see every failure. A [Halt](../../blocks/02-controls/10-halt.md#halt-in-a-suite-or-a-regression) with the scope `regression` ends the run early. The run keeps its full history, so you can study a failure later or use the results as proof.

::: design
**REQ-6.2.5** Regression collection schema

Regressions represent collections of test suites for comprehensive release validation.

**Regression Identity and Release Alignment**: Each regression declares unique identification (id, name, version) with semantic versioning that typically aligns with product release versions. Regressions serve as release gates, defining the complete validation criteria that must pass before a product version is considered release-ready.

**Suite Aggregation**: Regressions aggregate suites through an ordered list of suite identifiers with no version, and a run uses what each suite holds at that moment.

**Release Validation Workflow**: Regressions execute as comprehensive validation workflows, running all referenced suites in order and aggregating results into pass/fail outcomes for the entire regression. A failed suite does not end the regression: the remaining suites run, for comprehensive failure analysis. A Halt with the scope `regression` ends it early. Result artifacts capture complete execution history enabling post-mortem analysis and compliance documentation.
:::

## Variables

::: basics
A variable holds a value under a name. A Test has its own variables. It can also use the variables of the Suite or the Regression that runs it, and the variables of the whole system.

::: details
A variable has a name, a type and, when you give it one, a value. The value can be fixed. It can also be an expression that uses other variables or the output of a Block.

A Test names its own variables by their name. For all others, an expression always says where the value comes from:

- `suite.deploy_env`: a variable of the Suite, for all its Tests
- `regression.release_version`: a variable of the Regression, for all its Suites
- `system.var_name`: a system variable, for every Test
- `prof_alias.param`: a parameter of a connection profile

So a reader of a Test sees what the Test needs. WAVE looks up a Suite variable during the run, in the Suite that runs the Test.

The names `suite`, `regression` and `system` are reserved. When you give one of them to a variable of a Test, WAVE refuses it with an error message.

A Regression often has values for the whole release, such as addresses, names of connection profiles, time limits and thresholds. [Variables](../../guide/06-variables/index.md) tells how to work with all of them.

::: design
**REQ-6.2.2, REQ-6.2.3**

**Variable Management**: Tests define test-scoped variables that provide configuration values and store intermediate results throughout execution. Each variable includes a name and a type, and a value where the author gave one. Variables can be defined statically with fixed values or computed dynamically using expressions that reference other test variables, namespace-prefixed variables (system, suite, regression), or block return values. Suite, regression, and system variables are accessed via explicit namespace expressions at runtime.

**REQ-6.2.4**

**Suite-Level Variables**: Suites define suite-scoped variables that provide configuration values available to all tests in the suite. Suite variables are accessed explicitly via namespace references in test expressions (e.g., `suite.deploy_env`, `suite.timeout`) following the same pattern as profile references (`prof_alias.param`). Test authors explicitly reference suite variables by name, making dependencies visible and self-documenting. Suite variables resolve at execution time based on which suite is running the test. System variables are accessed via `system.var_name` and regression variables via `regression.var_name`.

**Reserved Variable Names**: The namespace identifiers `suite`, `regression`, and `system` are reserved keywords and cannot be used as test-level variable names. This prevents ambiguity between test-local variables and namespace references in expressions. Variable name validation rejects these reserved names at creation time with a clear error message.

**REQ-6.2.5**

**Regression-Level Variables**: Regressions define regression-scoped variables providing environment configuration, infrastructure references, and validation thresholds available to all suites. These variables are accessed explicitly via namespace references in expressions (e.g., `regression.release_version`, `regression.deploy_target`) following the same explicit namespace pattern used for suite and system variables. Typical regression variables include deployment endpoints, credential profiles, timeout limits, and acceptance criteria that apply broadly across all validation.
:::

## Versions

::: basics
Tests, Suites, Regressions and Functions have version numbers. WAVE raises the version of a Test, a Suite or a Regression for you.

::: details
All versions are semantic versions, with three numbers such as `1.2.0`.

| Item | How it gets its version |
|---|---|
| Test, Suite and Regression | WAVE raises the version by itself when the [content changes](../07-rest-api/01-tests-suites-and-regressions.md#versions). |
| Function | You pick the version when you [publish](../../guide/08-functions/04-publish-and-versions.md#version-numbers). WAVE makes sure that it follows the rules of semantic versions. |
| Plugin and control | Each one declares its own version. |

[Checks and dependencies](../../guide/08-functions/06-checks-and-dependencies.md) tells what WAVE checks when a Function uses another one.

::: design
- **REQ-6.3.1** Semantic versioning for components
- **REQ-6.3.2** Version pinning capability

Functions follow semantic versioning, and it is enforced for them. Plugins and controls declare a version, and tests, suites and regressions bump their version automatically.

**REQ-6.3.3** Dependency resolution

**REQ-6.3.2, REQ-6.3.3**

Function dependency checks are described in REQ-3.1.2.3.
:::
