# SQL

::: basics
The SQL Block works with a database, such as PostgreSQL or Oracle. It runs SQL, calls a stored procedure or loads rows into a table. Later Blocks can use what the database answers.

Use it to put data into a database, or to check what a Test wrote there.

::: details
The SQL Block works with PostgreSQL, MySQL / MariaDB, Oracle, SQL Server and SQLite. The answer comes back as typed WAVE values. The Block runs on the WAVE host, on a [remote host and through an SSH tunnel](#remote-hosts-and-ssh-tunnels).

'Operation' picks what the Block does:

- **[Run SQL](#run-sql)** (the default): Runs one statement or a whole script.
- **[Call procedure](#call-a-procedure)**: Calls a stored procedure or a function.
- **[Load table](#load-a-table)**: Writes rows into a table of the database.

Each Block opens its own connection, does its work and closes it. To use the same database in several Blocks, duplicate the Block.

The database session ends with the Block. So a `USE`, a `SET search_path`, an `ALTER SESSION` or a temporary table works only in the script that holds it.

::: design
**REQ-3.4.1.6** SQL database operations

The SQL block runs SQL against one database from a test: a script, a stored procedure, or a table load. It works against PostgreSQL, MySQL / MariaDB, Oracle, SQL Server and SQLite, on WAVE, on a remote host and through an SSH tunnel, and it hands back what the database answered as typed WAVE values.

**Purpose and Locus**: One block, three operations picked on its Operation row: Run SQL, Call procedure and Load table (SQL-1). The database type is picked on the block too, and it selects the driver, the dialect the editor colors, checks and suggests, and the default port. There is no Connect operation and no session value: every block carries its own connection rows, typed in or bound from a database profile, opens its own connection, does its work and closes it. That is the only shape that runs everywhere, because on a remote host every block is its own process; an author who needs the same database in six blocks duplicates the block. A consequence the block's documentation states: session state does not carry from one block to the next, so a `USE`, a `SET search_path`, an `ALTER SESSION` or a temporary table lives only inside the script that made it, and a script that ends on such a statement is flagged with a warning (SQL-3).

**REQ-5.1.4** SQL databases via drivers

WAVE reaches SQL databases through one Python driver per database type, chosen so that the same block runs on the WAVE host, on a remote host and through an SSH tunnel: PostgreSQL, MySQL / MariaDB, Oracle, SQL Server and SQLite.
:::

## Connect to a database

::: basics
Pick the database type, then enter the host, the database, the user name and the password. For SQLite, pick a file instead. Blocks can share these values through a connection profile.

::: details
| Setting | What it holds |
|---|---|
| Database type | One of the five databases, PostgreSQL by default. It also sets the default port and the kind of SQL that the editor expects. |
| Host | The host of the database. Required. |
| Port | When it is empty, the default port: 5432 for PostgreSQL, 3306 for MySQL / MariaDB, 1521 for Oracle, 1433 for SQL Server. |
| Database | The name of the database, or the service name for Oracle. Required. |
| Username | The user name. Required. |
| Password | The password, a secret. |
| File | Only for SQLite, in place of the five settings above. Click 'Browse' to pick a file from [Test Data or Artifacts](../../guide/11-results/04-test-data.md#pick-a-file), or enter a path where the Block runs. |
| Timeout | The seconds for the whole Block, 300 by default. When they run out, WAVE cancels the running statement on the database. |
| Connect timeout | In 'Advanced'. The seconds to connect, 30 by default. |

The Block can read a SQLite file from Test Data but not change it. When no file is at the path that you enter, WAVE creates a new database there.

A database [connection profile](../../guide/12-connection-profiles.md#use-a-profile-in-a-block) can hold the host, port, database, user name, password, certificate settings and driver options. You set the rest on each Block: the database type, the checkbox 'TLS', both timeouts, 'Max rows', 'Batch size' and the SQLite file.

::: design
**REQ-3.4.1.6**

**Connection Rows**: The top rows stand ungrouped in the order Operation, Database type, Host, Port, Database, Username, Password, then the operation's own rows, then Timeout (SQL-8). Port left blank means the type's own default - 5432, 3306, 1521, 1433. Database is the database name, and on Oracle the service name. Password is a secret. Host, Database and Username are required, with one waiver: on Oracle a `dsn` key in Driver options stands in for Host and Database, so with a `dsn` set neither row is required and neither shows a required mark. The block declares this rule once, and the Block window's required marks, Save, the recipe check, Get Tables and the run all read it, so an Oracle block with a `dsn` and no Host or Database saves, validates, pulls its tables and runs, and MCP's get_block shows the waiver on the Host and Database rows. On SQLite a File row replaces Host through Password: a path chosen with Browse over Test Data and Artifacts, or a path where the block runs. The TLS / Certificates group holds a TLS toggle that takes no expression, because it decides which rows show: on, it reveals Verify Server Certificate, CA Certificate, Client Certificate and Client Key, the rows the HTTP block already has, whose files are given as a path, a `testdata://` or an `artifact://` reference, in Get Tables too (REQ-4.5.16); it is on by default on SQL Server only. Off means a plain connection: on PostgreSQL, whose driver would otherwise try TLS unasked, WAVE asks for none. With Verify Server Certificate on, a CA Certificate set on the block is the only certificate trusted, and with it blank the block trusts the Additional Certificates and the public authorities chosen in Settings (REQ-4.5.16). On every database, a Driver option that disagrees with the TLS rows - one that turns TLS off while the toggle is on, turns it on while the toggle is off, or changes the certificate or name check the trust rows set - fails the block before connecting, and on Oracle an address or protocol given in Driver options must agree with the TLS toggle too (REQ-3.4.1.19). Advanced holds Connect timeout (30 seconds), Max rows (10000, 0 for no cap) and Driver options, a name / type / value list handed to the driver under the driver's own names - the block's documentation lists the common ones per database, and on Oracle a `dsn` entry, a full connect descriptor or an Easy Connect string, replaces Host, Port and Database, while a bare TNS alias there is refused because WAVE never reads Oracle's network configuration on the WAVE host (REQ-3.4.1.19). Each row declares its type with the shared element type picker (text, whole number, decimal, true/false, list or map, REQ-3.1.3.19) and the driver receives the value as that type: SQLite's `cached_statements` declared a whole number arrives as the number 16, SQL Server's `readonly` declared true/false arrives as a boolean, and an application name `2024` declared text stays text. A row may instead hold an expression, whose result is the value. A database profile's Driver options field carries the same per-row types, and a block bound to the profile receives them. There is no pasted connection string: five databases have five formats and the password would sit inside it. Every database that accepts a program name is told WAVE, and an Oracle session uses the database's own time zone, never the WAVE host's (REQ-3.4.1.19). Failure Handling carries On error as everywhere. Timeout, 300 seconds, bounds the whole block: when it runs out the running statement is canceled on the database, not merely abandoned.

A new block starts with Run SQL on PostgreSQL, with Script Type on Source, Mode on Add and Verify Server Certificate on.

A SQLite file from Test Data opens read-only, and at a path with no file WAVE creates a new database.

**REQ-5.1.4**

**Connections**: Every block opens its own connection, does its work and closes it; there is no connection pool, no registry and no keepalive, because nothing persists a connection between blocks and a pool could not exist on a remote host where every block is its own process (SQL-1). Connect timeout bounds the handshake; Timeout bounds the whole block, and when it runs out the running statement is canceled on the database with that database's own cancel mechanism, so a runaway query does not keep running after the block has given up. Through an SSH tunnel the block dials the tunnel's far side the way Netcat does, by an implicit lookup of the open tunnel on the Local Port, and the TLS server-name check uses the far host. On Oracle the lookup also covers a `dsn` Driver option that names 127.0.0.1 or localhost on the Local Port, and WAVE makes the name check itself rather than leaving it to the driver, so the name checked is the one the block means: the far host through a tunnel, and none when Verify Server Certificate is off.

**Profile Binding**: The database profile carries what describes the target under the block's own names - host, port, database, username, password, the four trust rows and driver options - and nothing that is a choice or a per-request bound (SQL-14): the database type, the TLS toggle, the timeouts, Max rows, Batch size and the SQLite file stay on the block. A bound profile supplies values that the block's rows reference, as every profile binding does.
:::

### Driver options

::: details
'Driver options', in 'Advanced', passes more options to the driver, the program that talks to the database. Each row has a name, a type and a value:

- **Name**: The driver's own name for the option. The help page of the Block lists the common ones.
- **Type**: string, integer, float, boolean, array or map. The driver gets `16` as a number when you pick integer, and `2024` as text when you pick string.
- **Value**: A plain value, or an [expression](../../guide/06-variables/07-expressions.md) whose result is the value.

Two databases have special options:

- **Oracle**: `dsn` replaces 'Host', 'Port' and 'Database', which are then not required. It takes a full connect descriptor or an Easy Connect string.
- **SQLite**: `timeout`, the seconds to wait for a locked file, and `cached_statements`. WAVE refuses any other name before it opens the file.

WAVE never reads Oracle network files or their environment variables on the WAVE host. So it refuses a `dsn` that needs a lookup, and the message says what to use instead. This covers a TNS alias, a host and port with no service name, a directory address and the address of a configuration provider.

A database that accepts a program name gets the name `WAVE`, unless you set your own as a driver option. A session uses the time zone of the database, not of the WAVE host. For another time zone, set it in your SQL.

::: design
**REQ-3.4.1.19** SQL drivers read no WAVE host configuration

The SQL block's drivers never take configuration from the WAVE host, so a connection behaves the same from every WAVE host and every remote host.

**Oracle connect strings**: WAVE never resolves an Oracle TNS alias and gives the driver no configuration folder, so the Oracle network files on the WAVE host, and the environment variables that point at them, are never read. A Driver options `dsn` is refused before connecting when it is a bare alias, any other form the driver would itself look up as an alias (a host and port with no service name, for example), a directory address (LDAP), or a configuration provider address. Each refusal says what to use instead: Host, Port and Service name, or the full connect descriptor. A full descriptor or an Easy Connect string is accepted; everything the connection needs lives in the test. A `dsn` key in Driver options stands in for Host and Database, so the block's one declared required-row rule waives both rows while a `dsn` is set, wherever that rule is read: the Block window, Save, the recipe check, Get Tables and the run (REQ-3.4.1.6).

**Session time zone**: An Oracle session uses the database's own time zone, as PostgreSQL, MySQL / MariaDB and SQL Server sessions do, never the WAVE host's. A test that needs a specific zone sets it in its own SQL.

**Client identity**: Every database that accepts a program name receives WAVE - PostgreSQL's application name, MySQL / MariaDB's program name attribute, Oracle's program and SQL Server's application name - rather than the path of the Python running the block. The machine name and the account the drivers report stay as they are, because they are true facts a database administrator uses to trace a connection. A Driver options entry of the same name still wins.

**SQLite**: SQLite runs on WAVE's own bundled SQLite, the same version on every WAVE host and remote host, never on the library the machine's Python was built with. It travels to a remote host like the other compiled drivers (SQL-15), in a build for every remote platform the block supports, so a remote host needs no SQLite of its own. SQLite takes two Driver options, `timeout` (seconds to wait on a locked file) and `cached_statements`; any other name is refused before the file is opened. A placeholder that has no value fails its statement with a message that names the placeholder and how to give it one. The Connected log line names its version. The bundled build needs glibc 2.28 or newer, or musl 1.2; a block on a machine where it cannot be loaded is refused before connecting, with a message that names the machine and carries the loader's own words.

### The driver of each database

**REQ-5.1.4**

**Driver Model**: Each database type binds to one driver behind one operational interface the SQL block uses: connect with the block's rows and TLS material, split a script the way that database's own tool splits it, translate `:name` placeholders into the driver's own parameter form, run statements with typed values, read a result's columns and types into a WAVE table, cancel a running statement, call a procedure with in and out arguments, load rows in batches with that database's insert and upsert statements, and read the catalog of tables and columns. PostgreSQL's, MySQL's and SQL Server's drivers are pure Python; Oracle's driver, the TLS layer SQL Server's needs, and SQLite, which WAVE bundles as its own build rather than taking the interpreter's, are compiled. The choice follows the remotability rule as it now stands: a remote host has nothing installed on it, and a compiled driver travels with the run (SQL-15). MySQL 8's default password exchange over a plain connection needs a small RSA step its driver takes from a compiled package; WAVE supplies that step itself so the block never fails on it. Because SQLite is WAVE's own build, it never depends on how a machine's Python was built.

### The help page of the Block

**REQ-3.4.1.6**

**Documentation Page**: The block's documentation page carries one table per database type: how statements are separated, the placeholder form the DEBUG log prints, the boolean mapping, the statement Add or replace builds, the common Driver options, and what is not offered on SQLite. It also states that session state ends with the block, and how Call procedure returns rows on each database: a `SELECT` in the procedure on MySQL / MariaDB and SQL Server, a cursor handed back with `DBMS_SQL.RETURN_RESULT` on Oracle, and on PostgreSQL a function called with `SELECT * FROM` when `CALL` finds no procedure by that name.
:::

## TLS and certificates

::: basics
Turn on 'TLS' to encrypt the connection. It is already on for SQL Server.

::: details
The checkbox 'TLS', in the group 'TLS / Certificates', is on by default only for SQL Server. When it is off, the connection is plain. The checkbox takes no expression, and SQLite has no TLS.

When it is on, you see these settings:

| Setting | What it does |
|---|---|
| Verify Server Certificate | Checks the certificate and the name of the server. It is on by default. When it is off, WAVE checks neither. |
| CA Certificate | The only certificate that the Block trusts. When it is empty, the Block trusts the Additional Certificates and the public authorities chosen in [Settings](../../guide/14-settings/03-certificates.md#what-a-block-trusts). |
| Client Certificate and Client Key | The pair for mutual TLS. |

A trusted certificate can be a root or an intermediate one. For a certificate or a key, give one of these:

- The path of a file on the machine where the Block runs.
- A [`testdata://` or `artifact://` reference](../../guide/11-results/04-test-data.md#use-a-file-in-a-block), for a file in Test Data or in the artifacts of the run. A Block inside a [Remote Execution](../04-remote/04-remote-execution.md) refuses it.
- A variable, or the PEM text itself.

The file must [hold PEM text](../../guide/14-settings/03-certificates.md#certificate-files-in-a-block). [Get Tables](#get-tables) takes the same forms.

::: design
**REQ-5.1.4**

**TLS**: Encryption is a toggle on the block with the trust rows the HTTP block already has: Verify Server Certificate, CA Certificate, Client Certificate and Client Key (SQL-8). Each driver negotiates TLS with the database's own protocol-level handshake and WAVE's certificate trust rule (REQ-4.5.16): a CA Certificate set on the block is the only certificate trusted, a blank one trusts the Additional Certificates and the public authorities chosen in Settings, any trusted certificate, root or intermediate, completes a chain, verification can be turned off for a lab, in which case neither the chain nor the server name is checked on any database, Oracle included, and a client certificate pair gives mutual TLS. Driver options never loosen or replace these rows (REQ-3.4.1.19). With the toggle off the connection is plain; PostgreSQL in particular is asked for no TLS rather than trying it unverified. The toggle is off by default on PostgreSQL, MySQL, Oracle and SQLite, and on by default on SQL Server, which forces encryption unless told otherwise.

A certificate or key row also takes a variable or the PEM text itself. Inside a Remote Execution body, the block refuses a `testdata://` or an `artifact://` reference in these rows, because both name files on WAVE (REQ-4.5.16).
:::

### Driver options that disagree with TLS

::: details
No driver option can make the connection less secure than the TLS settings show. The Block fails before it connects when an option does one of these things, and [Get Tables](#get-tables) refuses it too:

- It turns TLS off while 'TLS' is on, or on while 'TLS' is off.
- It changes the check of the certificate or of the server name.

For Oracle, an address or a protocol in the driver options must also agree with 'TLS'.

The table lists what WAVE refuses. Other options are allowed, such as `ssl_version`, `use_sni` and Oracle's `wallet_password`. The message for a password option leaves out its value.

| TLS | Driver options refused | Message |
|------------|------------------------|---------|
| On | PostgreSQL `ssl_context` false; MySQL / MariaDB `ssl_disabled` true; SQL Server `enc_login_only` true | `{database} Driver option {option} '{value}' turns TLS off but TLS is on: turn TLS off with the TLS row instead` |
| On | PostgreSQL `ssl_context` true or null; MySQL / MariaDB `ssl` (any value), `ssl_ca`, `ssl_cert`, `ssl_key`, `ssl_key_password`, `ssl_verify_cert` false, `ssl_verify_identity` false; Oracle `ssl_context` (any value), `wallet_location`, `ssl_server_dn_match`, `ssl_server_cert_dn`, and inside a `dsn` the keys `SSL_SERVER_DN_MATCH`, `SSL_SERVER_CERT_DN` and `WALLET_LOCATION`; SQL Server `cafile`, `validate_host` false | `{database} Driver option {option} '{value}' changes the certificate check the TLS rows set: use CA Certificate and Verify Server Certificate instead`; for a key inside a `dsn`, `{option}` is the key as written there |
| On | Oracle `use_tcp_fast_open` true | `Oracle Driver option use_tcp_fast_open 'true' sends data before TLS starts but TLS is on: remove it` |
| Off | PostgreSQL `ssl_context` true; MySQL / MariaDB `ssl` (any value), `ssl_ca`, `ssl_cert`, `ssl_key`, `ssl_verify_cert` true, `ssl_verify_identity` true; Oracle `ssl_context`, `wallet_location`, `ssl_server_dn_match`, `ssl_server_cert_dn`; SQL Server `cafile`, `enc_login_only` true | `{database} Driver option {option} '{value}' uses TLS but TLS is off: turn TLS on, so the block's certificate rows apply` |

::: design
**REQ-3.4.1.19**

**Driver options and TLS**: No block connects less securely than its TLS rows show. On PostgreSQL, MySQL / MariaDB, Oracle and SQL Server, a Driver option that turns TLS off while the TLS toggle is on, that weakens, replaces or widens the certificate or name check while TLS is on, or that turns TLS on while the toggle is off, fails the block before anything connects, with reason Validation, in a run and in Get Tables alike. So a block never reaches the database unencrypted while its TLS toggle is on, never trusts other certificates than its rows say, and never falls back to the trust list of the machine it runs on while the toggle is off. `ssl_version`, `use_sni`, Oracle's `wallet_password` and every option not listed below stay allowed, because they do not undo what the rows promise; SQLite has no TLS. On Oracle, an address or a protocol given in Driver options must also agree with the TLS toggle: with TLS on, the address uses TLS throughout and the block's certificate rows apply to it; with TLS off it does not use TLS; one that disagrees is refused before anything connects, with a text of its own.

| TLS toggle | Driver options refused | Message |
|------------|------------------------|---------|
| On | PostgreSQL `ssl_context` false; MySQL / MariaDB `ssl_disabled` true; SQL Server `enc_login_only` true | `{database} Driver option {option} '{value}' turns TLS off but TLS is on: turn TLS off with the TLS row instead` |
| On | PostgreSQL `ssl_context` true or null; MySQL / MariaDB `ssl` (any value), `ssl_ca`, `ssl_cert`, `ssl_key`, `ssl_key_password`, `ssl_verify_cert` false, `ssl_verify_identity` false; Oracle `ssl_context` (any value), `wallet_location`, `ssl_server_dn_match`, `ssl_server_cert_dn`, and inside a `dsn` the keys `SSL_SERVER_DN_MATCH`, `SSL_SERVER_CERT_DN` and `WALLET_LOCATION`; SQL Server `cafile`, `validate_host` false | `{database} Driver option {option} '{value}' changes the certificate check the TLS rows set: use CA Certificate and Verify Server Certificate instead`; for a key inside a `dsn`, `{option}` is the key as written there |
| On | Oracle `use_tcp_fast_open` true | `Oracle Driver option use_tcp_fast_open 'true' sends data before TLS starts but TLS is on: remove it` |
| Off | PostgreSQL `ssl_context` true; MySQL / MariaDB `ssl` (any value), `ssl_ca`, `ssl_cert`, `ssl_key`, `ssl_verify_cert` true, `ssl_verify_identity` true; Oracle `ssl_context`, `wallet_location`, `ssl_server_dn_match`, `ssl_server_cert_dn`; SQL Server `cafile`, `enc_login_only` true | `{database} Driver option {option} '{value}' uses TLS but TLS is off: turn TLS on, so the block's certificate rows apply` |

`{database}` is the Database type's name (`PostgreSQL`, `MySQL / MariaDB`, `Oracle`, `SQL Server`) and `{value}` is the option's value as JSON text gives it: `true`, `false` or the string. A password option, such as MySQL / MariaDB `ssl_key_password`, is named without its value: `{database} Driver option {option} changes the certificate check the TLS rows set: use CA Certificate and Verify Server Certificate instead`. The block's documentation and the description of its Driver options row state the rule.
:::

## Run SQL

::: basics
Write the SQL in the Block, or pick a `.sql` file. Where a value goes, write a name such as `:order_id`, and give its value in 'Parameters'.

To check rows, put an [Assert](../02-controls/04-assert.md) after the Block. To wait for a row, put the Block in a [Wait Until](../02-controls/08-wait-until.md).

::: details
| Setting | What it does |
|---|---|
| Script Type | 'Source' (the default) takes the SQL that you write, and 'File' takes a `.sql` file. |
| SQL | Your SQL, for 'Source'. It opens in the [SQL editor](#write-sql-in-the-editor). It can also be an expression that gives the SQL text. |
| SQL File | A file from Test Data or Artifacts, which WAVE reads, or a path where the Block runs. |
| Parameters | The values for the [names in your SQL](#put-values-into-the-sql). |
| Stop on error | Decides what a [failing statement](#how-a-script-runs) does. On by default. |
| Max rows | In 'Advanced'. The most rows to keep from a result, 10000 by default. `0` keeps all rows. |

When a result has more rows than 'Max rows', the Block keeps the first ones and writes a warning to the run log. It does not fail. WAVE never adds `LIMIT`, `TOP` or `FETCH FIRST` to your SQL.

::: design
**REQ-3.4.1.6**

**Run SQL**: Script Type is Source or File, as on the Python block; Source opens the SQL in the shared Edit value sheet in a SQL mode, File takes a `.sql` file from Test Data or Artifacts, read on WAVE and sent along, or a path where the block runs. The SQL row also takes the expression toggle: in expression mode the row holds an expression whose result is the SQL text, and the `:name` placeholders in that text are still bound from Parameters. Values reach the SQL as bound parameters (SQL-2): the author writes `:name` where a value goes and lists the name and its value in Parameters. The statement and the values travel to the database separately, so quoting and escaping are never the author's problem, a number stays a number, empty text binds as empty text and a null value binds NULL (see REQ-3.1.3.22); one entry covers every use of the name, and the `:name` form is the same on all five databases. A placeholder with no entry fails the block before anything is sent, naming it. A table or column name, which no database can bind, varies through a `{{ }}` expression in the SQL text. A script is split the way the database's own tool splits it - `;` on every database but SQL Server, where only a `GO` line splits and each batch counts as one statement, and a `/` line after a PL/SQL block on Oracle - so a script pasted from psql, SSMS or SQL Developer runs unchanged, and its statements go in order (SQL-3). WAVE opens no transaction of its own: each statement commits on its own, and an author who wants a transaction writes BEGIN and COMMIT in the script. Stop on error, ticked by default, stops the script at the first failing statement and fails the block with that statement's error; unticked, every statement runs, each failure is a WARN line carrying the database's own text, the block passes, and when every statement failed it ends amber. Max rows caps what is kept from a result on the fetch side, without touching the SQL (SQL-4): the rows so far are kept and a WARN line says so. WAVE never injects LIMIT, TOP or FETCH FIRST.

On MySQL / MariaDB, a `DELIMITER` line changes what ends a statement, as in the mysql client.
:::

### Put values into the SQL

::: details
Write `:name` where a value goes, on all five databases. Then add the name and its value to 'Parameters'. This example needs one entry, `order_id`:

```sql
SELECT status FROM orders WHERE id = :order_id
```

One entry covers every use of its name. A name with no entry fails the Block before it sends anything.

WAVE sends the SQL and the values separately, so you add no quotes and escape nothing. A number stays a number, an empty text stays empty, and a [null](../../guide/06-variables/09-null.md) value becomes `NULL`.

The name of a table or a column cannot be a parameter. To change one, write a `{{ }}` expression in the SQL, as in a [template](../../guide/06-variables/08-templates.md).
:::

### How a script runs

::: details
WAVE splits a script as the database's own tool does, so a script from psql, SSMS or SQL Developer runs unchanged:

| Database | What ends a statement |
|---|---|
| PostgreSQL, SQLite | `;` |
| MySQL / MariaDB | `;`, or the separator that a `DELIMITER` line sets |
| Oracle | `;`, and a line with `/` after PL/SQL code |
| SQL Server | Only a line with `GO`. Each batch counts as one statement. |

The statements run in order, and each one commits on its own. For a transaction, write `BEGIN` and `COMMIT` in the script.

'Stop on error' decides what a failing statement does:

- **On**: The script stops there, and the Block fails with the error of that statement.
- **Off**: Every statement runs, and each failure is a warning in the run log. The Block passes, and shows amber when every statement failed.

A script that ends on a statement such as `USE`, `SET` or `ALTER SESSION` gives a warning, because the effect ends with the Block.
:::

### Check or wait for data

::: details
The Block returns what the table holds at that moment. It never waits by itself.

- **To check**: Compare 'Rows' or 'Row count' in an [Assert](../02-controls/04-assert.md). A number is compared as a number, not as text.
- **To wait**: Put the Block in a [Wait Until](../02-controls/08-wait-until.md#pick-the-wait-mode) in Retry mode. The Block runs again in every round until the condition is true.

::: design
**REQ-3.3.3.3** SQL database state checks

A database state check is a Run SQL block followed by the checks every other value gets. The block hands back Rows as a typed table and Row count as a number; Assert compares them, and Wait Until in Retry mode re-runs the block on every round until the condition comes true, which is how a test waits for a pipeline to land a row. The SQL block itself never waits or polls: a query returns what the table holds at that moment, its outputs land when the block ends, and waiting for data is the job of the control around it, so one waiting idiom serves every block (SQL-1). Because the values are bound and typed, a check reads the database's own numbers, dates and text rather than their string forms.
:::

## Call a procedure

::: basics
Enter the name of the procedure and its arguments. What it writes back is in the output 'Out values'.

::: details
| Setting | What it holds |
|---|---|
| Procedure | The name of the procedure or function, with its schema or package. |
| Arguments | The name and the input value of each argument, in the order of the procedure. For an argument that the procedure only writes, leave the value empty. Null and empty text work as in [Run SQL](#put-values-into-the-sql). |
| Out arguments | The names of the arguments that the procedure writes back. |

The output 'Out values' is a table with one row. It has a column for each out or in-out argument, with the type from the database.

A procedure can also return rows:

| Database | Where the rows come from |
|---|---|
| MySQL / MariaDB, SQL Server | A `SELECT` in the procedure. |
| Oracle | A cursor that the procedure hands back with `DBMS_SQL.RETURN_RESULT`. |
| PostgreSQL | A function. WAVE calls it with `SELECT * FROM` when `CALL` finds no procedure with that name. |

For a PostgreSQL function, name its OUT parameters in 'Out arguments' to get them in 'Out values'. 'Rows' then stays empty, and 'Out values' has the values of the first row. To get the rows, leave 'Out arguments' empty.

'Max rows', in 'Advanced', limits these rows as in [Run SQL](#run-sql).

SQLite has no procedures, so it does not offer this operation.

::: design
**REQ-3.4.1.6**

**Call procedure**: Procedure names the procedure or function with its schema or package. Arguments is a list in the procedure's own order whose entries are the parameter name and the input value; an argument value is a data field like a parameter value, so a null value binds NULL and empty text binds empty text. Out arguments names the arguments the procedure writes back (SQL-6). The call is built per database - a PL/SQL block with out variables on Oracle, `EXEC` with `OUTPUT` parameters on SQL Server, `CALL` with session variables read back on MySQL, `CALL` or `SELECT * FROM` on PostgreSQL - and uses named notation where the database has it. A PostgreSQL function is selected with its Arguments only; its OUT parameters named under Out arguments fill Out values the same way a procedure's out arguments do. SQLite has no procedures, so the operation is not offered there.

In Arguments, the value of an out argument stays empty.

When Out arguments names an OUT parameter of a PostgreSQL function, Rows stays empty and Out values has the values of the first row.

Max rows also limits the rows that Call procedure returns.
:::

## Load a table

::: basics
Load table writes many rows into a table that already exists. The rows come from a table variable, a CSV file or an Excel file. Columns match by name.

::: details
| Setting | What it does |
|---|---|
| Table | The rows: a table variable, or a CSV or Excel file from Test Data or Artifacts that you pick with 'Browse'. |
| Target table | The table of the database. It must exist, because WAVE creates no tables. |
| Mode | What happens to the rows that are already there, as the next table says. |
| Key columns | Only for 'Add or replace'. The columns that identify a row, with commas between them. When it is empty, WAVE uses the primary key of the table. |
| Commit each batch | Decides [what stays after an error](#batches-and-errors). Off by default. |
| Batch size | In 'Advanced'. The rows that WAVE sends at a time, 1000 by default. |

| Mode | What it does |
|---|---|
| Add (the default) | Inserts the rows. A key that already exists is an error of the database. |
| Add or replace | Updates each row whose key already exists, and inserts the others. On MySQL / MariaDB, any unique key of the table counts. With no key columns and no primary key, the load fails before it sends anything. |
| Overwrite | Empties the table with `DELETE`, then loads the rows. It never drops the table. |

WAVE compares the column names before it sends a row. A column of yours that the target table does not have fails the load at once, and the message names it. A column of the target table that you do not fill gets its default value.

In a CSV file, the first line names the columns, and an empty cell becomes `NULL`. From an Excel file, WAVE loads the first sheet.

The database converts the values to its own types. On Oracle and SQL Server, WAVE sends true and false as 1 and 0.

::: design
**REQ-3.4.1.6**

**Load table**: Table is the rows to load, a WAVE table variable or a CSV or Excel file from Test Data or Artifacts chosen with Browse; Target table must already exist, because WAVE creates no tables and the schema stays the DBA's (SQL-7). Columns match by name. Before any row is sent the target's columns are read from the database, so a WAVE column with no match fails at once by name and a database column with no match is left to its default. Values are bound with their types and the database converts them the way it converts any bound value; the one WAVE-side rule is that booleans become 1 and 0 on Oracle and SQL Server, which have no boolean type. A value the database refuses fails the load with the row number and the database's own text, `Row {n}: {database's own text}`; the database's text names the columns it refused, and a rule over several columns has no single column to name. Mode is Add (plain inserts; a duplicate key is the database's error), Add or replace (matching on Key columns, empty meaning the table's primary key, read from the database; a table with no primary key and no key columns fails before sending; on MySQL the database matches any unique key and the documentation says so) or Overwrite, which empties the table with DELETE and loads in the same transaction and never drops it. Commit each batch, off by default, makes every batch commit on its own and reveals Stop on error with the Run SQL semantics - ticked, a failed batch stops the load and fails the block with the earlier batches kept; unticked, the failed batch is skipped with a WARN line and the block passes, amber if every batch failed. Off, the whole load is one transaction across every batch: all rows or none. Batch size, 1000 under Advanced, is rows per round trip, never a commit.

Key columns takes column names with commas between them. The first line of a CSV file names the columns, and an empty cell becomes NULL. An Excel file gives its first sheet.

With Commit each batch on, Overwrite empties the table together with the first batch, so a later error does not bring the old rows back.
:::

### Batches and errors

::: details
When 'Commit each batch' is off, the whole load is one transaction, with the `DELETE` of 'Overwrite' in it: all rows or none. When it is on, every batch commits on its own, and you see 'Stop on error', which is on by default:

- **On**: A failed batch stops the load, and the Block fails. The earlier batches stay in the table.
- **Off**: WAVE skips a failed batch and writes a warning to the run log. The Block passes, and shows amber when every batch failed.

With 'Commit each batch' on, 'Overwrite' empties the table together with the first batch. A later error does not bring the old rows back.

When the database refuses a value, the message is `Row {n}: {database's own text}`, with the number of the row.
:::

## Write SQL in the editor

::: basics
The editor colors your SQL, checks it and suggests names while you type. Click 'Run' to run only this Block.

::: details
The editor colors the SQL of your database type. Press `Ctrl+F` to find and replace, `Ctrl+G` to go to a line and `F1` to see all [keys](../../guide/05-workbench/07-keyboard-and-mouse.md#keys-in-a-script-editor). To use `{{ }}` in the SQL, change the kind from 'Literal' to 'Template'.

Each time you pause, WAVE checks the SQL. It underlines and lists these problems:

- SQL that the check cannot read. WAVE does not look for this in SQL that holds `{{ }}`.
- A `:name` with no entry in 'Parameters', or an entry that the SQL does not use.
- A `{{ }}` expression with a problem.
- A script that ends on a statement whose effect ends with the Block.
- A table or column that is not in the list from [Get Tables](#get-tables). The list can be old, or an earlier Block can create the table.

All of them are warnings, and you can still save and run. The database decides in the run, and it can refuse SQL that passed the check.

The suggestions fit the place, with the keywords and functions of the database below them:

| Where you type | What the editor suggests |
|---|---|
| After `FROM`, `JOIN`, `INTO`, `UPDATE` or `table.` | Tables and their columns |
| After `:` | The entries of 'Parameters' |
| Inside `{{ }}` | The variables of WAVE |

'Run' runs this Block once with the SQL as it is in the editor. The button then changes to 'Stop', which cancels the statement on the database.

::: design
**REQ-3.4.1.6**

**The SQL Editor**: The SQL body opens in the shared Edit value sheet in a SQL mode (SQL-10): SQL coloring for the chosen database type in the sheet's existing highlight styles, `:name` placeholders in the variable color, line numbers, Kind Literal by default with Template opt-in for an author who needs `{{ }}`, and Format locked to SQL. The syntax check lives on the WAVE server and runs while typing: after each typing pause the whole script goes to the server once, the server parses it with a dialect-aware SQL parser set to the chosen database and answers the lines and messages, and an answer that arrives after further typing is discarded. It runs only on a body that holds no `{{ }}`, because a template is not SQL until it is expanded. Its findings, together with a `:name` that has no Parameters entry, a Parameters entry no placeholder uses, a `{{ }}` expression the expression field would flag, a script ending on a session-state statement and - once the tables are loaded - a table or column the catalog does not know, show as underlines and in the validation strip. They are warnings: they never block Save or Run, since the database is the judge on Run; an unknown table is amber because the catalog may be stale or the table may be created by an earlier block. Suggestions come in three kinds, each only in its place (SQL-11): tables and their columns where a name goes (after FROM, JOIN, INTO, UPDATE and after `table.`), the Parameters entries after `:`, WAVE variables inside `{{ }}`, with the database's keywords and functions underneath as the baseline. Run and Stop follow PYRUN-21 (SQL-13): Run executes this block once with the SQL as it sits in the editor; a running Run turns into Stop, and Stop cancels the statement on the database. The Python editor's Run has the same Stop.

**REQ-5.1.4**

**Editor Services**: Two services on the WAVE server back the SQL editor. The syntax check parses a script with a dialect-aware SQL parser set to the chosen database and answers the lines and messages of what it could not parse, treating `:name` as a value placeholder; it runs after each typing pause on a body that holds no `{{ }}` and its findings never block a save or a run (SQL-10). The parser is lenient by design - it is built to translate SQL, not to police it - so a script it accepts can still be refused by the database, and the database stays the judge on Run. The catalog read connects with the block's own rows and the same trust rule, lists the tables and views with their columns for the schema the connection lands in, disconnects, and is cached per connection while the workbench holds the test open. It reaches the database the way a run of the block would, through the SSH sessions the workbench holds open: a Host on the Local Port of a live SSH tunnel of the test goes through that tunnel, and a block inside a Remote Execution body goes through a port forward on the remote host's live SSH session, so the connection starts at the remote host; with no live session it fails at once and names the SSH blocks still to run. Each pull keeps a 30-second connect bound. It can be canceled while it connects or reads, a cancel while it connects closing the connection at once, and it never runs on its own (SQL-12).
:::

### Get Tables

::: details
WAVE reads the names of tables only when you ask. Click 'Get Tables' at the bottom of the editor, or pick 'Get tables from the database' in the suggestions where a table name goes. WAVE connects as the Block does, and reads the tables and views of the schema that the connection opens, with their columns.

| The button shows | What it means |
|---|---|
| `Connecting…`, then `Getting tables…` | WAVE is at work. Click the square to stop. |
| `Got {N} tables` | It worked. The text stays for three seconds, or until you type. |
| `Tables · {N}` | Click it to search the tables and to insert a name at the cursor. The arrow keys, `Home` and `End` move through the list. Click the refresh button beside it to read them again. |
| `Could not get tables. Try again` | It failed. A notice and the tooltip say why. Click to try again. |

WAVE keeps the list while the Test is open, and Blocks with the same connection share it.

The connection must work without a run:

- 'Host', 'Database' and 'Username' need a value. If one is empty, the message names it, such as `Host is required`. An Oracle `dsn` stands in for 'Host' and 'Database' here too.
- Use fixed values, variables of the environment or a profile. A value that an earlier Block sets exists only in a run.
- WAVE waits up to 30 seconds for the connection.

For a Block that uses an SSH tunnel or is inside a [Remote Execution](../04-remote/04-remote-execution.md), first use ['Run Current'](../../guide/09-run-and-debug/06-run-one-block.md#run-one-block) on the SSH Blocks. Get Tables then goes the same way as a run. If something is not open, you get one of these messages:

- `Run SSH Session Open and SSH Tunnel Open first, then try again`
- `Run SSH Tunnel Open first, then try again`
- `Run SSH Session Open first, then try again`, for a Block inside a Remote Execution

Inside a Remote Execution, the SSH server must allow port forwarding. If it does not, the message is `{ssh host} refused port forwarding, so WAVE cannot reach {host}:{port} from it`.

::: design
**REQ-3.4.1.6**

**Get Tables**: The catalog is never read on its own (SQL-12). Get Tables, a chip in the editor footer, and the same action as the first row of the suggestion list at a table position while nothing is loaded, connect with the block's own connection rows or bound profile, trusting server certificates by the block's own rule (REQ-4.5.16) and refusing the Driver options a run refuses with the same text, read the tables and views with their columns for the schema the connection lands in, and disconnect. The pull reaches what the run reaches, because it goes through the SSH sessions the workbench holds open: a Host of 127.0.0.1 or localhost on the Local Port of an SSH Tunnel Open block in the test goes through that live tunnel, with the TLS name check on the far host as in a run, and a block inside a Remote Execution body is pulled through a port forward on the remote host's live SSH session, so the connection starts at the remote host. Running the SSH blocks with Run Current opens those sessions. Before it connects, Get Tables checks the block's required rows by the same declared rule as the run, the `dsn` waiver included, and names the first blank one: `Host is required`, `Database is required` or `Username is required`. With nothing live the pull fails at once and its reason names only the blocks still to run: `Run SSH Session Open and SSH Tunnel Open first, then try again` when neither ran, `Run SSH Tunnel Open first, then try again` when the session is live but the tunnel is not, and `Run SSH Session Open first, then try again` inside a Remote Execution body whose remote host has no live session. A remote host whose SSH server refuses port forwarding fails the pull with `{ssh host} refused port forwarding, so WAVE cannot reach {host}:{port} from it`, where `{ssh host}` is the SSH Session Open block's Host row as resolved, without user or port, and `{host}:{port}` the block's own Host and Port. Each pull keeps the 30-second connect bound. While it runs the chip reads `Connecting…` then `Getting tables…` with a square Stop, named `Stop getting tables`, that cancels it; Stop while the pull is still connecting ends it at once, the chip returns to `Get Tables`, nothing is cached and no toast appears. Done, it reads `Got {N} tables` with a checkmark for three seconds or until the next keystroke, then settles to `Tables · {N}` with a refresh button beside it. Failed, the chip reads `Could not get tables. Try again`, and that visible text is the button's accessible name; a click tries again, and its tooltip and an error toast titled `Could not get tables` carry the reason. The result is cached per connection while the workbench has the test open, so blocks on the same database share one pull and never pull on an edit, and Refresh re-pulls the connection the editor is in. The Tables popover holds a search box, `Search tables`, that filters the loaded tables with their columns under each and inserts the chosen name at the cursor. Above 50 rows the popover draws only the rows in view, and scrolling, the arrow keys, Home, End and the filter still reach every table, the active row scrolling into view. A connection row whose value exists only at run time - set by an earlier block - cannot be resolved when the sheet is open, so the pull works when the connection is described by fixed values, Environment variables or a profile.
:::

## Outputs and failures

::: basics
The Block gives you the rows, their number and how many rows changed. When it fails, the message holds the words of the database. 'On error' decides what happens then.

::: details
Later Blocks can use these outputs, when you [store them in variables](../../guide/06-variables/10-block-outputs.md#store-an-output-in-a-variable):

| Output | Operations | What it holds |
|---|---|---|
| Success | All | Whether the Block succeeded. |
| Rows | Run SQL, Call procedure | For Run SQL, the rows of the last statement that returned rows, or an empty table. For Call procedure, the rows that the procedure returned. |
| Row count | Run SQL, Call procedure | The number of rows. |
| Rows changed | Run SQL, Load table | The rows that the whole script changed, or the rows that the load committed. |
| Out values | Call procedure | What the [procedure](#call-a-procedure) wrote back. |
| Error and Reason | All | The message and the kind of a failure, only with 'Record and continue'. |

A number stays a number. A date, and any other type that WAVE does not have, comes as text. A `NULL` becomes [null](../../guide/06-variables/09-null.md), and its column keeps its type.

'On error', in the group 'Failure Handling', decides what a failure during the run does:

- 'Fail the block' (the default): The Test stops, unless a [Try / Catch](../02-controls/06-try-catch.md) handles the error.
- 'Record and continue': The Block shows amber with 'Success' false, and the Test goes on.

With 'Record and continue', 'Reason' and 'Error' tell what failed:

| Reason | What happened | Message |
|---|---|---|
| `Unreachable` | The host, the port or TLS does not answer. | `Could not connect to {database type} at {host}:{port}: {driver's own text}` |
| `Unreachable` | WAVE cannot open the SQLite file, for example because its folder is not there. | `Could not open the SQLite file {file}: {SQLite's own text}` |
| `AuthFailed` | The database refused the login. | `Authentication failed for {user} at {host}: {database's own text}` |
| `DatabaseError` | The database refused a statement. | The code and the text of the database, unchanged |
| `Timeout` | The Block ran longer than 'Timeout'. | `Statement timed out after {n} seconds` |
| `Validation` | A certificate or key file is not PEM text. | `{Row label} is not PEM text: {path}` |
| `Validation` | A `:name` has no entry in 'Parameters'. | `Parameter '{name}' is used in the SQL but not defined` |
| `Validation` | A driver option [disagrees with TLS](#driver-options-that-disagree-with-tls). | One that names the option |
| `Unsupported` | The driver does not work on [this host](#what-a-remote-host-needs). | One that names the host |

When a statement fails, the run log gives its number and its first line.

::: design
**REQ-3.4.1.6**

**Outputs and Failure Handling**: Success is an output of every operation. Rows, a Table, and Row count are outputs of Run SQL (the last statement that returned rows, or an empty table) and Call procedure (rows the procedure returned). Rows changed is an output of Run SQL (the sum over the script) and Load table (rows committed). Out values, a one-row Table with a column per out or in-out argument typed as the database typed it, is an output of Call procedure - a table rather than a map for the reason Ping's Summary is one: it reads as a grid in the run log and the inspector (SQL-6, SQL-9). Column types follow the database's own; a type WAVE has no match for comes as text. A NULL in a result or in Out values becomes null, keeping the column's type (see REQ-3.1.3.23). Error and Reason appear under Record and continue.

A failure while the block runs follows On error and carries the reason shown (SQL-5):

| Failure | Message | Reason |
|---------|---------|--------|
| The host, port or TLS handshake does not answer | `Could not connect to {database type} at {host}:{port}: {driver's own text}` | Unreachable |
| A SQLite file cannot be opened: the file or its folder is not there, a Test Data file that does not exist included | `Could not open the SQLite file {file}: {SQLite's own text}`; a Test Data file that does not exist is named as typed | Unreachable |
| The login is refused | `Authentication failed for {user} at {host}: {database's own text}` | AuthFailed |
| The database refuses a statement: syntax, a missing object, a constraint, a permission | the database's own code and text, unchanged (`ORA-00942: table or view does not exist`) | DatabaseError |
| The whole block runs past Timeout | `Statement timed out after {n} seconds` (singular "second" when {n} is 1); the running statement is canceled on the database | Timeout |
| A CA Certificate, Client Certificate or Client Key file is not PEM text | `{Row label} is not PEM text: {path}`, for example `CA Certificate is not PEM text: /home/u/ca.der`, before anything connects (REQ-4.5.16) | Validation |
| A `:name` in the SQL has no Parameters entry | `Parameter '{name}' is used in the SQL but not defined`, before anything is sent | Validation |
| A remote host has no driver build for its Python, CPU or libc | `{host} cannot run {database type}: it has Python {x.y} on {cpu} / {libc}; WAVE carries {list}` | Unsupported |

The log names a failing statement by its number and first line, because a script may hold ten. Reaching Max rows is not a failure: the rows so far are kept and the log carries `Stopped after {n} rows (Max rows)` at WARN.

On error is Fail the block by default. With Record and continue, the block ends amber with Success false, and the test goes on.

**REQ-5.1.4**

**Errors**: The database's own words are never rewritten: a refused statement reaches the author as the database's own code and text, so that an error code found in the log can be looked up in one step. Connection failures, refused logins, timeouts, undefined placeholders and unsupported hosts each carry their own reason so that On error and a Try / Catch can tell them apart (SQL-5).
:::

### Lines in the Console

::: details
The [Console](../../guide/09-run-and-debug/07-console.md) shows these lines. The values of parameters and the contents of rows show only at the level DEBUG. Secret values never show.

::: design
**REQ-3.4.1.6**

**Console Output**: The run console receives these lines; parameter values and row contents are logged at DEBUG only and secret values never:

::: details design
| When | Level | Line |
|------|-------|------|
| Connected | INFO | `Connected to {database type} {server version} at {host}:{port}` |
| A statement finished | INFO | `Statement {i}: {rows} rows, {ms} ms` or `Statement {i}: {n} rows changed, {ms} ms` |
| A call finished | INFO | `Called {procedure}: {rows} rows, {n} out values, {ms} ms` |
| A statement failed under Stop on error off | WARN | `Statement {i} ({first line}) failed: {database's own text}` |
| A script ends on a session-state statement | WARN | `Statement {i} ({first word}) ends the script; its effect ends with the block` |
| Max rows reached | WARN | `Stopped after {n} rows (Max rows)` |
| Load table | DEBUG then INFO | the statement once in the database's placeholder form, then `batch {i}/{n}: {rows} rows`, then `{rows} rows into {table}, {s} s`; with Commit each batch on, a batch's line follows its commit, so a batch whose commit the database refuses writes none |
| A one-transaction load failed (Commit each batch off) and rolled back | INFO | `Transaction rolled back: 0 rows into {table}`, so batch lines already written never read as rows that landed |
:::

## Remote hosts and SSH tunnels

::: basics
The Block also works inside a Remote Execution and through an SSH tunnel. You install nothing on the remote host.

::: details
**Through an SSH tunnel**: Set 'Host' to `127.0.0.1` or `localhost`, and 'Port' to the 'Local Port' of an open [SSH tunnel](../04-remote/02-ssh-tunnels.md#use-the-tunnel-in-other-blocks). An Oracle `dsn` with such an address works too. With TLS, WAVE compares the certificate with the name of the host at the far end.

**On a remote host**: Inside a [Remote Execution](../04-remote/04-remote-execution.md), the Block has the badge `R` and runs on the remote host. WAVE brings the drivers in a [folder of its own](../04-remote/04-remote-execution.md#what-the-remote-host-needs) and removes them afterwards.

SQLite is a build of WAVE's own, with the same version on every host. The `Connected to` line in the Console names the version.

::: design
**REQ-3.4.1.6**

**Where the Block Runs**: The block is remotable and carries the R badge inside a Remote Execution body. A remote host has nothing installed on it (SQL-15): PostgreSQL's and MySQL's drivers travel as source like every other pure-Python dependency, and what exists only compiled - Oracle's driver, the TLS layer SQL Server's driver needs, and WAVE's own SQLite - travels with the run as the prebuilt build that fits the host's Python (3.10 to 3.14), CPU (x86_64, aarch64) and libc (glibc, musl), in the scratch directory the worker already owns and removes: the host's temp folder, or a hidden folder in the SSH user's home folder when the temp folder is mounted so that programs cannot run from it, so the block works on such a host too. A host outside that set fails the block at once with reason Unsupported, naming the host, the database type, what the host has and what WAVE carries. Each build needs a minimum glibc version, which comes from the build itself: WAVE's own SQLite needs glibc 2.28 or newer (or musl 1.2), Oracle's driver and SQL Server's TLS layer glibc 2.17. The host check reads the host's glibc version, and a host older than the build needs fails the block before the build is sent, with reason Unsupported and `<host> cannot run <database>: it has glibc <host version>; WAVE's build needs glibc <minimum> or newer`. A host where a build still cannot be loaded fails the block at once with reason Unsupported. SQLite is WAVE's own bundled build on the WAVE host and on every remote host, so a script meets the same SQLite version everywhere, and the Connected line names it. Through an SSH tunnel the block behaves as Netcat does: a Host of 127.0.0.1 or localhost on the Local Port of an open tunnel goes through that tunnel, and the TLS server-name check then uses the far host. On Oracle a `dsn` Driver option that names 127.0.0.1 or localhost on that Local Port goes through the tunnel the same way, with the name check on the far host.
:::

### What a remote host needs

::: details
PostgreSQL, MySQL / MariaDB, and SQL Server without TLS work on any remote host. The others need Python 3.10 to 3.14, an x86_64 or aarch64 CPU, and one of these C libraries:

| Database | C library |
|---|---|
| Oracle | glibc 2.17 or newer, or musl |
| SQL Server with TLS | glibc 2.17 or newer, or musl |
| SQLite | glibc 2.28 or newer, or musl 1.2 |

On another host, the Block fails before it connects, with the reason `Unsupported` and one of these messages:

- `{host} cannot run {database type}: it has Python {x.y} on {cpu} / {libc}; WAVE carries {list}`
- `{host} cannot run {database type}: it has glibc {host version}; WAVE's build needs glibc {minimum} or newer`

The reason is also `Unsupported` when the host fits but cannot load the driver. The message then names the host and the driver, and says why it did not load.

::: design
**REQ-5.1.4**

**Nothing Installed on a Remote Host**: The remote worker already learns the host's Python version before it runs; it also learns the host's CPU and libc. For each compiled driver WAVE keeps the prebuilt builds for Python 3.10 through 3.14 on x86_64 and aarch64 with glibc and musl, pushes the one build that fits over the same channel the bundle rides, unpacks it into the run's own scratch directory on the host, and removes it with the rest when the worker stops. Nothing is installed, no package manager runs, and the host is left as it was found. A host outside the carried set fails the block before connecting, naming what it has and what WAVE carries. A guard test parses every piece of third-party code carried as source at the oldest Python the bundle supports, so a driver update cannot silently raise the host requirement. A driver that cannot be loaded on the machine where the block runs fails the block as unsupported, with a message that names the machine and the driver and carries the loader's own words; nothing is dialed.
:::

::: design
## Design decisions

| ID | Decision |
|----|----------|
| SQL-1 | One block whose Operation row selects Run SQL, Call procedure or Load table, against one of five database types picked on the block: PostgreSQL, MySQL / MariaDB, Oracle, SQL Server, SQLite. There is no Connect operation and no session value: every block carries its own connection rows, typed or profile-bound, and an author who needs the same database twice duplicates the block. A held connection would earn a session only if something persisted it, and nothing does: each block opens its own connection, does its work and closes it, which is also the only shape that runs on a remote host where every block is its own process |
| SQL-2 | Values reach the SQL as bound parameters. The author writes `:name` where a value goes and lists the name and its value in Parameters; the statement and the values travel to the database separately, so quoting and escaping are never the author's problem, a number stays a number, empty text binds as empty text and a null value binds NULL. The `:name` form is the same on all five databases. A placeholder with no entry fails the block before anything is sent, naming the parameter. Names a database cannot bind - a table or column - vary through a `{{ }}` expression in the SQL text |
| SQL-3 | A script is split the way the database's own tool splits it: `;` on every database but SQL Server, where only a `GO` line splits and each batch counts as one statement, and a `/` line after a PL/SQL block on Oracle, so a script pasted from psql, SSMS or SQL Developer runs unchanged. Statements go in order. WAVE opens no transaction of its own: each statement commits on its own and BEGIN / COMMIT belong in the script, as in psql. Stop on error, ticked by default, stops the script at the first failing statement and fails the block with that statement's error; unticked, every statement runs, each failure is a WARN line carrying the database's own text, the block passes, and when every statement failed it ends amber. Rows holds the last statement that returned rows; Rows changed is the sum. A script that ends on a statement whose effect lives only in the session - USE, SET, ALTER SESSION, SET ROLE and their kin - is flagged with a warning that the effect ends with the block |
| SQL-4 | Max rows caps what the block keeps from a result, on the fetch side and without touching the SQL: 10000 by default, 0 keeps every row, and when the cap is reached the rows so far are kept and a WARN line says so. WAVE never injects LIMIT, TOP or FETCH FIRST; an author who wants the database to do the cutting writes it |
| SQL-5 | A failure follows On error and carries a reason: Unreachable when the host, port or TLS does not answer; AuthFailed for a refused login; DatabaseError for anything the database itself refuses, carrying the database's own code and text unchanged so that `ORA-00942` reads as `ORA-00942`; Timeout when the whole block runs past Timeout, at which point the running statement is canceled on the database; Validation for a placeholder with no entry, before anything is sent; Unsupported when the remote host has no driver build that fits. The log names the failing statement by its number and first line |
| SQL-6 | Call procedure takes the procedure's name with its schema or package, an Arguments list in the procedure's own order whose entries are the parameter name and the input value, and an Out arguments list naming the arguments the procedure writes back. Out values is a one-row table with a column per out or in-out argument, typed as the database typed it, for the same reason Ping's Summary is a table: it reads as a grid in the run log and the inspector. The call is built per database and uses named notation where the database has it. SQLite has no procedures, so the operation is not offered there |
| SQL-7 | Load table writes a WAVE table, or a CSV or Excel file from Test Data or Artifacts, into a database table that must already exist: WAVE creates no tables, so the schema stays the DBA's. Columns match by name; the target's columns are read from the database before any row is sent, so a WAVE column with no match fails at once by name and a database column with no match is left to its default. Values are bound with their types and the database converts; the one WAVE-side rule is that booleans become 1 and 0 on Oracle and SQL Server. The statement is printed once at DEBUG in the database's own placeholder form, then one line per batch. Mode is Add, Add or replace (matching on Key columns, empty meaning the table's primary key; on MySQL the database matches any unique key) or Overwrite, which empties the table with DELETE and loads in the same transaction and never drops it. Commit each batch, off by default, makes every batch commit on its own and reveals Stop on error with the Run SQL semantics; off, the load is one transaction across every batch, all rows or none. Batch size, 1000, is round trips, never commits |
| SQL-8 | The connection rows are Database type, Host, Port (blank means the type's default: 5432, 3306, 1521, 1433), Database (the service name on Oracle), Username and Password; on SQLite a File row replaces them. TLS is a toggle with no expression option, because it changes which rows show: on, it reveals Verify Server Certificate, CA Certificate, Client Certificate and Client Key, copied from the HTTP block; it is on by default on SQL Server only. Off is a plain connection: WAVE never negotiates TLS with the toggle off, PostgreSQL included. With Verify Server Certificate on, a CA Certificate set is the only certificate trusted; left blank, the block trusts the Additional Certificates and the public authorities chosen in Settings > Network > Certificates. Driver options, a name / type / value list under Advanced, goes to the driver under the driver's own names, each row as the type picked for it (the shared element type picker beside the expression toggle); Oracle's `dsn` there replaces Host, Port and Database, and a bare TNS alias there is refused, since WAVE never reads Oracle's network configuration on the WAVE host. There is no pasted connection string. Bounds: Connect timeout 30, Timeout 300 for the whole block, Max rows 10000, Batch size 1000. On every database a Driver option that turns TLS off while the toggle is on, turns it on while the toggle is off, or weakens, replaces or widens the certificate or name check the trust rows set is refused before connecting, reason Validation; on Oracle a Driver options address or protocol must also agree with the TLS toggle |
| SQL-9 | Outputs: Success on every operation; Rows and Row count on Run SQL and Call procedure; Rows changed on Run SQL and Load table; Out values on Call procedure; Error and Reason under Record and continue. Column types follow the database's own, and a type WAVE has no match for comes as text |
| SQL-10 | The SQL body opens in the shared Edit value sheet in a SQL mode: SQL coloring per database type in the browser, `:name` in the variable color; Kind Literal by default and Template opt-in; Format locked to SQL. The syntax check is server-side and runs while typing: after each typing pause the whole script goes to the server once, the server parses it with a dialect-aware SQL parser set to the chosen database and answers lines and messages, and a stale answer is discarded. It runs only on a body that holds no `{{ }}`. The parser is lenient by design, which is accepted because its findings are warnings: they underline and list, and never block Save or Run - the database is the judge on Run. The SQL row takes the {} expression toggle, the expression yields the SQL text, and `:name` parameters still bind. The SQL editor offers find and replace (Ctrl+F) and go to line (Ctrl+G) from the editor library, as PYRUN-18 gives them for Python. Its F1 help lists Autocomplete, Run, Save, Close, Toggle comment, Find and replace, Go to line, Indent / outdent and Undo / redo. |
| SQL-11 | Three suggestion kinds, each only in its place: tables and their columns where a name goes (after FROM, JOIN, INTO, UPDATE and after `table.`), the Parameters entries after `:`, WAVE variables inside `{{ }}`; keywords and functions underneath as the baseline |
| SQL-12 | The catalog is never pulled on its own. Get Tables, a chip in the editor footer, and the same action as the first row of the suggestion list at a table position while nothing is loaded, connect with the block's own connection rows and read tables and columns. The pull goes through the workbench's live SSH sessions as a run would: a Host on an SSH tunnel's Local Port through that live tunnel, a block inside a Remote Execution body through a port forward on the remote host's live session; with none live it fails at once, naming the SSH blocks still to run (`Run SSH Session Open and SSH Tunnel Open first, then try again`, `Run SSH Tunnel Open first, then try again`, `Run SSH Session Open first, then try again`). While it runs the chip reads `Connecting…` then `Getting tables…` with a square Stop, and Stop while connecting ends the pull at once and returns the chip to `Get Tables`; done, it reads `Got {N} tables` with a checkmark for three seconds or until the next keystroke, then settles to `Tables · {N}` with a refresh button beside it; failed, the chip reads `Could not get tables. Try again`, its accessible name, and the toast titled `Could not get tables` carries the reason. The result is cached per connection while the workbench has the test open, so blocks on the same database share one pull and Refresh re-pulls the one the editor is in. A search box in the Tables popover filters the loaded tables with their columns under each and inserts the chosen name at the cursor; above 50 rows the popover draws only the rows in view, and the filter and the keyboard reach every row |
| SQL-13 | Run in the editor follows PYRUN-21. A running Run turns into Stop, and Stop cancels the statement on the database rather than only abandoning the wait; the Python editor's Run has the same Stop |
| SQL-14 | The database profile carries what describes the target under the block's own names and nothing that is a choice or a per-request bound: host, port, database, username, password, verify_ssl, ca_cert, client_cert, client_key and driver_options. The database type, the TLS toggle, the timeouts, Max rows, Batch size and the SQLite file stay on the block |
| SQL-15 | A remote host has nothing installed on it. What is compiled - Oracle's driver, SQL Server's TLS and WAVE's own SQLite - travels with the run in the scratch directory the worker already owns and removes (the temp folder, or a hidden folder in the SSH user's home when the temp folder is mounted noexec), in the build that fits the host's Python (3.10 to 3.14), CPU (x86_64, aarch64) and libc (glibc, musl); a host outside that set fails the block at once, naming the host, the database type, what it has and what WAVE carries. WAVE's own SQLite needs glibc 2.28 or newer (or musl 1.2); a host where it cannot be loaded fails the block at once with reason Unsupported. The host check reads the host's glibc version, and a host below a build's minimum glibc fails the block with reason Unsupported before the build is sent. PostgreSQL and MySQL run on any host; SQLite is WAVE's own bundled build, so every WAVE host and remote host runs the same SQLite version. Through an SSH tunnel the block behaves as Netcat does: a host of 127.0.0.1 or localhost on the Local Port of an open tunnel goes through it |
:::
