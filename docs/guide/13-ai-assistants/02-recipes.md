# Recipes

::: basics
A recipe describes one Test as text that you can read. An AI assistant writes the recipe, and WAVE builds the Test on the canvas. The assistant learns the format from WAVE itself.

::: details
A recipe is YAML text. An [AI assistant](index.md) writes it, and WAVE builds one Test from it. It holds:

- the name, the description and the tags of the Test
- its variables and its Local Functions
- its flow: the steps, in the order in which they run
- the Notes beside the flow

You can edit the Test like one that you build by hand, and it has versions too.

WAVE gives assistants a guide to the format and worked examples, next to [its tools](01-what-an-assistant-can-do.md). The guide matches the version of your WAVE and needs no internet.

::: details design
This small recipe calls a service, and ends the Test as failed when the answer is not 200:

```yaml
test:
  name: Health check
  description: Checks that a service answers.
  tags: [smoke]
variables:
  base_url: {type: string, value: "http://localhost:8000"}
flow:
  - block: http-client
    label: Get health
    settings:
      url: "{{ base_url }}/health"
      method: GET
    capture:
      status_code: health_status
  - if:
      when: "health_status == 200"
      then:
        - block: log
          settings: {message: "The service answers"}
      else:
        - halt: {scope: test, status: failed, message: "No answer"}
```

```mermaid
flowchart LR
  accTitle: From a recipe to a Test and back
  recipe[Recipe] --> checks{WAVE checks it}
  checks -->|error| revise[Revise the recipe]
  revise --> checks
  checks -->|valid| test[Test on the canvas]
  test -->|read back as a recipe| revise
```

::: design
A recipe is a complete, declarative description of a single test in human-readable structured text. It carries the test's identity (name, description, tags), its variable declarations, its local Functions, its flow, and the Notes beside the flow. Recipes contain no canvas geometry, no block identifiers, and no wiring - those are compilation outputs, never authoring inputs.

Compilation turns a recipe into a genuine canvas test: the same document shape, the same block and connection model, the same storage and versioning as a test built by hand in the workbench. A compiled test carries no capability a hand-built one lacks and is fully editable in the workbench afterwards. Compilation is also where the platform's guarantees attach - a recipe that does not produce a valid test is rejected, never persisted.

**REQ-5.2.7.7** Self-serve format guide

The MCP serves the recipe format guide and a set of worked examples as reference material alongside its tools. A client LLM in any deployment - including air-gapped ones - learns to author recipes from the running WAVE instance itself, with the guide versioned together with the server so documentation and behavior cannot drift apart.
:::

## Steps and conditions

::: basics
Steps run in the order in which the recipe lists them. A step runs a Block, or holds steps of its own, as a loop does.

::: details
A step runs one Block, or it opens a control that holds steps of its own:

- an [If / Else](../../blocks/02-controls/02-if-else.md) or a [Switch](../../blocks/02-controls/03-switch.md) with its branches
- a [loop](../../blocks/02-controls/05-loops.md) with its body, or a [Try / Catch](../../blocks/02-controls/06-try-catch.md) with its sections
- a [Parallel](../../blocks/02-controls/07-parallel.md) with its branches

When a control is done, the flow goes on with the step after it. A recipe has no connections, so it cannot leave a Block unconnected or connect Blocks in a circle.

Every step except a Note can have a description, and can be disabled.

### Conditions

- Join comparisons and expressions with `and` or `or`, and put them in groups.
- The value of a comparison is a plain value, an expression or, for text, a template.
- A branch of an If / Else or a Switch can have a label, and more than one condition.
- 'is null' and 'not null' take no value and need no value type. They use the declared type of the variable. When it has none, they work for a value of any type.

### Notes

A [Note](../../blocks/02-controls/12-note.md) can stand in two places:

- **In the flow**: The Note is a step, connected to the steps before and after it. It can hold the place of a Block that you add later. The run goes on past it.
- **Beside the flow**: The Note has no connection and is only a comment. The Test and each Local Function list these Notes.

A Test can have an empty flow only when its canvas holds nothing but Notes.

