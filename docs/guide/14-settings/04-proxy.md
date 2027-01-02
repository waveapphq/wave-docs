# Proxy

::: basics
In some networks, a request to a web address must go through a proxy, a server in between. In 'Settings > Network > Proxy', you tell WAVE which proxy to use, and for which addresses.

The proxy is off until you turn it on. Until then, WAVE's requests ignore a proxy set on the machine that WAVE runs on.

::: details
'Settings > Network > Proxy' sets one proxy for the web requests, over HTTP and HTTPS, that WAVE makes from the WAVE host. It is off by default. The proxy variables of the WAVE host change nothing until you choose to use them.

Proxy has two pages:

- **Setup**: Here you turn the proxy on and set it up.
- **Blocks**: Shows which Blocks use the proxy.

::: design
**REQ-4.7.14** Proxy for web requests from the WAVE host

Settings > Network > Proxy turns on one proxy for the web requests (HTTP and HTTPS) WAVE makes from the WAVE host. It is off by default, so a WAVE host's proxy variables decide nothing until an admin chooses to use them. Proxy is a parent with two pages: Proxy Setup holds the setting, and Proxy Blocks shows which blocks use it.
:::

## What uses the proxy

::: basics
Blocks that make web requests use the proxy: HTTP, OpenSearch, Helm and the Kubernetes Blocks. Other connections, such as SSH and SQL, never do. The page 'Blocks' shows which Blocks use the proxy and which do not.

::: details
These requests follow the proxy settings:

- [HTTP](../../blocks/03-network/01-http.md), when its setting 'Proxy' is 'WAVE setting', which is the default
- [OpenSearch](../../blocks/05-databases/02-opensearch.md), and 'Get fields' in its editor
- Every [Kubernetes](../../blocks/07-kubernetes/index.md) Block
- [Helm](../../blocks/08-helm.md), for the cluster and for the charts

These never use the proxy of this page:

- Connections that are not web requests, such as SSH, SQL, Netcat and Ping.
- Blocks on a remote host, inside a [Remote Execution](../../blocks/04-remote/04-remote-execution.md). There, HTTP and Helm use the proxy settings of that host, and the Kubernetes Blocks and OpenSearch connect directly.
- Your browser.
- Scripts. They get the environment of the WAVE host unchanged, with its proxy variables.

For an HTTPS request, the proxy opens a tunnel to the server. TLS and the check of the [certificate](03-certificates.md) stay between WAVE and the server. When a Kubernetes or OpenSearch connection uses the proxy, it always goes through such a tunnel.

### The page 'Blocks'

'Settings > Network > Proxy > Blocks' sorts the Blocks into three sections:

| Section | What it holds |
|---|---|
| Blocks that use this proxy | HTTP, OpenSearch, Helm and the Kubernetes Blocks |
| Blocks that do not use this proxy | Shell Exec, Shell Script and Python |
| Not applicable | The Blocks that make no web requests of their own, such as SSH and SQL |

The lists are the same when the proxy is off. Remote Execution is not in them, because each Block inside it has its own place there. In each section, the Blocks stand in the groups of the [Tools Palette](../05-workbench/02-tools-palette.md).

Click the header of a section to open or close it. 'Not applicable' is closed at first. WAVE remembers your choice for the browser session.

::: design
**REQ-4.7.14**

**One rule for every web request**: The proxy carries the web requests WAVE itself makes from the WAVE host: the HTTP block on its WAVE setting proxy choice (REQ-3.4.3.9), every Kubernetes block over REST and over the exec stream, the OpenSearch block and the editor's field lookup, which connects the way the block does, and Helm for both cluster and chart traffic. Kubernetes and OpenSearch connections pass through the proxy as a tunnel it opens to the server, so TLS and its certificate checks stay end to end with the server; an https request of the HTTP block is tunneled the same way and keeps the block's own TLS settings. Connections that are not web requests, such as SSH, SQL, Netcat and Ping, never use it.

**Proxy Blocks**: The second page lists every plugin's block in one of three sections, "Blocks that use this proxy", "Blocks that do not use this proxy" and "Not applicable", whether the proxy is on or off. The lists are built from each plugin's own proxy declaration and from nothing else (REQ-3.4.2.10). Remote Execution is a container and is not listed: the blocks inside it state their own.

