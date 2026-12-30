# Variables

::: basics
A variable is a named place for a value. One Block can store its result in a variable, and a later Block can use it. You add variables and watch their values in the [Variable Manager](01-variable-manager.md).

::: details
Each variable has a name, a type and a value. You use its name in the settings of a Block or in an [expression](07-expressions.md), and WAVE puts in the value during the run.

The types are String, Integer, Float, Boolean, Array, Map and Table. The value can be fixed, or WAVE works it out from an expression or a template.

| To do this | Read |
|---|---|
| See the variables of a Test and their values | [Variable Manager](01-variable-manager.md) |
| Add, change or rename a variable | [Add and edit a variable](02-add-and-edit-a-variable.md) |
| See a whole value, or follow it in a run | [Inspect a variable](03-inspect-a-variable.md) |
| Try another value before a run, while it is paused or after it | [Change a value during a run](04-change-a-value-in-a-run.md) |
| Pick the right type | [Value types](05-value-types.md) and [Tables](06-tables.md) |
| Work out a value, or fill in a text | [Expressions](07-expressions.md) and [Templates](08-templates.md) |
| Work with a missing value | [Null](09-null.md) |
| Keep the result of a Block | [Block outputs](10-block-outputs.md) |
| Hide a password or a token | [Secrets](../07-secrets/index.md) |

::: design
The variable system provides hierarchical scoping, type-safe storage, and expression evaluation for workflow data. Variables flow through the execution hierarchy with clear visibility rules and support both primitive and complex data types.
:::

## Levels, and who can read them

::: basics
Most variables belong to one Test, and only that Test reads them. A variable of a Suite or a Regression is for the Tests in it. Every Test can read a system variable.

::: details
Variables live at four levels, and each level has its own list:

| Level | Who reads it | How you write it | Where you set it |
|---|---|---|---|
| Test | The Blocks of that Test | `timeout` | [Variable Manager](01-variable-manager.md) |
| Suite | The Tests of that Suite | `suite.deploy_env` | [The page of the Suite](../10-organize-tests/02-suites.md#suite-variables) |
| Regression | The Tests of that Regression | `regression.release_version` | [The page of the Regression](../10-organize-tests/03-regressions.md#regression-variables) |
| System | Every Test in WAVE | `system.timeout` | [Settings](../14-settings/index.md#system-variables) |

No level takes a variable from another level. The variables of one Suite are separate from those of another Suite, and the same is true for two Regressions.

The system variables belong to no Test, Suite or Regression. They have the same types as other variables, and you can mark them as secret too.

A [Function](../08-functions/01-inputs-and-outputs.md) has variables of its own. The Blocks inside a Function read only its inputs, its outputs and its variables. To use another value there, pass it in through an input.

::: design
**REQ-3.1.3.1** Variable scoping with namespace-based access

The variable system stores variables at multiple organizational levels - system, regression, suite, and test - where each level maintains its own independent variable set. There is no inheritance chain or implicit scope walking. Test-level variables are accessed directly by name in expressions. Variables at other levels are accessed through explicit namespace prefixes that make the source of each variable visible and unambiguous.

**Storage Levels**: System (managed through Settings), Regression (campaign-wide configuration), Suite (test grouping configuration), Test (workflow-specific parameters). Each level stores its own variables independently with name, type, and value. No level references or resolves variables from another level.

**Scope Isolation**: Each scope's variables are isolated from siblings at the same level. Variables in one suite are independent of another suite's variables. Variables in one regression are independent of another regression's variables.

**System Variable Management**: System variables are managed through a dedicated settings interface, independent of any regression, suite, or test. They use the same type system (string, integer, float, boolean, array, map, table) and support secret masking. Changes take effect when namespace objects are constructed at execution time.

The Blocks inside a Function read only its inputs, its outputs and its variables, and no variable of the Test, a Suite, a Regression or the system.
:::

## Read a variable

::: basics
Write the name of a Test variable to use its value, such as `timeout`. For a variable of another level, write the level first, such as `system.timeout`.

::: details
Write a variable of the Test by its name only. Put `suite.`, `regression.` or `system.` in front of the name for the other levels, so you always see where the value comes from.

A name with no level in front means a variable of the Test, and nothing else. When the Test has no such variable, WAVE does not look at the other levels. So `timeout` and `system.timeout` are two different variables.

WAVE reads the values of the other levels when the Test runs, not when you open or save the Test. A changed system variable counts from the next run.

::: design
**REQ-3.1.3.1**

**Test-Level Variable Access**: Variables defined on the test itself are directly accessible by name in expressions. A test variable named `timeout` is referenced as `timeout` in any plugin parameter or computed expression within that test's workflow.

**Namespace-Based Access to Other Levels**: Variables from system, suite, and regression levels are accessed via explicit namespace prefixes in expressions. A system variable named `timeout` is referenced as `system.timeout`. A suite variable named `deploy_env` is referenced as `suite.deploy_env`. A regression variable named `release_version` is referenced as `regression.release_version`. The namespace prefix makes the variable's source immediately visible.

**No Scope Chain Walking**: When a variable name is referenced without a namespace prefix, it resolves only against test-level variables. If no test-level variable with that name exists, the reference is unresolved - the system does not search suite, regression, or system levels. This eliminates implicit dependencies and makes every variable reference self-documenting.

**REQ-3.1.3.2** Self-contained test variables with namespace access

**Namespace Expressions at Runtime**: When a test expression references `system.timeout`, the runtime constructs a namespace object for the system scope and resolves the attribute. Namespace objects provide attribute-based access to the variables defined at their respective level. This resolution happens at execution time, not at save or load time.
:::

## Change a variable during a run

::: basics
A run can change the variables of its Test. It can only read the variables of a Suite, a Regression or the system.

::: details
A Block can write only to a variable of its Test. Inside a Function, it can write only to the outputs and the variables of that Function. WAVE refuses to write to a name such as `system.x`, `suite.x` or `regression.x`.

A value changes in one of three ways:

- A Block stores [one of its outputs](10-block-outputs.md) in the variable.
- A [Variable Setter](../../blocks/02-controls/11-variable-setter.md) writes a new value.
- You [change the value yourself](04-change-a-value-in-a-run.md), while the run is paused or after it stopped.

::: design
**REQ-3.1.3.1**

**Read-Only Namespace Access**: Namespace objects provide read-only attribute-based access to their respective variable sets. Variables cannot be assigned to namespace targets - attempting to set a value on `system.x`, `suite.x`, or `regression.x` is rejected. Only test-level variables support mutation during workflow execution.

A Block inside a Function writes only to the outputs and the variables of that Function, never to its inputs.
:::

## Names that you cannot use

::: details
You cannot name a variable of a Test `system`, `suite` or `regression`. WAVE uses these words for the other levels, and it shows an error when you try to create such a variable. [Add and edit a variable](02-add-and-edit-a-variable.md#name) tells the other rules for a name.

::: design
**REQ-3.1.3.1**

**Reserved Names**: The identifiers `system`, `suite`, and `regression` are reserved and cannot be used as test-level variable names. This prevents ambiguity between test-local variables and namespace references. Variable name validation rejects these reserved names at creation time with a clear error message.

**REQ-3.1.3.2**

**No Shadowing**: Test-level variables cannot share names with reserved namespace identifiers (`system`, `suite`, `regression`). Suite and regression variables are read only through their namespaces, so each variable reference maps to exactly one source without shadowing rules.
:::

## Pass values between Blocks

::: basics
All Blocks of a Test share its variables. When one Block stores a value, each Block after it can use that value.

::: details
Variables are how the Blocks of a Test pass data to each other. For example, one Block stores a table, the next Block changes it, and a later Block checks it.

- **One after another**: A Block sees every value that the Blocks before it stored.
- **At the same time**: The branches of a [Parallel](../../blocks/02-controls/07-parallel.md) share the same variables. When one branch stores a value, the others see it from then on. The value stays after the branches are done.
- **Before the first write**: A variable has its start value until a Block writes to it. A variable that you gave no value starts as [null](09-null.md), and so does one that WAVE created.

Give a variable a name that says what it holds. You can then tell where its data comes from.

::: basics details
```mermaid
flowchart LR
  accTitle: One Block stores a value, and a later Block uses it
  A[HTTP logs in] -->|stores| V[(Variable token)]
  V -->|gives| B[HTTP gets orders]
```

::: design
**REQ-3.1.3.3** Runtime variable passing between elements

The runtime variable passing mechanism enables elements (plugins and controls) executing within the same test workflow to exchange data through shared test-scoped variables.

**Shared Test Scope**: All elements in a test share the test's variable namespace. When an element assigns an output to a test-scoped variable, subsequent elements can reference it. This eliminates explicit message passing - the variable system is the communication channel.

**Sequential Data Flow**: In sequential execution, earlier elements produce variables that later elements consume. Element N sees all variables assigned by elements 1 through N-1. This creates a pipeline pattern where each element transforms or augments data, storing results for the next stage.

**Data Availability Guarantees**: Sequential execution provides deterministic availability by execution order. Parallel branches share the test's live variables: a value one branch writes is visible to any read a sibling performs afterwards, and stays the variable's value after the join (see REQ-3.2.3.3). A variable holds its start value until a block writes it; one declared with no value, or created by WAVE, starts as null (see REQ-3.1.3.20).

**Variable Naming Conventions**: Producer elements document the variables they create. Consumer elements declare dependencies on specific variable names through their parameter configuration. Descriptive names clarify data provenance without tracing execution paths.
:::

## Save a Test with its variables

::: basics
WAVE saves the variables with the Test. Each one needs a name and a type, but it can have no value yet.

::: details
A Test stores its own variables and no others. Each one needs a name and a type, and it keeps the value that you gave it. When you open the Test again, you see the same variables.

- **No value**: You can save a variable with no value. It then holds null. A new variable starts with [the default value of its type](02-add-and-edit-a-variable.md#type-and-kind), such as empty text, zero, false, or an empty array, map or table.
- **A variable that does not exist**: WAVE refuses the save when a Block uses a variable that the Test does not have. Add the variable, or remove its name from the Block. See [Checks before a run](../05-workbench/10-check-a-test.md).

::: design
**REQ-3.1.3.2** Self-contained test variables with namespace access

Test definitions contain only test-local variables, each with a name, a type, and a value where the author gave one. There are no external references, no `resolved_from` annotations, and no dependency tracking against higher-scope variables. Higher-scope variables (system, suite, regression) are accessed at runtime through namespace expressions resolved by namespace objects.

**Self-Contained Variables**: Every variable stored in a test definition includes a name and a type, and carries a value only when the author gave it one. A variable always holds a value: one declared without a value is stored with no value at all rather than an invented one and holds null, and the creation editors preset the type's default (empty string, zero, false, empty collection) as the starting value (see REQ-3.1.3.20). No entry is a placeholder for, or a reference to, a variable held at another scope. A test's variable set is complete and self-describing - loading a test does not require resolving any variables against other scopes.

**No External References**: Test definitions do not store references to variables from system, suite, or regression levels. The test file contains only what the test owns. Higher-scope variables are accessed through namespace expressions at runtime, not through stored references that require resolution.

**Validation on Save**: A declaration with no value saves as declared and holds null; the save is not blocked. The creation editors offer the type's default as the starting value. What save validation does require is a complete declaration - a name and a type - and that every variable a workflow references is declared: a reference to an undeclared variable is an error the user resolves explicitly, by adding the variable or by removing the reference.

**Load Pipeline**: Loading a test returns its variables directly with no assembly, merging, or annotation step. The variable set stored on disk is the variable set used in the editor. No resolution against other scopes occurs at load time.

**Save Pipeline**: On save, the system stores the test's variables as declared. There is no scan for external variable usage, no external reference extraction, and no hierarchy validation. The test's variable set is persisted as-is.
:::

## Environment variables of the operating system

::: basics
A Test does not see the environment variables of the operating system. A Python, Shell Script or Shell Exec Block can read them.

::: details
Environment variables of the operating system are not variables of WAVE. When WAVE does not find a name, it does not look for it there.

To use one, read it in a [Python](../../blocks/06-system/02-python.md) Block, with `os.environ`. The script of a [Shell Script](../../blocks/06-system/01-shell-script-and-shell-exec.md) Block and the command of a Shell Exec Block can read it too. The Test then shows clearly where the value comes from.

::: design
**REQ-3.1.3.4** Environment variable integration

The variable system does not implicitly integrate with OS environment variables. Environment variables are not part of the variable storage levels and are not automatically available to test workflows.

**Explicit Access Only**: Tests that need to read environment variables do so through the Python plugin, which has full access to the Python standard library including `os.environ`. This keeps environment access explicit and traceable in the workflow rather than creating hidden dependencies through implicit variable resolution.

**No Implicit Fallback**: Variable references resolve against test-level variables (by name) or against namespace objects for system, suite, and regression levels (by namespace prefix). If a variable is not found in the applicable scope, the reference is unresolved - it does not fall back to OS environment variables.

The Shell Script and Shell Exec Blocks also give the environment variables of the operating system to what they run.
:::
