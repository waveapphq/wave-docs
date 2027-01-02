# OpenSearch

::: basics
OpenSearch stores what an application writes while it works, such as log lines and events. The OpenSearch Block reads that data into a table. Use it to check what the application logged. It changes nothing in OpenSearch.

::: details
The OpenSearch Block reads what your application sent to an OpenSearch cluster: logs, events and counters. OpenSearch calls each entry a document. The Block works with OpenSearch 1.x, 2.x and 3.x.

The Block only reads. To keep a result as a file, give the table to a [CSV](../09-data/01-csv.md) Block.

'Mode' comes right after 'Query' and decides what you get:

- **Search** (the default) gives the matching documents, with the fields that you pick.
- **Aggregate** gives numbers that OpenSearch works out from those documents.

The window shows only the settings of that mode. Both modes have the same outputs, which you can [store in variables](../../guide/06-variables/10-block-outputs.md#store-an-output-in-a-variable):

| Output | What it holds |
|---|---|
| Success | Whether the Block succeeded. |
| Results | A table, with the documents or the numbers. |
| Total results | The exact number of matching documents, at any size. |
| Error, Reason | What [went wrong](#errors-and-warnings). They are there only with 'Record and continue'. |

::: design
**REQ-3.4.1.15** OpenSearch operations (query, index, bulk)

The OpenSearch block reads what the system under test sent to an OpenSearch cluster: log lines and events come back as a table of results, and numbers OpenSearch works out from them come back as a table too. It works against OpenSearch 1.x, 2.x and 3.x, on WAVE, on a remote host and through an SSH tunnel, and it hands back what the cluster answered as WAVE values.

**Purpose and Locus**: One block with no Operation row. A Mode row right after Query picks Search, which returns the matching documents with the fields the author picks, or Aggregate, which returns numbers OpenSearch works out from those documents; each mode shows only its own rows, and Mode takes no expression because it decides which rows show. The block is read-only. OpenSearch is where the application under test leaves its outcome - its logs, its events, its counters - and the block reads that outcome and writes nothing: it creates no index, loads no document, updates nothing and deletes nothing. Writing a file is not its job either: a Results table that should be kept as a file goes to the CSV block. WAVE reaches the cluster's REST port directly or over SSH, never through OpenSearch Dashboards. There is no Connect operation and no session value: every block carries its own connection rows, typed in or bound from an OpenSearch profile, opens its own connection, sends its requests and closes it, which is the one shape that runs the same everywhere. The block never waits or polls: a search answers with what the cluster holds at that moment, and waiting for a line to land is the job of a Wait Until around the block (REQ-3.3.2.2).

**REQ-5.1.2** OpenSearch REST API

WAVE reaches OpenSearch clusters through the cluster's REST API with a REST client of its own, so that the same OpenSearch block runs on the WAVE host, on a remote host and through an SSH tunnel. It talks to the cluster's REST port, usually 9200, directly or over SSH, and never through OpenSearch Dashboards.

**Client Model**: WAVE speaks OpenSearch's REST API over HTTP and HTTPS with its own client and no client library. The client does what the OpenSearch block needs and nothing more: send a search to an index pattern, asking for the matching documents in Search mode or only for the numbers in Aggregate mode, with the matching documents counted exactly; page past OpenSearch's 10,000-document window by continuing after the last document's sort values with the document ID as tiebreaker; read the answer into WAVE tables; read which indexes a pattern matches and the fields they hold; and end a search on demand. It is read-only: it has no call that writes, updates or deletes. The same client runs on the WAVE host and on a remote host, where it travels with the run as source and needs nothing beyond the Python the host already has, so nothing is installed on a remote host and the host is left as it was found. DQL is turned into Query DSL inside this client, where the block runs, because the field types the translation needs can only be read from where the block reaches the cluster. The index pattern is sent as written and OpenSearch resolves wildcards, comma lists, exclusions, aliases, data streams and date-math names on the cluster; WAVE resolves no pattern itself.

**Supported Clusters**: The block works against OpenSearch 1.x, 2.x and 3.x. Every call it makes has the same shape on all three lines, so it never asks the cluster for its version. API keys exist only on clusters that issue them. Elasticsearch is not a target: common calls may answer, and none is tested. AWS request signing is not offered; a managed domain that accepts a username and password works like any other cluster.
:::

## Connect to a cluster

::: basics
Type the address of the cluster in 'Cluster URL', such as `https://host:9200`. If the cluster needs a login, add a username and password, an API key or a token.

::: details
Each Block opens and closes its own connection. 'Cluster URL' is the address of the cluster, such as `https://host:9200`:

- An `https` URL uses TLS, and an `http` URL does not.
- Without a port, the Block uses 443 for `https` and 80 for `http`. A cluster usually listens on 9200.
- WAVE keeps a path in the URL, for a cluster behind a proxy.
- WAVE refuses a username or password in the URL.

The address of OpenSearch Dashboards does not work, and gives the error `This is the OpenSearch Dashboards address. The block needs the cluster address, usually port 9200`.

| Time limit | Default | What it covers |
|---|---|---|
| Timeout | 300 seconds | The whole Block, with all pages of a long result. |
| Connect timeout, in 'Advanced' | 30 seconds | The time to reach the host and set up TLS. |

After a timeout or a stop, the search ends on the cluster too. The Block does not repeat a failed request.

An optional [connection profile](../../guide/12-connection-profiles.md#use-a-profile-in-a-block) can hold the Cluster URL, the credentials and the certificate settings.

::: design
**REQ-3.4.1.15**

**Rows**: The top rows are Cluster URL, Index pattern, From, To, Query language, Query and Mode, shared by both modes, then the chosen mode's ungrouped rows, then Timeout, then the groups: Sort (Search only), Authentication, TLS / Certificates, Advanced and Failure Handling. Cluster URL is one address such as `https://host:9200`. The scheme decides TLS; a path prefix is kept, for a cluster behind a proxy mount; a URL with no port uses the scheme's default port, and the Unreachable error names the port it tried; credentials written inside the URL are refused. An address that answers as OpenSearch Dashboards gets the message "This is the OpenSearch Dashboards address. The block needs the cluster address, usually port 9200". The Authentication group, collapsed, holds Username, Password, API Key and Bearer Token with no mode picker: emptiness carries the meaning. Password, API Key and Bearer Token are sealed secrets. A username and password, an API key and a bearer token all travel in the one Authorization header, so more than one set fails validation with one message saying so; none set means an anonymous cluster or a cluster with security off; a value typed with its scheme word in front gets an amber note on the row. The group's footer line reads "How WAVE identifies itself to the cluster: a username and password, an API key, a bearer token, or none. A client certificate under TLS / Certificates can go with any of them." The TLS / Certificates group, collapsed and with no toggle because the URL already says whether TLS is on, holds Verify Server Certificate (on by default), CA Certificate, Client Certificate and Client Key, the rows the HTTP and SQL blocks already have, whose files are given as a path, a `testdata://` or an `artifact://` reference, in the field lookup too, with WAVE's certificate trust rule: a CA Certificate set on the block is the only certificate trusted, and a blank one trusts the Additional Certificates and the public authorities chosen in Settings (REQ-4.5.16); they are used only for an https URL, and filled on an http URL they show an amber note that they are not used. Advanced holds Time field (`@timestamp` by default) and Connect timeout (30 seconds). Failure Handling carries On error and Secrets work as on every block. Timeout, 300 seconds, bounds the whole block, paging included: when it runs out the search is ended on the cluster, not merely abandoned.

A new block starts in Search mode. With no port in the URL, the block uses 443 for https and 80 for http.

**REQ-5.1.2**

**Connections**: Every block opens its own connection, sends its requests and closes it; there is no connection pool, no connection manager, no keepalive between blocks and no failover list, because nothing persists a connection between blocks and a pool could not exist on a remote host where every block is its own process. A block names one cluster by one URL. Connect timeout, 30 seconds, bounds reaching the host and the TLS handshake. A failed request is not retried inside the block: it fails the block with its reason, and waiting or trying again is the job of a Wait Until around the block. Through an SSH tunnel the block dials the tunnel's far side the way SQL and Netcat do, by an implicit lookup of the open tunnel on the Local Port when the Cluster URL names 127.0.0.1 or localhost, and the TLS server-name check and the host the request names both use the far host, so a cluster behind a reverse proxy that routes by host name still answers. When Settings > Network > Proxy is on, a block on the WAVE host reaches the cluster through that proxy or directly, as the setting's route decision says for the cluster's address; through the proxy the connection is a tunnel the proxy opens so TLS stays end to end. A Cluster URL on a local address, an SSH tunnel's Local Port included, connects directly unless the setting sends local addresses through the proxy too; a block on a remote host never uses it (REQ-4.7.14).

**Profile Binding**: The OpenSearch profile carries what describes the cluster under the block's own names - the cluster URL, username, password, API key, bearer token and the four trust rows - and nothing that is a choice or a per-request bound: the index pattern, the time range, the query, the mode and its rows, the Time field and the timeouts stay on the block. There is no host and port pair; the URL carries both. A profile is never required: every row can be typed on the block, and a bound profile supplies values that the block's rows reference, as every profile binding does.

**Stop and Timeout**: Timeout, 300 seconds, bounds the whole block, paging included. Stop and Timeout shut the live connection down rather than only abandoning the wait, and OpenSearch ends a search whose connection closes, so a stopped or timed-out search does not keep running on the cluster. The same holds for Stop in the editor.
:::

### Authentication

::: details
In the group 'Authentication', fill in what your cluster accepts:

| What you fill in | When to use it |
|---|---|
| Username and Password | The cluster, or a managed domain, accepts a username and password. |
| API Key | The cluster issues API keys (OpenSearch 3.7 and later). |
| Bearer Token | You have a token, such as a JSON Web Token. |
| Nothing | The cluster is anonymous, or its security is off. |

With more than one of these, the Block fails before it sends anything. A client certificate can go with any of them.

'Password', 'API Key' and 'Bearer Token' are secret fields. Credentials never show in the run log or in an output. An amber note shows when a value starts with its scheme word, such as `Bearer`.

::: design
**REQ-5.1.2**

WAVE presents who it is in one of the ways OpenSearch's security layer accepts: a username and password, an API key on the clusters that issue them (OpenSearch 3.7 and later), a bearer token such as a JSON Web Token, a client certificate, or nothing at all for an anonymous cluster or one with security off. Username and password, API key and bearer token all travel in the one Authorization header, so more than one set fails validation with one message before anything is sent; a client certificate rides the TLS handshake and goes with any of them. There is no mode picker: which fields are filled decides. Credentials written inside the URL are refused, because a URL is not a sealed field. Every credential is a secret: never logged, never in an output.
:::

### Certificates

::: details
WAVE uses the group 'TLS / Certificates' only for an `https` URL. When you fill it in for an `http` URL, an amber note says that it is not used.

| Setting | What it does |
|---|---|
| Verify Server Certificate | Checks the certificate of the cluster. It is on by default. |
| CA Certificate | The certificate of your own authority, root or intermediate. When it is set, the Block trusts nothing else. |
| Client Certificate, Client Key | Show the cluster who you are, for mutual TLS. |

With 'CA Certificate' empty, the Block trusts the Additional Certificates and the public authorities chosen in [Settings](../../guide/14-settings/03-certificates.md#what-a-block-trusts). For a certificate or a key, give one of these:

- The path of a file on the machine where the Block runs.
- A [`testdata://` or `artifact://` reference](../../guide/11-results/04-test-data.md#use-a-file-in-a-block), for a file in Test Data or in the artifacts of the run. A Block inside a [Remote Execution](../04-remote/04-remote-execution.md) refuses it.
- A variable, or the PEM text itself.

The file must [hold PEM text](../../guide/14-settings/03-certificates.md#certificate-files-in-a-block). ['Get fields'](#pick-fields-from-a-list) takes the same forms.

::: design
**REQ-5.1.2**

**TLS**: The URL scheme decides: an https URL uses TLS and an http URL does not, so a lab cluster with security off works over plain http and there is no TLS toggle. TLS uses the four trust rows the HTTP and SQL blocks already have: Verify Server Certificate, on by default, CA Certificate for an internal authority, and Client Certificate with Client Key for mutual TLS. Verification follows WAVE's certificate trust rule (REQ-4.5.16): a CA Certificate set on the block is the only certificate trusted, a blank one trusts the Additional Certificates and the public authorities chosen in Settings, and any trusted certificate, root or intermediate, completes a chain. The handshake is standard TLS as the platform negotiates it, with no version or cipher rows. The trust rows are used only for an https URL; filled on an http URL they are not used, and the block says so with an amber note.

A certificate or key row also takes a variable or the PEM text itself. Inside a Remote Execution body, the block refuses a `testdata://` or an `artifact://` reference in these rows, because both name files on WAVE (REQ-4.5.16).
:::

## Choose the index and time range

::: basics
OpenSearch keeps documents in indexes. Type a name or a pattern such as `logs-*` in 'Index pattern'. 'From' and 'To' set the time range, which is the last 15 minutes by default.

::: details
OpenSearch keeps documents in indexes. 'Index pattern' is required, and matches the same indexes as in Dev Tools of OpenSearch Dashboards. It can be:

- One name, an alias or a data stream.
- A wildcard, such as `logs-*`.
- A list with commas. A minus in front of a name leaves it out.
- A name with a date in UTC, such as `<logs-{now/d}>` for the daily index of today.

Both modes read a time range, by default the last 15 minutes. Both ends belong to it. Expand 'From' or 'To' to pick a time:

| Tab | What you set |
|---|---|
| Absolute | A day and a time, or a timestamp that you type. |
| Relative | A number, a unit from seconds to years, and ago or from now, such as `now-15m`. It counts from the time of the search. You can round to the unit: 'From' goes to its start and 'To' to its end. |
| Now | The time of the search. |

With the `{x}` button, use a variable or an expression that gives a timestamp, epoch milliseconds, or a relative time such as `now-1h` or `now/d`.

- A timestamp without a time zone is in UTC, and a gray hint says so.
- A time in epoch seconds or after the year 9999 makes the Block fail. For seconds, multiply by 1000.
- When 'From' is later than 'To' or now, the Block runs, finds nothing and writes a warning.

'Time field', in the group 'Advanced', names the date field that holds the time. It is `@timestamp` by default.

::: design
**REQ-3.3.2.5** OpenSearch index pattern selection (wildcards, date math)

Index pattern is required and takes what OpenSearch takes: one name, a wildcard such as `logs-*`, a comma list, exclusions written with a leading minus, an alias, a data stream, or a date-math name such as `<logs-{now/d}>` for today's daily index. WAVE sends the pattern as written, encoded for the request, and OpenSearch resolves it on the cluster; WAVE keeps no pattern resolver of its own, so the block matches exactly what the same pattern matches in Dev Tools, and date math resolves in UTC as the cluster resolves it. A pattern that matches no index ends the block amber with a WARN naming the pattern rather than handing back an empty table that reads as a pass. Get fields shows what the pattern matches before the test runs, with daily indexes folded into their wildcard.

**REQ-3.3.2.3** Filter logs by time range

Every search, in either mode, reads a window on the Time field, `@timestamp` by default under Advanced; the Time field must be a date field of the matched indexes. From and To each show their value as written - `now-15m`, `now`, `2026-09-25T10:42:05Z` - and their expand opens a popover with three tabs, as OpenSearch Dashboards' date picker does, ending with Cancel and Save (FIELD-9): Absolute, with the shared calendar, a time of day and a box for a typed ISO timestamp; Relative, with a number, a unit from seconds to years, ago or from now, Round to the unit, and the resulting value such as `now-15m` shown underneath; and Now. From defaults to 15 minutes ago and To to now. With the expression toggle a row takes a variable or an expression instead, whose value is a timestamp, epoch milliseconds, or OpenSearch's own relative time such as `now-1h` or `now/d`. Relative time counts back from the moment the search runs. A timestamp with no zone is read as UTC, and the row shows a muted hint saying so; both ends are inclusive. A number that reads as epoch seconds is refused with "for seconds, multiply by 1000", and a time past the year 9999, the last date OpenSearch can search, such as `now+100000y`, fails before anything is sent with `{From or To} '{value}' is past the year 9999, the last date OpenSearch can search: use a nearer time`; a From later than To or later than now runs and logs a WARN, since the search can only find nothing. The run log states the window in UTC. In Aggregate the time slots of Group by time span the whole window, from From to To.

Rounding to the unit takes From to the start of the unit and To to its end.
:::

## Write a query

::: basics
The query picks the documents that you want, such as all errors. Write it in DQL, the language of the search bar in OpenSearch Dashboards.

::: details
The query filters the documents in both modes. 'Query language' has two choices:

| Query language | What you write |
|---|---|
| DQL (the default) | One line, as in the search bar of Discover in OpenSearch Dashboards: a field and a value, `and`, `or`, `not`, parentheses, ranges, wildcards, or whether a field exists. |
| Query DSL | The query part of a request in JSON, for what DQL cannot say. |

For example, `log.level: "ERROR" or message: "Batch complete"` finds an error or a final line. Write the name of a nested field with dots.

An empty 'Query' filters nothing, so the Block takes every document in the time range.

From a whole request in Query DSL, the Block keeps only the query part. The run log names what it dropped.

WAVE sets no limit on the length of an `or` or `and` chain. A limit of the cluster itself can still make the Block fail.

::: design
**REQ-3.3.2.6** OpenSearch field-based filtering and queries

**Query Languages**: Query language picks DQL, the default, or Query DSL. DQL, the language of Discover's search bar, covers everyday filters in one line: a field and a value, `and`, `or` and `not`, parentheses, ranges, wildcards and field existence, so a filter such as an error line OR the final info line is one DQL line and a line copied from Discover works unchanged. WAVE translates a DQL line into Query DSL with Dashboards' own rules. Query DSL covers what DQL cannot say and holds only the query part of a request; a whole request pasted into the row keeps only its query part, because what comes back and in what order is set by the block's own rows. The query string syntax and OpenSearch's SQL and PPL are not query languages of the block. The Query filters the documents in both modes: in Aggregate it picks the documents the numbers are worked out from.

An empty Query filters nothing, so the block takes every document in the time range.
:::

### Values in a query

::: details
Put a value in the query with `{{ }}`. WAVE writes it to fit its place, so it never changes what the query means:

| Where `{{ }}` stands | What WAVE sends |
|---|---|
| In DQL, inside quotes | The value as quoted text. |
| In DQL, outside quotes | One literal value, also with several words or an `or` in it. A `*` that you type beside it stays a wildcard. |
| In JSON, inside a string | The value as text of that string. |
| In JSON, on its own | The value in JSON form. A null value becomes `null`. |

Two values make the Block fail before it sends anything. The message names the `{{ }}`:

- A null value in DQL, or inside a string in JSON.
- In DQL outside quotes, a value with "not" in lowercase before a space, as in "cannot stop". Put the `{{ }}` inside quotes.

With the `{x}` button, an [expression](../../guide/06-variables/07-expressions.md) gives the whole query as text or, for Query DSL, as a map. WAVE does not adapt the values in such a query.

::: design
**REQ-3.3.2.6**

In text mode, `{{ }}` expressions are filled by default in the Query row, and each value is escaped for where it lands: inside a DQL quoted phrase it is quoted text; in DQL outside quotes it is one literal value however many words or operator words it holds, while a `*` the author typed beside it stays a wildcard; inside a JSON string it is JSON-escaped text; and standing alone as a JSON value it becomes that value in JSON form, a null value becoming JSON `null`. A null value inside quotes, in a JSON string or anywhere in DQL fails the block before anything is sent and names the `{{ }}` (see REQ-3.1.3.22). A trace ID or a user name from an earlier block can therefore never change what the query means. The one value DQL cannot hold outside quotes is a lowercase "not" followed by a space: DQL reads it as the NOT operator, even inside a word such as "cannot stop", and has no escape for it, so the block fails before sending anything and names the `{{ }}` to put inside quotes. A capital "Not" or "NOT" is escaped as usual.

**Expression Mode**: Query has the expression toggle. In expression mode the row holds an expression whose result is the query: DQL text, or for Query DSL a map or JSON text. The where-it-lands escaping applies to text mode only, because an expression builds the whole query itself.
:::

### The query editor

::: details
Expand 'Query' to open its editor. It suggests field names in DQL, and keys and their values in Query DSL. When you stop typing, it marks what looks wrong:

- **DQL**: a mistake, with the error text of Dashboards, and a field that the cluster does not know.
- **Query DSL**: an unknown key, a key that is there twice, and a value of the wrong kind. Comments are allowed.

These warnings never stop 'Save' or 'Run'.

'Run' runs only this Block, once, with the text in the editor. 'Stop' then ends the search, also on the cluster. Press `Ctrl+F` to find and replace, `Ctrl+G` to go to a line, and `F1` for all [keys](../../guide/05-workbench/07-keyboard-and-mouse.md#keys-in-a-script-editor).

::: design
**REQ-3.4.1.15**

Query opens in the shared Edit value sheet in a DQL mode built on the SQL editor: DQL coloring, `{{ }}` expressions in the variable color, line numbers, a FIELDS suggestion list wherever a field name goes, and for a field the cluster does not know an amber underline and a line in the validation strip. A DQL line is checked with the grammar Dashboards itself uses and reports Dashboards' own error text. WAVE sets no limit on the length of an `or` / `and` chain: a chain of a thousand ids built from a table runs, the editor check flags nothing, and a cluster's own clause limit, if one is hit, fails the run with OpenSearch's words. Query DSL opens in the same editor with JSON coloring and suggests keys, their allowed values and their descriptions from OpenSearch's published API specification; its check allows comments, as OpenSearch does, flags duplicate keys, and underlines an unknown query key or a value of the wrong kind. A Custom (JSON) stat opens in the JSON editor the same way. Checks and suggestions run on the WAVE server after each typing pause; their findings are warnings that never block Save or Run, since the cluster is the judge on Run. The editor footer carries the Fields chip, whose states are `Get fields`; `Getting fields…` with a Stop named `Stop getting fields`; `Got {N} fields` with a checkmark; `Fields · {N}` with a refresh button; and `Could not get fields. Try again`, where a click tries again. The failed text is the same one the field lists' footers show, and the chip's visible text is its accessible name. Run and Stop follow PYRUN-21 and SQL-13, as in the SQL editor: Run executes this block once with the text as it sits in the editor; a running Run turns into Stop, and Stop ends the search on the cluster.
:::

## Get documents with Search

::: basics
Search gives you one row for each matching document. Choose the columns in 'Fields'. The newest documents come first.

::: details
'Results' has one row for each matching document:

| Setting | Default | What it does |
|---|---|---|
| Fields | `@timestamp` | The columns of the table, in your order. An empty list gives the whole document as JSON text in one column, `_source`. |
| Max results | 10,000 | The most documents that 'Results' keeps. `0` keeps all. |
| Sort by, in the group 'Sort' | The Time field | Any sortable field. |
| Order, in the group 'Sort' | Newest first | 'Newest first' or 'Oldest first'. |

When more documents match than 'Max results' allows, 'Results' keeps the first ones in the sort order, and the run log warns you. For more than 10,000 documents, the Block reads page by page, and loses or repeats none.

'Results' shows the data like this:

- A nested object becomes one column for each field, in name order, such as `user.id` and `user.name`.
- An array is JSON text in its cell.
- A field that a document does not have is null.
- An empty table keeps its columns.

**Find a document by its ID**: Use the field `_id` in DQL, or the ID query of Query DSL. For an unknown ID, 'Total results' is 0 and the Block does not fail. To fail the Test, add an [Assert](../02-controls/04-assert.md).

::: design
**REQ-3.4.1.15**

**Search Mode**: Search reads the documents of the Index pattern (REQ-3.3.2.5) inside the From / To window on the Time field (REQ-3.3.2.3) that match the Query (REQ-3.3.2.6) and hands them back as Results (REQ-3.3.3.1). Its rows are Fields, an ordered list of the columns that come back, which opens with `@timestamp` and where every entry can be removed, empty meaning the whole document as one column; Max results, 10,000 by default and 0 for all, where past 10,000 the block pages through the matches in sort order behind the scenes; and the Sort group, closed by default, holding Sort by, the Time field by default or any sortable field, and Order, Newest first by default or Oldest first.

**REQ-3.3.2.6**

**Fields and Sort**: In Search, Fields picks the columns that come back, and Sort by and Order pick the order; nested fields are named with dots, as Discover names them. After Get fields, every field list offers the fields sorted by name from A to Z, and an `object` field that only holds sub-fields is left out, while its sub-fields stay.

**REQ-3.3.3.1** Retrieve JSON events from OpenSearch index patterns

**Results**: Search hands the matching documents back as the Results table, one row per document and one column per Fields entry in the order listed; since Fields opens with `@timestamp`, the time is the first column unless the author removes it. A nested object becomes dotted columns in name order, `user.id` beside `user.name`, as Discover shows them; an array is JSON text in its cell; a field a document lacks is a null cell. With Fields empty, Results holds the whole document as one column. An empty result keeps its columns, so a check on a column still finds it. Total results is the exact number of matching documents at any size.

**Max Results and Paging**: Max results, 10,000 by default, bounds how many documents Results keeps; 0 keeps them all. OpenSearch answers at most 10,000 documents to one request, so past that the block pages through the matches in sort order, continuing after the last document of each page with the document ID as tiebreaker, so no line is dropped or repeated when several share a timestamp. When Total results is larger than Max results, Results keeps the first documents in sort order and the log says `Kept N of M results (Max results)` at WARN.

With an empty Fields list, the one column is `_source`, and it holds the document as JSON text.

**REQ-3.3.3.6** Query OpenSearch documents by ID or search criteria

A document ID is one more field condition in the query, not a separate operation: `_id` is named in DQL like any other field, or in the Query DSL's ID query, and it combines with any other criterion. In Search the document comes back as a one-row Results table with Total results 1; an ID that is not there gives an empty table with Total results 0 and the block passes, so an Assert decides whether absence is a failure. Search criteria of any other kind go through the same Query row. Because the block searches, a document the application has just written is found after the cluster's next refresh, and a Wait Until around the block covers the gap.
:::

## Get numbers with Aggregate

::: basics
Aggregate gives you numbers, such as an average or the errors in each minute. You set them in a form and check them with an Assert.

::: details
Check the numbers with an [Assert](../02-controls/04-assert.md). For one count, check 'Total results' in either mode. For any other number, use Aggregate and check 'Results':

| Setting | Default | What it does |
|---|---|---|
| Group by time | Every 1 minute | Splits the range into slots of 10 or 30 seconds, 1, 5 or 15 minutes, or 1 hour. 'No' makes no slots. |
| Group by field | Empty | Splits the documents by the values of one field. |
| Top values | 10 | How many of the most frequent values get rows. A warning says how many documents this leaves out. |
| Stats | Count | The list of numbers that you want. |

::: design
**REQ-3.4.1.15**

**Aggregate Mode**: Aggregate asks OpenSearch to work out numbers from the same documents - the same Index pattern, window and Query - and hands back the numbers, not the documents behind them. Its rows are a plain form rather than pasted JSON: Group by time, Group by field with Top values, and Stats, the list of numbers wanted (REQ-3.3.3.2).

**REQ-3.3.3.2** OpenSearch statistics validation

**Two Kinds of Number**: The simplest statistic is Total results, which both modes give: the count of errors in a window is an error Query over that window followed by an Assert on Total results. Anything else - a count per minute, a sum, an average, a percentile, a unique count, how much a counter grew - is Aggregate mode, and it is checked the same way: the block hands back Results and Assert compares its cells.

**The Aggregate Form**: The author describes the numbers in a plain form. Group by time splits the window into time slots: No, or Every 10 seconds, 30 seconds, 1 minute, 5 minutes, 15 minutes or 1 hour, with Every 1 minute by default. Group by field, optional and picked from the field list, splits by that field's values, and Top values, 10 by default, sets how many of its most frequent values get rows; documents outside those values are left out and the log says how many at WARN. Stats is an ordered list that opens with one Count entry. Each entry reads in words, such as "Count" or "95th percentile of latency_ms", and opens a popover with Stat, Field and the column name the entry produces:
:::

### Choose the stats

::: details
Each entry in 'Stats' gives one column and reads in words, such as '95th percentile of latency_ms'. Open it to set the stat and its field. In these column names, `X` is the field:

::: details design
::: design
**REQ-3.3.3.2**

::: details design
| Stat | What it gives | Column name |
|------|---------------|-------------|
| Count | the number of matching documents; it needs no field | count |
| Sum | the sum of the field's values | sum of X |
| Average | the average of the field's values | average of X |
| Min | the lowest value of the field | min of X |
| Max | the highest value of the field | max of X |
| Percentile | the value below which the given Percent of the field's values fall; Percent is set on the entry | percentile 95 of X |
| Unique count | the number of distinct values of the field | unique count of X |
| Increase | how much a running total, such as a request counter, grew: each time slot counts the rise from the previous slot's highest value, the first slot with documents counts the rise inside it, and a slot where the counter restarted counts the rise from its own lowest value, so the drop at a restart is never counted | increase of X |

::: details
'Percent' is a number from 0 to 100, and starts at 95. 'Unique count' is approximate for a field with very many different values.

For anything else, pick 'Custom (JSON)' and write one OpenSearch aggregation as JSON. Its editor has the checks and suggestions of Query DSL. The column holds a number when the aggregation gives one value. For any other answer, such as that of `stats` or `terms`, it holds JSON text.

Give the column a name in 'Column name'. Without one, the name is `custom` and the place of the entry in the list, such as `custom 2`.

::: design
Custom (JSON), the last choice of Stat, takes one OpenSearch aggregation written as JSON for anything the list does not offer; it opens in the JSON editor with the same checks and suggestions as Query DSL.

Percent is a number from 0 to 100 and starts at 95. Unique count is approximate for a field with very many different values. A Custom (JSON) stat takes a Column name; when it is empty, the column is custom and the position of the entry, such as custom 2.
:::

### Read the table

::: details
'Results' has one row for each time slot, each field value, or each pair of the two. Without a group, it has one row. The time column and the value column have the names of their fields.

The time slots cover the whole range. A slot with no documents keeps its row:

- Count, Sum, Unique count and Increase show 0. Custom (JSON) does too when its aggregation gives one value. Otherwise its cell holds JSON text here too.
- Average, Min, Max and Percentile are empty (null). In an Assert or an expression, `max`, `min`, `sum` and `avg` skip these cells.

::: design
**REQ-3.3.3.2**

**Results in Aggregate**: Results has one row per time slot, one row per field value, or one row per slot and value pair when both groupings are set, and one row for the whole window when neither is. The time column is named after the Time field, the value column after the grouped field, and each stat adds one column. A time slot with no documents stays in the table rather than being left out, so a quiet minute stays visible: in it Count, Sum, Unique count, Increase and Custom (JSON) show 0, and Average, Min, Max and Percentile are empty (null), because no value exists to average or compare (OS-8). An Assert or expression over such a column reads the empty cells as the table rules say: `max`, `min`, `sum` and `avg` skip them (REQ-3.1.3.13). Total results is the exact number of matching documents; the run log shows only the summary line and any warnings, never the table.

A Custom (JSON) stat shows a number, and 0 in a slot with no documents, only when its aggregation gives one value. Any other answer, such as that of `stats` or `terms`, is JSON text in the cell, also in such a slot.

**Checking the Numbers**: Checks go through Assert on Results, such as the highest per-minute error count staying under a limit, and waiting for a number to reach a value is a Wait Until around the block, as for any other value.
:::

## Pick fields from a list

::: basics
Click 'Get fields', and WAVE reads the field names from the cluster. It then suggests them as you type.

::: details
Fill in 'Index pattern', then click 'Get fields' in the footer of the query editor or of a list of fields. WAVE connects with the settings of the Block or its connection profile, and only when you click.

Every setting that takes a field, and the editor, then offer the names from A to Z. A field that only holds other fields is not in the list. WAVE keeps the list while the Test is open. The footer of the editor shows what goes on:

- `Getting fields…`: The stop button ends the work at once.
- `Got {N} fields`, then `Fields · {N}`: The list is ready. The refresh button reads it again.
- `Could not get fields. Try again`: Click to try again. The tooltip and a notice give the reason.

'Get indexes', on 'Index pattern', lists the indexes, aliases and data streams that match your pattern. With no pattern, it lists all that your credentials can see. Daily indexes share one line, such as `logs-*, 412 indexes`.

WAVE reaches the cluster as a run does. It waits for the connection as long as 'Connect timeout' says, 30 seconds by default. When the Block uses an [SSH tunnel](../04-remote/02-ssh-tunnels.md) or is inside a [Remote Execution](../04-remote/04-remote-execution.md), that tunnel or SSH session must be open in the Workbench. If it is not, the notice names the Blocks to run first, as for [Get Tables](01-sql.md#get-tables). The remote host must also allow port forwarding.

::: design
**REQ-3.4.1.15**

**Get Fields**: Get fields, the counterpart of the SQL block's Get Tables, connects with the block's own connection rows or bound profile, trusting certificates and using the Proxy setting the way the block does, reads which indexes the Index pattern matches and the fields they hold with their types, and disconnects. It runs only when the author clicks for it. Like Get Tables, it reaches what the run reaches through the SSH sessions the workbench holds open: a Cluster URL on 127.0.0.1 or localhost at the Local Port of an SSH Tunnel Open block in the test goes through that live tunnel, with the TLS name check and the host the request names on the far host, and a block inside a Remote Execution body is pulled through a port forward on the remote host's live SSH session, so the connection starts at the remote host. With nothing live it fails at once and names only the blocks still to run, with the texts Get Tables uses (REQ-3.4.1.6); a remote host that refuses port forwarding is named the same way, with the host and port of the Cluster URL. Each pull keeps a 30-second connect bound. Stop on the busy chip, which keeps showing `Getting fields…` while it connects, ends the pull at once, also while it is still connecting: the chip returns to `Get fields`, nothing is cached and no toast appears. The result is one field list per connection, sorted by field name from A to Z and without the `object` fields that only hold sub-fields, cached while the workbench has the test open, and it is offered first on Time field, Fields, Sort by, Group by field and a stat's Field, and in the editor. Above 50 rows a suggestion list draws only the rows in view, and scrolling, the arrow keys, Home, End and typing to filter still reach every field, the active row scrolling into view. While a pull runs a list's footer reads `Getting fields…` or, on the Index pattern row, `Getting indexes…`; failed, it reads `Could not get fields. Try again` or `Could not get indexes. Try again`. A field list needs an Index pattern: while the row is blank, those rows and the editor pull nothing and say so. The Index pattern row offers the same pull as Get indexes: the indexes, aliases and data streams the pattern matches, or every index the credentials may see while it is blank. Daily indexes fold into their wildcard, so a pattern matching 412 dated indexes reads `logs-*, 412 indexes` rather than 412 lines. A failed pull raises one error toast with the reason, titled `Could not get fields` for Get fields, and the failed chip's tooltip carries the same reason; a refusal to list every index is said in plain words, and a refusal to read the pattern names the pattern in plain words before OpenSearch's own text.
:::

## Wait for a log line

::: basics
A search does not wait, and a new line shows up after about a second. To wait for one, put the Block inside a [Wait Until](../02-controls/08-wait-until.md).

::: details
A search answers with what the cluster holds at that moment. A new document shows up after the next refresh of the cluster, about a second by default. To wait for one, put a Search in the retry branch of a [Wait Until](../02-controls/08-wait-until.md#pick-the-wait-mode) in Retry mode.

To collect all lines up to the final line of the application, use two Searches:

1. Early in the Test, save the start time in a variable with a [Python](../06-system/02-python.md) or [Shell Script](../06-system/01-shell-script-and-shell-exec.md) Block. An expression has no clock.
2. Add a Wait Until in Retry mode. In its retry branch, add a Search for an error line or the final line.
3. In this Search, set 'From' to the start time, 'Order' to 'Oldest first' and 'Max results' to 1. In 'Fields', add what tells the two lines apart.
4. In the condition of the Wait Until, check 'Total results'.
5. Add an [If / Else](../02-controls/02-if-else.md) on the level of the line.
6. Add a [Delay](../02-controls/09-delay.md) of a few seconds, for lines that are still on their way.
7. Add the second Search with 'Max results' at 0. Set 'From' to the start time, and 'To' to the time of the line that the first Search found.

A relative 'From' such as `now-15m` can match lines from before the Test started.

::: design
**REQ-3.3.2.2** Collect logs from OpenSearch with query filtering

A log collection is a Search: an Index pattern for where the application's logs land, a From / To window, a Query that picks the lines, the Fields that matter as columns, and an order by time. The lines come back as the Results table; the run log shows only the summary line and any warnings. The block writes no file: to keep every line of a long test as a file in Artifacts, Results goes to the CSV block.

**Waiting Is the Control's Job**: The block never waits for data; a Wait Until in Retry mode re-runs a Search in its retry sub-flow on every round until its condition comes true, the same idiom every block uses. A document becomes searchable only after the cluster's next refresh, about a second by default, so a line the application just wrote may be missing from a search sent at the same moment; the wait absorbs that.

**Wait, Then Collect**: To collect every line up to the application's final line without re-reading every line on every round, the pattern is two Searches. The Search inside the Wait Until's retry sub-flow looks only for the final line - a Query such as an error line OR the final info line, the Fields that tell them apart, Oldest first, Max results 1 - so each round costs one small answer, and the wait's condition checks Total results. An If/Else on the found line's level branches the error path from the success path. A short Delay, a few seconds, lets lines still on their way land. Then one collecting Search with Max results 0 reads the whole window, from the test's start to the final line's timestamp taken from the first Search's Results. WAVE expressions have no clock, so the test's start is captured by the author with a Python or Shell block early in the test and handed to From as a variable; a relative From such as `now-15m` could match lines from before the test started.
:::

## Errors and warnings

::: basics
The Block fails when it cannot connect or when OpenSearch refuses the query. It turns amber when the cluster does not know a name that you typed.

::: details
'On error', in the group 'Failure Handling', decides what a failure does:

- 'Fail the block' (the default): The Test stops, unless a [Try / Catch](../02-controls/06-try-catch.md) handles the error.
- 'Record and continue': The Block shows amber with 'Success' false, and the Test goes on.

With 'Record and continue', 'Error' holds the message and 'Reason' holds one of these:

| Reason | When it happens | What the message tells you |
|---|---|---|
| `Unreachable` | The host, the port or TLS does not answer. | The host and the port that WAVE tried. |
| `AuthFailed` | The cluster refuses who you are: a 401, or a 403 security error. | The words of OpenSearch, such as `HTTP 401: Unauthorized`. |
| `RequestFailed` | OpenSearch refuses the request, such as a query on a field of the wrong type. | The words of OpenSearch. When all shards failed, also the query as WAVE sent it. |
| `Timeout` | The Block runs longer than 'Timeout'. | How long it ran. |
| `Validation` | A setting cannot work. | The setting, and what to change. |

`Validation` also covers a mistake in the query, an empty entry in 'Fields', and a Time field that is not a date. A certificate or key that is not PEM text gives a message such as `CA Certificate is not PEM text: {path}`. WAVE finds most of these before it sends anything.

::: design
**REQ-3.4.1.15**

**Outputs and Failure Handling**: Both modes have the same outputs: Success; Results, a Table, holding the documents in Search and the numbers in Aggregate; and Total results, the exact number of matching documents at any size. Error and Reason appear under Record and continue. Every run checks the Index pattern and every field the rows name against the cluster's field list for the pattern, because a search that quietly finds nothing reads as a pass (REQ-3.3.2.6). Two outcomes end the block amber rather than failed, each with a WARN line naming the cause: an Index pattern that matches no index or a named field the cluster does not know, and partial results, where some shards failed or the search timed out on the cluster. A Time field that is not a date field fails the block. Reaching Max results is not a failure: Results keeps the first documents in sort order and the log says so at WARN. Neither is Top values leaving documents out of the groups: the log says how many at WARN.

A failure while the block runs follows On error and carries the reason shown:

| Failure | Message | Reason |
|---------|---------|--------|
| The host, the port or the TLS handshake does not answer | names the host and the port it tried, with the network's own text | Unreachable |
| The cluster refuses who WAVE is: any 401, including the security layer's plain-text Unauthorized, or a 403 security exception | OpenSearch's own words: the error's type and reason, or for a plain-text answer its status and first line, such as `HTTP 401: Unauthorized` | AuthFailed |
| OpenSearch refuses the request: a query it cannot parse, a field of the wrong type for the query, a setting it rejects | OpenSearch's own words: the type and reason of the error's first root cause; when all shards failed, OpenSearch's summary, then the first root cause and the query as sent | RequestFailed |
| The whole block runs past Timeout | says how long it ran; the search is ended on the cluster | Timeout |
| The rows cannot make a request: a filled `{{ }}` value broke the query, a Query that does not parse, an empty Fields entry or a Stats entry that cannot work, settings that conflict such as more than one credential set, credentials inside the URL, a From or To in epoch seconds, a From or To past the year 9999, a CA Certificate, Client Certificate or Client Key file that is not PEM text; or the cluster's first answer shows a Dashboards address or a Time field that is not a date | names the row and what to change, before anything is sent except for the two the cluster's answer shows; a time in epoch seconds says "for seconds, multiply by 1000"; a far-future time says `{From or To} '{value}' is past the year 9999, the last date OpenSearch can search: use a nearer time`; a file that is not PEM text names its row: `CA Certificate is not PEM text: {path}`, `Client Certificate is not PEM text: {path}` or `Client Key is not PEM text: {path}`, and a Get fields or Get indexes pull with that file fails with the same text | Validation |

Stop and Timeout shut the live connection down, and the search ends on the cluster rather than running on after the block has let go of it.

On error is Fail the block by default. With Record and continue, the block ends amber with Success false, and the test goes on.

**REQ-5.1.2**

**Errors**: OpenSearch's own words are never rewritten, so a type and reason found in the log can be looked up in one step. The author sees them whatever shape the answer takes: the standard error envelope as the type and reason of its first root cause, a plain-text body such as the security layer's refusal as its HTTP status and first line (`HTTP 401: Unauthorized`), and an empty body as its HTTP status. When all shards failed, the error carries the first root cause and the query as sent, so a DQL line OpenSearch refused shows what it became. Each class of failure carries its own reason so that On error and a Try / Catch can tell them apart: Unreachable when the host, the port or the TLS handshake does not answer, naming the host and the port tried; AuthFailed for a 401, or a 403 security exception; RequestFailed for anything else OpenSearch refuses; Timeout when the block runs past its Timeout; and Validation when a filled value cannot work: most of these checks run before anything is sent, while a Dashboards address and a Time field that is not a date are known only from the cluster's first answer. Partial results are not a failure: a search where some shards failed or that timed out on the cluster ends the block amber with a WARN.
:::

### When the Block turns amber

::: details
OpenSearch gives no error for an unknown field. So each run checks the index pattern and every field that you name. The Block turns amber, but does not fail, in these cases:

- The index pattern matches no index.
- The cluster does not know a field.
- The results are incomplete, because some shards failed or the search timed out on the cluster.

A warning in the run log names the cause.

::: design
**REQ-3.3.2.6**

**No Silent Zeros**: OpenSearch answers a filter on a field it does not know with no results and no error, so every run checks the Index pattern and every field that the Query, Fields, Sort by, Time field, Group by field and the stats name against the cluster's field list for the pattern. A pattern that matches nothing or a field the cluster does not know ends the block amber with a WARN naming it.
:::

### What the run log shows

::: details
The [Console](../../guide/09-run-and-debug/07-console.md) shows these lines. The documents and numbers are only in 'Results'.

::: design
**REQ-3.4.1.15**

**Console Output**: The run console receives these lines and no result data: the documents and numbers are in Results. Credentials and secret values are never logged.

::: details design
| When | Level | Line |
|------|-------|------|
| A run finished | INFO | one line with the index pattern, the window in UTC, the total results, the results kept (Search) or the rows (Aggregate) and the duration |
| Max results reached | WARN | `Kept N of M results (Max results)` |
| Top values left matching documents out of the groups | WARN | how many documents fall outside the kept values |
| The Index pattern matched no index, or a named field is unknown to the cluster | WARN | names the pattern or the field; the block ends amber |
| Partial results | WARN | the failed shards, or that the search timed out on the cluster; the block ends amber |
| From is later than To, or later than now | WARN | names both ends in UTC |
| A whole Query DSL request was pasted into Query | INFO | `Query: kept only "query" from the pasted request; dropped ...`, naming the dropped keys |
| Every request to the cluster | DEBUG | the method, the path and the body exactly as sent; never a header |
| A failure under Record and continue | WARN | `Search failed (Reason): message` or `Aggregate failed (Reason): message` |
:::

## Proxy, tunnels and remote hosts

::: basics
When WAVE cannot reach a cluster directly, use an SSH tunnel, or put the Block inside a Remote Execution.

::: details
- **Tunnel**: For a cluster behind an [SSH tunnel](../04-remote/02-ssh-tunnels.md#use-the-tunnel-in-other-blocks), use `127.0.0.1` or `localhost` in 'Cluster URL', with the Local Port of the open tunnel. WAVE checks the certificate for the host at the far end, and the request names that host too.
- **Remote host**: Inside a [Remote Execution](../04-remote/04-remote-execution.md), the Block has the badge `R`, runs on the remote host and connects from there. It needs only the Python of that host.
- **Proxy**: On the WAVE host, the Block follows the [Proxy](../../guide/14-settings/04-proxy.md) setting. When it is on, it decides for each address whether the Block uses the proxy. A [local address](../../guide/14-settings/04-proxy.md#local-addresses), a tunnel included, connects directly unless the setting says otherwise. On a remote host, the Block never uses the proxy.

::: design
**REQ-3.4.1.15**

**Where the Block Runs**: The block is remotable and carries the R badge inside a Remote Execution body. A remote host has nothing installed on it: WAVE's own REST client, the same one the WAVE host runs, travels with the run as source and needs nothing beyond the Python the host already has. DQL is turned into Query DSL where the block runs, because the field types the translation needs can only be read from where the block reaches the cluster. Through an SSH tunnel the block behaves as SQL and Netcat do: a Cluster URL on 127.0.0.1 or localhost at the Local Port of an open tunnel goes through that tunnel, and both the TLS server-name check and the host the request names use the far host. On the WAVE host, when the Proxy setting is on, the block reaches the cluster through the proxy or directly as the setting's route decision says for the cluster's address; a Cluster URL on a local address, a tunnel's Local Port included, connects directly unless the setting sends local addresses through the proxy too; on a remote host the block never uses the proxy (REQ-4.7.14).
:::

::: design
## Design decisions

| ID | Decision |
|----|----------|
| OS-1 | One read-only OpenSearch block with no Operation row. A Mode row right after Query selects Search or Aggregate and shows only that mode's rows; it takes no expression because it reveals rows. The block reads what the system under test sent to OpenSearch and never writes |
| OS-2 | Connection: Cluster URL is required; the scheme decides TLS, a path prefix is kept, no port means the scheme's default and the Unreachable error names the port tried, credentials inside the URL are refused, and a Dashboards address is named as such with `This is the OpenSearch Dashboards address. The block needs the cluster address, usually port 9200`. The Authentication group holds Username, Password, API Key and Bearer Token and is modeless: emptiness carries the meaning. The last three are sealed secrets. They share the one Authorization header, so more than one set fails validation with one message; none set means anonymous access or security off; a value typed with its scheme word gets an amber note. Its footer line reads `How WAVE identifies itself to the cluster: a username and password, an API key, a bearer token, or none. A client certificate under TLS / Certificates can go with any of them.` The TLS / Certificates group holds Verify Server Certificate (on), CA Certificate, Client Certificate and Client Key, has no toggle, is used only for https, and gets an amber note when filled on an http URL |
| OS-3 | Index pattern is required and takes a name, wildcards, comma lists, exclusions, aliases, data streams and date-math names; WAVE encodes date-math names into the path |
| OS-4 | From and To: each row is the time field of FIELD-9 and shows its value as written (`now-15m`, `now`, `2026-09-25T10:42:05Z`); its expand opens a popover with the three tabs of the OpenSearch Dashboards date picker: Absolute (the shared calendar, a time field, a typed ISO timestamp), Relative (number, unit from seconds to years, ago or from now, Round to the unit, and the resulting value such as now-15m shown underneath) and Now. Defaults are From 15 minutes ago and To now. A zone-less timestamp is UTC; both ends are inclusive; the {} toggle takes a variable or expression. Time values are checked: epoch seconds are refused with `for seconds, multiply by 1000`, and a From after To or in the future warns |
| OS-5 | Query language is DQL (default) or Query DSL; no Lucene, no SQL. Query has the {} toggle. In text mode `{{ }}` is filled by default and each value is escaped for where it lands: DQL inside quotes; DQL outside quotes as one literal value, where an author-typed `*` beside it stays a wildcard, and a value that puts a lowercase "not" before a space fails the block, naming the `{{ }}` to put inside quotes (DQL reads it as NOT even inside a word and cannot escape it); Query DSL inside a JSON string; Query DSL standing alone as a JSON value, where a null value is JSON `null`. A null value inside quotes or anywhere in DQL fails the block and names the `{{ }}`. In expression mode the row is a Python expression yielding DQL text, or for Query DSL a map or JSON text. Query DSL holds the query part only; a pasted whole body keeps only its query part. WAVE translates DQL to Query DSL with the Dashboards rules |
| OS-6 | Search mode: Fields, an ordered list opening with @timestamp where every entry is removable and an empty list means the whole document as one column; Max results, 10000 by default, 0 keeps all, and past 10,000 the block pages in sort order behind the scenes; a Sort group, closed by default, with Sort by (default the Time field, any sortable field) and Order (Newest first / Oldest first) |
| OS-7 | Aggregate mode: Group by time (No, Every 10 seconds, 30 seconds, 1 minute, 5 minutes, 15 minutes, 1 hour; default Every 1 minute), Group by field (optional, from the field list) with Top values (10), and Stats, an ordered list opening with one Count entry. Each entry reads in words ("Count", "95th percentile of latency_ms") and opens a popover: Stat (Count, Sum, Average, Min, Max, Percentile with Percent, Unique count, Increase of a running total, where the first slot counts the rise inside it and a restart slot counts its rise from its lowest value, so a restart's drop is never counted, Custom (JSON) for anything else), Field, and the column name it produces ("count", "sum of X", "average of X", "min of X", "max of X", "percentile 95 of X", "unique count of X", "increase of X") |
| OS-8 | Outputs in both modes: Success; Results, a table (in Search the documents with the chosen fields, time first, nested objects as dotted columns, arrays as JSON text, an empty result keeping its columns; in Aggregate one row per time slot and / or field value, or one row for the whole range, with a time column named after the Time field, a value column named after the grouped field, one column per stat; a quiet time slot, one no document falls in, shows 0 for Count, Sum, Unique count, Increase and Custom (JSON) and an empty value for Average, Min, Max and Percentile); Total results, the exact number of matching documents; Error and Reason under Record and continue |
| OS-9 | No silent wrong answers: every run checks the index pattern and every named field against the cluster's field list, and no match or an unknown field ends amber with a WARN naming it, while a Time field that is not a date fails; partial shard results end amber with a WARN; Max results cutting logs WARN `Kept N of M results (Max results)`; Top values leaving documents out logs a WARN with how many |
| OS-10 | Run log: one INFO line per run (index, window in UTC, total, kept or rows, duration) plus the WARN lines; no result data is ever printed, the data is in Results |
| OS-11 | Failure reasons: Unreachable, naming host and port; AuthFailed, for any 401 including the plain-text Unauthorized and for a 403 security exception; RequestFailed, carrying OpenSearch's own words by body shape, where "all shards failed" shows the first root cause and the query as sent; Timeout, for the whole block, 300 s by default; Validation, when a filled value broke the query, for a Query that does not parse, an unusable Fields or Stats entry, conflicting settings, a Dashboards address and a Time field that is not a date, and for credentials in the URL. Stop and Timeout shut the live connection down and the search ends on the cluster |
| OS-12 | Query opens in the shared Edit value sheet in a DQL mode built on the SQL editor: DQL coloring, a FIELDS suggestion list where a field goes, an amber underline and check-strip line for an unknown field, the Fields chip states (`Get fields`; `Getting fields…` with Stop; `Got {N} fields` with a check; `Fields · {N}` with refresh; `Could not get fields. Try again`, the same text as the field lists' footers and the chip's accessible name), and Run as SQL. A DQL `or` / `and` chain has no length limit in WAVE. Query DSL uses the same editor with JSON coloring and key, value and description suggestions from OpenSearch's published API specification. Checks and suggestions run on the WAVE server and never block Save or Run. Custom (JSON) stats use the JSON editor the same way. The DQL, Query DSL and Custom (JSON) editors offer find and replace (Ctrl+F) and go to line (Ctrl+G) from the editor library, as PYRUN-18 gives them for Python. The F1 help of DQL and Query DSL lists Autocomplete, Run, Save, Close, Find and replace, Go to line, Indent / outdent and Undo / redo; Custom (JSON) lists the same without Run. |
| OS-13 | Get fields: one field list per connection, pulled on a click through the workbench's live SSH sessions as Get Tables is (SQL-12) and cached while the test is open, sorted by field name from A to Z without `object` fields that only hold sub-fields, offered first on Time field, Fields, Sort by, Group by field and a stat's Field, and in the editor, and only once Index pattern is filled (blank: "Fill in Index pattern to get fields"); the Index pattern row offers the same pull as Get indexes (blank: every index the credentials may see); daily indexes fold into their wildcard ("logs-*, 412 indexes"); list footers read `Getting fields…` and `Getting indexes…` while a pull runs, `Could not get fields. Try again` and `Could not get indexes. Try again` when it failed; Stop while connecting ends the pull at once; above 50 rows a list draws only the rows in view, and the filter and the keyboard reach every row; a failed pull raises one error toast with the reason |
| OS-14 | The block runs on WAVE, on a remote host with nothing installed, and through an SSH tunnel: a Cluster URL on 127.0.0.1 or localhost at an open tunnel's Local Port goes through it, and the certificate and Host header use the far host |
| OS-15 | The opensearch profile carries url, username, password, api_key, bearer_token, verify_ssl, ca_cert, client_cert and client_key, the block's own names, and no host, port, use_ssl, index or timeout. No profile field is required |
| OS-16 | The block's Details page explains the two modes first (Search returns the matching documents with the fields you pick; Aggregate returns numbers OpenSearch works out from them), then each mode's rows, outputs and one worked example |
:::