Shell Exec, Shell Script and Python stand under Blocks that do not use this proxy. Not applicable holds the blocks that make no web requests of their own, such as the SSH and SQL blocks.

**What it does not touch**: Blocks running on a remote host are not affected and keep that host's own proxy settings. Scripts keep the WAVE host's environment unchanged, proxy variables included (SHRUN-2). The proxy settings are this WAVE's own settings, kept in its config file (REQ-4.7.17).

On a remote host, the HTTP and Helm blocks use that host's own proxy settings, and the Kubernetes and OpenSearch blocks connect directly.
:::

## Turn on the proxy

::: basics
Open 'Setup' and turn on 'Use a proxy'. Then pick where the settings come from: the WAVE host, or values that you enter. Click 'Save'.

::: details
1. Open 'Settings > Network > Proxy > Setup'.
2. Turn on 'Use a proxy'.
3. Under 'Source', pick where the proxy comes from.
4. Fill in the fields, if you picked 'Custom'.
5. Click 'Save'.

| Source | What WAVE uses |
|---|---|
| WAVE host's settings | The proxy variables of the WAVE host. |
| Custom | The address, the login and the address list that you enter on the page. |

WAVE uses only one source at a time. With 'Custom', or with the proxy off, its web requests ignore the proxy variables of the WAVE host.

A save keeps only what the page shows. So when you turn the proxy off or change the source, and then save, your 'Custom' values are gone.

The proxy settings belong to this WAVE alone, and WAVE keeps them in its [config file](01-config-file-and-data-folder.md).

::: design
**REQ-4.7.14**

**Source**: With "Use a proxy" on, the source is either "WAVE host's settings" or "Custom", and both are offered on every WAVE host. Only one source is ever used: with Custom, or with the proxy off, WAVE's web requests ignore the WAVE host's own proxy variables. Turning the proxy off or changing the source discards the Custom values when the page is saved: a Save keeps only what the page shows (REQ-4.7.16).
:::

## Use the WAVE host's settings

::: basics
Pick 'WAVE host's settings' when the machine that WAVE runs on has a proxy set already. The page shows these values, and you cannot change them there.

::: details
WAVE reads three variables of the WAVE host each time it makes a request. The page shows them, with a lock, and hides any password inside them. A variable that is missing shows 'Not set'.

| Variable | What it sets |
|---|---|
| `HTTPS_PROXY` | The proxy for `https` addresses. |
| `HTTP_PROXY` | The proxy for `http` addresses. |
| `NO_PROXY` | The hosts that WAVE connects to directly. |

Each of the two proxies has its own address, port and login. When only one of them is set, requests of the other protocol connect directly. A proxy value without a protocol is read as an `http` address, and a value without a port means port 80.

### What NO_PROXY can hold

| Entry | What connects directly |
|---|---|
| `*`, alone | Every host. |
| A host name, with or without a dot in front | That host and all its subdomains. |
| An IP address | That address. |
| An address range | Every address in the range. |

Upper and lower case make no difference, and WAVE ignores a port in an entry. Local addresses always connect directly with this source.

### When a variable is missing or wrong

- **Neither proxy variable is set when you save**: WAVE refuses the save.
- **Neither is set when a Block runs**: The request connects directly, and the run log shows a warning, once for each run of the Block. This can happen after a restart.
- **A value names a SOCKS proxy, or a proxy that WAVE reaches over TLS**: WAVE cannot use it, and refuses the save. In a run, a Block fails only when its request needs that value.

::: design
**REQ-4.7.14**

**WAVE host's settings**: The source is the WAVE host's HTTPS_PROXY, HTTP_PROXY and NO_PROXY variables, read each time a request is made and shown read-only on the page with any password inside a value masked. No other variable of the WAVE host takes part. A value written without a protocol is read as an http address, and a value that names no port means port 80. Saving this source with the proxy on is refused when the WAVE host sets neither HTTPS_PROXY nor HTTP_PROXY, so the choice never turns silently into a direct connection. If the WAVE host sets neither variable when a block runs, which can happen after a restart, the request connects directly and the run log says so with a warning, once per block run. A value that names a proxy WAVE cannot use, one reached over TLS or a SOCKS proxy, is refused at Save too; at run time it fails only a block whose request would use that value, with the same message.