::: design
**REQ-5.2.7.3** Recipe-based test authoring

**Structural control flow.** The flow is an ordered sequence of steps. A step either invokes a block from the catalog or opens a structural construct - a conditional with its branches, a loop with its body, an error-handling scope with its sections, a parallel split with its branches - whose contents are themselves nested flows. Connectivity is implied by structure: consecutive steps run in order, a construct's children belong to it, and a construct rejoins its parent flow when it completes. Because wiring is derived rather than declared, a recipe cannot express a dangling connection, an orphaned block, or a cycle; the document's shape is the flow's shape. Every step except a Note step may carry a description and a disabled mark. A Note keeps its place, in the flow or beside it. A Note written in a flow stands there as one of its steps, connected to the step before and the step after it like any Block, so it can hold the place of a Block not yet added; the run passes it straight on. A Note with no connection at all is an annotation only: the recipe lists it in the notes beside the flow, the test's notes for the test's canvas and a local function's own notes for that function's canvas, and holds nothing but Notes there. A test whose canvas holds only Notes has an empty flow beside its notes; a test's flow is empty only then. A condition is written with the parts the condition rows have: comparisons and expression rows joined by `and` or `or` and nested in groups, each comparison's value written plain, as an expression or, for text, as a template; an If/Else or Switch branch carries its label and one or more conditions. In a condition, is null and not null take no value and need no value type: they take the checked variable's declared type when it has one, and otherwise work for a value of any type.
:::

## Block settings and outputs

::: basics
A step names a Block and gives its settings. It can also put what the Block returns into variables.

::: details
A step names a Block of the [Tools Palette](../05-workbench/02-tools-palette.md) with a short name, such as `http-client` for HTTP. WAVE makes the same checks as the Block's window: required settings, types, allowed values, lowest and highest values, and settings that the Block does not have.

A step can also take credentials, and values that change with the environment, from a [connection profile](../12-connection-profiles.md).

### Write a value

A setting takes a plain value, a variable, a template or an expression. An expression can be a whole setting, or one entry of an array or a map. A template can only be a whole text setting. In a setting with a fixed list of words, a word such as `off` needs no quotes. Some settings have their own rules:

| Setting | What you can write |
|---|---|
| Row of a [Variable Setter](../../blocks/02-controls/11-variable-setter.md) | The same forms. An entry of an array or a map can be an expression or, for text, a template. |
| Time limit of a Parallel branch | A number or an expression, never a template. |
| 'Arguments' of Shell Script and Python, 'Out arguments' of SQL | A list of rows. Each row is a plain value or an expression. |

### Settings that a step leaves out

| Setting | What happens |
|---|---|
| Field that you fill in freely | The step stores nothing. The run uses the default when the Block runs. |
| Choice, or true / false | WAVE writes the default into the Block when it builds the Test. |
| Choice with its default in Settings, such as the SSH host key action | WAVE writes the value that Settings has at that moment. |

### Capture outputs

A step can write the outputs of its Block into variables. When the recipe does not declare such a variable, WAVE declares it with the type of the output. It holds null until the Block writes it.

The variables that a Shell Script or a Python Block exports are outputs too. For the [JSON](../../blocks/09-data/03-json.md) and [XML](../../blocks/09-data/04-xml.md) Blocks, the outputs depend on 'Output Mode':

| 'Output Mode' | Outputs of the queries |
|---|---|
| Individual | Each query name is an output, and `results` is not. The output has the result type of the query. It is a String when that type is not set, or when the query path is an expression. |
| Combined | `results` is the only one. |
| An expression | No query is an output. |

WAVE refuses these captures and names:

- an output that the mode does not give
- a query that goes into a variable with another name: `Block '{block}' output '{query}' must be captured into variable '{query}'`
- a query that goes into a variable whose type does not fit: `Output '{query}' (type {query type}) cannot bind to variable '{query}' (type {variable type})`
- a query with the name `success` or `errors`, a name that another query has, or a name that no variable can have

::: design
**REQ-5.2.7.3**

