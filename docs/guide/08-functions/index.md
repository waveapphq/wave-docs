# Functions

::: basics
A Function is a Block that you build yourself from other Blocks. Give it a name, and use it wherever you need the same work again.

For example, put the Blocks that log in to a system into one Function. Each Test that needs a login then uses that one Block.

::: details
A Function packs a part of a flow into one Block with a name. You choose which values go in and which values come out. A reader of the Test sees the name, the inputs and the outputs, and does not need to look inside.

The canvas has three kinds of Blocks:

| Kind | What it does | Who makes it |
|---|---|---|
| Plugin | Does one piece of work, such as SSH, Kubernetes or HTTP. | It is part of WAVE. |
| Control | Directs the flow, such as a loop, a Try / Catch or a condition. | It is part of WAVE. |
| Function | Runs the Blocks that you put into it. | You. |

A Function can hold plugins, controls and other Functions. Inside it, you connect Blocks as you do in a Test, and the flow follows the same rules. Each Function has one place where its flow starts.

You place a Function on the canvas and set it up like any other Block. It has the same window, the same kind of fields and the same table of outputs.

::: design
The function management subsystem provides capabilities for composing, validating, and reusing parameterized subgraph components. Functions encapsulate sequences of plugin invocations, control flow elements, and nested Function Blocks into named, type-checked units that workflow authors place the same way they place any other Block. A Function presents an external interface of declared input parameters and declared output values; its internal implementation remains encapsulated behind that interface.

**Position in the component hierarchy.** WAVE workflows are assembled from three Block kinds: plugins, controls, and functions. Plugins are atomic executors implemented in the platform (SSH, Kubernetes, HTTP, and similar). Controls express flow primitives (loops, try-catch boundaries, conditional gates). Functions are user-authored compositions of plugins, controls, and child functions, exposed through a typed parameter contract. For the workflow author, dropping a Function onto a canvas is identical to dropping a plugin or control: the same configuration window, the same fields and output bindings, the same lifecycle.

Functions are composed from plugin invocations, control flow elements, and other Functions, arranged into a directed subgraph with a single declared entry and a defined set of declared outputs. The composition model mirrors the workflow model used at the Test level: Blocks connected by edges, with flow semantics consistent across all levels of nesting. The distinguishing characteristic of a Function is its declared parameter contract, which specifies the typed inputs the Function accepts and the typed outputs it produces.
:::

## Local and Shared Functions

::: basics
A new Function belongs to one Test, and you can change it there at any time. This is a Local Function. Publish it to use it in other Tests too. It is then a Shared Function.

::: details
A Function is always in one of two states. The badge on its Block shows which one:

| | Local Function | Shared Function |
|---|---|---|
| Badge | `L` | `S` |
| Where it lives | Inside one Test. | Published in the [Function library](05-function-library.md). |
| Who can use it | Only that Test. | Every Test. |
| Can you change it | Yes, at any time. | No. You publish a new version. |
| Use it for | Work that you still build and try out. | Work that many Tests need. |

Apart from the badge, both kinds look the same on the canvas.

::: design
**Two lifecycle states.** A Function exists in exactly one of two states at any moment. A Local Function is a definition embedded inside an owning Test's storage; it is mutable, has no identity outside its owning Test, and exists to support iterative authoring of behavior that does not yet belong in the shared library. A Published Function is an immutable entry in the shared Functions library; it is referenced by identifier from any Test that wishes to use it. The two states share a single schema; the storage location and mutability rules differ.

A Function on a Test canvas is either **Local** (inline definition stored on the Test) or **Published** (a reference to an immutable library entry, identified by UUID). The on-canvas lifecycle badge (`L` slate / `S` indigo) is the single visual cue distinguishing the two; the body chrome is identical across both states. The library is a flat collection of Function definitions. Multi-version history and edit-mode drafts are described with REQ-3.1.2.2 in [Publish a Function](04-publish-and-versions.md).
:::

## Build once, use in many Tests

::: basics
Build the Function in a Test and choose its inputs and outputs. Then publish it, and pick it from the library in your other Tests.

::: details
1. Build a Local Function on the canvas of a Test.
2. Open the Function and [add its inputs and outputs](01-inputs-and-outputs.md) in the Variable Manager.
3. [Publish the Function](04-publish-and-versions.md). You give it a name, a version, a description, tags, a changelog and details.
4. Take the Function from the library in your other Tests.

The window for publishing does not ask for the inputs and outputs again. WAVE copies them into the library as you set them, together with the local variables of the Function.

After you publish, your Test uses the Shared Function in place of the Local one.

::: basics details
```mermaid
flowchart LR
  accTitle: The way of a Function from one Test into many
  A[Local Function in one Test] -->|you publish it| L[(Function library)]
  L --> T1[Test A]
  L --> T2[Test B]
  L --> T3[Test C]
```