**One endpoint per protocol**: The proxy in force is one endpoint for https targets and one for http targets, each with its own address, port and login. Custom fills both from its one address and one login. The WAVE host's settings fill each from its own variable. Each of the WAVE host's two proxy values keeps its own login. A protocol with no endpoint connects directly: a WAVE host that sets only HTTPS_PROXY proxies https targets and connects directly to http targets, and the reverse, with no fall-back from one to the other.

With the WAVE host's settings, the WAVE host's NO_PROXY value decides: a lone asterisk matches every host; an entry matches that host and its subdomains, with or without a leading dot; an IP address matches exactly; an address range matches every address inside it; case and any port written in an entry are ignored. Local addresses always connect directly under this source.
:::

## Use a custom proxy

::: basics
Pick 'Custom' to enter the address and the port of the proxy yourself. Add a username and a password if the proxy asks for them.

::: details
| Setting | What you enter | Limits |
|---|---|---|
| IP or Hostname | An IPv4 address, an IPv6 address or a host name, with no protocol. Required. | Up to 253 characters |
| Port | The port of the proxy. Required. | A whole number from 1 to 65535 |
| Username | The login, if the proxy needs one. It can stand without a password. | Up to 255 characters, no colon |
| Password | The password of that login. It needs a username. | Up to 255 characters |

This one proxy serves both `http` and `https` addresses. WAVE reaches the proxy itself over a plain connection.

WAVE stores the password encrypted and never shows it again. The page shows a saved password masked, and asks you to confirm before you replace or remove it. When you save an empty username, WAVE removes the stored password too.

::: design
**REQ-4.7.14**

**Custom**: The custom proxy is an address, which is an IPv4 address, an IPv6 address or a host name, and a port. No protocol is entered: WAVE reaches the proxy over a plain connection, and the proxy still carries HTTPS traffic. Both are required while the source is Custom and the proxy is on. The address holds at most 253 characters and the port is a whole number from 1 to 65535. A login is optional: a username may stand without a password, a password needs a username, and saving an empty username also removes the stored password. The username and the password hold at most 255 characters each, and the username holds no colon. The password is sealed at rest like every WAVE credential and is never shown: once saved the page shows it masked, and replacing or removing it goes through the clear-and-edit confirm used for every protected value.
:::

## Choose the addresses

::: basics
With a custom proxy, you can list addresses. You choose if the proxy serves all addresses except the list, or only the addresses in the list. Local addresses, such as `localhost`, connect directly unless you turn on a switch.

::: details
With 'Custom', 'Use the proxy for' decides what the address list means:

| Choice | An address in the list | Every other address |
|---|---|---|
| All addresses except the list (the default) | Connects directly | Goes through the proxy |
| Only the addresses in the list | Goes through the proxy | Connects directly |

'Only the addresses in the list' needs at least one entry. The list holds up to 100 entries, with up to 256 characters each. Click 'Add' for a new entry, and pick its type:

| Type | What you enter | When it matches |
|---|---|---|
| Exact | A protocol, a host and an optional port, such as `https://api.example.com:8443`. Nothing can follow, not even a slash. | All three parts are the same as in the address of the request. |
| Regex | A regular expression, such as `\.example\.com`. | WAVE finds it anywhere in the address. Upper and lower case make no difference. |

WAVE compares each entry with the protocol, the host and the port of the request. The host is in lower case, and an IPv6 host is in brackets. The port is there only when it is not the default of the protocol. WAVE keeps an 'Exact' entry in this same form.

For a Kubernetes Block, the protocol is the one in the cluster's server URL, `https` or `http`.

WAVE decides for each request on its own. When a server redirects a request, WAVE decides again for the new address.

A regular expression gets 100 milliseconds to match one address. When it takes longer, the run of the Block fails, and the message names the expression and the address. Other runs go on.

### Local addresses

`localhost`, every `127.x.x.x` address and `::1` are local addresses. They connect directly, whatever the list says. Turn on 'Use the proxy for local addresses too' to make them follow the list.

::: design
**REQ-4.7.14**

**The route decision**: Whether a request goes through the proxy or connects directly is one decision, made the same way for every transport, for each request and for each hop of a redirect. It compares the request's address, which is its protocol, host and port in a normal form: the host in lower case, an IPv6 host in brackets, and the port left out when it is the protocol's default. The exec stream of a Kubernetes block takes the protocol of the cluster's server URL, https or http.

