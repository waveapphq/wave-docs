# Plugin system

::: basics
A plugin does the work of one kind of Block, such as HTTP, SQL or Python. All plugins are built in the same way, so WAVE checks, runs and shows them in the same way.

::: details
A plugin does the work of one kind of Block, such as HTTP, SQL or Python. All plugins follow one contract, which says what each of them must have and do. The part of WAVE that runs a Test treats every plugin alike, however complex the work inside it is.

See [Plugin parameters](02-plugin-parameters.md) for the settings that a plugin declares, and [Write a plugin](03-write-a-plugin.md) to add one of your own.

::: design
The plugin system follows these core principles:

- **Abstract Base Class**: All plugins inherit from a common base class that defines the plugin interface
- **Metadata Declaration**: Each plugin declares its metadata including parameters, return types, and category
- **Asynchronous Execution**: Plugins execute asynchronously to support concurrent operations
- **Context Awareness**: Plugins receive execution context including variables, logger, and credentials
- **Validation**: Built-in parameter validation before execution
- **Lifecycle Management**: Support for initialization, execution, and cleanup phases

**REQ-3.4.2.1** Plugin creation interface

The plugin system provides an abstract foundation that standardizes how plugins are created, ensuring consistency across all plugin implementations while maintaining flexibility for diverse functionality.
:::

## What every plugin has

::: basics
A plugin tells WAVE which settings it takes and what it returns. In a run, WAVE checks the settings, runs the plugin and then cleans up.

::: details
Every plugin extends one shared base directly. The base holds what all plugins have in common:

| Part | What it does |
|---|---|
| Description of the plugin | Names its settings, the types that it returns and its category. |
| Check | Verifies the settings before the plugin starts its work. |
| Phases | Prepare the plugin, run it, then clean up after it. |
| Context | Gives the plugin the variables, the log and the credentials of the run. |

Plugins run asynchronously, so several operations can go on at the same time.

WAVE registers all plugins when it starts. A Test names each plugin by its ID and version, and WAVE finds the plugin with these two.

::: design
**REQ-3.4.2.1**

**Abstract Plugin Foundation**: The system defines an abstract base that establishes the contract all plugins must fulfill. This foundation enforces a consistent interface across all plugin types while allowing plugins to specialize their behavior. Plugin creators extend this foundation and provide concrete implementations of the required operations, ensuring that every plugin presents a uniform interface to the execution engine regardless of its internal complexity.

**Plugin Factory Pattern**: The system supports plugin instantiation through a factory mechanism that manages plugin lifecycle from creation through disposal. This factory handles plugin registration during system initialization, resolves plugin references by identifier and version during workflow composition, and manages plugin disposal after execution completing cleanup operations.

**Inheritance Hierarchy**: Plugins are organized in a shallow inheritance tree where the abstract base provides common functionality and concrete plugin implementations extend the base directly without deep hierarchies. This flat structure keeps plugin code simple and avoids the complexity of multi-level inheritance while still enabling shared behavior through the base.
:::

## Checks before the work starts

::: basics
WAVE checks the settings of a Block before the Block does any work. A wrong setting fails early, with a message that says what is wrong.

::: details
WAVE checks the settings of a plugin at three moments:

| When | What WAVE checks |
|---|---|
| You set up the Block | Required settings with no value, and values of the wrong type. You see these before you save. |
| WAVE loads a saved Test | The saved values still follow the rules of the settings. |
| Right before the plugin runs | The values that expressions gave, and what the plugin needs to run. |

WAVE checks the declared rules of each setting itself. A plugin can also have checks of its own. They can compare settings with each other, or look outside WAVE, such as whether a file exists or the network answers.

::: design
**REQ-3.4.2.3** Plugin validation logic

Plugins include built-in validation mechanisms that verify parameter correctness and execution preconditions before any work is performed, enabling fast failure and clear error messages.

**Multi-Stage Validation**: Validation occurs at multiple points in the plugin lifecycle providing progressive validation from composition through execution. Composition-time validation checks parameter schemas during workflow design, catching missing required parameters and type mismatches in the GUI before saving. Load-time validation ensures stored parameter values still satisfy schema constraints after workflows are loaded from storage. Pre-execution validation performs final checks immediately before plugin execution, validating computed parameter values and checking execution preconditions.