**Catalog-driven block settings.** A block step names its block kind using the same identity the workbench palette exposes, and provides that block's settings. Settings are validated against the block's own declared metadata - required settings, types, allowed values, minimum and maximum, and unknown settings - which is the same source of truth and the same check the UI configuration forms and a Test save use. The same check covers the HTTP block's multipart parts: each bad part is one error finding, `INVALID_MULTIPART_PART`, at step `flow[<i>].settings.parts[<n>]` with parts counted from 0, whose problem is the parts editor's own message for that part and whose fix reads `Write each part as {kind: text, name, value} or {kind: file, name, source}` (REQ-3.4.1.4). A free-entry setting a step leaves out is not set: the step stores nothing for it, and the run fills it from its default when the block runs. A choice setting or true / false a step leaves out is written with its default when the recipe compiles, as a block created in the workbench holds it from the start (FIELD-8); a choice whose default lives in Settings, such as the SSH host key action, takes the Settings value at that moment. A setting that takes one of a fixed list of words also accepts the YAML true or false that exactly one of those words is read as, so a word such as off needs no quotes. A block added to the platform is therefore immediately expressible in recipes with no format change. Settings accept the full expressiveness of the UI: literal values, variable references, templated text, and expressions. An expression may stand for a whole setting or for an entry of a list or map; templated text stands for a whole text setting only. A Variable Setter row takes the same forms on the row, and an expression or, for text, templated text on an entry of its list or map value. A Parallel lane's time limit is a number or an expression, never templated text. A list setting the configuration window shows as one line - the Shell and Python Arguments, the SQL Out arguments - is written in a recipe as its rows: each row is a plain value or an expression, in the list's order. A step may also capture the block's outputs into declared variables; a capture target the recipe does not declare is declared with the output's type, holding null. Some blocks declare outputs of their own from a setting, and a step captures them like any output: the Shell Script and Python variable exports, and the JSON Parser and XML Parser queries while Output Mode is Individual. There each query name is an output, typed by the query's result type, or a string when that type is not set or the query path is an expression, and results is not an output; in Combined mode results is the only one, and when Output Mode is an expression no query output is declared. A capture of an output the mode does not produce, results in Individual mode or a query name in Combined mode, is refused as an unknown output. A query is captured only into the variable of the same name, because the canvas binds each query to the variable it names: another name is refused with `Block '{block}' output '{query}' must be captured into variable '{query}'` and the fix `Capture it as {query}: {query}`, and a declared variable of that name with a type the query's type cannot bind to is refused with the output binding type message, `Output '{query}' (type {query type}) cannot bind to variable '{query}' (type {variable type})`. A query named success or errors, a repeated query name, or one that is not a valid variable name is refused by the same output name checks the variable exports use. Validation, readback and amendment apply these rules alike, so a hand-built Test with an Individual-mode parser reads back as a recipe and amends like any other, and the served guide states them beside a worked example that parses a JSON document in Individual mode (REQ-5.2.7.7). A step may bind profile fields where the block consumes credentials or environment-specific values.
:::

## Variables and secrets

::: basics
A recipe declares each variable that it uses, with its type. It can hold secrets too. When WAVE gives a recipe back, it leaves secret values out.

::: details
Each variable needs a [type](../06-variables/05-value-types.md). The start value is optional: a plain value, an expression or a template. With no value, or with null, the variable holds null.

