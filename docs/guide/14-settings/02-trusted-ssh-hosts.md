# Trusted SSH hosts

::: basics
WAVE keeps a list of the SSH hosts that you trust, each with the key that identifies it. When a Block opens an SSH session, WAVE can check the key of the host against this list. It can then refuse a host that is unknown, or whose key changed, before it logs in.

You see and change the list in 'Settings > Network > SSH Hosts'.

::: details
WAVE has its own list of trusted SSH hosts, in 'Settings > Network > SSH Hosts'. It is the only place where WAVE looks up the key of an SSH host. WAVE never reads the known hosts file of the account that it runs under.

[SSH Session Open](../../blocks/04-remote/01-ssh-sessions.md) checks the host when it connects, directly or through another session. The Blocks that use the session rely on that check:

- SSH Session Exec and SSH Session Script
- [SSH tunnels](../../blocks/04-remote/02-ssh-tunnels.md)
- [SFTP](../../blocks/04-remote/03-sftp.md)
- [Remote Execution](../../blocks/04-remote/04-remote-execution.md)

::: design
**REQ-4.5.14** WAVE's trusted SSH hosts list

WAVE keeps its own list of trusted SSH hosts in its data folder, and it is the only source of host keys for every SSH connection WAVE makes: SSH Session Open, direct and chained, and everything that rides a session (Session Exec, Session Script, SSH Tunnel, SFTP and the Remote Execution transport). The known hosts file of the account WAVE runs under is never read.
:::

## Set the check for new Blocks

::: basics
The setting 'Host Key Verification' of SSH Session Open decides how strict the check is. 'Strict' takes only hosts from the list. 'Accept New' adds a new host to the list the first time. 'Disabled' does no check, and is the default.

On the page 'SSH Hosts', 'Default block action' sets the choice that a new Block starts with.