**Custom Validation Logic**: Beyond schema validation, plugins can implement custom validation logic for complex constraints that can't be expressed declaratively. Custom validators receive all parameter values and can check cross-parameter relationships, validate parameter combinations for consistency, verify external preconditions (e.g., file existence, network connectivity), and return detailed error messages explaining validation failures. Custom validation integrates seamlessly with schema validation providing a comprehensive validation pipeline.
:::

## Rules and defaults

::: basics
Each setting has a type, and some settings are required. When you leave a setting empty, the run uses its default.

::: details
WAVE reads the rules from the settings that the plugin declares:

- **Type**: The value has the declared type. WAVE converts a value when the conversion is safe, and refuses it when the conversion would lose information. A setting that accepts a value of any type is not checked.
- **Required**: Each required setting has a value.
- **Rules**: The value follows the declared pattern, range or list of allowed values.

Save stores only what you set. When a run starts, WAVE fills each setting that has no value, or a blank expression, with its default at that moment.

| Case | What happens |
|---|---|
| A Block of a Shared Function | The default comes from the version of the Function that the Block uses. |
| A required input of a Function | WAVE never fills it from its default. |
| A setting holds null | It is not a missing value. The Block fails and names the setting, unless the setting is a data field that accepts null. |
| A stored setting that the Block does not have | Save refuses it, and a run ignores it. |

[Null](../../guide/06-variables/09-null.md) tells more about null in settings.

::: design
**REQ-3.4.2.3**

