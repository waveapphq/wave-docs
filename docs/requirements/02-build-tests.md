# 3.1 Build tests

This page tells what WAVE must do. The [Guide](../guide/01-what-is-wave.md) and the [Blocks](../blocks/01-about-blocks.md) tell what it does today.

## Build a Test on the canvas

::: basics
You must be able to drag Blocks onto a canvas and connect them. The Blocks can run one after another, or in branches at the same time. Every Block must have a form for its settings, and all these forms must work the same way.

::: details
| To learn about | Read |
|---|---|
| Dragging Blocks and connecting them | [Place and connect Blocks](../guide/05-workbench/03-place-and-connect-blocks.md) |
| Branches that run at the same time | [Parallel](../blocks/02-controls/07-parallel.md) |
| The fields of a Block, their defaults and the reset icon | [Values in a Block](../guide/05-workbench/06-values-in-a-block.md) |
| What you see while a Test loads | [Open a Test](../guide/05-workbench/01-open-a-test.md) |

In this list, a workflow is the flow of a Test. A merge is the place where branches come together again.

::: details design
- REQ-3.1.1.1: Drag-and-drop interface for block arrangement
- REQ-3.1.1.2: Sequential flow connections between blocks
- REQ-3.1.1.3: Parallel branch creation and merging
- REQ-3.1.1.4: Nested block composition (blocks containing blocks)
- REQ-3.1.1.5: Block parameter configuration forms (every Block - control, plugin, Function - keeps, edits, checks and runs its fields one way; a free-entry field nobody set shows its default in gray in literal and expression mode, switching modes copies nothing in, Save stores only what the user set, and the run fills the rest from the current default; a choice list or true / false holds a value from the moment the Block is created; a reset icon inside the field takes it back to not set)
- REQ-3.1.1.6: Expandable/collapsible blocks for granularity control
- REQ-3.1.1.7: Expanded blocks display detailed internal flow
- REQ-3.1.1.8: Collapsed blocks show simplified flow view
- REQ-3.1.1.9: Expand/collapse all blocks globally
- REQ-3.1.1.10: Expand/collapse one level from current view
- REQ-3.1.1.11: Maintain flow visibility at all expansion levels
- REQ-3.1.1.12: Workbench loading experience with centered canvas initialization
  - REQ-3.1.1.12.1: Loading overlay during test fetch and canvas preparation
  - REQ-3.1.1.12.2: Canvas centered on Start node for blank/draft workflows
  - REQ-3.1.1.12.3: Smooth transition from loading to ready state
  - REQ-3.1.1.12.4: No visual flicker of intermediate canvas states
:::

## Build your own Functions

::: basics
You must be able to make your own Functions, with inputs and outputs. WAVE must check a Function before it saves it, and keep its versions. You must also be able to save a Function as a file and to load it from one.

An input or an output can hold a secret. An input can also offer a fixed list of values to choose from.

::: details
| To learn about | Read |
|---|---|
| Inputs, outputs, defaults, secrets and lists of allowed values | [Inputs and outputs](../guide/08-functions/01-inputs-and-outputs.md) |
| Running a Function in a Test or on its own | [How a Function runs](../guide/08-functions/03-how-a-function-runs.md) |
| Versions | [Publish a Function](../guide/08-functions/04-publish-and-versions.md) |
| The check before a save, and the Functions that a Function needs | [Checks and dependencies](../guide/08-functions/06-checks-and-dependencies.md) |
| Files | [Import and export Functions](../guide/08-functions/07-import-and-export.md) |

In this list, an enum input is an input with a fixed list of allowed values.

