# HTTP

::: basics
The HTTP Block sends a request to a web address and gives you the answer. Use it to test an API, or to check that a web service works.

::: details
The HTTP Block sends a request over HTTP or HTTPS and returns the status code, headers and body of the answer. All requests use HTTP/1.1. Use the Block to:

- Test the endpoints of an API.
- Check that a service is healthy.
- Call a webhook.
- Get data or upload a file.

The Block does not judge the answer. Check it with an [Assert](../02-controls/04-assert.md) or a control such as [If / Else](../02-controls/02-if-else.md).

::: design
**REQ-3.4.1.4** HTTP/HTTPS client operations

The HTTP client plugin performs request/response operations over HTTP and HTTPS for service API testing: configurable method, URL, headers, query parameters, and request body; response status, headers, and body capture; TLS verification with optional custom certificate authority; redirect handling; retry with backoff; and a per-request timeout.

**REQ-5.1.6** HTTP/HTTPS for service APIs

WAVE provides comprehensive HTTP/HTTPS client capabilities enabling workflows to interact with RESTful APIs, web services, and HTTP-based endpoints with reliability features including automatic retry logic and comprehensive response handling.

**Plugin Purpose and HTTP Operations**: The HTTP plugin enables workflows to make HTTP and HTTPS requests to web services, RESTful APIs, and any HTTP-accessible endpoint. Primary capabilities include executing standard HTTP methods (GET, POST, PUT, DELETE, PATCH, HEAD, OPTIONS), sending request bodies with configurable content types (JSON, XML, form-encoded, binary), setting custom HTTP headers for authentication and content negotiation, returning the response without parsing it, and extracting response data through structured output variables. The plugin serves critical testing scenarios including API endpoint validation, service health checking, webhook triggering, data retrieval from web services, and integration testing of HTTP-based microservices.
:::

## Set up the request

::: basics
Enter the URL and pick a method, such as GET or POST. Add query parameters as rows, and WAVE puts them into the address.

::: details
| Setting | What it does |
|---|---|
| URL | The whole address, with `http://` or `https://` at the start. It is required, and it can be an expression. |
| Method | `GET` (the default), `POST`, `PUT`, `DELETE`, `PATCH`, `HEAD` or `OPTIONS`. |
| Query Params | Names and values that WAVE encodes and adds to the URL. |

Query parameters, headers, form fields and the text parts of a multipart body all take values in the same way:

- A value is either plain text or one whole [expression](../../guide/06-variables/07-expressions.md). It cannot mix the two.
- WAVE sends plain text as you type it, also when it looks like an expression.
- To use an expression, click the `{x}` button of the value.
- Names are always plain text.

The editor of these values has a 'Visual' and a 'Code' view. In 'Code', put names and plain values in quotes. Write an expression without quotes, as `{{ expression }}`. The editor refuses any other value.