**Schema-Driven Validation**: The system automatically validates parameters against declared schemas without custom validation code. Type checking ensures parameter values match declared types, converting when safe and rejecting when conversion would lose information. A field that declares it accepts a value of any type is not checked, so an expression result of any type reaches it (see REQ-3.4.2.2). Required parameter checking ensures all non-optional parameters have values. Default value application happens at run time, the same way for every Block: Save stores only what the user set, and the run fills every setting given nothing, or holding a blank expression, with its default as it stands when the run starts (for a Shared Function Block, the pinned version's default; a Required Function input is never filled from its default). A stored setting the Block does not declare is refused at Save and ignored by the run. A setting given null is not missing: it fails and names the setting, unless it is a data field that accepts null (see REQ-3.1.3.21). Constraint checking evaluates validation rules (patterns, ranges, enumerations) against parameter values.
:::

## Error messages of a check

::: basics
The message names the setting, says why its value is wrong and, when possible, how to correct it.

::: details
When a check fails, the message tells you:

- which settings failed
- why, such as a wrong type or a broken rule
- what to do about it, when WAVE can tell

In a run, WAVE checks the lists of allowed values after it works out expressions and templates. When a value is not in its list, the message shows every allowed value and the value that the setting got. A value of more than 50 characters does not show in full.

The message is the same for a value that you typed, one from an expression and one from an import. All plugins and controls use the same check, and so do the inputs of a Function.

::: design
**REQ-3.4.2.3**

**Validation Error Reporting**: When validation fails, the system produces structured error messages identifying which parameters failed validation, explaining why validation failed (constraint violated, type mismatch, etc.), suggesting corrective actions when possible, and indicating the validation stage (composition, load, execution). These detailed error messages help users quickly identify and fix configuration issues without trial-and-error debugging.

**Unified Enumeration Validation**: Enumeration constraints declared in a parameter's schema are enforced at runtime by a single shared validator that all plugins and controls call into. The validator reads the allowed values from the schema rather than from a duplicated literal at the call site, ensuring the schema remains the single source of truth. Validation runs after expression evaluation and template substitution, so values produced by expression-mode parameters or computed expressions go through the same gate as literal values. When the actual value falls outside the allowed set, the validator emits a structured error message that lists every allowed value and the actual offending value. To keep the message bounded for runtime values that may be arbitrarily long (for example, when an expression resolves to a large string), the actual value is presented in a length-bounded form: at most fifty characters, with the trailing portion replaced by an ellipsis when the original is longer. Non-string values are stringified before measurement and presentation. The shared run path applies it once to every Block's fields, Function Block inputs included. This unified approach guarantees that every plugin and control surfaces enumeration violations identically regardless of whether the violating value came from direct authoring, expression evaluation, or imported data.
:::

## Versions

::: basics
Each plugin has a version number, such as 1.0.0. A Test keeps the version that it uses until you change it.

::: details
A version has three numbers: `MAJOR.MINOR.PATCH`. The number that goes up says what changed:

| Number | What changed |
|---|---|
| Major | A setting was removed or got another type, or a new required setting came. Tests that use the plugin can break. |
| Minor | The plugin can do more, such as with a new optional setting. What it did before stays the same. |
| Patch | A bug was fixed or something inside got better. The plugin behaves the same. |

Each version has a release date and a changelog, which tells what changed since the version before.

WAVE can hold several versions of a plugin at the same time. When a new major version arrives, the earlier ones stay. Your Tests go on with the version that they name, so you can try the new one first and change each Test when you are ready.

A version can be marked as deprecated. Its changelog then shows the mark 'Deprecated', with a message that says why and which version to use instead.

::: design
**REQ-3.4.2.4** Plugin versioning

Plugins follow semantic versioning enabling version evolution.

**Semantic Version Enforcement**: All plugins must declare semantic versions (MAJOR.MINOR.PATCH) at creation and increment versions appropriately when changes are made. Interface changes (parameter additions, removals, type changes) require MAJOR version increment signaling breaking changes. Behavior additions (new optional parameters, new capabilities maintaining existing behavior) require MINOR version increment. Bug fixes and internal improvements without behavior changes require PATCH version increment. This disciplined versioning enables consumers to understand compatibility implications from version numbers alone.

**Version Metadata**: Each plugin version includes metadata documenting the version's characteristics. Version release date tracks when the version was created. Changelog entries describe what changed compared to previous versions. Compatibility notes document minimum required system version, deprecated features in this version, and migration guidance for breaking changes. This metadata helps users understand version progression and plan upgrades.

**Multiple Version Coexistence**: The system supports loading multiple versions of the same plugin simultaneously. Workflows reference specific plugin versions. This coexistence enables gradual migration where old workflows continue using stable plugin versions while new workflows adopt newer versions.

**Deprecation Workflow**: Plugins can mark versions as deprecated. Deprecated versions include deprecation notices explaining why deprecation occurred and recommended replacement versions.

**Version Independence**: When a developer adds a new major version of a plugin, the previous versions remain available in the system. Tests and blocks continue using their pinned plugin versions without requiring immediate updates. Test designers can evaluate new plugin versions independently and update their workflows when appropriate, enabling gradual adoption without forcing synchronized updates across the test library.
:::

## Help and documentation

::: basics
Each plugin has its own help. You see a short text for each setting, and you can open the full documentation from the Block's window.

::: details
Each plugin has help in two places:

- **At each setting**: A short description says what the setting is for. For a complex setting, notes say how it works with other settings and how to choose a value.
- **In the full documentation**: You open it from the [window of the Block](../../guide/05-workbench/05-block-window.md).

The full documentation has these parts:

| Part | What it tells |
|---|---|
| Use Cases | What you can use the plugin for. |
| Behavior | How the plugin works, what else it can change, and when it fails. |
| Parameters | Each setting, with a description. |
| Outputs | The data that the plugin returns, and its structure. |

::: design
**REQ-3.4.2.5** Plugin documentation

Each plugin includes comprehensive documentation enabling users to understand plugin capabilities, parameters, behavior, and usage patterns through the GUI's context-sensitive help system and full documentation viewer.

**Structured Documentation Components**: Plugin documentation consists of multiple components addressing different information needs. Overview section describes what the plugin does and primary use cases. Parameter documentation details each input parameter with descriptions, types, constraints, and examples. Return value documentation explains what data the plugin produces and its structure. Behavior documentation describes how the plugin operates, side effects it may cause, and error conditions. This structured approach ensures documentation is comprehensive and accessible through the GUI.

**Context-Sensitive Inline Help**: Parameter schemas include inline documentation that appears contextually in the GUI during plugin configuration. Each parameter has a description field explaining its purpose in human-readable terms, answering "what is this parameter for" rather than just repeating the parameter name. When a user focuses on a parameter field while configuring a plugin in a block, the GUI displays the parameter's description, validation constraints, and allowed values as contextual help (tooltip, info panel, or inline text). For complex parameters, additional notes explain relationships with other parameters and provide guidance on value selection. This context-limited help keeps users focused on the immediate task without overwhelming them with full documentation.

**Full Documentation Viewer**: While configuring a plugin, users can open a dedicated documentation window displaying the plugin's complete documentation. This full view includes the plugin overview, all parameter details, return value specification, and behavior description. The documentation window remains accessible while configuring parameters, allowing users to reference detailed behavior descriptions as they work.
:::

## Icons

::: basics
Each plugin has an icon. It is the same in the Tools Palette, on the canvas and in lists, so you find a Block fast.

::: details
The icon of a plugin is the same wherever the plugin shows: in the Tools Palette, on the canvas and in lists. The palette groups the plugins by category.

Each plugin names one icon from the Lucide icon set. No plugin has a picture of its own. The icons follow the category of the plugin:

| Category | What the icons show |
|---|---|
| Network | Connections |
| Database | Data |
| System | A terminal or a file |
| Kubernetes | A connection for the connect Block, and a different icon for each action |
| Data | A file format |

Plugins of the categories Remote and Helm have icons from the same set. When WAVE does not know the name of an icon, or the name is empty, it shows a neutral icon.

The plugins that come with WAVE are part of the web app, so the palette shows them at once, without a request to the server.

::: design
**REQ-3.4.4.1** Plugin icon name field

Each plugin declares a visual representation through an icon name, enabling consistent rendering across all user interfaces including the workflow canvas, palette panel, and library browsers.

**Icon Declaration**: Plugins include an icon identifier in their definitions that references a visual representation from the system's icon library. This identifier is a string name that maps to a specific icon in the predefined icon set. The icon appears wherever the plugin is displayed, creating visual consistency and rapid recognition across different contexts.

**Built-in Plugin Definitions**: Built-in plugins follow the same architectural pattern as controls, with definitions hardcoded in the frontend. Each built-in plugin definition includes its identifier, display name, category, icon name, and color class. This approach ensures immediate availability without API calls and maintains consistency with the control system architecture.

**Palette Integration**: The workflow canvas palette renders plugins using their declared icons. Users see plugins organized by category with consistent visual treatment, where each plugin's icon provides immediate recognition of its functionality. Network plugins display connectivity-related imagery, database plugins show data-centric icons, and system plugins use terminal or file-related visuals.

**Canvas Rendering**: When plugins are dropped onto the workflow canvas, the icon appears prominently within the node representation. This visual anchor helps users quickly identify plugin types within complex workflows, particularly when reviewing execution history or debugging test failures.

**REQ-3.4.4.2** Icon names from predefined set

Plugin icons must reference names from a controlled vocabulary that maps to the system's icon library, ensuring consistent availability and rendering across all platforms.

**Lucide Icon Library**: The system standardizes on Lucide React icons as the icon source, providing a comprehensive set of consistently styled icons suitable for technical and workflow visualization. Plugin definitions select icon names from this predefined set rather than providing custom imagery, ensuring visual consistency across all plugins.

**Centralized Icon Registry**: All icon names are registered in a centralized registry that maps string names to icon components. This registry serves both controls and plugins, providing a single source of truth for icon availability. The registry includes icons for all built-in plugin categories: network, remote, database, system, kubernetes, helm, and data.

**Category-Specific Icons**: Icons align with plugin categories to create intuitive visual groupings. Network plugins use icons like Globe, Radio, and Cable. Database plugins use icons like Database, Users, and Search. System plugins use icons like FileTerminal, Terminal and FileCode. Kubernetes plugins pair a connection icon with one distinct icon per verb, such as Cable for the connection and PackageSearch, Gauge, Terminal and ArrowRightLeft for verbs. Data plugins use file format icons. This categorical consistency aids user navigation and recognition.

**Fallback Handling**: When a plugin references an unknown or empty icon name, the system renders a neutral fallback icon rather than failing. This graceful degradation ensures configuration errors do not disrupt the user interface while still surfacing an indication that icon configuration may need attention.
:::

## Plugins and the proxy

::: basics
In Settings, you can send the web requests of WAVE through a proxy. Each plugin says if it uses this proxy, and a page in Settings shows the list.

::: details
Each plugin declares how it relates to the setting in 'Settings > Network > Proxy':

| Declaration | What it means | Blocks |
|---|---|---|
| Uses the proxy | WAVE makes the web requests. They go through the proxy or directly, as the setting says for each address. | HTTP, OpenSearch, all Kubernetes Blocks and all Helm Blocks |
| Does not use the proxy | The Block can cause web requests, but WAVE does not control them. They follow the settings of the WAVE host. | Shell Script, Shell Exec and Python |
| Not applicable | The Block makes no web requests. | All others, such as SSH, SFTP, SQL, Netcat, Ping and the file and data Blocks |

A plugin that declares nothing is not applicable.

A script gets the environment of the WAVE host without changes, with its proxy variables. A plugin that uses the proxy never reads those variables. It asks the Proxy setting about each address, so every such plugin treats an address in the same way.

The Proxy setting covers only requests from the WAVE host. A Block that runs on a remote host, inside a Remote Execution, does not follow it.

The declaration shows in two places:

- **In 'Settings'**: The page 'Settings > Network > Proxy > Blocks' has a section for each of the three declarations. Remote Execution is not on this page.
- **In the list of Blocks for AI assistants**: Each Block has its declaration there. Remote Execution reads as not applicable.

[Proxy](../../guide/14-settings/04-proxy.md) tells how to set the proxy up, and which requests go through it.

::: design
**REQ-3.4.2.10** Plugin proxy declaration

Every plugin declares how it relates to the Proxy setting in Settings > Network > Proxy (REQ-4.7.14), so an admin can see, block by block, what turning the proxy on changes and what it leaves alone.

**Three Values**: A plugin declares one of three things. It uses the proxy: the web requests it makes from the WAVE host follow the Proxy setting, through the proxy or directly as the setting's route decision says. It does not use the proxy: it can cause web requests, but they are outside WAVE's control and follow the WAVE host's own settings whatever the Proxy setting says. Or the setting is not applicable: the plugin makes no web requests, so there is nothing for a proxy to carry.

**Default**: A plugin that states nothing is not applicable. The default is held once, in the abstract foundation every plugin extends (REQ-3.4.2.1), so only a plugin that makes or causes web requests states a value and no plugin repeats the default.

**Which Plugins Declare What**: The plugins whose web requests WAVE makes itself use the proxy: the HTTP block, the OpenSearch block, every Kubernetes block and every Helm block. The script blocks, Shell Script, Shell Exec and Python, do not use it: the commands a script runs inherit the WAVE host's environment unchanged, proxy variables included, so their traffic goes where that environment sends it (SHRUN-2). Every other plugin is not applicable: the plugins whose connections are not web requests, such as SSH, SFTP, SQL, Netcat and Ping, and the plugins that open no connection at all, such as the file and data plugins.

**One Route Decision**: A plugin that uses the proxy asks the Proxy setting's one route decision for each address it is about to reach, and connects through the proxy or directly as the decision says. It never reads the WAVE host's proxy variables itself, so every such plugin treats the same address the same way and none can differ from the rule Settings shows. On a remote host inside a Remote Execution body the declaration changes nothing: the Proxy setting covers requests made from the WAVE host only.

**Where the Declaration Shows**: The Proxy Blocks page under Settings > Network > Proxy sorts every plugin's block into three sections, "Blocks that use this proxy", "Blocks that do not use this proxy" and "Not applicable". The sections are built from these declarations and from nothing else, so no second list exists that could fall out of step with the plugins. The block catalog served to assistants carries the same value on every block, so an assistant that reads a block's entry learns its relation to the proxy from the same source. Remote Execution, a container, is not on the page; in the catalog it reads as not applicable.
:::
