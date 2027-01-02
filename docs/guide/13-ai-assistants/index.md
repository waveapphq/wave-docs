# AI assistants

::: basics
You can let an AI assistant build, run and check Tests in WAVE for you. The assistant connects to the MCP server, a part of WAVE. MCP, the Model Context Protocol, is a way for AI assistants to use other tools.

WAVE itself contains no AI. You choose the assistant.

::: details
WAVE has a built-in MCP server. MCP, the Model Context Protocol, is a way for AI assistants to use other tools. An assistant that can use MCP connects to an address that WAVE serves, and gets a set of tools to work in WAVE.

WAVE itself contains no AI. It gives the tools, and the assistant is your choice. For example:

- A coding assistant on your own computer.
- A local LLM at a site that is cut off from the internet.

::: design
WAVE embeds a Model Context Protocol (MCP) server that lets AI assistants act as test engineering clients. Any MCP-capable client - a coding agent on a developer workstation, or a locally hosted LLM stack inside an air-gapped deployment - connects to a WAVE-served endpoint and gains a curated set of tools for building tests, organizing them, running them, and diagnosing failures. WAVE itself contains no AI: it offers the socket and the tools, and the intelligence lives entirely in whatever client the deployment chooses. This preserves the platform's air-gapped posture while giving regulated environments with local LLMs the same assisted-authoring capability as connected ones.
:::

