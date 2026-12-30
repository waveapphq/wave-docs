# What an assistant can do

::: basics
A connected AI assistant gets a set of tools. With them it reads what is in WAVE, creates and changes Tests, runs them, and explains a run that failed.

::: details
An assistant works in WAVE through tools. Each tool tells the assistant what it is for and what input it takes. WAVE also gives the assistant a guide to the [recipe](02-recipes.md) format, with worked examples.

When an assistant sends an input that a tool does not know, the tool refuses the call and names that input. So a wrong or misspelled input never passes unseen.

To turn the tools on and connect an assistant, see [AI assistants](index.md).

::: design
The MCP exposes a small, deliberate tool surface in four families. Tools are self-describing: each declares its purpose and inputs to the client, and the recipe format guide with worked examples is served alongside them as reference material. A tool refuses an input it does not declare and names it, the way the recipe format refuses a key it does not define, so a misspelled or misplaced input is never silently ignored.
:::

## Look things up

::: basics
An assistant can see your Tests, Suites, Regressions, Functions and past runs. It can also see which Blocks exist and which variables it can use. Looking changes nothing.

::: details
The Discover tools only read:

| What | What the assistant sees |
|---|---|
| Blocks | Every Block, with its settings and its outputs. |
| Functions | A card for each Function in the library, with its name, description, tags, inputs and outputs. When the card is not enough, the assistant can open the full Function and see what it depends on. |
| Tests, Suites and Regressions | The lists, with the variables of each one. A Suite and a Regression come with the status of their last run. |
| Environments and connection profiles | The lists, with secret values masked. |
| System variables | The variables, with secret values masked. |
| [Test data](../11-results/04-test-data.md) | The files of a Test, the same ones that its 'Test Data' window shows. The assistant can then use the real path of a file. |
| Past runs | The runs and how they ended. |

The assistant can search Functions, Tests, Suites and Regressions by name and description.

A Test can use a value that a Suite, a Regression, or the system variables hold. The assistant sees the variables at all these places, so it knows what a new Test can use.

::: design
**REQ-5.2.7.8** Discover tools

Read-only visibility into everything an authoring or diagnosing assistant needs: the block catalog with each block's declared settings and outputs; the Functions library as contract cards (name, description, tags, typed inputs and outputs), searchable by name and description, with a deep-inspect lookup that returns a Function's full definition and dependencies for the cases where the card is not enough to decide; tests, suites, and regressions with their variables, each listing searchable by name and description, and each suite and regression with the status of its last run; environments and profiles; system and global variables; a test's own test data files, listed as the same entries the Test Data sheet shows so an assistant references real paths rather than guessed ones; and past executions with their outcomes. Variable visibility across the suite, regression, system, and global scopes exists because correct authoring depends on it: a recipe that relies on an inherited value must be able to see what is declared above it.
:::

## Create and change

::: basics
An assistant can create and change Tests, Suites, Regressions, connection profiles and variables. It can also add files to the test data of a Test. A change to a Suite, a Regression or the system variables removes only what the assistant asks to remove.

::: details
These are the Author tools. WAVE checks each change with the same rules as a change in the UI.

| What | What the assistant can do |
|---|---|
| Tests | Check a [recipe](02-recipes.md) without saving anything. Create a Test from a recipe, or change a Test with a new version of its recipe. Read any Test as a recipe. |
| Suites and Regressions | Create and change them, and add or remove their Tests and Suites. The assistant names each one by its ID, or by its name when no other one has that name. |
| Connection profiles | Create and change them. |
| System variables | Create, change and remove them. |
| Test data | Write a file, create a folder, and rename or delete either one. |

**Fast or live.** The assistant can create or change a Test in one step, or do the same work live in the Workbench. The result is the same Test. If someone takes the session from the assistant before the live work is done, WAVE saves nothing and tells the assistant so. See [Watch an assistant build](04-watch-it-build.md).

**Changes to Suites, Regressions and variables.** What the assistant leaves out of such a change stays as it is. WAVE removes a variable, or takes a Test or a Suite out, only when the assistant asks for that. WAVE also checks that each Test or Suite in the change exists before it accepts the change.

**Test data.** A file can be text or any other kind of data. The same rules hold as in the 'Test Data' window: the messages are the same, and WAVE refuses a change while the Test runs. The assistant creates the Test first, and then writes the files that its `testdata://` paths name.

Only a person can publish a Function to the library, and does so in the UI.

::: design
**REQ-5.2.7.9** Author tools