::: details
Each SSH Session Open has the setting ['Host Key Verification'](../../blocks/04-remote/01-ssh-sessions.md#check-the-host-key). 'Strict' connects only to hosts in the list. 'Accept New' adds the key of an unknown host the first time. From then on, it takes only that key for the same host, port and key type. 'Disabled' does no check.

'Default block action' on the page 'SSH Hosts' sets the choice that a new SSH Session Open starts with. It is 'Disabled' until you change it. A new Block takes it when you place the Block from the Tools Palette or with [Quick Insert](../05-workbench/02-tools-palette.md#quick-insert). A Block from a [recipe](../13-ai-assistants/02-recipes.md) takes it too, unless the recipe sets its own choice.

A change of the default never changes a Block that is already in a Test.

'Strict' is most useful when a person looks after the list and locks it. When nobody looks after it, the list only grows, and nobody notices the check.

::: design
**REQ-4.5.14**

**Default block action**: Settings holds the host key action (Strict, Accept New or Disabled; Disabled by default) that is stamped into an SSH Session Open block when it is placed, from the palette, from Quick Add, or by an MCP recipe that does not set it. Disabled is the default because strict fingerprinting pays off where an admin curates the list and locks it; where nobody curates it, verification goes unnoticed and the list would only accumulate hosts. A block that holds no host key action, and a placement that cannot read the Settings value, use Disabled as well, so every path agrees. When the app fails to read the value at start, it reads it again each time its connection to WAVE comes back, until a read succeeds, and every read of the SSH Hosts page also renews the value placement uses, so a block placed after either takes the action the admin set. The value is never looked up at run time, so changing it never changes an existing test, and existing blocks keep their value. Turning Lock on while the default is Accept New makes the default Strict, and Accept New cannot be chosen while the list is locked. The Host Key Verification row of SSH Session Open, in its Advanced group, shows the same three labels in the same order, Strict, Accept New and Disabled, closed and open, while the saved test, the Code view, recipes and MCP keep the values `strict`, `accept-new` and `disabled` (SSH-2, SSH-12). Its help reads: `Host key policy: Strict requires the host to be in WAVE's trusted hosts list, Accept New adds an unknown host's key to that list the first time and refuses it later if it changes, Disabled skips verification. While trusted hosts are locked in Settings, Accept New acts as Strict. Default: Disabled; a newly placed block takes the Settings default.` The block's help page says the same in one line: Strict / Accept New / Disabled, checked against WAVE's trusted hosts list, with Accept New acting as Strict while trusted hosts are locked.
:::

## Add hosts

::: basics
Click 'Add hosts', then enter the host and click 'Detect'. WAVE reads the keys of the host and shows them. Click 'Add', and then 'Save'.

::: details
A host gets into the list in two ways: a Block with 'Accept New' adds it, or you add it in Settings.

To add hosts in Settings, click 'Add hosts' and pick 'Detect from host' or 'Paste lines'. Both show the keys that WAVE found, with a checkbox for each. Every new key is checked at first. Clear the checkbox of a key that you do not want, and click 'Add'. The checked keys go into the table on the page. Then click 'Save'.

Some keys in the window have no checkbox that you can use:

| What the row says | What it means |
|---|---|
| 'Already trusted' | The table holds this key already. |
| 'Key changed' | The table holds another key of the same type for this host and port. To trust the new key, remove the old row first. |

### Detect from host

1. Enter the host, and the port if it is not 22.
2. Click 'Detect', or press `Enter`.
3. Read the keys. Each row shows the key type and the whole SHA-256 fingerprint.

The WAVE host connects directly, never through a [proxy](04-proxy.md), and does not log in. It reads the ED25519, ECDSA and RSA keys of the host. The read stops after 10 seconds, and 'Cancel' stops it earlier.

| Message | What it means |
|---|---|
| `Port must be between 1 and 65535` | The port is out of range, so you cannot click 'Detect'. |
| `Could not reach {host}:{port}: {reason}` | The connection failed. |
| `Timed out after 10 seconds reaching {host}:{port}` | The host did not answer in time. |
| `{host}:{port} did not answer as an SSH server` | What answers there is not an SSH server. |

### Paste lines

Paste lines of a known hosts file, or the output of `ssh-keyscan`. WAVE reads the text as you change it, and shows the keys that it finds. For a port other than 22, a line has the form `[host]:port`. A line that names several hosts shows as one row, and adds one entry for each name.

WAVE lists each line that it cannot use under the table, as `Line {n}: {reason}`. You can still add the good lines. These are some of the reasons:

| Reason | What it means |
|---|---|
| `not a known_hosts line` | The line does not have the format of a known hosts file. |
| `hashed host name, run ssh-keyscan without -H and paste again` | The line hides the name of the host, and the list takes only plain names. |
| `wildcard host patterns are not supported` | The line names a pattern, and the list takes only the names of hosts. |
| `@cert-authority and @revoked lines are not supported` | The line marks an authority or a revoked key, not a trusted host. |
| `unsupported key type {type}` | WAVE takes only ED25519, ECDSA and RSA keys. |

::: design
**REQ-4.5.14**

**Who adds a host**: A block set to Accept New adds an unknown host's key the first time it connects, unless the list is locked, and from then on that key is the only one accepted for that host, port and key type. An admin adds hosts in Settings > Network > SSH Hosts in one of two ways. Detect from host asks the host for its keys: the WAVE host connects directly, never through a proxy, and reads the key of each supported type (ED25519, ECDSA, RSA) without logging in, within ten seconds; the admin can cancel a read in progress, and a port outside 1 to 65535 is refused before any read (NET-4). Paste lines takes lines in the known hosts format or the output of the standard key-scan tool. A line that names several hosts becomes one entry per name. A key already in the list is shown as already trusted; a different key for a host, port and key type already in the list is shown as a changed key and cannot be added until the admin removes the old entry, so trusting a changed key is always a deliberate act.
:::

## Read the list

::: basics
Each row shows a host, its port, its key type, its fingerprint and the date when it was added. To remove a host, click the trash icon in its row, and then 'Save'.

::: details
The table 'Trusted SSH Hosts' has one row for each host, port and key type:

| Column | What it shows |
|---|---|
| Host | The plain name or address of the host. |
| Port | The SSH port. The same host on another port is an entry of its own. |
| Key type | `ED25519`, `ECDSA` or `RSA`. |
| Fingerprint | The whole SHA-256 fingerprint of the key. |
| Added | The date when the host was added, in the [time zone](index.md#time-zone) that you chose. A host that you did not save yet shows 'Unsaved'. |

You can search the table for a host, and sort it by a column. It shows 10 rows on a page. With no entries, it says `No trusted SSH hosts`.

To remove one entry, click its trash icon. To remove several, use 'Delete' under 'Mass Action'. WAVE asks for no confirmation, because 'Cancel' on the page brings them back until you save.

For a session through an [SSH tunnel](../../blocks/04-remote/02-ssh-tunnels.md), the row shows the host and the port at the far end of the tunnel.

::: design
**REQ-4.5.14**

**Entries**: An entry is a host, a port, a key type and the host's public key, shown with its SHA-256 fingerprint and the time it was added. A host on a port other than 22 is an entry of its own, and a session opened on a tunnel's Local Port is checked and recorded under the tunnel's far host and port (SSH-8). Entries name hosts plainly: hashed host names, wildcard patterns, and certificate-authority or revoked markers are not part of the list.

A host that is on the page but not saved yet shows Unsaved in the column Added.
:::

## Lock the list

::: basics
Turn on 'Lock trusted hosts' to stop Blocks from adding hosts to the list. You can still add them yourself in Settings.

::: details
'Lock trusted hosts' is off by default. When you turn it on:

- A Block with 'Accept New' acts as 'Strict', so WAVE refuses an unknown host. This holds for new Blocks and for those in your Tests.
- A Block with 'Disabled' works as before, with no check.
- When 'Default block action' is 'Accept New', it changes to 'Strict'. You cannot pick 'Accept New' while the list is locked.

You can still add and remove hosts in Settings. When you turn the lock off, 'Default block action' stays as it is.

The lock stops Blocks, not people. WAVE has no login, so everyone who can open WAVE can change its Settings, the lock included.

::: design
**REQ-4.5.14**

**Lock**: Lock trusted hosts, off by default, stops every block from adding hosts: a block set to Accept New then acts as Strict and an unknown host is refused. Lock does not affect a block set to Disabled.

WAVE has no login, so everyone who can open WAVE can change its Settings, this lock included.
:::

## Save your changes

::: basics
Your changes on the page count only after you click 'Save'.

::: details
Your changes on the page count only after you click 'Save', [as on the other pages of Settings](index.md#save-your-changes).

A Block can trust another key for one of your new hosts while you have the page open. WAVE then refuses the save, and a notice names the host, the port and the key type.

::: design
**REQ-4.5.14**

**Saving**: Every change on the page, the lock and the default action as well as added and removed hosts, is held on the page until Save writes it in one step, and Cancel restores the saved state. The lock and the default action are written to this WAVE's config file and the host changes to the list by the same Save; when the list cannot be written, the config file is put back (REQ-4.7.16). Save sends only the changes, never the whole list, so hosts that blocks added while the page was open are kept. Every addition is checked again when it is saved, and a conflict found then, such as a block having trusted a different key for the same host in the meantime, is refused naming the host, port and key type, with the page's changes kept.
:::

## When WAVE refuses a host

::: basics
WAVE stops the connection before it sends your password or key. The error tells you if the host is unknown, or if its key changed.

::: details
WAVE refuses a host in these cases:

- The host is unknown, and the Block has 'Strict'.
- The host is unknown, the Block has 'Accept New', and the list is locked.
- The key of the host changed, and the Block has 'Strict' or 'Accept New'.

The refusal comes before WAVE sends any login data. The error names the host and the port, and points to 'Settings > Network > SSH Hosts'. It also says whether the key changed or the host was never trusted.

For an unknown host, [add it](#add-hosts) to the list. For a changed key, remove the old entry, and then add the new key.

::: design
**REQ-4.5.14**

**Refusals**: An unknown host under Strict, or under Accept New while the list is locked, and a changed key are refused before any credential is sent. The refusal names the host and port, says whether the key changed or the host was never trusted, and points to Settings > Network > SSH Hosts; the Host Key Verification help speaks of WAVE's trusted hosts list.
:::

## Where WAVE keeps the list

::: details
The list is shared work. WAVE keeps it in its [data folder](01-config-file-and-data-folder.md), and it is part of [backup and restore](06-backup-and-restore.md). When several Blocks add hosts at the same time, no entry gets lost.

'Lock trusted hosts' and 'Default block action' belong to this WAVE alone. WAVE keeps them in its config file.

::: design
**REQ-4.5.14**

**Storage and backup**: The list lives in the data folder as shared work. Every write replaces the list whole and atomically under a lock, so concurrent first contacts and an admin's Save never lose an entry. The list is part of backup and restore; the lock and the default block action are this WAVE's own settings, kept in its config file (REQ-4.7.17).
:::

::: design
## Design decisions

| ID | Decision |
|----|----------|
| NET-2 | SSH Hosts opens with a Host Key Policy section of two rows. "Lock trusted hosts", help `No block can add hosts. New and existing SSH blocks using "Accept New" act as "Strict".`, is a switch, off by default. "Default block action", help `New blocks are configured in this mode by default. Existing blocks keep their current setting.`, is a select of Strict, Accept New and Disabled, Disabled by default. Turning Lock on changes a select showing Accept New to Strict, and Accept New stays visible but disabled while Lock is on; turning Lock off again leaves the selected value as it is. |
| NET-3 | The Trusted SSH Hosts table lists every entry of WAVE's trusted hosts list: Host, Port, Key type (ED25519, ECDSA, RSA), Fingerprint (the full SHA-256, monospace) and Added, with a trash icon per row. Search sits on the left; Mass Action, with Delete as its only item, and Add hosts sit on the right; pages hold 10 rows. Added uses the shared date display (`Dec 6, 2026 UTC`, following the Time Zone preference, REQ-4.7.19); Port, Added and the count line use tabular digits, so the numbers line up from row to row. Empty, the table reads "No trusted SSH hosts" with its Add hosts button and draws no paging footer (LIST-27). |
| NET-4 | Add hosts opens the shared edit dialog titled "Add Hosts", with no description, no corner X, and Cancel and Add in its footer. The shared edit dialog keeps its header and footer in view and scrolls its body within its 85% height limit, so a long preview or a long list of bad lines never pushes Cancel and Add out of the window; previews keep every row. This holds for every user of the shared edit dialog. A segmented control (default variant) switches between "Detect from host" and "Paste lines". Detect from host takes Host, Port (default 22) and a Detect button: the WAVE host connects directly, never through a proxy, and reads the host key of each supported type (ED25519, ECDSA, RSA) without logging in, within 10 seconds; the keys found list as rows of checkbox, Key type and the full SHA-256 Fingerprint in monospace. Before Detect runs, a muted line under Host and Port reads `Enter the host and port, then click Detect to read its keys.` A Port outside 1 to 65535, 0 included, shows `Port must be between 1 and 65535` under the row in the field error look, and Detect stays disabled; an empty Port shows no message. While Detect runs, the Detect button turns into `Cancel` with a spinner inside, at the same fixed width and marked busy, Host and Port are disabled, and the line reads `Reading keys from {host}:{port}. This stops after 10 seconds.` That Cancel stops the read and returns to the start state, Host, Port and Detect enabled and the first line back, with no error. A Detect result or failure replaces the line. The line sits in the dialog's polite live region, so a screen reader hears each change; Enter in Host or Port runs Detect, and the spinner follows the app's reduced motion rule. A failure shows under the Host row in the error text color: `Could not reach {host}:{port}: {reason}`, `Timed out after 10 seconds reaching {host}:{port}` or `{host}:{port} did not answer as an SSH server`. Paste lines takes known_hosts or ssh-keyscan lines, the `[host]:port` form included (port 22 otherwise), in WAVE's plain-text editor with line numbers and soft wrap, the numbers marking logical lines only, in the normal text color; the text is read as it changes, and the keys found list as rows of checkbox, Host, Key type and Fingerprint, the fingerprint cut with an ellipsis and never wrapped. A line naming several hosts is one row listing the names comma-separated and adds one entry per name. A bad line is not a row: each is listed under the table in the error text color as `Line {n}: {reason}`, among them `not a known_hosts line`, `hashed host name, run ssh-keyscan without -H and paste again`, `@cert-authority and @revoked lines are not supported`, `wildcard host patterns are not supported` and `unsupported key type {type}`; good lines stay selectable beside them. Rows are checked by default and compared with the page's staged table: the same host, port, key type and key reads "Already trusted" in muted text with its checkbox disabled; the same host, port and key type with a different key reads "Key changed" in the error text color with its checkbox disabled, so the admin removes the old row first. Add is enabled while at least one row is checked and adds the checked rows to the page's table. |
:::
