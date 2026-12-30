# Delay

::: basics
Delay pauses the Test for a time that you set. Then the Test goes on with the next Block.

Use it when another system needs a moment before the next Block. For example, wait two seconds after a request that starts work in the background.

::: details
Delay is a control that holds the flow for a set time. Use it for these cases:

- Work that another system does in the background
- An external system that must settle before the next Block
- Pauses between actions, as a person would make them

To wait until something is true, and not for a set time, use [Wait Until](08-wait-until.md).

::: design
**REQ-3.5.4.1** Configurable delay blocks

The delay control pauses workflow execution for a specified duration, enabling timing-sensitive scenarios such as waiting for asynchronous operations, simulating user pacing, or allowing external systems to stabilize.
:::

## Set the duration

::: basics
Enter the time in milliseconds in 'Duration'. One second is `1000`.

::: details
Delay has one setting, 'Duration', and it is required. It is the time of the pause in milliseconds, as a whole number above 0. One second is `1000`.

You can enter it in two ways:

| What you enter | Example | When WAVE checks it |
|---|---|---|
| A number | `5000` | When you set up the Block |
| An expression, with the '{x}' button on | `delay_ms` or `base * 2` | The syntax when you set up the Block, and the result when the Block runs |

The [expression](../../guide/06-variables/07-expressions.md) can use your variables, so the pause can change during a run. For example, make the pause longer each time that a loop tries again. The result must also be a whole number above 0. WAVE rejects a number with decimals.

::: design
**REQ-3.5.4.1**

**Duration Parameter**: The control accepts a single required parameter specifying pause duration in milliseconds. The backend validates the value as a positive integer greater than zero.

**Variable Integration**: The duration parameter supports expression evaluation, enabling dynamic delays based on runtime variables (e.g., increasing delay on retry iterations).

**Expression Validation**: The duration parameter accepts two forms of input:

| Input Form | Example | Validation |
|------------|---------|------------|
| Literal integer | `5000` | Must be positive integer (ms) |
| Expression (toggle enabled) | `delay_ms`, `base * 2` | AST-validated at design time, result type-checked at execution |

When the expression toggle is enabled, the value is a pure Python expression evaluated at runtime. The result must be a positive integer representing milliseconds. Float results are rejected. The validation method performs AST-based syntax checking at design time and defers value validation to execution time when variables are resolved.
:::

## During the pause

::: basics
The run waits at the Delay. When you stop the run, the pause ends at once.

::: details
The run log gets two lines from a Delay. The first line tells the duration when the pause starts. The second line tells how much time really passed when it ends.

The pause uses no processing time. When you stop the run, or when the run reaches a time limit, the pause ends at once and the flow does not go on.

::: design
**REQ-3.5.4.1**

**Execution Behavior**: The control suspends execution using async sleep, yielding to the event loop without consuming CPU. Execution logs duration at start and actual elapsed time at completion. If the workflow is canceled or times out during the delay, the control terminates immediately and propagates cancellation.
:::