With Custom, an address list of at most 100 entries decides, in one of two modes. "All addresses except the list", the default, sends every request through the proxy except to the addresses the list matches. "Only the addresses in the list" sends only requests to matched addresses through the proxy and connects directly to everything else; it needs at least one entry. An address that no entry matches takes the mode's default. Each entry is Exact or Regex. An entry holds at most 256 characters. An Exact entry is a protocol, a host and an optional port, kept in the normal form, and it matches when all three equal the request's address; anything after the host and port, a trailing slash included, is refused at Save, so one address cannot be listed in two spellings. A Regex entry is a regular expression, kept as typed; it is matched ignoring case, because the host part of an address is lower case, and it matches when it is found anywhere in the address. An entry equal to an earlier one is refused at Save. Matching one address against one regular expression is limited to 100 milliseconds per match: when the limit is passed the block run fails with a message naming the pattern and the address, and other runs keep going. An expression is checked at Save by the engine that matches it in a run, so what Save accepts is what a run uses.

Local addresses, which are localhost, every 127.x.x.x address and ::1, connect directly whatever the list says, unless "Use the proxy for local addresses too" is on; with it on they follow the list like any other address.
:::

## Checks while you type

::: basics
When a value is wrong, a message shows under its field. You can save when no message is left.

::: details
WAVE checks the values shortly after each change. A message shows under each field and each list row that is wrong, and 'Save' stays off until all of them are right. For example, WAVE refuses an entry that is in the list already, and a regular expression that it cannot read.

WAVE checks everything again when you save. If it still refuses a value, a notice shows in the corner of the screen. When the page cannot reach the check, it shows no messages, and you can still save.

Someone can also change the config file by hand and leave a wrong value in it. What happens then depends on the value:

