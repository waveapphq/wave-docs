# Controls

::: basics
A control is a Block that decides how a Test runs. It can pick a path, repeat other Blocks, wait, or stop the run. The work itself, such as an HTTP request, is the job of a plugin.

This page tells how WAVE builds its controls. To use one in a Test, start at [About Blocks](../blocks/01-about-blocks.md).

::: details
A control decides which Blocks run, when they run, how many times and under what conditions. WAVE has three kinds of Blocks:

| Kind | What it does |
|---|---|
| Plugin | Does one piece of work, such as SSH, HTTP or SQL. It takes an input, works, and gives an output. |
| Function | Holds Blocks that you use again in many places. |
| Control | Changes the path of the run. If / Else picks a branch, a loop runs Blocks again, a Delay waits, and a Halt stops the run. |

Because a control works in another way than a plugin, WAVE treats it as a type of its own. The web app and the backend share one fixed set of controls, so a control behaves the same in both.

::: design
The control system provides flow-modifying constructs that determine how test workflows execute. Unlike plugins which execute logic and return values, controls modify the execution graph itself through branching, looping, timing, and flow modification. Controls are a fixed set of built-in constructs that both frontend and backend implementations share, ensuring consistent behavior across the system.

Controls represent a distinct entity type that modifies execution flow rather than performing computational logic. This fundamental distinction from plugins and blocks drives the control system architecture: controls determine what executes, when, how many times, and under what conditions.

**REQ-3.5.0.1** Controls as distinct entity type separate from plugins and blocks

Controls occupy a unique position in WAVE's component hierarchy. Plugins serve as atomic executors (SSH, HTTP, SQL), Functions serve as reusable compositions, and controls serve as flow modifiers that alter the execution path.

**Execution Semantics**: Plugins follow input-process-output. Controls modify the execution graph topology at runtime. A conditional creates branching paths, a loop causes repeated execution. This semantic difference requires controls to be modeled as a separate entity type.
:::

## The controls in WAVE

::: basics
The set of controls is fixed. It holds conditions, loops, timing, a note, and controls that change the flow, such as Parallel and Try / Catch.

::: details
Each control belongs to one of five categories:

| Category | Controls |
|---|---|
| Conditionals | [If / Else](../blocks/02-controls/02-if-else.md), [Switch](../blocks/02-controls/03-switch.md), [Assert](../blocks/02-controls/04-assert.md) |
| Loops | [For Loop, For Each, While Loop, Break, Continue](../blocks/02-controls/05-loops.md) |
| Flow | [Parallel](../blocks/02-controls/07-parallel.md), [Try / Catch](../blocks/02-controls/06-try-catch.md), [Halt](../blocks/02-controls/10-halt.md), [Variable Setter](../blocks/02-controls/11-variable-setter.md) |
| Timing | [Delay](../blocks/02-controls/09-delay.md), [Wait Until](../blocks/02-controls/08-wait-until.md) |
| Misc | [Note](../blocks/02-controls/12-note.md) |

Each control has these data:

- **Identifier**: A fixed value, such as `if-else`, `for`, `delay` or `assert`.
- **Version**: The number that a Test keeps, as [Versions](#versions) tells.
- **Name and description**: The name is the short label in the Tools Palette and on the canvas. The description tells what the control is for.
- **Category**: It groups the controls in the UI. WAVE takes it from the identifier and does not store it.
- **Icon**: The picture in the palette and on the canvas.

The palette shows the controls without a call to the API, because the web app holds these data itself.

::: design
**REQ-3.5.0.1**

**Fixed Control Set**: Controls are a closed set of built-in constructs: conditional branching (if/else, switch, assert), iteration (for, for-each, while, break, continue), flow modification (parallel, try-catch, halt, variable setter), timing (delay, wait-until), and misc (note). Both frontend and backend share hardcoded definitions, eliminating discovery API complexity while ensuring type safety.

**REQ-3.5.0.4** Control metadata for core controls (id, name, category, iconName)

**Core Control Inventory**:

| Category | Controls |
|----------|----------|
| Conditional | If/Else, Switch/Case, Assert |
| Loop | For, For-Each, While, Break, Continue |
| Flow | Parallel, Try-Catch-Finally, Halt, Variable Setter |
| Timing | Delay, Wait-Until |
| Misc | Note |

**Metadata Structure**: Each control defines: identifier, display name, category, and icon name (Lucide library). This enables palette rendering and node display without runtime API calls.

**REQ-3.5.0.2** Control data model with id, version, name, description, category

**Identity**: Each control has a unique identifier from a fixed enumeration (if-else, for, delay, assert). Enumerated identifiers provide compile-time validation.

**Descriptive Metadata**: Human-readable name and description support UI presentation. Name provides concise labels for palette and nodes ("If/Else Conditional"). Description explains purpose and behavior.

**Category**: Controls organize into categories (conditional, loop, flow, timing, misc) for UI grouping. Category derives from control identity rather than stored data, eliminating synchronization concerns.
:::

## Settings of a control

::: basics
A control has settings, like a plugin. A Delay has a duration, for example. Many settings take a fixed value or an expression that reads variables.

::: details
Each control declares its settings as a list of fields. A plugin does the same, and WAVE keeps, edits, saves, checks and runs both in the same way. 'Save' stores only the values that you set.

For example, a Delay has a duration, and a For Loop has a mode, a count and a step. A Note has a text and a color.

A field declares its name, its type, whether it is required, its default, the values that it allows and its bounds. It also says whether it takes null and whether it takes an expression.

Some fields of a control hold more than one value:

| Field | Where it is | What it holds |
|---|---|---|
| Condition list | Controls that check conditions, such as If / Else, Switch, While Loop and Wait Until | Comparisons and expressions, joined by AND or OR, in groups. |
| Branch list, case list | If / Else, Switch | Branches or cases, each with a label and a condition list. |
| Lane list | Parallel | Lanes, each with a name and an optional time limit. |
| Variable rows | Variable Setter | The variables to set, and their values. |
| Loop target | Break, Continue | The loop that the control acts on. |

These settings can be expressions that read the variables of the Test: counts, bounds, time limits, messages, values to compare with and the values of a Variable Setter. A text can also be a template.

WAVE works out the settings once, before the control runs. Conditions are different. A While Loop, a Wait Until and a Switch check them again each time they reach them.

::: design
**REQ-3.5.0.3** Control parameter schema definition (inputs for configuration)

**Declared Fields**: Each control declares its settings as a list of fields, the same kind of list a plugin declares: name, type, required, default, allowed values, bounds, whether a whole null is accepted, and whether the field is evaluated at run and so takes an expression. Delay declares a duration; For declares a mode, a count and a step. Beyond the plain kinds a control field can hold structure: a condition list (literal comparisons and expression rows joined by AND / OR, in groups), the If/Else branch list and the Switch case list (each entry with a label and a condition list), the Parallel lane list (each lane with a name and an optional time limit), the Variable Setter's map of variable rows, and a loop target. A Note declares its text and color the same way. A control's fields are kept, edited, saved, checked and run by the same shared Block code as a plugin's settings and a Function Block's inputs (REQ-3.1.1.5): one stored place, one set of expression, template and element-type marks, and one Save that stores only what the user set.

**Expression Parameters**: Counts, bounds, time limits, messages, compare values and Setter values may be expressions or, for text, templates, and reference workflow variables. The shared resolver evaluates a control's fields once, before the control runs, the entries of a Setter row's list or map value included. Conditions keep their own evaluator, because a While, a Wait Until and a Switch check them again each time they reach them and groups nest deeper than one level.
:::

## Checks when you save

::: basics
WAVE checks the settings of every control when you save. It refuses a value that would make the run fail, and tells you why.

::: details
The save check gives the fields of a control the same rules as the fields of every other Block:

- A required field has a value, and the value has the right type.
- The value is one that the field allows, and it is inside the bounds.
- Every field and every variable is known.
- An expression only reads data.
- A field is not an expression and a template at the same time.
- A field that has a default does not take null.

These rules also hold deep inside a condition list, a branch list or a lane list. Some controls have rules of their own:

| Control | Rule |
|---|---|
| If / Else | It starts with its 'if' branch. An 'else' branch comes last. |
| Switch | It has at least one case. It has one default at most, and the default comes last. |
| If / Else, Switch | Each 'if', 'else if' and case branch has a condition. No two branches have the same identity. |
| Parallel | It has at least two lanes, and each time limit is at least 1. No two lanes have the same identity. |
| For Loop | The count is not negative, and the step is not 0. |
| While Loop | The maximum number of iterations is at least 1. |
| Break, Continue | It aims at a loop, and it is in the body of that loop. |
| A condition | It names a variable. When its operator needs a value to compare with, it has one. |

The save refuses what the run would refuse. For a fixed value, you see the same message at the save as in a run. The result of an expression is known only in the run. When that result breaks a rule, the run fails there with its own message.

::: design
**REQ-3.5.0.3**

**Validation**: One save check covers every control field with the rules every Block field gets - required, type, allowed values, bounds, unknown fields, undeclared variables and read-only expressions - at any depth of a condition list, a branch list or a lane list; no place is marked both expression and template, and a setting with a default that is given null is refused. It adds each control's structure rules: an If/Else starts with its if branch and keeps its else last, a Switch holds at least one case and keeps its single default last, every if, else-if and case branch carries a condition, branch and lane identities are unique, a Parallel holds at least two lanes and each of its time limits is at least 1, a For count is not negative and its step is not 0, a While's max iterations is at least 1, each Break and Continue aims at a loop whose body holds it, and a condition row names a variable and, when its operator takes one, a compare value. The save refuses what the run would refuse, a written value with the message the run gives for that value, so a malformed configuration never persists; an expression whose result breaks one of these rules fails at run with the run's own line.
:::

## Versions

::: basics
Each control has a version, and a Test keeps the version that it was built with. A new version of a control does not change your older Tests.

::: details
Each control has its own versions, so a new version of Delay does not touch If / Else. The numbers follow the same rules as those of a [plugin](04-plugins/01-plugin-system.md#versions). The first number goes up for a change that breaks older use, such as a removed setting or another behavior in a run. The second goes up for an addition, such as a new optional setting, and the third for a fix.

Each version comes with its release date and its list of changes.

A Block in a Test names its control by identifier and version. The Test goes on with that version when WAVE gets a new one, so its runs stay the same. New Tests take the new version.

WAVE can hold several versions of one control at the same time, each with its own settings. Two Tests can use different versions and do not disturb each other. You can try a new version in one Test, and update the others one by one.

::: design
Controls follow semantic versioning enabling version evolution while maintaining stable workflow references. Controls are a fixed set of built-in constructs where versioning applies to behavior and parameter changes within existing control types.

**REQ-3.5.0.2**

**Version**: Controls support semantic versioning enabling tests to pin specific versions. Existing tests continue using pinned versions while new tests adopt updates.

**REQ-3.5.0.5** Independent semantic versioning per control type

Each control type maintains its own version lineage independent of other controls. The Delay control may reach version 2.0.0 while If/Else remains at 1.0.0, reflecting independent evolution trajectories. Version progression follows MAJOR.MINOR.PATCH conventions: MAJOR for breaking changes (parameter removal, altered execution semantics), MINOR for backward-compatible additions (new optional parameters), PATCH for bug fixes without interface changes. Each version includes metadata documenting release date, changelog entries, and compatibility notes.

**REQ-3.5.0.6** Test/Block models support control references (controlId + controlVersion)

Workflows reference controls through explicit identifier and version pairs, enabling version pinning and controlled upgrades. Older workflows continue using pinned versions regardless of system updates, ensuring test reproducibility.

**REQ-3.5.0.7** Multiple control versions available simultaneously

The control registry supports multiple versions of each control type concurrently. Each version maintains its own complete definition including metadata and parameter schema. Different workflows can execute using different versions of the same control within the same session without interference. Teams evaluate new versions in isolation and update workflows incrementally without forced synchronization.
:::

## How WAVE loads the controls

::: basics
WAVE loads all its controls when it starts, before it answers the first request. When a control has a mistake in its definition, you see it at the start and not in a run.

::: details
Controls load in the same way as [plugins](04-plugins/01-plugin-system.md):

1. Each control is built on one common base. It declares its identifier, its version, its settings and how the canvas shows it.
2. At the start, WAVE puts every version of every control in a registry. The first version of each control is `1.0.0`.
3. A run finds a control in the registry by its identifier and version.

The start checks each control, and it fails at once in these cases:

- The same version of a control is there twice.
- Data that a control must declare are missing.
- The list of settings is not valid.

The base also asks each control for the code that runs it and for a check of its settings. A control can prepare before it runs and clean up after it.

::: design
Control registration establishes runtime infrastructure for control availability. The registration system mirrors the plugin architecture pattern, providing a familiar abstraction for control implementation with systematic initialization and version management.

**REQ-3.5.0.10** Control base class with metadata declaration

Controls implement a common abstract interface declaring identity and capabilities. The base class requires metadata declaration (control identifier, semantic version, parameter schema, structural hints for rendering), an execution contract (execute method receiving context, lifecycle hooks for initialization/cleanup), and a validation interface for parameter checking. Concrete controls extend this base, enabling introspection without instantiation.

**REQ-3.5.0.11** Control registry for runtime version lookup

A central registry maintains all registered control versions for runtime resolution. Indexed structures provide constant-time lookup by control identifier and version. The immutable-after-startup design enables concurrent read access without synchronization overhead.

**REQ-3.5.0.12** Control registration at application startup

Controls register during application initialization, completing before the application accepts requests. The core controls register their initial versions (1.0.0), populating the registry with the baseline inventory. Registration validates each entry: duplicate versions, missing metadata, and invalid parameter schemas fail immediately, surfacing configuration errors at startup rather than during execution.
:::
