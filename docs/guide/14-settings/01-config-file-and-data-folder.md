# Config file and data folder

::: basics
WAVE keeps its own settings in one file, the config file. It keeps your Tests and your other work in one folder, the data folder. You need both when you install WAVE.

::: details
WAVE keeps two kinds of things apart:

- **The data folder** holds your work, such as Tests and test data. It is laid out so that several WAVEs can share it as a repository.
- **The config file** holds the settings of this WAVE alone. Some are set before WAVE starts. Others change in [Settings](index.md) while WAVE runs.

The preferences of a browser stay in that browser.

::: design
WAVE keeps two kinds of state apart. The data folder holds shared work, laid out so that several WAVE instances can share it as a repository of its own. The config file holds this WAVE's own settings: what an installation fixes before WAVE starts and what an admin changes in Settings while WAVE runs. Browser preferences stay in each browser.
:::

## Install WAVE

::: basics
Install WAVE and create its config file from the example that comes with it. Write into the file where your data folder is, and add a [secret key](../07-secrets/02-secret-key.md) that you make yourself. Then start WAVE and open it in your browser.

The [Quick Start](https://github.com/waveapphq/wave#quick-start) in the README of WAVE has the commands.

::: details
First check that the WAVE host has these:

- Python 3.12 or later, with Poetry 2 or later
- Node.js 22 LTS, in version 22.13 or later. Node.js 24 or later works too.
- Git 2.0 or later

Then install WAVE. The [Quick Start](https://github.com/waveapphq/wave#quick-start) in the README of WAVE has the commands for these steps:

1. Install the backend and what it depends on.
2. Install the frontend and what it depends on.
3. Copy the example `config.example.yaml` to `config.yaml`, in the same folder. This is your config file.
4. Write the location of the data folder into the config file. The example has `../data`, the folder `data` beside the config folder.
5. Make a [secret key](#the-secret-key) with `poetry run wave-new-secret-key` in the backend folder, and write it into the config file.
6. Create the data folder. The start command of the Quick Start stops with an error when the folder does not exist.
7. Start the backend and the frontend, each in its own terminal.
8. Open WAVE in your browser. With the commands of the Quick Start, the address is `http://localhost:3000`.

::: design
The deployment process includes the following steps:

**Prerequisites Check**:
- Verify Python 3.12+ installation
- Verify Node.js 22 LTS installation
- Verify Git 2.0+ availability

**Installation Steps**:
1. Install backend dependencies and package
2. Build frontend application bundle
3. Create the configuration file from the example shipped with WAVE and write the data folder location into it
4. Make the installation's own secret key with the documented key command and write it into the configuration file
5. Start the application server

Poetry 2 or later installs the backend. Node.js 22 must be 22.13 or later, and Node.js 24 or later works too. The README in the repository of WAVE has the commands.

The key command is `poetry run wave-new-secret-key`, run in the backend folder.

The README installs the frontend with `npm ci`, and starts the backend and the frontend as two servers. The data folder must exist before its start command runs. WAVE then opens at `http://localhost:3000`.
:::

## Where the config file is

::: basics
The config file is in the config folder, inside the folder where WAVE is installed. Each WAVE has one. To see its path, open 'Settings > WAVE Server'.

::: details
Each WAVE has one config file: `config/config.yaml`, in the backend folder of WAVE. WAVE finds it from its own installation folder, so it reads the same file, whatever folder you start it from.

To keep the file somewhere else, name it in the environment variable `WAVE_CONFIG_FILE`. Give the absolute path, because WAVE refuses a relative one. When you run several WAVEs, give each one its own file.

There are two ways to see which file is in use:

- Open 'Settings > WAVE Server'. The card 'Backend Server' shows the path in the row 'Config file'. You can copy the path there, but not change it.
- Read WAVE's own log. WAVE writes it to the terminal or the service that runs the backend, not to a file. At each start, one line gives the absolute path of the config file.

The example file `config.example.yaml` shows what you can set, with comments. It holds no secret key.

::: design
**REQ-4.7.15** One config file per WAVE

WAVE reads its settings from one config file. By default it is the file in the config folder of the folder WAVE is installed in; WAVE finds that folder from where its own code lives, never from the folder it was started from, so starting WAVE from another folder always reads the same file. An environment variable names another file instead, by absolute path, for deployments that keep their configuration elsewhere and for test stacks that each need a file of their own; a relative path is refused because it would depend on the folder WAVE was started from. There is one file per WAVE: no environment name selects among several.

The file is `config/config.yaml` in the backend folder, and the environment variable is `WAVE_CONFIG_FILE`. WAVE writes its own log to the output of the process that runs the backend, not to a file.

WAVE ships an example file that holds every setting at its default with a one-line comment, and an installation creates its config file from it ([Install WAVE](#install-wave)).

**Configuration file**: One file per WAVE, in a structured text format, holding the settings a deployment pins rather than passes at launch - the data folder among them - and the settings an admin changes in Settings, which WAVE writes back into it (REQ-4.7.15, REQ-4.7.16). WAVE finds it in its own installation folder, or at the absolute path an environment variable names; no environment name selects among several files. The environment-variable override of the data folder stays for deployments that place it at launch.

**REQ-6.1.5** Configuration file hierarchy

**One file, found from WAVE itself**: The file lives in the config folder of WAVE's installation folder, or wherever an environment variable names it by absolute path (REQ-4.7.15). Nothing selects among several files by an environment name; a deployment that runs several WAVEs gives each its own file.

**Example file**: WAVE ships an example that holds every setting at its default with a one-line comment; an installation creates its configuration file from it.

The example is `config/config.example.yaml`. It holds no secret key. Its data folder is `../data`, the folder `data` beside the config folder.
:::

## What the config file holds

::: basics
Some settings go into the file before WAVE starts, such as the data folder and the secret key. WAVE writes the others there when you click 'Save' in Settings.

::: details
WAVE reads the file when it starts. You write these settings into it yourself, before that:

| Setting | Name in the file | Environment variable | What it does |
|---|---|---|---|
| Data folder | `storage.base_path` | `WAVE_STORAGE_BASE_PATH` | Says where your work is. It is required. |
| Secret key | `security.secret_key` | `WAVE_SECRET_KEY` | Encrypts every stored secret. It is required. |
| Browser origins | `security.cors_origins` | `WAVE_SECURITY_CORS_ORIGINS` | Say from which web addresses a browser can call WAVE's API. With no address and no pattern set, WAVE refuses them all. |
| Pattern for browser origins | `security.cors_origin_regex` | `WAVE_SECURITY_CORS_ORIGIN_REGEX` | Accepts more web addresses, all that fit the pattern. The one in the example file accepts `http` addresses on localhost and in private networks. |
| Folder for recipe secrets | `security.secrets_input_dir` | `WAVE_MCP_SECRETS_DIR` | A folder on the WAVE host that [recipes](../13-ai-assistants/02-recipes.md) can read secrets from. |
| Details in error answers | `server.debug` | `WAVE_SERVER_DEBUG` | Sets whether the API's error answers give details. It is off by default. |

A name such as `storage.base_path` means the setting `base_path` in the section `storage`.

An edit of the file by hand counts from the next start. Settings shows the data folder, with a lock. You can read it there but not change it, because WAVE takes it when it starts.

You change these settings in WAVE, and 'Save' writes them into the file:

- The two log levels
- The defaults of the Workbench: the options that each Test or Function starts with there
- Secret masking
- The SSH lock and the default host key action
- The source of the public certificate authorities
- The proxy
- The MCP server
- The schedule of the periodic backup

So they stay after a restart, and the file always shows how this WAVE is set up. [Settings](index.md#how-a-save-changes-the-config-file) tells what a save changes in the file, and when WAVE refuses one.

::: design
**REQ-4.7.8** Application settings configuration

**Installation settings**: The config file holds what an installation fixes before WAVE starts: the data folder, the browser origins the API accepts, the secret encryption key, the server-side folder recipe secrets may be read from, and whether error responses carry detail. Values resolve from built-in defaults, then the config file, then the environment variables that name a setting, each overriding the one before it ([Which value WAVE uses](#which-value-wave-uses)). Settings shows the ones an admin needs to see read-only and lock-marked, because WAVE cannot change what it was started with (WSRV-2).

In the file, these are `storage.base_path`, `security.cors_origins`, `security.secret_key`, `security.secrets_input_dir` and `server.debug`. Their environment variables are `WAVE_STORAGE_BASE_PATH`, `WAVE_SECURITY_CORS_ORIGINS`, `WAVE_SECRET_KEY`, `WAVE_MCP_SECRETS_DIR` and `WAVE_SERVER_DEBUG`. An edit of the file by hand counts from the next start. A pattern for further browser origins is `security.cors_origin_regex` or `WAVE_SECURITY_CORS_ORIGIN_REGEX`. The pattern in the example file accepts `http` addresses on localhost and in private networks.

**Settings changed in WAVE**: The same file holds what an admin changes in Settings while WAVE runs (REQ-4.7.17): the two log levels, the Workbench defaults, secret masking, the SSH lock and default host key action, the public certificate authorities source, the proxy, the MCP server and the periodic backup schedule. A value the file does not hold takes its built-in default, and a section that sets only some of its values keeps the defaults of the others. Settings writes these values back into the file when the admin saves a page (REQ-4.7.16), so they survive a restart and the file stays the one place that shows how this WAVE is set up. They describe one WAVE and are never part of the shared work in the data folder.

**REQ-6.1.5**

**Written by Settings**: The file is read at startup and written back when an admin saves a settings page, changing only the saved settings and keeping the file's comments and layout (REQ-4.7.16), so it always shows how this WAVE is set up.
:::

## Which value WAVE uses

::: basics
Most settings have a default, which counts when the file does not hold them. A value in the file replaces the default. An environment variable for that setting replaces both.

::: details
WAVE takes each setting from three places. A later one replaces an earlier one:

1. The default that is built into WAVE.
2. The config file.
3. The environment variable that names the setting, when there is one. For example, `WAVE_LOG_LEVEL` sets 'WAVE Log Level'.

The data folder and the secret key have no default, so you must set both. When a section of the file sets only some of its values, the others keep their defaults.

Two more choices have an environment variable, but no setting in the file:

- `WAVE_STORAGE_ARTIFACTS_DIR` says where WAVE writes the artifacts of runs. By default, they go to the folder `artifacts` in the data folder.
- `WAVE_ADMIN_ALLOWED` allows [admin mode of the API](../../architecture/07-rest-api/05-system-and-admin.md#allow-admin-mode), whose requests can delete data. Admin mode is off by default, and a request must also turn it on.

The defaults are the safe choice. For example, a WAVE with no browser origins set accepts no browser origin, instead of all of them.

The README files of the backend and of the configuration list every environment variable, its setting and its default.

::: design
**Resolution order**: Settings resolve from three sources, each overriding the one before it: built-in defaults, the configuration file, and the environment variables that name a setting. Defaults are secure, so an installation that sets nothing refuses browser origins rather than accepting all of them.

**REQ-6.1.5**

WAVE has one configuration file per installation rather than a hierarchy of global and per-environment files. Built-in defaults are the base layer, the configuration file overrides them, and the environment variables that name a setting override the file; a setting the file does not hold takes its default, and a section that sets only some of its values keeps the defaults of the others.

Beyond [the secret key](#the-secret-key) and [the data folder](#the-data-folder), a deployment chooses the browser origins the API accepts, where execution artifacts are written, log verbosity, and whether the administrative surface exists at all. Anything the deployment does not state falls back to a default.

The place of the artifacts is `WAVE_STORAGE_ARTIFACTS_DIR`, by default the folder `artifacts` in the data folder. `WAVE_ADMIN_ALLOWED` allows admin mode of the API, which is off by default. A request must also turn it on. `WAVE_LOG_LEVEL` sets WAVE Log Level.

The concrete inventory - literal variable names, the settings each one reaches, coercion rules, and defaults - is operational reference material rather than architecture, and is maintained with the code it describes in the backend and configuration READMEs.
:::

## The secret key

::: basics
WAVE encrypts your stored secrets with a key. You make the key once, when you install WAVE. Do not change it in the file afterwards, or WAVE cannot read the stored secrets.

::: details
Every stored secret and credential is encrypted with the secret key. WAVE comes with no key, so you make one when you install WAVE.

WAVEs that share a [data folder](#the-data-folder) must all have the same secret key. A WAVE with another key does not start on that folder.

When you change the key by hand in the config file, WAVE can no longer read the secrets that it stored.

WAVE does not start when the key is missing, has the wrong form, or cannot open the stored data. When it is missing, the message names the key command. So you learn of the problem at the start, not in the middle of a run.

[The secret key](../07-secrets/02-secret-key.md) tells how to make the key, and what WAVE encrypts with it.

::: design
**What a deployment must supply**: Two settings have no default. The secret encryption key is made once per installation with the documented key command, since WAVE ships none, and every stored secret and credential is sealed under it. Editing it in the configuration by hand leaves the stored secrets unreadable. Startup fails loudly when the key is missing, malformed, or unable to decrypt existing data, rather than running in a state where runs stall on secrets that cannot be opened; when the key is missing, the message names the key command.

WAVEs that share a data folder must all have the same secret key: the data folder holds a check value that only this key opens.
:::

## The data folder

::: basics
The data folder holds your Tests, their test data and the results of your runs. You choose where it is when you install WAVE.

::: details
The data folder holds:

- Tests and your other saved work, with their versions
- Test data
- The list of [trusted SSH hosts](02-trusted-ssh-hosts.md) and the Additional [Certificates](03-certificates.md)
- The history of runs, and their artifacts

You set its location in the config file when you install WAVE. You cannot change it in WAVE, because WAVE takes it when it starts.

- **A relative path** starts at the folder of the config file, not at the folder that you start WAVE from. So you never get an empty WAVE because you started it from another folder.
- **The environment variable** `WAVE_STORAGE_BASE_PATH` can set the location when WAVE starts, in place of the file. It takes an absolute path only.

Without a location, WAVE does not start, and the message names the setting to add.

To see which folder is in use, open 'Settings > WAVE Server'. The card 'Backend Server' shows the absolute path in the row 'Data folder', and you can copy it. WAVE also writes the path to its log at each start, in the line after the config file.

::: design
**REQ-4.7.13** Data folder set at installation

The data folder holds the shared work of WAVE: the entities and their versions, test data, the trusted SSH hosts list and the Additional Certificates, together with the run history and artifacts WAVE writes. This WAVE's own settings are not in it; they live in the config file (REQ-4.7.17). Its location is a required setting of the config file, written there when WAVE is installed as a step of the installation instructions. A relative value starts at the folder that holds the config file, never at the folder WAVE was started from, so starting WAVE from another folder can never create an empty data folder and present an empty WAVE. The environment-variable override of the location stays for deployments that place the data folder at launch, and it takes an absolute path only.

When the location is not set, WAVE refuses to start and its message names the setting to add. At startup WAVE writes one log line naming the absolute path of the data folder in use. Settings > WAVE Server shows the same absolute path in the Backend Server card as a lock-marked, read-only and copyable Data folder row, because the data folder is fixed when WAVE starts and is not changed from within it (WSRV-10).

The data folder is the other setting with no default, beside [the secret key](#the-secret-key). Its location is written into the configuration file when WAVE is installed, and a relative value starts at the folder that holds that file, never at the folder WAVE was started from. Startup refuses to proceed without it, naming the setting to add, and logs the absolute path in use; Settings shows the same path read-only (REQ-4.7.13).
:::

## When WAVE does not start

::: basics
WAVE does not start with a config file that it cannot use. The message names the file, and the setting that is wrong.

::: details
WAVE does not start when it cannot use the config file. Each message names the file. These are the cases:

- The file is missing, or WAVE cannot read it.
- The text of the file has an error in its format. The message names the line and what is wrong there. It never shows a value from the file, because the value can be a secret.
- The file holds something other than settings with their values, such as a plain list.
- A setting has a value that WAVE cannot accept. The message names the setting.

WAVE also does not start without a location for the [data folder](#the-data-folder), or with a missing or wrong [secret key](#the-secret-key). It also refuses to start when the WAVE host [does not use UTF-8 for file names](05-wave-and-its-host.md#when-wave-does-not-start).

A section with an unknown name, such as a misspelled one, does not stop WAVE. WAVE ignores the section and writes a warning to its log. The warning names the file and the section.

::: design
**REQ-4.7.15**

WAVE refuses to start when the file is missing, cannot be read, does not hold a mapping of settings, or holds a setting it cannot accept, and its message names the file and the setting. For a file that does not parse, the message names the line and what the parser found there, in one line, and never quotes a value from the file: a value may be a secret. A top-level section WAVE does not know does not stop it from starting: WAVE ignores the section and writes one warning log line for each such section, naming the file and the section, so a misspelled section name shows in the log and is never taken for a setting that had no effect. At startup WAVE writes one log line naming the absolute path of the file in use, before the line naming the data folder, and Settings > WAVE Server shows the same path in the Backend Server card as a lock-marked, read-only, copyable Config file row beside the Data folder row (WSRV-11). Environment variables still override the settings they name, the log level among them (REQ-4.7.18).

WAVE also refuses to start when the WAVE host does not use UTF-8 for file names, as [WAVE and its host](05-wave-and-its-host.md#when-wave-does-not-start) says.
:::