::: design
**REQ-3.1.2.1** Create custom Functions with input parameters

The create-and-share loop is the union of three surfaces: the canvas (where Local Functions are built and parameter schemas are declared - input and output parameters are declared through the Variable Manager's `+ Add` menu while drilled into the Function and edited from the row pencil, both in the one variable window, see REQ-3.1.3.11), the publish dialog (which freezes the Local definition into a library entry), and the library modal (which surfaces published entries to other Tests). A user can build a Function once, declare its inputs (and outputs) via the schema editor, then publish to make it reusable. Inputs, outputs (with their Kind) and local variables declared on a Local Function carry through verbatim into the published entry; the library entry stores them as part of its immutable definition.

The publish dialog collects the library-entry metadata (display name, version, description, tags, changelog, details) but never re-collects the parameter schema - that has already been declared on the canvas. Publishing replaces the Test's local content with a published reference; future opens of the same Test render the Function as a Published instance.
:::

## Inputs and outputs

::: basics
Inputs are the values that a Function needs, such as a user name. Outputs are the values that it gives back. You give each one a name and a type.

::: details
Inputs are the values that a Function takes in, and outputs are the values that it gives back. Each one has a name, a type and, if you want, a description. [Inputs and outputs](01-inputs-and-outputs.md) tells how to add them. It also tells the rules for types, defaults, required inputs and lists of allowed values.

::: design
**REQ-3.1.2.1** Create custom Functions with input parameters

Functions support input parameter declarations enabling their use as parameterized templates rather than fixed workflows. The parameter mechanism aligns with the plugin parameter system so workflow authors reason about a single type model across plugins, controls, and Functions.

**Input parameter declaration.** Each input parameter is described by an identity (name), a type classification, an optionality flag, an optional default value, and descriptive metadata. The type classification covers primitive types (string, integer, float, boolean) for scalar values; ordered list types (array) for sequences, each item with a type of its own; key-value types (map) for structured records; and tabular types (table) for two-dimensional matrices. Optional parameters carry default values that apply when a Function Block leaves the field not set. Required parameters must be set on every Function Block and surface as validation errors when missing; a Required parameter may still carry a default, which serves only when the Function runs on its own, never a Function Block (REQ-3.1.2.10), except that a choice-list or true / false input starts on its default when the Block is created (FIELD-8). The input rule is the same for a literal and an expression: a field that gives null fails the Function Block for a required or defaulted input and names the input; only an optional input with no default takes null, and a null item, map value or table cell inside an input reaches the Function as null. WAVE checks this when the Function Block runs, before the first block of the Function runs, so the Function needs no check of its own (see REQ-3.1.3.21). An input's declared default is always literal: a plain value, never an expression; the Function Block's field for that input holds a literal, a template or an expression like any Block field.

**Output parameter declaration.** Each output parameter is described by an identity (name), a type classification, a kind, a default value, and descriptive metadata. Outputs offer the same kind choice as a variable: Literal, Expression, and Template for text (REQ-3.1.2.8). Outputs are produced by the Function's internal logic during execution by assigning to the output's declared name; the runtime reads the final value on return and makes it available to the flow the Function Block sits in. Outputs that the Function's body does not assign during a particular run hold their declared default, or null when there is none, which reaches that flow through the Function Block's output bindings.

**Enum-constrained parameters.** An input whose type is string, integer or float may be marked as an enum: the input's value space is restricted to a fixed list of literal values of that type, and there is no array enum (VMGR-112). The allowed-values list is part of the declaration. On a Function Block, an enum input is a choice list over the allowed values, holding the input's default from the moment the Block is created, with {x} beside it (FIELD-8); a picked value is checked when the block is saved, a variable or expression when the run starts, and a value outside the list fails the Function Block and names the input (REQ-3.1.2.11). Enum inputs are always required (the Function Block must give one of the listed values), never null and never secret, and carry a required default that is one of the allowed values.

**Self-documentation through the contract.** Because the input and output contract is part of the Function definition, workflow authors who instantiate the Function see its parameter list and types without examining its internal implementation. The composition surface is the parameter list; the implementation is encapsulated behind it. This makes Functions readable as units of intent at the parent canvas level.
:::

## Set the inputs and use the outputs

::: basics
In the window of the Function Block, fill in a field for each input. For each output that you need, choose the variable that takes its value.

::: details
Each input is a field in the window of the Function Block. You fill it like a field of any other Block. For each output that you need, you choose the variable that takes its value when the Function is done. [Use a Function in a Test](02-use-a-function.md#set-the-inputs) has the rules.

::: design
**REQ-3.1.2.1**

**Inputs as the Function Block's fields.** A Function Block's fields are the Function's declared inputs, held and edited like any Block's settings: a literal, a template on a text input, an expression over the variables visible where the Block sits (system, regression, suite or test scope, or the enclosing Function's scope), or per-entry expressions in a list or map. A field not set takes the input's default when the Block runs. The fields are evaluated in the flow the Block sits in when the Block runs; the resulting values populate the corresponding inputs inside the Function for that run.

**Output bindings on the Function Block.** Outputs returned by the Function are routed back through the Function Block's output bindings, the same output table a plugin Block has. Each output binding names a destination variable in scope where the Block sits (a test-scope variable, for instance) and the source output from the Function's declared outputs. After the Function returns, WAVE reads the declared outputs and applies the bindings, writing the produced values to the destinations the Block names.
:::

## How WAVE checks types

::: basics
WAVE checks that each value fits the type of its input or output. When it can tell the type early, it shows a mistake before the Test runs.

::: details
| What WAVE checks | When |
|---|---|
| A plain value or a picked value in a field | When you save the Block. |
| A variable or an expression in a field | When the Function Block runs, before the first Block inside it. |
| The variable that takes an output | When you save, if WAVE can already tell the type. If not, during the run. |

So a wrong type gives an error when you save, or an error in the run when only the run can show the type.

::: design
**Type validation.** Functions declare typed input and output parameters. Type compatibility between a Function Block's fields and the Function's declared types is enforced by the same field checks every Block gets, when the Block is saved and again when it runs. Type mismatches surface as validation errors before execution begins where possible, preventing classes of late-stage failures.

**REQ-3.1.2.1**

**Type compatibility.** Each Function Block field is checked against the declared type of its input by the same check every Block's fields get: a literal when the Block is saved, an expression once it is evaluated, before the Function flow runs. The type of each output binding's destination is checked against the declared type of the corresponding Function output. Type mismatches surface as validation errors on save wherever the type can be determined statically, and as run errors when an expression's type is only knowable at execution.
:::

## Variables inside a Function

::: basics
A Function cannot use the variables of your Test. Give it each value that it needs through an input.

::: details
The Blocks inside use only the inputs, outputs and local variables of the Function, never those of the Test. [Variables inside a Function](03-how-a-function-runs.md#variables-inside-a-function) has the rules.

Local variables are a part of the Function. They stay with it when you publish it or make a Shared Function Local.

::: design
**Variable isolation.** Inside a Function three categories of variables are visible: declared inputs (read-only, set by the Function Block's fields; an optional input the Block leaves not set takes its default, or null when it has none, and a required input must be set; see REQ-3.1.3.21), declared outputs (mutable, propagated back to the flow the Function Block sits in on return), and locals (mutable, scoped to this Function invocation). External scopes (system, regression, suite, and the test scope around the Function) are not visible inside a Function. Variables are referenced by name without any namespace prefix; the runtime resolves each name against the Function's declared schema and enforces direction. Any data the Function needs from outside is bound explicitly through its inputs; any data it returns flows out through its outputs and is applied to the flow the Block sits in through the Function Block's output bindings.

**Value semantics.** A Function Block's run copies values from the flow it sits in into the Function's input variables; the Function does not see that flow's variables by reference. Function outputs are read on completion and applied to that flow through the Block's output bindings. Function-internal mutations never affect that flow, and changes in that flow during Function execution never affect the running Function.

**REQ-3.1.2.1**

**Parameter flow into the Function's body.** Inside the Function, declared inputs are exposed as read-only named variables in the Function's scope; declared outputs are mutable named variables in that same scope. The Function's internal Blocks reference both by bare name, exactly the way they reference local variables. The Function author maps inputs to internal Block fields and internal results to outputs, producing a self-contained component whose external contract is fully described by its declared inputs and outputs.

**Function-local variables.** A Function's own local variables are part of its definition: publishing, every published version, loading a Test and detaching a Published Function keep them with the body. A local secret variable's value is sealed at rest like a Test's secret variable (REQ-4.5.1), and a local Expression or Template variable is evaluated like a Test's (REQ-3.1.3.13, REQ-3.1.3.15).
:::

## Look inside a Function

::: basics
Open a Function on the canvas to see the Blocks in it. The path above the canvas shows where you are.

::: details
When you [open a Function](02-use-a-function.md#open-a-function), the canvas shows its Blocks in place of your Test. The path above the canvas shows where you are. You can change the Blocks of a Local Function. A Shared Function opens read-only.

::: design
**Drill-down navigation.** A Function instance on a canvas is openable: the parent canvas swaps to display the Function's inner canvas, with breadcrumb navigation tracking the path. Local Functions are drilled into the owning Test; Published Functions are drilled into a read-only inspect view of the shared definition. Nested Function instances are drillable to arbitrary depth, with each level of drill preserving the parent context.
:::