::: details design
- REQ-3.1.2.1: Create custom Functions with input parameters
- REQ-3.1.2.2: Version control for Functions with metadata
- REQ-3.1.2.3: Function dependency specification
- REQ-3.1.2.4: Function validation before save
- REQ-3.1.2.5: Import and export Functions as files
- REQ-3.1.2.6: Optional log level override per Function instance
- REQ-3.1.2.7: Run-log warning for an unused input or an unwritten output (every run of a Function Block writes a WARN to the run console log for each input no block in it uses and each output no block writes; it never blocks saving, running or publishing)
- REQ-3.1.2.8: Function output kind (an output is Literal, Expression, or Template for text, like a variable; an expression output is evaluated once, at its first read or when the Function returns, and counts as written)
- REQ-3.1.2.9: Secret input and output parameters (a secret input acts as a block's secret field: any value passed in is masked inside the Function and the variable passed in is never made secret; a secret output seeds Secret ticked in the Function Block's outputs table, and its default is sealed at rest and masked everywhere)
- REQ-3.1.2.10: Inputs with no default and the value of a run on its own (a Required input may have a default, and a Required true/false input must have one, as an enum input must; a Function Block never falls back to it when it runs and must give the value, so the default is used only when the Function runs on its own, with no Function Block running it; the one exception is a Required choice-list or true/false input, which a Function Block starts on the input's default, written when the field appears; a secret input has no default; running a Function alone uses the Current value set before the run, also right after Reset, and a Required input with no value stops the run and names it)
- REQ-3.1.2.11: Enum inputs (an enum input's type is String, Integer or Float and its allowed values are of that type, offered as a choice in the Function Block, and checked on Save for a picked value and when the run starts for a variable or expression; an enum input is always Required, never secret and never null, and its default is required and is one of the allowed values)
:::

## Use variables

::: basics
Blocks must be able to pass values to each other through variables. A variable can hold a fixed value, an expression or a text with parts that WAVE fills in. WAVE must show you the variables while a Test runs.

Three rules matter most:

- WAVE hides secret values in the logs, unless you choose to show them.
- Numbers stay exact.
- A variable with nothing in it holds null, which is different from an empty text and from zero.

::: details
| To learn about | Read |
|---|---|
| The levels of variables, from the whole of WAVE down to one Test | [Variables](../guide/06-variables/index.md) |
| Watching variables during a run | [Variable Manager](../guide/06-variables/01-variable-manager.md) |
| Types, also of the items in an array or a map | [Value types](../guide/06-variables/05-value-types.md) |
| Values that WAVE works out during the run | [Expressions](../guide/06-variables/07-expressions.md) |
| Texts with `{{ }}` parts | [Templates](../guide/06-variables/08-templates.md) |
| Null in Block settings, scripts, SQL, checks and loops | [Null](../guide/06-variables/09-null.md) |
| What a Block gives back | [Block outputs](../guide/06-variables/10-block-outputs.md) |
| Hiding and showing secrets | [Masking and reveal](../guide/07-secrets/01-masking-and-reveal.md) |

In this list, a scalar is a single value, such as a text or a number. A hash is a map.

::: details design
- REQ-3.1.3.1: Variable scoping with namespace-based access (system, regression, suite, test)
- REQ-3.1.3.2: Self-contained test variables with namespace access
- REQ-3.1.3.3: Runtime variable passing between blocks
- REQ-3.1.3.4: Environment variable integration
- REQ-3.1.3.5: Secret variable masking in logs
- REQ-3.1.3.6: Return values from plugins (scalar, array, hash)
- REQ-3.1.3.7: Return values from blocks (scalar, array, hash)
- REQ-3.1.3.8: Return values from tests (scalar, array, hash)
- REQ-3.1.3.9: Return values from suites (scalar, array, hash)
- REQ-3.1.3.10: Store return values as variables for reuse
- REQ-3.1.3.11: Variable watching UI panel
- REQ-3.1.3.12: Auto-refresh watched variables on change
- REQ-3.1.3.13: Computed variables with expressions and runtime evaluation
- REQ-3.1.3.14: Exact numeric precision for integer and float variables (arbitrary precision, no IEEE-754 rounding)
- REQ-3.1.3.15: Template variables (a string variable whose `{{ }}` pieces are filled when it is read)
- REQ-3.1.3.16: Per-block protocol-field masking control (a plugin declares the exact fields it knows are credential-bearing; each is masked by default and individually revealable per block)
- REQ-3.1.3.17: System-wide secret reveal controls (four controls, each off by default, decide where secrets may be shown across the deployment: run output, a test's variable values in the workbench, the global, regression and suite variable editors, and plugin credential input fields; the run-output control is the default every block's run-output masking inherits; revealing never touches exports or encryption at rest; kept in this WAVE's config file and changed by saving Settings > General)
- REQ-3.1.3.18: Declared credential input fields (a plugin declares which of its input fields carry credentials; a literal typed into one is sealed at rest and write-only, an expression follows the referenced variable's secrecy, and each field shows a protection-status indicator - declaration-driven, with no user-facing secret toggle on a plugin's input fields; a Function input its author marks secret acts as such a field, REQ-3.1.2.9)
- REQ-3.1.3.19: Declared element types for array and map values (each array item and map value carries the type its author declared - string, integer, float, boolean, array or map - stored beside the value, kept by every surface that edits, stores, transfers or reads the value back, and deciding the element's run-time type; a type is never taken from how the text looks)
- REQ-3.1.3.20: Null is the only empty value (every variable holds a value; null is a value of every type, distinct from empty and zero, and keeps the declared type)
- REQ-3.1.3.21: Block settings and Function inputs refuse null (a setting or input given null fails and names it, unless it is a data field that accepts null or a Function input that is optional with no default; a null item, map value or table cell reaches the Block, which uses it its own way or fails naming the field and the entry)
- REQ-3.1.3.22: Null in text, scripts and SQL (a null `{{ }}` piece fails and names the piece, a null reaching a script as text fails before the script starts, and SQL sends empty text as empty text and null as NULL)
- REQ-3.1.3.23: One null across languages (Python None, SQL NULL and JSON null become WAVE's null and back, and null prints as `null`)
- REQ-3.1.3.24: Set to null by hand (a "Set to null" choice in the one window for adding and editing a variable, Function local variable, Function input or Function output, for the Initial value (an input's default) and the Current value; hidden while Kind is Expression or Template; off on a Required or enum input; forced on a secret input)
- REQ-3.1.3.25: Checks and loops on null (a check treats null as holding nothing, "is null" and "not null" are offered, and loops run zero times on null)
:::