- **WAVE does not start**: For example, the port is out of range, or the password is in plain text. See [When WAVE does not start](01-config-file-and-data-folder.md#when-wave-does-not-start).
- **WAVE starts, but a Block that makes a web request fails**: For example, WAVE cannot read a regular expression in the list. The Block fails with the message that 'Save' gives for that value.

::: design
**REQ-4.7.14**

**Where the rules are checked**: The refusals named above, for the WAVE host's values, the custom address, port and login, and the list entries, are one set of rules that exists once, on the server. The Proxy Setup page shows them while the values are typed, each under its field or list row, and keeps Save disabled until nothing is invalid; the server applies the same rules again at Save, so the page and the server cannot disagree.

A stored custom proxy that lacks an address or a port, or a stored entry that would fail the Save rules, as can happen when the config file is edited by hand, fails the block run with the message Save gives for that case; WAVE still starts.

Some wrong values in the config file stop WAVE from starting instead, such as a port out of range or a password in plain text.
:::

## Helm and the proxy

::: details
Helm is a separate program that makes its own connections. WAVE decides whether each of these two goes through the proxy, and passes the result to Helm:

- **The cluster**: The Kubernetes cluster that Helm works on.
- **The chart source**: A chart repository, a chart URL or an OCI registry. Any other host that Helm contacts during a download follows the chart source.

In two cases the chart source connects directly, even when your settings send it through the proxy:

- The chart source is on a local address. The switch 'Use the proxy for local addresses too' does not change this.
- The cluster connects directly, and the chart source has the same port and the same host, or a name under that host.

The run log says so in both cases.

::: design
**REQ-4.7.14**

**Helm**: Helm is a separate program that makes its own connections, so WAVE decides the route for the two addresses it knows, the cluster and the chart source (a chart repository, a chart URL or an OCI registry), and hands helm the result. When the chart source goes through the proxy, helm's clean environment carries the proxy variables. The cluster's route is written into the cluster configuration WAVE generates for the call; when the cluster connects directly while the chart source is proxied, the cluster's host is the one NO_PROXY entry helm is given. Helm cannot keep the two routes apart when the cluster connects directly and the chart source's host is the cluster's host, or a name under it, on the same port: the chart source then connects directly too, and the run log says so. Any other host helm contacts during a download takes the chart source's route. A chart source on a local address is never proxied by helm, whatever the local-addresses switch says, and the run log says so (REQ-3.5.3.6).
:::

## Find the proxy in the run log

::: basics
To see if a Block used the proxy, set 'Log Level' under 'Runtime Options' in the Workbench to `DEBUG`, then run the Test. A line then names the address and the port of the proxy.

::: details
When a request of a Block goes through the proxy, the Block writes one `DEBUG` line in the run log. A run writes it only at that [log level](../09-run-and-debug/07-console.md#filter-by-level). To see it, set 'Log Level' under 'Runtime Options' in the Workbench to `DEBUG` before the run. For a run outside the Workbench, set 'Run Log Level' in [Settings](index.md#log-levels). The line names the address and the port of the proxy, and never the login.

A direct connection writes no line, except in two cases:

- The source is 'WAVE host's settings', and the WAVE host has no proxy variable set.
- Your settings send the chart source of [Helm](#helm-and-the-proxy) through the proxy, but Helm connects directly.

Blocks on a remote host and 'Get fields' in the OpenSearch editor write no line about the proxy.

::: design
**REQ-4.7.14**

**Run log**: A block run on the WAVE host whose requests went through the proxy writes one DEBUG line naming the proxy by its address and port, never its login. A request that connected directly writes no such line, and neither does the editor's field lookup, where no run is open, or a block running on a remote host. The run log names a direct connection in two cases only: the warning above, when the proxy is on with the WAVE host's settings and the WAVE host sets no proxy variable, and a Helm chart source that the route decision sends through the proxy but helm connects directly (REQ-3.5.3.6).
:::

::: design
## Design decisions

| ID | Decision |
|----|----------|
| NET-10 | Proxy is a parent under Network in the Settings menu with two children, "Setup" and "Blocks", drawn by the rule the menu uses for Network and its children: a chevron on the parent, indented children on a rail, the active child highlighted. Proxy has no page of its own and opens Setup. The page titles are "Proxy Setup" and "Proxy Blocks". Proxy Setup: one line sits under the title, exactly `For web requests (HTTP and HTTPS) made from the WAVE host. Your browser and blocks on a remote host do not use it.`, and the page has no note under its card. The card's rows, top to bottom: "Use a proxy", a switch, off by default, with no help line; off, the card holds only that row. On, "Source", a segmented control, picks "WAVE host's settings" or "Custom"; the part that is not chosen shows a hover background. WAVE host's settings shows the WAVE host's HTTPS_PROXY, HTTP_PROXY and NO_PROXY read-only and lock-marked, a password inside a URL masked and a variable the WAVE host does not set reading "Not set". Custom shows "IP or Hostname", "Port", "Username" and "Password", the masked field every protected value uses (MCP-7; help `Stored sealed; shown write-only like other credentials.`); IP or Hostname, Username and Password are 256px wide and Port is a short number input. Under them come "Use the proxy for", a segmented control with "All addresses except the list" and "Only the addresses in the list", then the address list, then "Use the proxy for local addresses too", a switch. The address list is rows of an Exact / Regex choice, the same two-part segmented control as "Source", the address in the mono font and a remove control, with an "Add" button under the last row, announced to a screen reader as "Add entry"; "Add" is disabled at 100 rows. The Setup page validates while the user types: shortly after each change, every field and every list row that is not valid shows its message directly under it, in the error look the MCP Server Port field has, and Save is disabled until nothing is invalid. The rules exist once, on the server: the page asks the server to check the values as they stand, and the server checks again when the setting is saved, so the page and the server cannot disagree. Anything the server still refuses at Save shows in the save-failure toast. If the check cannot be reached, the page shows no messages and Save stays possible. Proxy Blocks: the title only, with no Cancel, no Save and no line under the title. Three sections, each a card that opens and closes from its header, with the same chevron at the right end: "Blocks that use this proxy" and "Blocks that do not use this proxy" open at first, "Not applicable" closed; each section keeps the user's open or closed choice for the browser session (SHELL-9). In an open section each palette group is a row: the group's name at the left, in capitals and in the group's color, and its blocks at the right in four aligned columns, each drawn like the palette's list row (the block's icon in the group's color, then its name); a name that does not fit its column is cut with an ellipsis and shows whole in a tooltip on hover. Groups and blocks keep the palette's order; a group with no block in a section is not shown, and neither is a section with no block. No counts, no descriptions. The sections are built from each plugin's own proxy declaration (REQ-3.4.2.10), and each block takes the name, group, icon and color the palette uses; a block the palette does not know sits under the category it declares, written like the palette groups and in the muted text color, after the palette groups; it shows the name it declares and the palette's default icon. The HTTP block's default proxy choice is named "WAVE setting" and follows this page (HTTP-13). |
:::