- A template makes text, so WAVE refuses it for any type but String.
- A recipe can also use variables of [the levels above the Test](../06-variables/index.md#levels-and-who-can-read-them).

### Types in arrays and maps

A recipe can declare the type of each item of an array or a map. Without it, the written value decides: a value in quotes is a String, and a whole number with no quotes is an Integer.

To keep every digit of a number, such as `1.0` or a decimal with 28 digits, declare it as Integer or Float and write its exact text. WAVE checks each item against its declared type.

### Secrets

A recipe can have secret variables and secret settings. [Give a secret](01-what-an-assistant-can-do.md#give-a-secret) tells how an assistant gives their values.

A step can also mark outputs of its Block as secret:

- When the step makes no choice of its own, WAVE marks the outputs that the Block or the Function declares secret.
- When the recipe does not declare the variable of a marked output, WAVE declares it as secret.
- When the recipe declares that variable as a plain one, WAVE makes it secret and shows a warning with its name.

When WAVE gives a recipe back, it leaves out the value of each secret variable, setting and Variable Setter row. To change the Test, the assistant gives the value again, or sends [the mask](01-what-an-assistant-can-do.md#give-a-secret) to keep the stored one. A setting or a row with an expression comes back as written, and so does a row with a template.

::: design
**REQ-5.2.7.3**

**Variables.** A recipe declares the variables it uses, with their types and, where the author has one, an initial value or expression. A declaration carrying a type alone is valid and declares the variable holding null, and an explicit null value is valid for every type; the type is what a declaration cannot omit (see REQ-3.1.3.20). Recipe validation enforces the same declaration discipline the platform enforces: a reference to an undeclared variable is an error, reported in recipe terms. Variables declared at enclosing scopes - suite, regression, system, global - are visible to the author through the Discover tools, so a recipe can rely on inherited values knowingly rather than accidentally.

**Declared element types.** A map or list written in a recipe - a variable's value, a map block setting that takes typed entries, or a Variable Setter row - declares the type of each element beside it, keyed like the value: on the variable declaration for a variable, beside the step's settings or its set rows for a setting or a row (REQ-3.1.3.19). An element the declaration does not list takes the type its written value has - a quoted value is text, an unquoted whole number an integer. A number declared integer or float may be written as its exact text, which is the only way to keep digits such as `1.0` or a 28-digit decimal through the recipe's own text format, and the declared type is checked against the element exactly as a scalar literal is checked against its variable's type. A readback writes every element in its stored exact form with the complete declaration, so amending a test from its readback reproduces the same stored values and types.

**Secrets.** A recipe may declare secret-typed variables and secret-valued settings, authored in one of the secret write modes defined in [What an assistant can do](01-what-an-assistant-can-do.md); values are never emitted into a recipe read back from the platform. A Variable Setter row marked secret that holds a literal reads back as a secret row without its value, and an amendment gives the value again in one of those modes; one held as an expression or a template names variables, not a value, so it reads back as written, still marked secret.
:::

## Functions

::: basics
A recipe can define its own Functions, or use one from the Function library. An assistant cannot publish a Function: only a person does that, in WAVE.

::: details
A [Function](../08-functions/index.md) is a step like any Block. Its inputs are the settings of the step, and its outputs can go into variables.

- **Local Function**: The recipe defines it, with its name, inputs, outputs, variables and flow. Steps of the same Test can use it.
- **Function from the [library](../08-functions/05-function-library.md)**: The step gives its name and its version. When WAVE builds or changes the Test, the Block gets the name that the Function has in the library.

Inputs and outputs have rules for their defaults:

| Part of a Function | Default |
|---|---|
| Input | Always a plain value. |
| Input that is a choice or true / false | When the step leaves it out, WAVE writes the default, also for a required one. |
| Secret input | None. WAVE refuses a recipe that gives one. |
| Output | A plain value, an expression or, for a String, a template. The default of a secret output is masked, and left out of a recipe that WAVE gives back. |

Only a person can [publish a Function](../08-functions/04-publish-and-versions.md), in WAVE.

::: design
**REQ-5.2.7.3**

**Functions.** A recipe defines local functions inline: a named unit with its own declared inputs, outputs, variables, and nested flow, usable as a step within the same test. A Function step has the same shape as a block step: it names a local function, or a Published Function from the shared library by name and version, and gives the Function's inputs as its settings, with the same setting forms, element types, captures, Secret outputs and label as any block step. A choice-list or true / false input the step leaves out is written with the Function's default when the recipe compiles, Required included. An input's default is always a plain value, and a secret input takes none: a recipe that gives a secret input a default is refused. An output declares its kind the way a variable does - a plain default, an expression or a template (REQ-3.1.2.8) - and a secret output's default is masked wherever a tool reads it back. A template builds text, so a variable or output that takes one is a string; any other type is refused. A Function step marks which outputs are Secret the way the Function Block window's Secret column does (SECUI-11): unless the step lists its own choice, the outputs the Function declares secret are marked, and a capture target the step declares for a marked output is declared secret. A block step marks its Secret outputs the same way, starting from the outputs its schema marks secret (SECUI-4). A marked output captured into a variable the recipe declares plain makes that variable secret, with a warning that names it, as a block Save does (SECUI-12). Publishing itself is not a recipe concern - promoting a local function to the library is performed by a person in the UI.
:::

## Files

::: basics
A setting can name a file of the Test, a file that the run makes, or a path where the Block runs.

::: details
| Form | Which file it is |
|---|---|
| `testdata://` | A file of the Test, which its Blocks can only read. An assistant places it with a tool, or you upload it in ['Test Data'](../11-results/04-test-data.md). |
| `artifact://` | One of the [artifacts](../11-results/03-artifacts.md), the files that the run writes. |
| A plain path, absolute or relative | A file where the Block runs. You can use `..` in every form. |

When a `testdata://` path names a file that the Test does not have, WAVE gives a warning that names the setting. The recipe is still valid, because you can add the file later. A new Test has no files yet, so WAVE warns about each such path.

Inside a [Remote Execution](../../blocks/04-remote/04-remote-execution.md), Shell Script, Shell Exec, Excel and SFTP run on the WAVE host, so both forms work for them. For a Block on the remote host, they work only in [a few settings](../11-results/04-test-data.md#use-a-file-in-a-block) of HTTP, Python, Netcat and SQL. Any other file setting there, such as the SQLite file, fails in the run. The checks of a recipe do not find this.

::: design
**REQ-5.2.7.3**

**Files.** A setting that takes a file accepts testdata:// (the test's own read-only files, placed with the test data tools or uploaded in the Test Data sheet), artifact:// (the run's outputs) or a plain path, absolute or relative, where the block runs, with `..` followed in every form. Inside a Remote Execution body a few file settings of a block that runs on the remote host are read on WAVE and sent with the request when they name either scheme: the Python Script File, the Netcat payload File, the SQL File and Load table Table, and the HTTP File body and multipart file parts. Every other file setting of a block that runs on the remote host, the SQLite File included, fails at run time on either scheme, and the recipe still validates, while a block that is not remotable (Shell Script, Shell Exec, Excel, SFTP) runs on WAVE there and keeps both schemes. Validation warns when a testdata:// literal names no file in the target test - a warning, never a blocker, because the files can be placed after the recipe; creation warns for every such literal, since the test does not exist yet. The warning names the setting and suggests placing the file or correcting the reference.
:::

## Checks and errors

::: basics
WAVE checks a recipe before it saves anything. Each error names the step, the setting and what is wrong. WAVE saves the Test only when it is valid.

::: details
WAVE checks a recipe in two stages, and saves only a valid Test:

1. It looks in the recipe for unknown Blocks, missing settings, wrong types, variables that nothing declares, and steps in a wrong form.
2. It builds the Test and checks it as a Save in the Workbench does.

Each error names the step, the setting and what is wrong, and proposes a fix when WAVE knows one. WAVE also refuses a flow that can never reach one of its Blocks.

For example, a bad part of a multipart HTTP request gives the error `INVALID_MULTIPART_PART` with the number of the part, counted from 0.

::: design
**REQ-5.2.7.5** Validation relay

Submissions pass two validation stages. Recipe-level validation checks the document against the format and the catalog: unknown block kinds, missing or mistyped settings, references to undeclared variables, malformed structure. Platform-level validation is the same save pipeline the UI runs, applied to the compiled result. Errors from both stages are reported in recipe coordinates - which step, which setting, what is wrong - with a proposed fix wherever the platform knows one and a plainly stated blocker where it does not. The authoring path over MCP is therefore a fully validated ingress: nothing persists in a state the UI's own save would refuse.
:::

## Where the Blocks go on the canvas

::: basics
WAVE connects and places all Blocks by itself. The flow runs from top to bottom, and branches stand side by side.

::: details
A recipe says nothing about places, sizes or connections. The same recipe always gives the same picture:

- **Main flow**: It runs straight down from Start.
- **Branches**: They stand side by side under their Block. The flow goes on below all of them.
- **Body of a loop or a Remote Execution, retry lane of a Wait Until**: The lane stands to the left. The next step is on the main line beside it, one row below the control.
- **An If with no Else, or a Switch with no default**: The path that has no steps goes on to the next step.

Blocks never overlap. WAVE makes each Block wide enough for its name, up to the limit for resizing on the canvas. A Note grows with its longest line until you resize it, and a long Note gets more room below it.

::: design
**REQ-5.2.7.4** Generated wiring and automatic layout

**Wiring generation.** The compiler derives all connectivity from the recipe's structure: sequential steps chain in order, construct children wire into their construct's sections and branches, and construct completions rejoin the parent flow. Multi-section constructs receive their section anchoring from the construct's own declared structure, so generated wiring is always anchored the way the canvas expects. A conditional whose sections do not cover every outcome - an if without an else, a switch without a default - still continues: the uncovered path is wired explicitly to the step that follows, exactly as a person would wire it, so no authored step is ever left unreachable. The compiler refuses to emit any graph containing a block that cannot be reached from the start of the flow - a wiring fault surfaces as a validation finding, never as a silently dead block.

**Deterministic layout.** The compiler places every block using a layout engine that follows the canvas's natural conventions: the main flow descends top to bottom on a steady vertical rhythm along the main line, x 0, which is the center of the Start node (CANVAS-248), so the link from Start to the first block is straight; branches fan out into side-by-side columns beneath their construct and rejoin below it, and loop and section bodies are grouped visibly within their construct's column. A construct with a single inner lane and a continuation exit - a loop or a remote execution with its body, a wait with its retry lane - hangs that lane to the left of the main line and places the step on its continuation exit one row below the construct, on the main line beside the lane, so that connection stays short; the steps after it run down the main line beside the lane, and whatever follows an enclosing construct starts below both the lane and those steps. When such a construct ends a branch of an if, the step after the if sits below the if on the main line, never beside the lane in that branch's column. A construct with several lanes keeps its continuation below all of its lanes. The engine sizes each block kind as the canvas draws it - wider function blocks, multi-section constructs whose width grows with their section count, the whole card's height with its status bar and description lines, and a Note by the rule under Block sizing - so blocks never overlap and connections remain readable. Rows sit 140 pixels apart, which leaves at least 32 pixels under the tallest card the canvas draws with its description collapsed (108 pixels); a taller card, such as a long Note, takes as many whole 140-pixel rows as its height plus 32 pixels needs. Layout is a pure function of the flow's structure: the same recipe always yields the same picture.

**Block sizing.** A block a recipe creates is sized to fit its name, bounded by the canvas resize limits and never narrower than the block's own handle row, so a step's name is legible on the canvas the moment it is generated rather than after a person widens it. A block placed by hand still starts at the canvas minimum width, because its name is not known when it is dropped. A Note has no generated width: only a person sets it. The layout sizes a Note by the width and height stored on it, and estimates each size the Note does not store from the size the canvas draws for its text: its longest line at 8 pixels a character plus 26 pixels of padding and border, at least 120 pixels wide with no upper limit, and 22.75 pixels for each line of its text plus 51 pixels of padding and status bar, at least 60 pixels tall, each rounded up to a whole pixel. A Note's text breaks only at its own line breaks until a person resizes it, because a Note left at its own size grows with its longest line. A long Note therefore never crowds the block after it: a fresh build gives the Note whole extra rows, and an amendment moves that block down under the rule for blocks that come too close, in [Change a Test with a recipe](#change-a-test-with-a-recipe).

**Geometry is generated, never authored.** Positions and sizes are the compiler's output, not part of the recipe: a recipe never carries them, and a readback of a compiled test does not emit them.

**Layout as a platform capability.** The layout engine belongs to the workflow domain, not to the MCP. It is defined over the canvas model itself, so any surface that holds a workflow can invoke it; the MCP compiler is one consumer.
:::

## Read a Test as a recipe

::: basics
WAVE can turn a Test back into a recipe, also a Test that you built by hand. An assistant uses this to change a Test.

::: details
The recipe shows each setting that a Block holds, in the form in which the Block stores it. A setting that the Block does not hold stays out, and so does a [secret value](#variables-and-secrets). A stored choice is always there, also when it is the default.

A step keeps its description, and a disabled step stays disabled. Controls lose nothing:

| Block | What the recipe keeps |
|---|---|
| If / Else, Switch | The labels, and every row, group and `and` or `or` of the conditions. |
| Variable Setter | The form of each row and each entry, the types of the items and the secret mark. |
| Assert | The captured output, and whether it has two lanes. |
| Break, Continue | The loop that it acts on. |
| For Loop | The step, in the mode `count`. |
| For Each | The collection type. |
| Note | The text, the color, and whether it stands in the flow or beside it. |
| Any time limit | Its expression, when it has one. |

**Connection profiles**: The recipe shows the current name of a profile, also after you or a restore renamed it. When the profile no longer exists, the recipe shows the name that the Block stored. The Block's window, the Variable Manager and the messages of a run do the same.

**Parts that do not fit**: Rarely, a Test that you built by hand has connections that a recipe cannot describe. WAVE names these parts. Change such a Test in the Workbench. WAVE also names a connected Block or Note when the flow never reaches it.

::: design
**REQ-5.2.7.6** Recipe round-trip

A test compiled from a recipe reads back as a recipe. The readback leaves out every secret-marked setting that holds a literal; a secret-marked setting written as an expression names a variable, not a value, so it reads back as written. Apart from those it lists the settings each block holds and only those, each in the mode it is stored in, never guessed from how the value looks: a setting left out stays left out, and every stored choice value is written, even one equal to the block's default today. A step keeps its description and its disabled mark. Control Blocks read back the same way, with nothing they hold dropped or approximated: a condition keeps its and / or joins, its groups, every row of every branch and each compare value in its mode; If/Else and Switch branches keep their labels; a Variable Setter keeps each row's mode, its per-entry modes and element types, and its secret mark; a time limit written as an expression stays an expression; an Assert keeps its captured output and its split mode, wired or not; a Break or Continue keeps the loop it targets; a For in count mode keeps its step; a For Each keeps its collection type; a Note keeps its text, its color and its place, so a Note the flow reaches reads back as a step at that place and a Note with no connection reads back in the notes beside the flow of its test or local function. A Note that has a connection but that the start never reaches is named as unreachable, like any other Block. A step bound to a profile reads back with the profile's current name, found through the profile's identity, so a renamed profile, or one a restore renamed, reads back under the name that validates; the name the block stored is used only when the profile no longer exists, and no stored Test is rewritten. The same lookup names a bound profile everywhere else it shows: the Block's Profiles binding, the Variable Manager's source line and suggestions, and the profile name and warning a run reports. Hand-built tests read back as recipes too; in the rare case a hand-built graph uses connectivity the structural format cannot express, the readback says so explicitly rather than silently approximating. The round-trip is what makes the amend loop work: fetch the test as a recipe, revise it, submit the revision. Because an amendment re-applies a whole recipe, a test whose graph the format cannot fully express is read back with its inexpressible parts named but is not amendable through the recipe loop; such a test is revised directly in the workbench, where its hand-built wiring stays intact.
:::

## Change a Test with a recipe

::: basics
The assistant reads the Test as a recipe, changes it and sends it back whole. The Blocks that you placed stay where they are, unless the change needs the room.

::: details
The assistant reads the Test as a recipe, changes it and sends all of it back. When someone saved the Test in the meantime, WAVE refuses the change, and the assistant must read the Test again.

WAVE looks for each Block of the recipe in the same section of the same control. It compares the kind, the name and the settings first. When the name or the settings changed, it goes by what is still the same, and at last by the kind and the order. When a step has a key of its own, that key counts instead.

WAVE still knows a Block when other Blocks come, go or move, or when a case of a Switch or a branch comes or goes.

A Block that WAVE knows, in the Test or in a Local Function, keeps these things:

- its place, unless the change needs the room or closes a gap that WAVE left
- a width that you set, and also the height of a Note
- your choices to reveal secrets, for the run output and for each credential field
- its description, open or closed

When you set no width, a new name gives the Block a new width. A Block that becomes another kind starts with the defaults.

After the change, the Test still reads from top to bottom:

- A new Block goes under the Block before it, in the same column. A new branch gets a column of its own.
- When there is no room, the Blocks below or beside it move and keep their order.
- When a Block goes away, the Blocks below it that WAVE placed move up. A gap that you left stays.
- Columns only move apart, as far as they must. The main line never moves to the side.
- When a Block that you placed, or a Note, is too close to another Block, the later one moves down.

The result is the same when you [watch the change](04-watch-it-build.md).

::: design
**REQ-5.2.7.4**

**Stability under amendment.** When a revision amends an existing test, layout is stability-preserving. A block untouched by the revision is recognized by what it is - its kind, its name and its settings, within the same section of the same construct - never by where it sits in the list, so adding, removing or moving other blocks never costs it its place; a step the recipe names with a key of its own is recognized by that key. Sections are matched the same way, by what they are - a switch case by its value, a parallel branch by its identity - never by their number, so a case or branch added or removed in the middle leaves the blocks of every other section recognized. Every block the amendment recognizes, untouched or with its name or settings revised, keeps its identity in the test and its canvas settings, and keeps its place unless the change needs the room or closes a gap WAVE left, so a fast and a watched change of the same recipe save the same test. After any change by an assistant, fast or watched, the test reads in flow order the way a fresh build does: each block under the block before it, each branch in its own column under its if or switch, the block after a lane one row below its parent beside the lane, nothing overlapping. A new block goes under the block before it, in that block's column; a new branch gets its own column. When there is no room, the blocks below or beside move to make room, keeping their order and how they sit relative to each other. Blocks the change does not need to move stay where they are, including blocks a person placed by hand; a person's own arrangement is kept, and the blocks after a new block in it move down only as far as needed. When a change removes a block, the blocks below it that WAVE placed move up to close the gap, so the test stays as tight as a fresh build; a gap a person left stays, and nothing slides sideways. Rows follow the fresh build's rules, top down in flow order: a block WAVE laid out one row step below the block before it keeps that step, and a block with room above it stays until the flow reaches it. Columns only move apart, never together, and only as far as needed: lanes move as whole lanes and keep their left-to-right order, a lane beside a continuation moves left so the main line stays straight, and the main line never moves sideways. If two blocks still come closer than 32 pixels from top to bottom and 40 pixels from side to side, which happens only when a block a person placed, or a Note, stands in the room the flow now needs, the later one in the flow moves down to one row step below the other - that block's height plus the 32 pixels, rounded up to whole 140-pixel rows - and the layout is worked out again; the 32 pixels are the space a row leaves under the tallest collapsed card, so a fresh layout never moves. A fast change ends with exactly the same layout as a watched change of the same recipe. A width a person set by resizing is kept, as a place a person gave a block is, while a block still at its generated width is re-sized when its name changes; a block that grew keeps its center, so its column stays straight. Every width stored on a Note is a person's, so an amendment keeps it whatever its value. Besides its identity, a width a person set and its place, kept unless the change needs the room or closes a gap WAVE left, a recognized block keeps the canvas settings a recipe cannot express: its secret reveal choices, for its run output and for each of its credential fields, and whether its description is expanded, so an open description takes its room in the layout. The blocks inside a local Function body are recognized the same way and keep all of this too, their place and width included, and a Note keeps the width and height a person gave it. Only a block that is still the same kind keeps these settings: one its key pairs with a stored block of another kind starts on the defaults. A Shared Function Block stores the name its library Function has when the recipe compiles, on creation and on every amendment, so the block names its library Function the way one dropped from the library does (REQ-3.1.1.5). The author's spatial memory of a test survives assisted edits.

A Block whose name or settings changed is recognized by what is still the same: its kind and settings first, then its kind and name, and at last its kind and its order in the section.

A recipe that was read back before the newest save of the Test is refused, so no newer work is lost.
:::