Creation and amendment of entities, always through the same validated services the UI uses. Tests are authored exclusively through recipes: a dry-run validation tool checks a recipe without persisting anything, a creation tool compiles and saves a new test, its watched counterpart takes the same input and builds the same test through the live session (REQ-5.2.7.17), an amendment tool applies a revised recipe to an existing test, its watched counterpart takes the same input and makes the same change through the live session (REQ-5.2.7.18), each watched counterpart answering as its fast tool does and also saying when the session was taken from it before it finished, in which case nothing is saved, and a readback tool returns any test as a recipe. Suites and regressions are created and updated as organizational entities, including attaching and removing tests and suites, each member named by its id or its unique name. Updates are additive: an entity or membership omitted from an update is left untouched rather than removed, removal is always an explicit act, and a referenced test or suite is confirmed to exist before the change is accepted, so an assisted edit never silently drops a variable, a member, or points at something that is not there. Profiles and system and global variables are authored with the secret-handling modes described in [Give a secret](#give-a-secret). A test's files are authored through the surface too: one tool writes a file (text or base64-encoded bytes) into the test's test data, one creates a folder, one renames an entry and one deletes it. They go through the same service as the Test Data sheet, answer with the same messages and are refused while the test is running (TDATA-12). Placing a file this way is how an assistant makes a testdata:// reference resolve after creating the test, since the files come after the recipe. Function publishing is not part of the surface: promoting work to the shared library is a human act performed in the UI.
:::

## Start and follow a run

::: basics
An assistant can start a Test, a Suite or a Regression, and see how the run goes and how it ends. You find these runs on the page 'Executions'.

::: details
With the Run tools, the assistant picks what to run and the [environment](../09-run-and-debug/02-environments.md) to run it in. It can also give a variable another value for this one run. That value can be null.

In these two cases, among others, WAVE refuses the start and nothing runs:

- The run is of one Test, and the assistant gives a value to a variable that this Test does not declare.
- [Another run](../09-run-and-debug/04-watch-a-run.md#one-run-at-a-time) goes on.

The assistant can check how far a run is, and how it ended. The run is a normal tracked run. The page 'Executions' shows it under the name of the assistant.

::: design
**REQ-5.2.7.10** Run tools

Starting an execution of a test, suite, or regression against a chosen environment, with optional profile selection and variable overrides, and checking the progress and outcome of a running or completed execution. Executions started here are ordinary tracked executions: they appear in the execution history attributed to the assistant client, indistinguishable in structure from human-triggered runs. An override gives a declared variable its value for that run only, null included; a name the test does not declare is refused and nothing starts.

A start is refused too while another run is in progress.
:::

## Explain a failed run

::: basics
Ask the assistant why a run failed. It gets a report with the Blocks that failed, their errors and the log lines around them.

::: details
With the Report tools, the assistant gets the failure report of a run that ended. It holds:

- The result of the whole run.
- Each Test that failed, with the Blocks that failed and their error messages.
- The log lines around the failure, with the level WARN and above.
- The secrets that have no value yet, so that a person must fill them in. [Give a secret](#give-a-secret) tells how a secret gets there.

The assistant can also get the full [report](../11-results/02-reports.md) that WAVE makes of a run. It gets the report as data to work with, or as a finished document to give to a person.

A secret value in a log line is masked in these reports, as it is in the saved log.

::: design
**REQ-5.2.7.11** Report tools

A structured failure report for an execution: the overall outcome; each failed test with the failing blocks, their error messages, and the surrounding warning-and-above log excerpt; and the pending manual action items: secrets authoring declared without a value, and secrets an import or a restore stored as null because WAVE could not open them or they arrived as a masked placeholder. The family also retrieves the platform's generated run reports - structured data for the assistant's own reasoning, or the rendered document for handing to a person. Log content in reports is masked exactly as it is masked at rest.
:::

## Give a secret

::: basics
A secret that you give to the assistant is in your chat with it. To keep it out of the chat, let the assistant leave it empty, and fill it in yourself. For a variable of a Test, WAVE can also read it from a file on the WAVE host.

::: details
For secrets, an assistant follows the same rules as everyone else. It can meet a secret in these places:

- A secret variable of a Test, a Suite or a Regression, or a secret system variable.
- A credential field of a connection profile.
- A secret setting of a Block.

There are three ways to give a secret:

| Way | What happens | Use it when |
|---|---|---|
| Give the value | The assistant sends the value, so it is in the conversation. WAVE stores it sealed, like every other secret. | The conversation may hold the secret. |
| Name a file | WAVE reads the value from a file on the WAVE host when it creates or changes the Test. The value never shows in the conversation. | The conversation must not hold the secret, and it is a secret variable in the recipe of a Test. This is the recommended way then. |
| Leave it empty | WAVE creates the secret with no value. The answer to the assistant lists what a person must fill in before a Test that uses it can run. | You want to type the value yourself. |

**The folder for the files.** WAVE reads such a file only from one folder on the WAVE host. Whoever installs WAVE sets this folder in the [config file](../14-settings/01-config-file-and-data-folder.md#what-the-config-file-holds). When no folder is set, or when the file is not in it, WAVE refuses the recipe and says why.

Two more cases leave a secret with no value, and WAVE lists it in the same way:

- An import or a restore brought a secret that WAVE could not open.
- An import or a restore brought only the mask, not the value.

A secret that a Block fills during the run is not on this list.

**The mask is not a value.** When the assistant sends the mask `********` as a secret in a recipe, the secret keeps the value that the Test has stored. If the Test has no stored value, WAVE refuses the recipe before it saves or shows anything. The refusal names the secret, so the assistant can give its value again. This holds for a check of a recipe, a fast change and a live change.

::: design
Secret handling over MCP follows one principle: the assistant obeys the same masking policy as every other client, with the user in control of anything that crosses it.

**REQ-5.2.7.12** Secret write modes

Wherever authoring involves a secret - a secret variable in a test, suite, regression, or the system and global scopes, a credential field in a profile, a secret-valued block setting - the client chooses one of three modes per secret. Provided value: the value is passed in directly and sealed at rest like any other secret write. Server-side file reference: the value is read by the server from a named file at authoring time, so it never appears in the client conversation at all; this is the recommended mode wherever the conversation transcript is itself a concern. Declared empty: the secret is created without a value, and the authoring result ends with explicit manual action items enumerating what must be filled in before the affected definitions can run. A declared-empty secret that a block's output fills at run time is not owed and gets no action item. A secret that an import or restore could not open, or that arrived as a masked placeholder, is stored as null and owed the same way. In a recipe the mask is no value: a secret a recipe gives as the mask - a secret variable, a block's credential field or a secret Variable Setter row alike - keeps the value the test has stored, never sets it, the same in a fast change, a watched change and a check of the recipe against that test; with none stored the recipe is refused before anything is saved or streamed, naming the secret so its value is given again.

WAVE reads a named file only from the folder that the config file sets for it. With no folder set, or with no such file in it, the recipe is refused.
:::

## Read a secret

::: basics
An assistant sees a mask in place of each secret, as you do on the screen. It can get a real value only while a switch in Settings shows secrets. The lists that it reads then show real values too. To ask WAVE for one secret, it needs your yes in the chat.

::: details
WAVE masks secret values in its answers to an assistant, as it does on the screen: in lists, variables of a run, logs and reports. A recipe that the assistant reads back [leaves them out](02-recipes.md#variables-and-secrets).

The switches in Settings that [show secrets](../07-secrets/01-masking-and-reveal.md#show-secrets-in-all-of-wave) hold for an assistant too:

- **The switch is off**, as it is by default: The assistant cannot get the value. It tells you so, and shows the mask.
- **The switch is on**: The assistant can ask WAVE for the value of one secret. It must warn you first, and you must agree in the conversation, each time.

Each kind of secret has its own switch:

| Secret | The switch that lets the assistant ask for it |
|---|---|
| System variable, or variable of a Suite or a Regression | 'Reveal global, regression, and suite variables' |
| Variable of a Test, or secret of a Function in the library | 'Reveal test variables' |
| Secret of a connection profile | 'Unmask plugin credential input fields' |

The assistant cannot ask for a secret setting of a Block.

While a switch is on, the lists that the assistant reads from that part of WAVE show the real values, as your screen does. WAVE does not ask you first. An assistant can never see more than the settings allow.

**Connection profiles** have two switches. Their lists show the real values while 'Reveal global, regression, and suite variables' is on. So the assistant can see a secret of a profile in a list, and WAVE can still refuse when it asks for that secret.

::: design
**REQ-5.2.7.13** Secret read policy

MCP responses mask secret values everywhere - discovery listings, execution variables, logs, reports - exactly as the equivalent UI surfaces mask them - and leave them out of recipes read back. When the deployment's system settings permit secret reveal, the assistant may retrieve a value, but only after warning the user and receiving explicit consent in the conversation for that retrieval. When masking policy does not permit reveal, the assistant states plainly that the value cannot be retrieved and presents the masked form. The MCP never widens reveal policy; it can only be as permissive as the system settings already are.

The switch that permits the request for one secret depends on its kind: 'Reveal global, regression, and suite variables' for system, Suite and Regression variables, 'Reveal test variables' for variables of a Test and secrets of a library Function, and 'Unmask plugin credential input fields' for connection profiles. A secret setting of a Block cannot be asked for.

While a reveal switch is on, the lists that an assistant reads from that part of WAVE hold the real values, with no consent asked.

The lists of connection profiles show their secrets while 'Reveal global, regression, and suite variables' is on.
:::
