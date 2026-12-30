# 4 Qualities, security and settings

This page tells what WAVE must do. The [Guide](../guide/01-what-is-wave.md) and the [Blocks](../blocks/01-about-blocks.md) tell what it does today.

## Speed and size

::: basics
WAVE must respond to what you do in less than 200 milliseconds. It must load an artifact in less than 5 seconds. A Suite must be able to hold 1,000 Tests or more.

::: details
WAVE must also update what you see live. To follow a run this way, see [Watch a run](../guide/09-run-and-debug/04-watch-a-run.md). The times for the pages of the web app are in [Interfaces](07-interfaces.md#speed-of-the-web-app).

::: details design
- REQ-4.1.1: UI response time < 200ms for interactions
- REQ-4.1.2: Support parallel operations (no artificial limit)
- REQ-4.1.3: Handle test suites with 1000+ tests
- REQ-4.1.4: Real-time updates via WebSocket
- REQ-4.1.5: Artifact loading < 5 seconds
:::

## Ease of use

::: basics
You must be able to build a Test without code, by dragging Blocks onto the canvas. If you can write code, you must be able to use code too.

::: details
- To build a Test on the canvas, see [Place and connect Blocks](../guide/05-workbench/03-place-and-connect-blocks.md).
- To use code in a Test, see [Python](../blocks/06-system/02-python.md) and [Expressions](../guide/06-variables/07-expressions.md).
- To open the help in WAVE, see [Find your way around](../guide/04-find-your-way-around.md#get-help).
- To find the keys, see [Keyboard and mouse](../guide/05-workbench/07-keyboard-and-mouse.md).

::: details design
- REQ-4.2.1: No-code test creation for basic users
- REQ-4.2.2: Code access for power users
- REQ-4.2.3: Intuitive drag-drop interface
- REQ-4.2.4: Contextual help system
- REQ-4.2.5: Keyboard shortcuts for common operations
:::

## Errors and recovery

::: basics
WAVE must handle errors well, try a connection again when it fails, and keep the artifacts of a run.

::: details
- To handle an error in a Test, see [Try / Catch](../blocks/02-controls/06-try-catch.md).
- To find what a run left behind, see [Artifacts](../guide/11-results/03-artifacts.md).
- To learn what WAVE does after an error, see [Errors and recovery](../architecture/06-run-engine/03-errors-and-recovery.md).

::: details design
- REQ-4.3.1: Graceful error handling
- REQ-4.3.2: Test execution recovery
- REQ-4.3.3: Artifact persistence
- REQ-4.3.4: Connection retry logic
- REQ-4.3.5: Transaction support for state changes
:::

## Tests of the WAVE code

::: basics
WAVE must have tests for its own code: for each component, for the critical paths and for work from start to end. These tests must cover 100% of the code.

::: details
[Testing](../architecture/09-testing.md) tells how the tests of WAVE run against real services.

::: details design
- REQ-4.4.1: Unit tests for all components
- REQ-4.4.2: 100% code coverage requirement
- REQ-4.4.3: Coverage reports in HTML and JSON formats
- REQ-4.4.4: Integration tests for critical paths
- REQ-4.4.5: End-to-end tests for workflows
- REQ-4.4.6: Code quality metrics (linting, complexity)
:::

## Security and secrets

::: basics
WAVE must encrypt every credential that it stores, and hide secrets in logs. Each WAVE has a secret key of its own, and does not start without one. In Settings, an admin says which SSH hosts and which certificates WAVE trusts.

::: details
These pages tell what the requirements mean for you:

| You want to | Read |
|---|---|
| Hide a secret, or show it | [Masking and reveal](../guide/07-secrets/01-masking-and-reveal.md) |
| Make and set the key that locks the secrets | [The secret key](../guide/07-secrets/02-secret-key.md) |
| Say which SSH hosts WAVE trusts | [Trusted SSH hosts](../guide/14-settings/02-trusted-ssh-hosts.md) |
| Log in to a host over SSH | [SSH sessions](../blocks/04-remote/01-ssh-sessions.md) |
| Say which certificates WAVE trusts | [Certificates](../guide/14-settings/03-certificates.md) |
| Keep a credential for many Tests | [Connection profiles](../guide/12-connection-profiles.md) |
| Use a credential that a Kubernetes Secret holds | [Kubernetes](../blocks/07-kubernetes/index.md#secrets-in-the-cluster) |
| Import items that hold secrets | [Import and export](../guide/10-organize-tests/05-import-and-export.md) |
| Restore a backup that holds secrets | [Backup and restore](../guide/14-settings/06-backup-and-restore.md) |
| Store a Block's output in a secret variable | [Block outputs](../guide/06-variables/10-block-outputs.md) |
| Set a secret in the middle of a run | [Variable Setter](../blocks/02-controls/11-variable-setter.md) |

[Security](../architecture/03-security.md) tells how WAVE does this inside.

::: details design
- REQ-4.5.1: Credential encryption at rest
- REQ-4.5.2: TLS for API communications
- REQ-4.5.3: Secret masking in logs
- REQ-4.5.4: Secure SSH key management
- REQ-4.5.5: K8s RBAC compliance
- REQ-4.5.6: Load credentials from K8s secrets
- REQ-4.5.7: Custom credential processing (decode/decrypt)
- REQ-4.5.8: Support custom binaries/scripts for decryption
- REQ-4.5.9: Credential loading at plugin/block level
- REQ-4.5.10: Credential loading at profile level
- REQ-4.5.11: Eager credential evaluation at test start
- REQ-4.5.12: Fail fast on credential loading errors
- REQ-4.5.13: Credential caching for efficiency
- REQ-4.5.14: WAVE keeps its own list of trusted SSH hosts in its data folder, and that list is the only source of host keys for every SSH connection. In Settings an admin views the list, adds hosts by reading their keys from the host or by pasting key lines, removes hosts, locks the list so no block can add to it, and sets the host key action stamped into newly placed SSH blocks, Disabled by default; these edits take effect only when the admin saves the page. An SSH block with no host key action uses Disabled. The list is shared work and is part of backup and restore; the lock and the default host key action are this WAVE's own settings, kept in its config file.
- REQ-4.5.15: An SSH connection authenticates only with the host, port, username, password, private key and passphrase its block names, and reaches jump hosts only through WAVE's session chain. The WAVE host account's SSH config file, default keys and SSH agent are never used.
- REQ-4.5.16: With certificate verification on, a block's CA certificate, when set, is the only certificate the block trusts. When it is blank, the block trusts the Additional Certificates in Settings plus the public authorities chosen there: WAVE's built-in list (the default) or the WAVE host's store. Any trusted certificate, root or intermediate, completes a chain. Environment variables of the WAVE host never change trust. The run log names the source used. In Settings an admin chooses the public authorities and adds or removes Additional Certificates; these edits take effect only when the admin saves the page. The choice of public authorities is this WAVE's own setting, kept in its config file; the Additional Certificates are shared work, kept in the data folder. A PostgreSQL connection with TLS off is a plain connection.
- REQ-4.5.17: Every secret WAVE stores is locked with one secret key that belongs to the WAVE instance, set in its config file or the WAVE_SECRET_KEY environment variable. WAVE ships no key: each installation makes its own with one documented command, and WAVE refuses to start without a key, with a message naming that command. The server never generates the key on its own and never writes it into the data folder, an export or a backup. In Settings an admin sees the key ID, a one-way fingerprint that tells keys apart without revealing them, and where the key comes from, and downloads the key as a key file with a short note on keeping and using it.
- REQ-4.5.18: In Settings an admin imports a key file to switch WAVE to that key, after a step that offers to export the current key and can be skipped only by confirming a copy is saved somewhere safe. The switch re-locks every stored secret, in the data folder and in the config file, with the imported key as one step that completes fully or not at all, even across a crash; a stored value the current key cannot open becomes null, shown before the admin confirms, so the block that uses it fails before sending anything and the secret shows as owed. The switch is refused while the key comes from the WAVE_SECRET_KEY environment variable, while a test runs and while a backup or restore is in progress.
- REQ-4.5.19: Every import (tests, suites, regressions, Functions, profiles, system variables, environments) and every backup restore treats secret values by one rule: a value without WAVE's locked-value marker is plain and is locked with the current key, except the masked placeholder a masked export leaves, which is treated like a value WAVE cannot open and becomes null, owed until a person enters the real value, though it never replaces a real secret already stored at the same place; a value locked with the current key is kept as it is; values locked with another key are opened with that key, provided by the person and checked against the archive's key ID when there is one, and locked with the current key, or else become null; either way the variable stays secret. WAVE never stores a secret value it cannot open: any save that would store one, from any client, is refused with the secret's name.
- REQ-4.5.20: A block Save that would turn an existing plain variable into a secret, through a Secret row in its outputs table or in a Variable Setter, first asks the person to confirm and names every such variable, one or many; canceling returns to the block unsaved.
:::

## Hosts, browsers and versions

::: basics
WAVE runs on a Linux host, and you open it in Chrome, Firefox or Edge. The result of a Test never depends on hidden settings of that host. WAVE reads and writes all text as UTF-8.

::: details
- To install WAVE, see [Config file and data folder](../guide/14-settings/01-config-file-and-data-folder.md#install-wave).
- To see what WAVE takes from its host, and how it handles text and file names, see [WAVE and its host](../guide/14-settings/05-wave-and-its-host.md).
- To check the version of a cluster, see [Connect to a cluster](../blocks/07-kubernetes/01-connect-to-a-cluster.md#cluster-versions).

::: details design
- REQ-4.6.1: Linux host support
- REQ-4.6.2: Modern browser support (Chrome, Firefox, Edge)
- REQ-4.6.3: Kubernetes 1.19+ compatibility
- REQ-4.6.4: Python 3.12+ requirement (latest stable)
- REQ-4.6.5: Node.js 22 LTS requirement
- REQ-4.6.6: React 19 for frontend
- REQ-4.6.7: Git 2.0+ for attribution
- REQ-4.6.8: A test's outcome never depends on hidden state of the WAVE host: its account files, environment variables or system configuration. Anything WAVE still takes from the WAVE host is turned on by an admin in Settings, shown there, and named in the run log when it is used.
- REQ-4.6.9: WAVE reads and writes all text as UTF-8, storage included, whatever the WAVE host's locale; the build fails when code opens a text file without an explicit encoding. WAVE does not start on a host whose file-name encoding is not UTF-8, and its message names the setting that turns it on. Text WAVE sends over an SSH session is never altered: a script, command or SFTP path that cannot be written as UTF-8 fails its block before anything is sent. A file name byte that is not UTF-8 shows as `\xNN` in SFTP, File I/O, K8s Copy and the session files panel; their path rows and the panel read `\xNN` back as that byte, and the panel downloads such a file under its `\xNN` name.
:::

## Settings and connection profiles

::: basics
Your Tests and other shared work live in the data folder. The settings of this WAVE live in one config file. A change in Settings applies only when you click 'Save'. A connection profile keeps the data of a connection, so that many Tests can use it.

::: details
| Topic | Read |
|---|---|
| The pages of Settings, 'Save' and 'Cancel', the log levels, the defaults of the Workbench and the time zone | [Settings](../guide/14-settings/index.md) |
| The config file, the data folder and what goes where | [Config file and data folder](../guide/14-settings/01-config-file-and-data-folder.md) |
| A proxy for web requests | [Proxy](../guide/14-settings/04-proxy.md) |
| Backups on a schedule | [Backup and restore](../guide/14-settings/06-backup-and-restore.md) |
| Connections to databases, SSH hosts, HTTP services and clusters | [Connection profiles](../guide/12-connection-profiles.md) |
| Different values for each environment | [Environments](../guide/09-run-and-debug/02-environments.md) |

::: details design
- REQ-4.7.1: Template library for editors (XML, JSON, YAML)
- REQ-4.7.2: Load and customize templates in editors
- REQ-4.7.3: Connection profiles (database, SSH, HTTP)
- REQ-4.7.4: Profile management UI
- REQ-4.7.5: Profile fields based on plugin requirements
- REQ-4.7.6: Plugin support for static inputs or profiles
- REQ-4.7.7: Kubernetes cluster profiles with namespace
- REQ-4.7.8: Application settings configuration
- REQ-4.7.9: Test artifacts directory configuration
- REQ-4.7.10: Environment-specific configurations
- REQ-4.7.11: Credential storage in profiles
- REQ-4.7.12: Profile reuse across tests
- REQ-4.7.13: The data folder is set in the config file (`storage.base_path`) when WAVE is installed; a relative value starts at the config file's folder. WAVE refuses to start when it is not set, names its absolute path in the startup log, and shows it read-only in Settings > WAVE Server.
- REQ-4.7.14: Settings > Network > Proxy turns on one proxy for the web requests (HTTP and HTTPS) WAVE makes from the WAVE host: either the WAVE host's own proxy variables, or a custom proxy given as an address and a port with an optional username and a sealed password. With the custom proxy an address list decides which requests use it, either every address except the listed ones or only the listed ones, each entry an exact address or a regular expression; local addresses connect directly unless a switch sends them through the proxy too. A second page, Proxy Blocks, lists which blocks use the proxy, which do not and which make no web requests. Other connections, and blocks running on a remote host, never use it. The run log says when a request went through the proxy. It is off by default.
- REQ-4.7.15: WAVE reads its settings from one config file: config/config.yaml in the folder WAVE is installed in, found from where WAVE's code lives and never from the folder WAVE was started from, or the file the WAVE_CONFIG_FILE environment variable names by its absolute path. WAVE refuses to start when that file is missing, cannot be read or holds an invalid setting, and its message names the file. The startup log names the file in use, and Settings > WAVE Server shows its path read-only. Environment variables still override the settings they name.
- REQ-4.7.16: Every Settings page that holds settings has Cancel and Save, both disabled until something changed, and a change applies only when the admin saves the page; Cancel restores the saved values. Save keeps only what the page shows: a setting hidden by another choice on the page, such as the fields of a feature that is switched off, goes back to its default, and a password stored for it is removed. Leaving a page with unsaved changes asks whether to stay, discard the changes or save them first. Save writes this WAVE's own settings into the config file: it changes only the saved settings, keeps the file's comments and layout, and keeps any edit made to the file by hand since WAVE started. When the config file cannot be written, Save is refused with the reason and nothing changes in the running WAVE.
- REQ-4.7.17: Shared work lives in the data folder: tests, suites, regressions, Functions, profiles, environments, system variables, test data, the trusted SSH hosts list and the Additional Certificates. This WAVE's own settings live in its config file: the two log levels, the defaults of the Workbench's runtime and console options, secret masking, the SSH lock and default host key action, the choice of public certificate authorities, the proxy, the MCP server and the periodic backup schedule, beside the data folder location, browser origins, secret key, recipe secrets folder and error detail. Browser preferences, such as the time zone, the theme and table layouts, stay in the browser.
- REQ-4.7.18: Two log levels are set in the config file. WAVE Log Level decides what the WAVE server writes to its own log, and the WAVE_LOG_LEVEL environment variable overrides it when WAVE starts. Run Log Level decides what Tests, Suites, Regressions and Functions write when they run, unless the Workbench sets another level for the open Test or Function; a line below the level is written nowhere. Settings > General > Logging shows the levels in force. Save applies them at once and writes them to the config file; when WAVE_LOG_LEVEL is set, it still wins at the next start.
- REQ-4.7.19: The Time Zone in Settings > General is a preference of the browser: it changes only how that browser shows times, and the page says so. The WAVE server is not affected and records and sends all its times in UTC.
- REQ-4.7.20: The periodic backup schedule lives in the config file. Its save folder defaults to wave-backups in the home folder of the account WAVE runs under; a save folder inside the data folder is refused. Turning the schedule off and saving returns its other settings to their defaults.
:::