![A chat with an AI assistant on the left, and on the right the Test that the assistant built and ran in WAVE](https://waveapp.dev/media/mcp-clip-poster.webp)

## What an assistant does in WAVE

::: basics
An assistant can look up what WAVE holds, create and change Tests, start runs, and tell you why a run failed. You can watch it build a Test on your own canvas, and take over at any time.

::: details
The tools come in four groups. [What an assistant can do](01-what-an-assistant-can-do.md) tells what each group holds.

| Group | What the assistant does |
|---|---|
| Discover | Looks up Blocks, Functions, Tests, Suites, Regressions, environments, connection profiles, variables and past runs. |
| Author | Creates and changes Tests, Suites, Regressions, connection profiles, system variables and test data. |
| Run | Starts a Test, a Suite or a Regression, and follows its run. |
| Report | Gets a failure report or the full report of a run. |

The assistant writes a Test as a [recipe](02-recipes.md): a text that lists the steps in order, with branches and loops around their contents. WAVE makes a normal Test from it, with all connections and the layout. The assistant learns the format from WAVE, which serves a guide and worked examples.

Only one person or assistant at a time can change what is open in the Workbench. Everyone else sees the changes live and read-only, and can take over. So you can [watch an assistant build a Test](04-watch-it-build.md), Block by Block, and take control at any moment. [Work in the same Test](03-work-in-the-same-test.md) tells how you and an assistant take turns.

::: design
**Tool families.** The surface is small and deliberate, organized in four families. Discover exposes read-only catalogs and listings: the block catalog with each block's declared settings, the Functions library, tests, suites, regressions, environments, profiles, system and global variables, and past executions. Author creates and amends entities: tests through the recipe format, plus suites, regressions, profiles, and system and global variables. Run starts and monitors executions of tests, suites, and regressions. Report produces the structured failure report for an execution and retrieves generated run reports.

**The recipe.** Tests are authored through a purpose-built recipe format rather than the canvas-native document. A recipe describes a test the way an engineer would narrate it - steps in order, branches and loops nesting their contents - and WAVE compiles it into a genuine canvas test, generating all wiring and layout itself. The client LLM never manipulates canvas mechanics, which removes the entire class of malformed-graph and layout failures that free-form definition authoring produces. The MCP serves the recipe format guide and worked examples as reference material, so any client learns the format from WAVE itself.

**Session ownership.** The workbench follows a single-active-session ownership model: one holder mutates a session at a time, and every other viewer mirrors it live in a read-only state with a visible way to take over. The MCP participates as an ordinary holder, which is what enables watch-mode authoring: the user observes the assistant building a test block by block on their own canvas and can take control at any moment.
:::

## The same rules as for people

::: basics
An assistant has no special rights. WAVE checks its work and hides secrets, as it does for you. The page 'Executions' shows which runs it started.

::: details
An assistant works through the same checks and the same storage as the pages of WAVE:

- WAVE refuses a Test over MCP when it would refuse it in the UI, with the same errors.
- WAVE masks [secret values](01-what-an-assistant-can-do.md#read-a-secret) in its answers to the assistant, as it does on the screen.
- WAVE refuses a secret value that is locked with a key that this WAVE does not hold, and names the secret. The UI does the same.
- The version history records what the assistant changes, like the changes of anyone else.
- A run that the assistant starts is a normal tracked run on the page [Executions](../11-results/01-past-runs.md).

The 'Triggered By' column of 'Executions' shows such a run as `mcp:<client name>`. You can filter by this name, as you can for any user. It is always the [short name](#see-who-is-connected) of the assistant, with two changes:

- A space or another special character shows as `-`. Only the letters from A to Z, digits, dots, `_` and `-` stay as they are.
- The name ends after 40 characters.

Each connected assistant has a session of its own, so WAVE always knows which one did what. No assistant can work without one.

::: design
**The assistant is an ordinary client.** Every action taken through the MCP endpoint flows through the same services, the same validation pipeline, and the same persistence rules as the web UI. There is no privileged path: a definition the UI would reject is rejected over MCP with the same errors, executions started over MCP are ordinary tracked executions attributed to the assistant client and visible in the execution history, and secret masking policy applies to MCP responses exactly as it applies to UI surfaces. A team lead can always audit what the assistant did using the same records that cover human activity.

**REQ-5.2.7.2** Ordinary-client guarantee and attribution

Everything the assistant does is attributable. Executions it starts carry the assistant client as their initiator in the execution history, by its short name, never its title. Entities it creates and amends move through the standard services, so version history records its changes like any other client's. Attribution rests on identity: every connected client holds an identifying session, and the endpoint serves only protocol modes that establish one - a client attempting a sessionless mode is refused and, through the protocol's standard fallback, reconnects via the session-forming handshake, appearing among the connected clients like any other. There is no MCP-only side channel to storage: disabling the MCP section removes the entire surface. Secret values the assistant writes meet the same rule as every other save: a value locked with a key this WAVE does not hold is refused, naming the secret, exactly as a save from the web interface is (REQ-4.5.19).

In the 'Triggered By' column, each character of the short name other than a letter from A to Z, a digit, a dot, `_` or `-` shows as `-`. The name ends after 40 characters.
:::

## Turn on the MCP server

::: basics
The MCP server is off by default. Open 'Settings > MCP Server', turn on 'Enable MCP server' and click 'Save'. You do not need to restart WAVE.

::: details
To turn on the MCP server:

1. Open 'Settings > MCP Server'.
2. Turn on one of the two switches.
3. Click 'Save'.

Both switches are off by default. They differ in how long the MCP server stays on:

- **Enable MCP server**: Until you turn it off. A restart of WAVE does not change it.
- **Enable until restart**: Until the next start of WAVE.

Only one switch can be on. When you turn one on, the other one turns off. The switch that is saved as on shows a green 'Active' sign.

A setting on this page changes only when you click 'Save'. 'Cancel' takes back what you changed. Both buttons are disabled until you change something. A 'Save' starts or stops the MCP server without a restart of WAVE.

WAVE keeps these settings in its [config file](../14-settings/01-config-file-and-data-folder.md). Only 'Enable until restart' is not in the file.

When you turn the MCP server off, no assistant can reach WAVE through it.

::: design
**REQ-5.2.7.1** Embedded server configuration

The MCP server is configured from Settings > MCP Server and is off by default. The page offers two ways to enable it - persistently, surviving restarts, or until-restart, reverting to disabled when the server next starts - both defaulting to off. The two modes are mutually exclusive: turning one on turns the other off, so exactly one mode is ever responsible for the endpoint being up. Like every settings page, the page holds every change, the enablement modes included, until the admin saves it, with Cancel and Save disabled until something changed (REQ-4.7.16); saving an enablement change starts or stops the endpoint without restarting the WAVE server. The persistent settings live in the config file (REQ-4.7.17); the until-restart mode is held only by the running server.
:::

## Set the port and who can reach it

::: basics
By default, only an assistant on the WAVE host can connect. For one on another machine, set 'Bind scope' to 'Network'. Every machine that can reach WAVE can then contact the MCP server, so require a password.

::: details
The group 'Endpoint' sets where the MCP server listens:

- **Port**: The port that the MCP server listens on, from 1024 to 65535. The default is 8765.
- **Bind scope**: The machines that can connect. The default, 'Local only (127.0.0.1)', allows the WAVE host alone. 'Network' allows other machines too.

**Port check.** The page refuses a port outside the range, and a port that WAVE itself uses. You cannot save while the port is wrong.

**Port in use.** When the MCP server is on, or you turn it on, WAVE refuses a port that another program on the WAVE host uses. It says why, and the saved settings and the running MCP server stay as they were. When another program takes the port before WAVE starts, the MCP server stays off. The status at the top of the page then shows the error.

**Save while the MCP server runs.** A change of any field in 'Endpoint' restarts the MCP server and disconnects the assistants. This also holds for 'Require authentication', the username and the password. WAVE itself and the runs that go on are not affected. The window 'Save MCP server changes?' says so first. Click 'Save and restart' to go on.

**Change to 'Network'.** The same window warns you that any machine that can reach WAVE can contact the MCP server. It recommends that you require authentication. When the MCP server is off, the window shows only this warning, and its button is 'Save'.

In all other cases, WAVE saves without a question.

::: design
**REQ-5.2.7.1**

Endpoint configuration - the port the MCP endpoint listens on, the bind scope (local-only, reachable solely from the server's own machine, or network-exposed for deployments where the assistant client runs elsewhere), and authentication - is saved by the same Save. Saving an endpoint change while the endpoint runs restarts the MCP endpoint with the new configuration and disconnects connected assistants, and the page says so in a confirmation before proceeding - noting that the platform itself and running executions are unaffected, since only the MCP listener restarts; when the change widens the bind scope to the network, the same confirmation carries the exposure warning. A Save that only starts or stops the endpoint asks nothing. Cancel always discards the page's changes.

Endpoint configuration is validated where it is edited: the port field accepts only numbers in the valid service range and immediately rejects the ports WAVE itself serves on, blocking Save while invalid. A port that is in range but already occupied on the host is caught when the change is saved or the endpoint is enabled - the request is refused with the reason, and neither the stored configuration nor the running endpoint changes. A port that becomes occupied while the endpoint is down (for example, taken by another process before WAVE starts) surfaces as an error on the status readout instead.

The port is a number from 1024 to 65535, and the default is 8765.
:::

## Require a password

::: basics
Turn on 'Require authentication', and set a username and a password. With this off, any assistant that can reach the MCP server can work in WAVE.

::: details
'Require authentication' is optional. With it on, an assistant must send the 'Username' and the 'Password' with HTTP Basic authentication. WAVE refuses a 'Save' without both. With it off, any assistant that can reach the MCP server can act in WAVE.

WAVE stores the password sealed and never shows it again. The field shows a mask instead. To replace the password:

1. Click the masked field.
2. In the window 'Edit Protected Value?', click 'Delete & Edit'.
3. Type the new password and click 'Save'.

You can show and hide a new password while you type it. After 'Save' or 'Cancel', it is hidden again.

Under the field, four bars and a word show how strong the new password is: 'Very weak', 'Weak', 'Fair', 'Strong' or 'Very strong'. A password that contains the username counts as weaker. A very long password gets its score from its first characters only. The score never stops you from saving. WAVE neither stores nor logs the password that it scores.

Set the password only on this page. WAVE does not start with a password that someone wrote into the config file as plain text.

::: design
**REQ-5.2.7.1**

The endpoint optionally requires HTTP Basic authentication: a username and a password that is sealed at rest like every platform credential and never revealed: once set it is shown masked, and replacing it goes through the clear-and-edit confirm used for every protected value. A password written into the config file by hand in plain text is refused at startup: it is set on the page, which seals it. While a new password is being typed and not yet saved, it can be shown and hidden for verification; every new password starts hidden, also after a Save or a Cancel. The page shows how strong the typed password is: a score from 0 to 4 and its label, from very weak to very strong, worked out on the server by a standard password-strength estimator that also counts the username against the password. A password longer than the estimator's input limit is scored on its first characters up to that limit. The score informs and never blocks Save, and the password sent for it is neither stored nor logged. With authentication off, the MCP endpoint carries the same trust model as the rest of the server: any client that can reach it may act through it. The local-only default binding keeps that reach to the machine's operator, which matches the platform's single-operator deployment posture; widening the bind scope is a deliberate administrative act confirmed with the exposure warning, which recommends requiring authentication.

A Save with authentication on is refused while the username or the password is empty.
:::

## Connect an assistant

::: basics
Copy the address at the top of 'Settings > MCP Server'. In your assistant, add an MCP server with this address, and with the username and password if you set them. The [MCP page](https://waveapp.dev/mcp.html) has the commands for Claude Code.

The assistant learns from WAVE how to write a Test.

::: details
1. In 'Settings > MCP Server', copy an address from the status at the top of the page.
2. In your assistant, add an MCP server with this address.
3. If ['Require authentication'](#require-a-password) is on, give the assistant the username and the password too.

The [MCP page](https://waveapp.dev/mcp.html) of the WAVE website has the commands that connect Claude Code.

The assistant always calls WAVE. WAVE never calls an AI service, so this also works at a site that is cut off from the internet. There, use any local assistant that can work with MCP. The guide for writing recipes comes from WAVE itself, so the assistant needs no other docs.

::: design
**REQ-5.2.7.1**

The server has no outbound AI dependency; the MCP endpoint is a listener, not a caller. An air-gapped site pairs it with whatever local MCP-capable client the site operates, and the recipe format guide served by the MCP itself means no external documentation is required for a client to become productive.

The [MCP page](https://waveapp.dev/mcp.html) of the WAVE website has the commands that connect Claude Code.
:::

## See who is connected

::: basics
'Settings > MCP Server' shows if the MCP server runs, which assistants are connected and what they did last. Click 'Disconnect' to end a connection.

::: details
The status at the top of the page shows a green dot and 'Running', or a gray dot and 'Stopped'. While the MCP server runs, the status also shows:

- The addresses that assistants can use, one for each network interface that 'Bind scope' allows. You can copy each one. They are always numbers, because a name such as `localhost` may not work for every assistant.
- How many assistants are connected.
- The time of the last activity.

When the MCP server is turned off, the status says `The MCP endpoint is disabled.`

**Sessions** lists each connected assistant with its name, its IP address, the time it connected and the time it was last active. 'Disconnect' ends its session at once. With nobody connected, the list says `No connected clients.`

**Recent Activity** lists the latest tool calls of assistants, the newest first. Each line shows the time, the name of the assistant and the tool.

An assistant sends WAVE a short name when it connects, and can also send a title. WAVE shows the title when there is one, and the short name otherwise. You see this same name in the Workbench, in the banner and in the messages about taking over and handing back. Only the page 'Executions' always uses the short name.

::: design
**REQ-5.2.7.14** Status visibility

The System Config MCP section shows the endpoint's live status: whether it is running, the concrete addresses it is reachable on - one per network interface within the bind scope, each individually copyable - how many clients are connected, and a scrolling feed of recent assistant tool calls. Addresses are always numeric: a hostname or "localhost" may not resolve, or may resolve to an address family the endpoint does not listen on, for the client that needs to connect. An administrator answers "is it on, and is anything talking to it?" from the same place they enable it; deeper protocol inspection is the province of standard MCP developer tooling pointed at the endpoint, not of the product.

Connected clients are listed individually: each session shows the client's display name, its network address, and when it connected and was last active. A client identifies itself when it connects, with a short name and, optionally, a title meant for people. The display name is that title when the client sends one, and its short name otherwise. It is the one name a person reads for the assistant everywhere: in this list and the activity feed, on the workbench banner, and in the take-over and hand-back messages that name the holder. An administrator can terminate any session from the list, immediately disconnecting that client.
:::

::: design
## Design decisions

| ID | Decision |
|----|----------|
| MCP-1 | System Config gets a dedicated "MCP Server" section: a new Settings navigation entry labeled "MCP Server" with the robot-head (Bot) icon, placed between the Network group and WAVE Server, reached at Settings > MCP Server like every other settings tab. |
| MCP-2 | Section order is status-first: live status bar, then Enablement, then Endpoint, then Sessions, then Recent Activity. The status bar answers "is it on, and is anything talking to it?" at a glance: state dot + word (green Running / gray Stopped), the endpoint URLs, one per network interface within the bind scope, each with a copy affordance, connected-client count, and time of last activity. When the endpoint is off the bar shows the gray dot, "Stopped", and "The MCP endpoint is disabled." with no URL or client info. |
| MCP-3 | Enablement is two switch rows, "Enable MCP server" (persistent) and "Enable until restart"; both default off and are exclusive; a change is staged and applied by Save without restarting the WAVE server; an active mode carries a green "Active" cue, which follows the saved state. |
| MCP-4 | Enablement and endpoint configuration (Port, Bind scope, Require authentication, Username, Password) are staged behind Cancel and Save at the right end of the "MCP Server" heading line (SETTINGS-18). The Endpoint group has no footer bar and no note under it. Every row with a help line centers its control (NET-11). |
| MCP-5 | Save opens a confirmation when a running endpoint would restart: title "Save MCP server changes?", the restart sentence, confirm "Save and restart". No dialog when the endpoint is stopped or the Save only starts or stops it, unless MCP-6 applies. |
| MCP-6 | When the staged change widens Bind scope to Network, the amber exposure warning joins the same Save confirmation, never a second dialog: any machine that can reach the server can contact the endpoint; require authentication to control who may act through WAVE. On a stopped endpoint the dialog carries the warning alone and its confirm reads "Save". |
| MCP-7 | The endpoint supports optional HTTP Basic authentication: a Require-authentication switch plus username and password rows inside the Endpoint group sharing the staged Save flow. The password is sealed at rest like every WAVE credential. The saved password shows in the masked field every protected value uses; clicking it asks "Edit Protected Value?" and "Delete & Edit" empties it for a new one. A screen reader announces the masked field with its row's label first: "Password: Edit protected value". While a new password is typed, a strength score shows under the field - four segments filled by the score and colored red, amber or green, and one word under them (Very weak, Weak, Fair, Strong, Very strong). It carries no other text and never blocks Save. |
| MCP-8 | A Sessions section lists each connected assistant client as a row: client display name (green presence dot; the title the client sends in its handshake, else its name), client IP address, connected-at and last-active times, and a Disconnect action that force-closes that client's session. Empty state: "No connected clients." |
| MCP-9 | Recent Activity is a scrollable feed (newest first, fixed-height viewport) of assistant tool calls: time, client display name (MCP-8), tool. Executions started over MCP appear in the Executions list attributed as `mcp:<client name>`, the short name and never the title, in the Triggered-by column, filterable like any user. |
:::