An HTTP [connection profile](../../guide/12-connection-profiles.md#use-a-profile-in-a-block) keeps values that several Tests share: a base URL, headers, credentials, certificate settings and a timeout.

::: design
**REQ-5.1.6**

**Request Configuration and Headers**: The plugin accepts comprehensive request configuration enabling workflows to construct complex HTTP requests. Configuration parameters include the HTTP method selection, request URL with variable substitution support, request body content, content-type header specification for request body format indication, custom HTTP headers as key-value pairs enabling authentication tokens and custom headers, query parameters with automatic URL encoding, request timeout configuration with per-request overrides, and SSL/TLS verification settings. Request bodies are raw text, URL-encoded form fields, multipart form-data, or a single file. Headers support authentication schemes including Bearer tokens from variables, Basic authentication credentials from connection profiles, custom API keys, and OAuth tokens. The plugin provides structured input accepting headers and query parameters as dictionaries eliminating manual URL construction and header formatting complexity.

**REQ-3.4.1.4**

**Map and part values.** Each value in the request maps - a header value, a query parameter value, a form field value - and each multipart text part's value is either a plain literal or a single whole-value expression; there is no mixing of literal text with expression fragments inside one value. A literal is stored and sent verbatim, and characters that look like an expression inside a literal stay literal and are never evaluated. An expression is one expression evaluated when the block runs, the same expression capability every other value field in WAVE offers. Map keys and multipart part names are always literal. The value field is WAVE's standard value input: a plain input for a literal, with the usual toggle that switches it to the full expression editing experience (inline autocomplete, live validation, and the full editor). The code view of a map keeps a valid-JSON shape so it can be validated - a literal value appears as a quoted string and an expression appears as a bare {{ expression }} in the value position, with keys always quoted - and a value that is neither a quoted string nor a braced expression is rejected. An expression that resolves from a secret variable stays masked on every scrubbed surface, and a credential-catalog key holding a plain literal draws the non-blocking unsecured-credential advisory, while an expression value, which may reference a secret variable, does not.

**REQ-3.4.1.4** HTTP/HTTPS client operations

**HTTP Plugin Configuration**: The HTTP plugin demonstrates the full configuration pattern with multiple parameter types and conditional visibility:

| Parameter | Type | Required | Behavior |
|-----------|------|----------|----------|
| URL | String | Yes | Text input with expression toggle for dynamic URLs |
| Method | Enum | Yes | Dropdown: GET, POST, PUT, DELETE, PATCH, HEAD, OPTIONS (default: GET) |
| Headers | Map | No | Key-value pair editor for request headers (string values only) |
| Body | String | No | Text area, visible for every method when the Body Mode is Text |
| Timeout | Integer | No | Request timeout in seconds (default: 30) |

The URL starts with `http://` or `https://`.

**REQ-5.1.6**

**Connection Profiles for HTTP**: The plugin integrates with WAVE's connection profile system enabling reusable HTTP configuration across tests. HTTP profiles specify base URL eliminating repeated URL prefix configuration across plugin instances, default headers applied to all requests using the profile (authentication tokens, custom headers, user-agent), authentication credentials (username/password for Basic auth, API keys, Bearer tokens), SSL/TLS verification settings (CA bundle path, certificate verification mode), and timeout defaults for all requests using the profile. Profiles enable centralized management of API credentials, consistent authentication across test suites, environment-specific configuration without workflow changes, and simplified plugin configuration focusing on request-specific parameters rather than repeated connection setup.
:::

## Headers

::: basics
Headers tell the server more about the request, such as the type of your data. WAVE adds the standard ones.

::: details
For a request from the WAVE host, WAVE adds standard headers such as `Host`, `User-Agent` and `Accept`. Add a row with the same name to replace one.

The editor also shows the headers that WAVE makes from your other settings: the one for [authentication](#authentication) and the `Content-Type` of the [body](#request-body). You cannot edit these rows. When you delete one, WAVE turns off the setting behind it. Only the `Content-Type` of a multipart body cannot be deleted.

To set the type of the data yourself, click '+ Content-Type' and pick a type, or pick 'Custom…'.

These rules hold for the names:

- Two headers cannot have the same name. Uppercase and lowercase are the same, and the rows that WAVE makes count too.
- You cannot set `Content-Length`, because the connection sets it.
- Every other header goes out as you wrote it, `Transfer-Encoding` included. When the connection refuses a value, the Block fails with that error.

WAVE checks the names while you edit and when you save.

One expression can also give all the headers, as a map. When this map holds `Content-Length`, the Block fails, and the error names where the headers came from. When it holds a header that WAVE also makes, the one from WAVE wins.

::: design
**REQ-3.4.1.4**

**Header model.** The headers map stores user intent; the editor additionally renders every header WAVE itself generates - the composed authentication header and the body section's automatic content type - as read-only rows, so the visible map always matches what the plugin sends. Standard transport headers (Host, User-Agent, Accept, and peers) are sent automatically and any user row overrides them. Duplicate-key validation is case-insensitive per HTTP semantics and counts generated rows like any other; deleting a generated row switches off the feature that produced it, except the multipart content type, whose row is locked because the transport owns its boundary. The single header the HTTP stack physically refuses to let a caller override, Content-Length, is rejected with a message saying exactly that; every other header, Transfer-Encoding included, is forwarded verbatim, and a value the transport refuses fails the block with the transport's own error. One key policy, with identical exact messages, applies in the visual editor, in the code view of the map, at save validation, and - for dynamically produced header maps - when the block executes, with the offending source named.
:::

## Authentication

::: basics
Turn on 'Enable Auth' when the service asks who you are. You can send a user name and password, a token or an API key.

::: details
'Enable Auth' adds a header with your credentials. 'Mode' sets the kind:

| Mode | What you fill in | What WAVE sends |
|---|---|---|
| Basic (the default) | Username and Password | Both, encoded for you |
| Bearer token | Token | The token |
| API key | Header Name (`X-API-Key` by default) and API Key | The key, in the header that you name |

The password, the token and the key are [secret fields](../../guide/07-secrets/01-masking-and-reveal.md#type-a-credential-into-a-block). In 'Headers', the finished header shows as a masked row.

If a required field is empty in a run, the Block fails before it sends anything. The message names the mode and the fields that it needs.

You can also write a header such as `Authorization` yourself, for example for an OAuth token. An amber sign warns you when the value of such a header is plain text, because nothing protects it. The sign does not show for an expression, and it never stops you from saving.

::: design
**REQ-3.4.1.4**

**Authentication.** A dedicated auth section composes the credential header for the ubiquitous schemes: Basic (username and password, encoded automatically), Bearer token, and API key under a chosen header name. The secret inputs are sealed credential fields. The composed value registers as a runtime secret at send; the composed header renders in the headers editor as a masked read-only row that participates in duplicate validation, and deleting it disables the section. Enabling the section with a required field empty fails the run before anything is sent, naming the mode and the missing fields. At runtime the composed header wins over a same-named header arriving from a dynamic map. Manual credential headers remain legal and keep the advisory and send-time masking treatment.

The default Mode is Basic, and the default Header Name of an API key is `X-API-Key`.

**REQ-5.1.6**

**Authentication and Security**: The plugin integrates with WAVE's connection profile system enabling reusable authentication configuration across workflows. Authentication options include Bearer token authentication with tokens loaded from secure variables or profiles, Basic authentication with username/password from connection profiles, custom header-based authentication schemes (API keys, custom tokens), and OAuth token support through header injection. All credentials are loaded from secure storage and never logged or exposed in output variables. SSL/TLS verification validates server certificates by default preventing man-in-the-middle attacks, with configurable modes including strict verification requiring valid certificates, custom CA certificate specification for internal certificate authorities, and disabled verification for testing environments with self-signed certificates. CA certificates may be provided as a file path, loaded from a variable, or uploaded directly into the connection profile as a PEM-formatted multiline string. Each profile or plugin instance supports one CA certificate PEM which may contain a certificate chain (subCA + rootCA concatenated). All configured endpoints must present certificates signed by the specified CA, which is then the only certificate trusted; with no CA set, the block trusts the Additional Certificates and the public authorities chosen in Settings, and any trusted certificate, root or intermediate, completes a chain (REQ-4.5.16). A request made from the WAVE host follows the block's proxy choice, by default the Proxy setting in Settings (REQ-3.4.3.9, REQ-4.7.14). The block presents a client certificate for mutual TLS when the server asks for one. Request and response bodies never appear in the debug trace.
:::

## Request body

::: basics
The body is the data that you send: text such as JSON, form fields, a file, or fields and files together. It can be empty.

::: details
You can send a body with every method. If the body is empty, WAVE sends none. 'Body Mode' sets the kind of body:

| Body Mode | What you fill in | Content type that WAVE sends |
|---|---|---|
| Text (the default) | 'Body': the text, such as JSON or XML | None |
| Form (URL-encoded) | 'Form Fields': names and values | The one for URL-encoded forms |
| Multipart (form-data) | 'Parts': the texts and files | The one for multipart, always |
| File | 'File Source': one file, which is the whole body | The one in 'Type': 'Auto' by default, or a type that you pick |

When you switch the mode, the window keeps what you typed in the others. Save keeps only the mode that you chose.

**Content type**: 'Auto Headers', on by default, adds the content type of the mode. With it off, WAVE adds none, and an amber sign on 'Headers' names the missing header. A form from the WAVE host still gets its usual type. A text body that is JSON shows an amber sign too, until you add a `Content-Type` header. You can still save and run the Test.

**Type of a file**: For 'Auto' and for file parts, WAVE takes the type from the file extension. It knows the common types, with spreadsheets, YAML and JSON Lines among them. A file with another extension goes out as generic binary data.

**Where a file is**: Give a `testdata://` or `artifact://` reference, or an absolute or relative path. See [Test Data and file paths](../../guide/11-results/04-test-data.md#use-a-file-in-a-block).

### Parts of a multipart body

Each part is a text with a name and a value, or a file with a name and a source. The server gets the name of the file without its folder. Two parts can have the same name.

In 'Visual', WAVE drops an empty row. A row that is half filled in shows a message and a red border, and you cannot save the parts. WAVE makes the same check in 'Code', when you save the Test, when a recipe creates or changes it, and before the Block sends the request. The messages count the parts from 0:

- `Part #<n>: text parts need "name" and "value"`
- `Part #<n>: file parts need "name" and "source"`
- `Part #<n>: kind must be "text" or "file"`
- `Part #<n>: unknown key "<key>"`
- `Part #<n>: must be an object`
- `Part #<n>: "name" must be a string`
- `Part #<n>: "source" must be a string`
- `Part #<n>: "value" must be a quoted string or a {{ expression }}`

::: design
**REQ-3.4.1.4**

**Request bodies.** A body may accompany any method; an empty body sends nothing. Body modes: raw text (with an advisory when the content is JSON but no content type is set), URL-encoded form fields, multipart form-data assembled from text and file parts, and a single file as the body. The body section owns automatic header management: a control governs whether the content type the mode implies is generated - form mode generates its URL-encoded type, file mode sends a type chosen from common media types or detected from the file extension in WAVE's own file-type table (REQ-3.4.3.10), and multipart always sends the transport-generated boundary type with the control locked on. With automatic headers off, WAVE sets nothing: the form encoding falls to the transport's own default while file and text bodies go out with no content type, and the editor shows a non-blocking amber advisory naming the header the mode would have supplied. File sources are artifact references, test-data references, or absolute or relative paths, resolved where the block runs, with a `..` segment followed wherever it leads; multipart and file bodies stream from disk without buffering in memory. Each attempt of a block with a file body, every retry included, whether it follows a retryable status or a connection failure, opens the file again and sends it whole.

By default, Body Mode is Text, Auto Headers is on, and Type is Auto.

**Multipart parts.** Each part is a text part with a name and a value or a file part with a name and a source, and an empty name, or a file part's empty source, counts as missing. One part check, with the parts editor's exact messages and parts counted from 0, applies in both views of the parts editor, at recipe validation, creation and amendment, at Test save, and when the block runs: a bad part refuses the save, and a Test saved with one before the check existed fails at the HTTP block with the part's message before anything is sent, so no nameless part reaches a server. The messages are `Part #<n>: must be an object`, `Part #<n>: kind must be "text" or "file"`, `Part #<n>: unknown key "<key>"`, `Part #<n>: "name" must be a string`, `Part #<n>: "source" must be a string`, `Part #<n>: "value" must be a quoted string or a {{ expression }}`, `Part #<n>: text parts need "name" and "value"` and `Part #<n>: file parts need "name" and "source"`.

**REQ-3.4.3.10** HTTP Auto content type

When a file body or a multipart file part has its content type on Auto, the type comes from the file's extension in WAVE's own file-type table, never from the WAVE host's file-type configuration, so the same file is sent with the same type from every WAVE host. The table covers the common types, spreadsheets, YAML, JSON Lines and TypeScript source (sent as text) among them; an extension it does not know is sent as generic binary data. An explicit content type always overrides it. The types WAVE names for artifacts and file downloads come from the same table.
:::

## Response

::: basics
The Block gives you the status code, the headers and the body of the answer. You can also save the body as a file.

::: details
The 'Response' setting decides what happens with the body of the answer:

| Response | What the Body output holds | Limit when 'Max Size' is empty |
|---|---|---|
| Body (the default) | The text of the answer | 1 MB |
| File | The path of the file that WAVE saved | None |

For an image, a PDF or generic binary data, the Body output holds base64 text. Use 'File' to get the data itself.

'Max Size' sets a limit of your own, in bytes. It must be more than 0. WAVE cuts off what is over the limit and writes a warning to the run log. The Block does not fail.

For 'File', set where the file goes in 'File Path': an `artifact://` reference or a path. WAVE replaces a file that is already there. Leave it empty, and WAVE picks the name and saves the file with the [artifacts](../../guide/11-results/03-artifacts.md) of the run.

The Block has these [outputs](../../guide/06-variables/10-block-outputs.md):

| Output | What it holds |
|---|---|
| Status Code | The status code, such as `200` or `404`. |
| Body | The text or base64 text of the answer, or the path of the saved file. |
| Headers | The headers of the answer, as a map of names and values. |
| Content Type | The type of the answer, as its headers give it. |
| Response Time | How long the request took, in seconds. |
| Final URL | The address that answered, after all redirects. |
| Size | The size of the body that you get, in bytes. |
| SHA-256 | A checksum of the saved file, only for 'File'. |
| Trace | The facts of the [trace](#trace-and-masking). |

WAVE does not parse the body. To take values out of it, use a Block such as [JSON](../09-data/03-json.md) or [XML](../09-data/04-xml.md).

::: design
**REQ-3.4.1.4**

**Responses.** Response handling is a mode: body capture (response text as an output) or file download, where the response streams to the execution's artifacts - or to a path on the remote host when the block runs inside a Remote Execution body, where an empty File Path names the file in the SSH user's home folder and an `artifact://` path fails at run time as it does for every block on a remote host - and the body output carries the resulting path, with a digest output for integrity assertions. Both modes honor a size cap; exceeding it truncates what is kept and logs a warning, never an error. A reply the server sends before closing the connection, as an HTTP/1.0 server or one that answers with `Connection: close` does, is read in full over HTTP and HTTPS alike. Verdicts about a response belong to the Assert and flow controls; transport failures fail the block, and a connection that fails before the reply is complete stays a transport failure the retry settings act on.

When File Path is set, the download replaces a file that is already there.

Max Size is a number of bytes and must be more than 0. The output Size is in bytes too, and counts what is left after the cut. The output Response Time is in seconds.

**REQ-5.1.6**

**Response Handling**: The plugin captures HTTP responses and returns raw response data without parsing, enabling workflows to extract and process response content using specialized plugins. Response data includes HTTP status code for success/failure determination, response headers as key-value dictionary, response body as raw text string without any parsing or transformation, detected content-type from response headers, response time metrics for performance monitoring, and final endpoint URL after redirects. All response bodies regardless of content type (JSON, XML, HTML, plain text, binary) return as raw strings, enabling workflows to assign the body to variables and process using specialized plugins such as JSON parser plugin for JSON content, XML plugin for XML content, or custom processing logic. This separation of concerns enables the HTTP plugin to focus exclusively on HTTP transport while delegating all format-specific parsing to dedicated plugins designed for those formats. The plugin supports configurable redirect following with maximum redirect limits preventing infinite loops.

For an image, a PDF or generic binary data, the output Body holds the data as base64 text.

**REQ-3.4.1.4**

**HTTP Outputs**: The plugin produces nine output variables, these three among them, that can be bound to workflow variables for use by downstream elements:

| Output | Type | Content |
|--------|------|---------|
| status_code | Integer | HTTP response status code |
| body | String | Response body as text |
| headers | Map | Response headers as string key-value pairs |

**REQ-5.1.6**

**Performance and Resource Management**: The plugin implements efficient resource utilization for high-volume testing scenarios. Request timeouts ensure workflows don't block indefinitely on unresponsive services. Response body streaming enables processing large responses without loading entire content into memory. All connections are properly closed during plugin cleanup using guaranteed cleanup mechanisms ensuring no connection leaks during exceptions or cancellations.
:::

## Errors, retries and redirects

::: basics
An answer such as `404` does not fail the Block, so you can check it. The Block fails when it gets no whole answer. You can let WAVE try again first.

::: details
An error status, 4xx or 5xx, does not fail the Block. The Block fails when the exchange itself fails:

- WAVE cannot find the host, or the host refuses the connection.
- The server does not answer within 'Timeout'.
- The TLS connection cannot be set up.
- The connection ends before the answer is complete.
- The server redirects more often than 'Max Redirects' allows.

To handle such an error in the Test, put the Block in a [Try / Catch](../02-controls/06-try-catch.md).

| Setting | What it does | Default |
|---|---|---|
| Timeout | How many seconds the Block waits for the server. | 30 |
| Retry Count | How many times WAVE tries again. | 0 |
| Retry Delay | The wait before the first new try, in seconds. | 1 |
| Backoff Factor | Multiplies the wait after each new try. With the defaults, the waits are 1, 2 and 4 seconds, and so on. | 2 |
| Retryable Codes | The status codes that also start a new try. | 502, 503, 504 |
| Allow Redirects | Follows a server that sends the Block to another address. | On |
| Max Redirects | How many redirects the Block follows. | 10 |

'Retry Count' is 0 or more. 'Timeout', 'Retry Delay', 'Backoff Factor' and 'Max Redirects' must be more than 0.

WAVE tries again after a failed connection, a timeout or a status code in 'Retryable Codes'. It does not try again after another answer, such as `400` or `404`. When the body is a file, each try reads the file again and sends it whole.

::: design
**REQ-5.1.6**

**Error Handling and Retry Logic**: The plugin implements comprehensive error detection and recovery for common HTTP failure scenarios. Connection-level errors including DNS resolution failures, connection refused, network timeouts, and SSL handshake failures are raised as exceptions enabling workflow error handling. HTTP-level errors including 4xx client errors and 5xx server errors are captured as response data rather than exceptions enabling workflows to validate error responses and implement custom retry logic through workflow try-catch blocks. The plugin distinguishes between retryable errors (connection failures, timeouts, 502/503/504 gateway errors) and non-retryable errors (authentication failures, 400 bad request, 404 not found) enabling intelligent retry behavior. Workflows configure retry policy through plugin parameters specifying maximum retry attempts, retry delay with exponential backoff, and HTTP status codes considered retryable. All error conditions produce structured output variables enabling workflow error handling and reporting.

By default, Retry Count is 0, so the Block makes no new try. Retry Delay is 1 second, Backoff Factor is 2, and Retryable Codes holds 502, 503 and 504. With these values, the waits are 1, 2 and 4 seconds, and so on.

Allow Redirects is on by default, and Max Redirects is 10. The Block fails when the server redirects more often than that.

Retry Count is 0 or more. Timeout, Retry Delay, Backoff Factor and Max Redirects must be more than 0.
:::

## Certificates and TLS

::: basics
For an `https` address, WAVE checks the certificate of the server. For a certificate authority of your own company, add its CA certificate.

::: details
The group 'TLS / Certificates' has these settings:

| Setting | What it does |
|---|---|
| Verify Server Certificate | Checks the certificate of the server. It is on by default. Turn it off for a self-signed certificate. |
| CA Certificate | The CA certificate of your own certificate authority. It can hold a chain. The Block then trusts nothing else. |
| Client Certificate, Client Key | Show the server who you are, for mutual TLS. The Block uses them when the server asks for a certificate. The key is a secret field. |
| Min TLS Version, Max TLS Version | The range of versions that the Block offers, from TLS 1.0 to 1.3. The default is 1.2 to 1.3. The lowest cannot be above the highest. |
| Cipher Suites | The ciphers that the Block offers, in your order. By default, it offers every cipher in the range. |

With 'CA Certificate' empty, the Block trusts what you chose in [Certificates](../../guide/14-settings/03-certificates.md#what-a-block-trusts). For a certificate or a key, give the PEM text, a variable or [a file](../../guide/14-settings/03-certificates.md#certificate-files-in-a-block). Name the file by its path, or with `testdata://` or `artifact://`.

Open 'Cipher Suites' to choose ciphers:

- TLS 1.0 to 1.2 and TLS 1.3 have a table each, with only the ciphers that fit your range of versions.
- Select the ciphers, and drag them into your order within their table.
- At first, the window shows `All N enabled` and `Default`. Click 'Reset to defaults' to go back to this.
- If you clear every cipher, the Block offers none.

You can also type an array of names in the field, or give one with an expression or a recipe. Each name can be the OpenSSL name or the IANA name. WAVE refuses an unknown name.

::: design
**REQ-3.4.1.4**

**Transport security.** TLS is provided by WAVE's own client rather than the host's system TLS library: the handshake and every choice that reaches the wire (the protocol versions offered, the cipher order, the server name, the client certificate and the chain verification) are WAVE's own, so a test's protocol-version and cipher choices put the same bytes on the wire on every operating system and stay reproducible over time and across the local backend and remote execution hosts. Only the bulk encryption of the records after the handshake (AES-GCM, ChaCha20-Poly1305 and AES-CBC) runs on the compiled `cryptography` library where that library loads, and on pure-Python ciphers where it does not; both produce the same bytes, so the choice changes speed and nothing else. With the compiled ciphers a large HTTPS transfer, in body capture or file download, runs at the speed of the network on every TLS version and suite the block offers, and it does not slow the rest of WAVE: the API, other runs and MCP keep their normal response times while it runs. The plugin verifies server certificates by WAVE's certificate trust rule (REQ-4.5.16): a CA Certificate set on the block is the only certificate it trusts, and with it blank the block trusts the Additional Certificates and the public authorities chosen in Settings, on the WAVE host and on a remote host alike. The CA Certificate, Client Certificate and Client Key rows take a path, a `testdata://` or an `artifact://` reference, or the PEM text itself (REQ-4.5.16). It presents client-certificate identity (a certificate and a sealed private key) for mutual TLS whenever the server requests it; identity is presence-based, with no separate switch. The negotiated protocol version can be pinned at both ends of a range spanning TLS 1.0 through 1.3, with the ordering validated, so a test can exercise and assert how a server responds to a specific version. Cipher preference is an ordered selection drawn from a fixed, host-independent catalog of common suites, each carried under both its OpenSSL and IANA names; unknown names are rejected by name. The catalog is split by protocol family: the suites usable at TLS 1.0 through 1.2, each tagged with the versions it applies to, and the TLS 1.3 suites, which are independently selectable and ordered. Only suites and families whose versions fall inside the selected range are offered; anything outside the range is not shown. Left unset, the block offers every catalog suite inside the selected range and nothing else - the same list it shows as the default - and deliberately selecting none offers no ciphers at all.

The default range is TLS 1.2 to 1.3.

Cipher Suites also takes an array of names, typed in the field or given by an expression or a recipe.
:::

## Proxy, tunnels and remote hosts

::: basics
The Block follows the proxy setting of WAVE, or connects directly when you set 'Proxy' to 'Off'. Inside a Remote Execution, the request starts from the remote host.

::: details
'Proxy', in the group 'Connection', has two choices:

- **WAVE setting**, the default, follows the [Proxy](../../guide/14-settings/04-proxy.md) setting of WAVE.
- **Off** always connects directly. Use it to show that a request fails without the proxy.

When a request from the WAVE host went through a proxy, the run log says so [at the level DEBUG](../../guide/14-settings/04-proxy.md#find-the-proxy-in-the-run-log).

On the WAVE host, you can reach a server through an [SSH tunnel](../04-remote/02-ssh-tunnels.md#use-the-tunnel-in-other-blocks) that is open in the same run. Send the request to `127.0.0.1` or `localhost` at the Local Port of the tunnel, with a direct connection. WAVE then checks the certificate for the server at the far end. The URL and the `Host` header stay as you wrote them.

Inside a [Remote Execution](../04-remote/04-remote-execution.md), the remote host sends the request, over its own network. These points differ:

| | On the WAVE host | On a remote host |
|---|---|---|
| Proxy | Your choice in 'Proxy' | The proxy settings of the remote host. The row is disabled and shows `Remote host's settings`. |
| A plain path to a file to send | A file on the WAVE host | A file on the remote host |
| An empty 'File Path' | WAVE saves the file with the artifacts of the run. | The file goes to the home folder of the SSH user. |
| An `artifact://` reference in 'File Path' | WAVE saves the file there. | The Block fails when it runs. |

A file to send from `testdata://` or `artifact://` works on a remote host too: WAVE reads it and sends it with the request. A certificate or a key cannot come from there: the Block refuses both references.

A Block that you move into a Remote Execution keeps its proxy choice until you save its settings there. If you move it out after that, 'Proxy' starts on 'WAVE setting'.

::: design
**REQ-3.4.1.4**

**Network path.** The block's proxy choice (REQ-3.4.3.9) has two values. WAVE setting, the default, follows the Proxy setting in Settings for a request made from the WAVE host (REQ-4.7.14); Off overrides the Proxy setting for that block and connects directly. The block holds no proxy address of its own. Inside a Remote Execution body the request uses the remote host's own proxy settings, and the Proxy row, disabled, says so. Requests are made over HTTP/1.1. On the WAVE host the block uses the far host of an SSH tunnel the way SQL and OpenSearch do: a connection made directly to 127.0.0.1 or localhost at the Local Port of a tunnel open in the same run sends the tunnel's far host as the TLS server name and checks the server's certificate under it, while the URL and the Host header stay as written. Each connection is looked up on its own, so a redirect to an address that is not a tunnel's Local Port is checked under its own host.

**REQ-3.4.3.9** HTTP proxy choice

The HTTP block's Proxy row offers two choices. WAVE setting, the default, follows Settings > Network > Proxy on the WAVE host: with the setting off the request connects directly, and with it on the request goes through the proxy or connects directly as the setting's route decision says for its address (REQ-4.7.14). Off makes a direct connection and overrides the Proxy setting for that block, so a test can show that a request fails without the proxy. The block holds no proxy address of its own: the only proxy it can use is the one the Proxy setting holds. The WAVE host's proxy variables are never read on their own: they take part only when an admin chooses them as the Proxy setting's source. Inside a Remote Execution body the request uses the remote host's own proxy settings, because the Proxy setting covers requests made from the WAVE host only; there the Proxy row is disabled and reads "Remote host's settings". The row does not show the block's own choice there, so saving the block's configuration inside a Remote Execution body stores no proxy choice, like a hidden row (REQ-4.7.16); when the row shows again it starts on its default, WAVE setting (FIELD-8). A block moved into a Remote Execution body keeps its choice until its configuration is saved there. A block run on the WAVE host whose request went through a proxy says so in the run log. A target given as an IPv6 address is written in brackets wherever the request names it to the proxy: the tunnel request for HTTPS, its Host header, and the absolute request line for HTTP.

The run log line about the proxy has the level DEBUG.

**REQ-3.4.1.4**

**Remote execution capability surface.** When the block runs inside a Remote Execution body the full surface runs remotely and behaves as it does on the WAVE host: a body on any method in every body mode (raw text, form fields, multipart and file), body capture and file download, the size cap, retries with their delay, backoff and retryable codes, the redirect limit, composed authentication, certificate verification, the full TLS configuration - protocol-version pins, cipher selection, and client-certificate identity - and the size, digest and trace outputs. The same request implementation and the same TLS client travel in the bundle, so no setting is refused at save time and none is silently ignored. The run also carries the `cryptography` build that fits the host (REQ-3.4.1.3), so a large transfer runs at the same speed there; on a host where no carried build fits, the block runs on the pure-Python ciphers with the same wire bytes and no message. A file body or a multipart file part given as a `testdata://` or `artifact://` reference is read on WAVE and sent with the request, as the Python script file and the Netcat payload file are (PYRUN-2); a plain path is read on the remote host.

**Location-Transparent Implementation**: The plugin's HTTP layer and TLS layer are WAVE's own Python code - the TLS layer is WAVE's own client rather than the host's system TLS library or any native-extension client - so a single implementation runs unchanged in two places: on the WAVE backend, and - when the block is placed inside a Remote Execution container - inside a self-contained bundle executed by a remote host's own interpreter. This makes the plugin remotable, and it makes a test's TLS behavior - protocol version, cipher offering, and verification - identical and reproducible on every operating system and on both the local and remote paths. Running the request on a host, rather than only tunneling egress to it, still gives the request that host's true network context: its routing and reachability and its proxy settings. Client-certificate identity and the certificate-authority trust it verifies against are WAVE-configured and portable, presented from wherever the block runs. A tunnel can carry connectivity but cannot supply that end-client fidelity, which is why HTTP participates in Remote Execution rather than relying on port-forwarding alone. The request path exchanges plain structured data, and its one compiled part, the `cryptography` library for bulk encryption, is optional: each connection uses it when it loads and the pure-Python ciphers otherwise, with the same bytes on the wire, keeping the host requirement to a compatible Python interpreter.

Inside a Remote Execution body the certificate and key rows refuse a `testdata://` or `artifact://` reference, because it names a file on WAVE (REQ-4.5.16).
:::

## Trace and masking

::: basics
The run log shows the address, status, time and size of each request. On the WAVE host, the level DEBUG adds more, such as the headers, with the credentials masked.

::: details
At the level INFO, the run log shows the method, URL, status, time and size. For a request from the WAVE host, the level [DEBUG](../../guide/09-run-and-debug/07-console.md#filter-by-level) adds the trace:

- **Connection**: the TLS version, the cipher, and the certificate of the server with its dates.
- **Exchange**: the headers that went out and came back. Each redirect and each try that got an answer is an exchange of its own.
- **Timing**: the time to connect, to the first byte, for the download and in total. The total covers all tries, but not the saving of a file.

The trace never holds the text of a body, only its size.

The 'Trace' output holds the same facts. Use an [Assert](../02-controls/04-assert.md) to check the days left on the certificate or the time to the first byte. When the server sends a header more than once, the trace keeps each one in order.

In the trace of a request from the WAVE host, WAVE masks each header with a known credential name, such as `Authorization` or `X-Api-Key`. It does so both ways, in every exchange. The value of such a header also counts as a secret in the rest of the run.

To leave a header readable, clear its name in the Block's part ['Secrets'](../../guide/07-secrets/01-masking-and-reveal.md#show-the-secrets-of-one-block). Mark the 'Trace' output as secret to mask every header.

::: design
**REQ-3.4.1.4**

**Evidence.** Every run leaves a wire-level evidence trail. The summary log states method, URL, status, duration, and size. At debug verbosity the block logs a combined trace: connection establishment with negotiated TLS protocol, cipher, and the server certificate's identity and validity window; each exchange with the headers actually sent and received (every redirect hop and retry attempt is an exchange); and a timing breakdown from connect through first byte to download. Bodies never appear in the trace. The same facts are available as a structured trace output for assertions such as certificate days-to-expiry or time-to-first-byte. Duplicate response headers are preserved in order within the trace while the plain headers output remains a map. Header values under known credential names are masked inside the trace by name at capture time, in both directions and on every hop including redirects and retries, regardless of value length; the per-block unmask choice keeps named values readable, and marking the trace output secret extends the same treatment to every hop header. The timing total covers the wire window only - from the first transport event to the last across all attempts - never the plugin's own preparation or artifact writing. All evidence surfaces are additionally masked through the run's secret registry.
:::

::: design
## Design decisions

| ID | Decision |
|----|----------|
| HTTP-1 | The headers map stores user intent only; the editor additionally renders the headers WAVE generates (the composed auth header, the body mode's automatic Content-Type) as read-only rows so the visible map matches the wire; the rows are derived, never stored. Anything the user adds overrides the transport's automatic headers (Host, User-Agent, Accept, ...); a one-line note in the map editor states that standard headers are sent automatically; the full wire truth is the DEBUG trace (HTTP-15) |
| HTTP-2 | Each value in the HTTP block's request maps (header values, query param values, form field values) and each multipart text part's value is either a plain literal or a single whole-value expression - never a mix of literal text and expression fragments in one value. A literal is stored and sent verbatim (expression-looking characters in a literal stay literal and are never evaluated); an expression is one expression evaluated when the block runs, the same capability every WAVE value field offers. Map keys and part names are always literal. The value field is the standard WAVE value input with the {x} toggle that swaps to the full expression editing experience (autocomplete, live validation, full editor). The Code view keeps a valid-JSON shape: a literal value is a quoted string and an expression is a bare {{ expression }} in the value position (keys always quoted), and a value that is neither is rejected. |
| HTTP-3 | Authentication is a dedicated Auth config section directly after the Headers row: an enable toggle plus mode (Basic / Bearer token / API key) with the mode's fields as sealed credential inputs, required when visible. The composed header value registers as a runtime secret at send, renders in the headers editor as a masked read-only row under the case-insensitive duplicate rule, and deleting that row disables the section; a run with a required field empty fails before sending, naming the mode. At runtime the composed header wins over a same-named header from a dynamic map. The expression language has no auth helpers and the headers editor offers no auth scaffold; manual auth headers are also legal |
| HTTP-4 | The amber unsecured-credential advisory (the SECFLD-2 slot inside the value field) extends to HTTP header rows: it fires when a credential-catalog key holds a plain literal value (unprotected plaintext) and stays calm for an expression value, which may reference a secret variable. Declared credential fields keep their SECFLD-2 states. It is informative only and never blocks |
| HTTP-5 | Request header values under credential-catalog keys (authorization, x-api-key, ...) register in the run's secret registry at send time regardless of authoring path - literal or expression - mirroring the existing response-side credential registration, so masking is value-based on every scrubbed surface |
| HTTP-6 | Content-Type is an ordinary header owned by the user, facilitated by a "+ Content-Type" quick-insert listing common media types plus Custom. Body modes that generate the header materialize it as a read-only generated row (HTTP-1) instead of erroring: a manual same-key row is an ordinary case-insensitive duplicate, deleting the generated row turns automatic body headers off (multipart excepted - its row is locked because the transport owns the boundary), file mode's generated type is chosen from common media types or auto-detected from the extension, and with automatic body headers off the mode's expected header becomes a non-blocking amber advisory (in-field icon plus an editor stripe listing the missing suggestions). At runtime a generated header silently overwrites a same-named header from a dynamic map. There is no Content-Type field on the Body |
| HTTP-7 | Headers key policy: duplicate-key validation is case-insensitive (HTTP semantics) and includes generated rows; Content-Length is the only rejected user row, with a message stating the transport reality (the HTTP stack blocks length overrides) rendered with canonical casing regardless of typed casing, while Transfer-Encoding is forwarded verbatim and a transport refusal fails the block with the transport's own error; Host and Connection are allowed. The same rules with the same exact messages apply in the visual editor, in Code view (including a source-level duplicate scan), at save validation, and to dynamic header maps checked when the block executes with the source named in the error. The strip shows the first message plus a "(+N more)" expander |
| HTTP-8 | The Body section is available on every method (empty means none is sent), with a Body Mode enum: Text, Form (URL-encoded), Multipart (form-data), File. In-sheet mode switches retain every mode's draft payload; only the active mode's parameters persist on save |
| HTTP-9 | Form (URL-encoded) mode edits a map of form fields whose values are each a literal or a whole-value expression (HTTP-2); the generated Content-Type appears as the read-only generated row (HTTP-6), and each config section's informational notes render together in one styled note container |
| HTTP-10 | Multipart (form-data) mode edits a Parts list in the shared sheet language: each part is Kind (Text / File) + Name + Value or Source; part names are literal and each text part's value is a literal or a whole-value expression carrying the {x} toggle (HTTP-2); a file part's filename defaults to the source basename and its part content type auto-detects. The parts Code view keeps a valid-JSON shape - a literal value quoted, an expression a bare {{ expression }} in the value position - with exact per-part messages, counted from `Part #0`; an empty `"name"` or `"source"` counts as missing. The Visual view runs the same check: as soon as a row has any field filled and its Name, or a file part's Source, is empty, the red error strip above the footer shows the first bad part's message (`Part #<n>: text parts need "name" and "value"` or `Part #<n>: file parts need "name" and "source"`), each bad field takes the destructive error border, and the editor's Save is disabled (FIELDERR-1). A wholly empty row is dropped and not flagged, and `<n>` counts only the kept rows, so it matches the saved list and the Code view; duplicate part names are legal per multipart semantics. The generated multipart Content-Type with its boundary is the locked generated row (HTTP-6) |
| HTTP-11 | File-source values (File body mode, multipart file parts) accept artifact://, testdata://, or an absolute or relative path, resolving where the block runs; the empty state names these forms. A `..` segment is followed wherever it leads. Inside a Remote Execution body a `testdata://` or `artifact://` file source is read on WAVE and sent with the request; a plain path is read on the remote host (PYRUN-2) |
| HTTP-12 | Response handling is a mode switch in the Assert style: Body (default - response text in the body output) or File (the response streams to disk and the body output IS the path: an artifact reference on WAVE, a host path under Remote Execution; a File Path field appears (TDATA-10), the name and location auto-derived when it is empty; a sha256 output is populated). Both modes honor an optional Max Size cap - empty means 1 MB in Body mode and unlimited in File mode; hitting the cap logs a WARN and truncates, never errors |
| HTTP-13 | Transport identity and network path: client certificate and client key live in the "TLS / Certificates" group, accepted as file path, variable, or inline PEM with the SECFLD credential treatment; client identity is presence-based - configuring a certificate presents it when the server asks. TLS is provided by WAVE's own client rather than the host's system TLS library, so protocol-version and cipher choices are OS-independent and reproducible, identical on the local backend and inside remote-execution bundles; bulk encryption runs on the `cryptography` library where it loads and on pure-Python ciphers elsewhere, with the same bytes on the wire. The group pins the negotiated protocol version (min / max across TLS 1.0-1.3, ordering validated) and orders cipher preference from a fixed, host-independent catalog of common suites shown under both OpenSSL and IANA names (unknown names rejected by name); the picker is two tables split by protocol family with TLS 1.3 independently selectable (HTTP-16). Left unset, the block offers every catalog suite inside the selected range - the default list shown in gray (FIELD-10) - and nothing else. The Connection group carries a proxy mode with two choices (WAVE setting, the default - follows Settings > Network > Proxy for a request made from the WAVE host; Off - a direct connection). Off overrides the Proxy setting for that block, and a run on the WAVE host whose request went through a proxy says so in the run log (NET-10). On a remote host the Proxy row is disabled and reads "Remote host's settings": the request uses that host's own proxy settings. The row does not show the block's own choice there, so a Save of the block's configuration on a remote host stores no proxy choice, like a hidden row (SHELL-10); when the row shows again it starts on its default, WAVE setting (FIELD-8). Requests use HTTP/1.1; there is no HTTP/2 |
| HTTP-14 | A Text body that parses as JSON while no Content-Type header is set shows the amber in-field advisory (icon + tooltip, non-blocking) suggesting one be added |
| HTTP-15 | Evidence: INFO keeps the two summary lines; at DEBUG the block logs a combined multiline trace - one entry for connect + TLS (negotiated protocol, cipher, peer identity, validity window), one entry per exchange with the headers actually sent and received (redirect hops and retry attempts each an exchange), one timing entry (connect, first byte, download, total). Bodies never appear in the trace (sizes only); credential-named header values mask by name at capture on every hop in both directions regardless of value length (the per-block unmask choice keeps them readable, and a user-marked-secret trace output extends the treatment to all hop headers); the timing total covers the wire window only - first transport event to last across all attempts - never body building or artifact writing; masking additionally applies through the run registry; the same facts bind as a structured trace output for Asserts (cert days-to-expiry, time-to-first-byte); duplicate response headers are preserved in order in the trace while the headers output stays a map |
| HTTP-16 | Cipher picker (TLS / Certificates group): two tables split by protocol family. The TLS 1.0-1.2 table carries a per-suite compatibility tag ("1.0-1.2" or "1.2") naming the versions each suite applies to; the TLS 1.3 table carries no tag (every row is 1.3). Each table supports select and drag-reorder for client preference order within its own family; order never crosses families, since the two are separate offerings on the wire. A suite is shown only when its versions fall inside the selected min / max range, and a whole table is hidden when it has no in-range suites - out-of-range suites and tables are hidden, not dimmed. Suites appear under both OpenSSL and IANA names. Unchecking every suite is a valid explicit-zero state (offer no ciphers); a Reset control returns to the default: every suite inside the range. With no list set the footer reads `All N enabled` and `Default`; a list may name suites by their OpenSSL or IANA names and the picker keeps every one. |
:::
