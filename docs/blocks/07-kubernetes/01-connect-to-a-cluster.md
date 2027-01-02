# Connect to a cluster

::: basics
K8s Connect gives a Test access to a Kubernetes cluster. You tell it where the API server of the cluster is and how WAVE signs in. The Block gives you a session, which every other Kubernetes Block needs.

::: details
K8s Connect is the first Kubernetes Block in a Test. The group 'Connection' holds these settings:

| Setting | What it is | Default |
|---|---|---|
| API URL | The address of the API server, with `http` or `https`. It can have a port, and a path when the cluster is behind a gateway. | - |
| Namespace | The namespace for each Block that uses the session and sets none of its own. | `default` |
| Timeout | The time for a request, in seconds. | 30 |

The Block has two outputs:

- **K8s Session** holds the address, the credentials, the certificate settings and the namespace. It is a kubeconfig document that `kubectl` can read too. Give it to every other Kubernetes Block.
- **Cluster Version** is the version of Kubernetes that the cluster runs.

The session is a secret, so its 'Secret' checkbox is on at first. Turn the checkbox off only when you want to show the value.

The session is a value and not an open connection. Each Block opens the connection that it needs and closes it again, so there is nothing to close at the end of a Test.

::: design
**REQ-5.1.1** Kubernetes API

**Stateless Context Model**: Kubernetes API access is authenticated per request over HTTPS; there is no session to establish or tear down. The unit of connectivity is a context bundle - server URL, trust material, credential, default namespace - produced by the K8s Connect block as a kubectl-compatible kubeconfig document in a secret-protected variable and consumed by every Kubernetes block. There is no server-side connection registry and no pooling layer: each block execution opens what it needs and closes it, and the context travels as a value into any execution locus, including remote ones.

'API URL' takes an `http` or `https` address, with any port and with a path for a cluster behind a gateway. 'Namespace' is `default` and 'Timeout' is 30 seconds until the author changes them.
:::

## Credentials and certificates

::: basics
Give WAVE a bearer token, a client certificate, or both. Leave both empty when the cluster lets you in without them. You can keep these values in a connection profile.

WAVE checks the certificate of the API server. When your cluster has a certificate authority of its own, give its CA certificate to K8s Connect.

::: details
Use the credentials of a service account. You can fill in the token, the client certificate, both or neither. Use neither for access that is anonymous or goes through a proxy.

| Setting | What it does |
|---|---|
| Bearer Token | The token that WAVE sends with each request. |
| Client Certificate, Client Key | The pair that WAVE shows when the TLS connection starts. A certificate that the cluster knows is also the identity of WAVE. |

The certificate and its key go together: WAVE refuses one without the other. Give both as PEM text. They are in the group 'TLS / Certificates', and the token is in 'Authentication'.

The credentials come from you: from a profile, a variable or the output of an earlier Block. WAVE opens no login page, runs no login plugin and reads no kubeconfig file on the WAVE host.

### Check the server

These settings are in the group 'TLS / Certificates'. Every Kubernetes Block and the [Helm](../08-helm.md) Blocks check the server by the rules of the session. There is one difference: Helm does not use the TLS versions and the cipher suites.

| Setting | What it does |
|---|---|
| Verify Server Certificate | Checks the certificate of the API server. It is on by default. You can turn it off for a lab cluster. |
| CA Certificate | The only certificate that the session trusts, as PEM text. When it is empty, the session trusts the Additional Certificates and the public authorities that you chose in [Settings](../../guide/14-settings/03-certificates.md). |
| TLS Server Name | The name that the certificate of the server must have. Set it when you reach the server through a tunnel or by its IP address. |
| Min TLS Version, Max TLS Version | The range of TLS versions that WAVE offers. The defaults are TLS 1.2 and TLS 1.3. |
| Cipher Suites | The ciphers that WAVE offers, in your order. By default, WAVE offers every cipher that it supports for these versions. You choose them as in [HTTP](../03-network/01-http.md#certificates-and-tls). |

### Keep the values in a profile

A [connection profile](../../guide/12-connection-profiles.md) of the type `kubernetes` holds where the cluster is, how WAVE trusts it and who WAVE is to it. A new profile opens with the type `custom`, so choose `kubernetes` first.

- **Starting values**: The namespace starts as `default`, and the certificate check starts as on.
- **Empty fields**: An empty field means that you gave no value. WAVE keeps each value as you typed it, spaces too.
- **Switches and modes**: A profile only gives values. You still turn on a switch, such as 'Get SA Token', on the Block itself.
- **Kubeconfig**: A profile has separate fields and does not take a kubeconfig document. For a minikube, kind or k3s cluster, copy the client certificate and the key out of its kubeconfig by hand.

::: design
**REQ-5.1.1**

**Authentication**: Two credential forms are supported, both ServiceAccount-shaped: bearer tokens, sent per request, and client certificates, presented during the TLS handshake. Server trust follows WAVE's certificate trust rule (REQ-4.5.16): a profile- or parameter-supplied CA certificate is the only certificate trusted, and with none the session trusts the Additional Certificates and the public authorities chosen in Settings; a TLS server-name override directs certificate verification when the server is reached through a tunnel or by IP literal; verification can be explicitly disabled. Credentials are supplied by the user - from a Kubernetes profile, a variable, or a prior block's output - and WAVE performs no interactive or plugin-based login flows and reads no kubeconfig files from the backend host, keeping engine behavior free of hidden host state.

The client certificate and its key are PEM text, and the Block refuses one without the other. 'Min TLS Version' is TLS 1.2, 'Max TLS Version' is TLS 1.3 and 'Cipher Suites' offers every supported cipher of that range, until the author changes them. Helm does not use the TLS versions and the cipher suites of the session.
:::

## Get a token for the run

::: basics
Some tokens expire soon. Turn on 'Get SA Token', and K8s Connect asks the cluster for a new token that lasts for the whole run.

::: details
'Get SA Token' is in the group 'Authentication'. K8s Connect then uses your credential once, to ask the cluster for a token of a service account. The new token takes the place of the bearer token in the session, so your own token can expire during the run. The command `kubectl create token` works the same way.

When the switch is on, these settings show:

| Setting | What it is | Default |
|---|---|---|
| Service Account | The service account that the token is for. | - |
| SA Namespace | The namespace of that service account. | `default` |
| Duration (s) | How long the token lasts, in seconds. The minimum is 600, which is ten minutes. | 14400, which is four hours |

The cluster can give a shorter time than you asked for, and it gives no warning. WAVE reads the real time from the answer of the cluster, and the run log says until when the token is valid.

Your credential must have the right to create tokens for the service account. Without it, the Block fails with the explanation of the cluster. Some of the oldest clusters that WAVE supports cannot create such tokens. You see the same error there.

::: design
**REQ-5.1.1**

**Run-Scoped Tokens**: The connectivity layer exposes the cluster's TokenRequest API: given any credential permitted to mint tokens for a ServiceAccount, it requests a token with a caller-chosen lifetime (the API's minimum is ten minutes, enforced up front). The granted lifetime is read back from the cluster's response, because servers cap requests silently. K8s Connect uses this for its run-token mode, exchanging a possibly short-lived organization credential for a token that lasts the test run; on the oldest supported clusters the endpoint exists only where the API server issues bound service-account tokens, and the ordinary permission-error path reports that plainly. Token lifecycle beyond this single exchange is the workflow author's domain, composed from ordinary blocks.

'SA Namespace' is `default` and 'Duration (s)' is 14400, which is four hours, until the author changes them. The run log says until when the token is valid.
:::

## Act as another user

::: basics
A Kubernetes Block can send its request as another user. Use this to test what a role can do. The cluster decides, so the Test proves the real permissions of the role.

::: details
The Blocks that use the session have the settings 'Impersonate user' and 'Impersonate groups', in the group 'Advanced'. The request still uses the credential of the session, and names the other user beside it.

- One session can check several roles, one after another. You need no credential for any of them.
- The identity of the session needs the right to impersonate. Without it, the cluster refuses, and you see a normal permission error.
- Separate several groups with commas.
- Groups need a user. When you fill in groups alone, WAVE refuses before it sends anything.

::: design
**REQ-5.1.1**

**Impersonation**: Any request the layer sends can be attributed to a different identity: a user, optionally with group memberships, carried in the standard Kubernetes impersonation headers beside the session's own credential. The cluster decides what that identity may do, so a test proves a role's real permissions instead of a WAVE-side approximation of them, and one connected session can check several roles in turn without holding a credential for any of them. The session's own identity must hold the right to impersonate; where it does not, the cluster refuses in the ordinary authorization path and the denial reads like any other. Groups named without a user are rejected before the request leaves WAVE, because the API server answers that shape with a bare server error that explains nothing.

'Impersonate groups' takes several groups with commas between them.
:::

## Proxy and remote hosts

::: basics
A Block connects to the cluster from the machine where it runs. On the WAVE host, it follows the proxy setting of WAVE. Inside a Remote Execution, it connects from the remote host.

::: details
| Where the request goes from | How it reaches the API server |
|---|---|
| The WAVE host, when the proxy is on in Settings | Through the proxy or directly, as the setting decides for the address of the server. |
| The WAVE host, to a local address | Directly, unless the setting sends local addresses through the proxy too. The local port of an [SSH tunnel](../04-remote/02-ssh-tunnels.md) is a local address. |
| A remote host | Without the proxy, always. |

Through a proxy, the TLS connection and its checks still go from WAVE to the API server. See [Proxy](../../guide/14-settings/04-proxy.md).

A Kubernetes Block inside a [Remote Execution](../04-remote/04-remote-execution.md) acts the same as on the WAVE host. Only the place in the network differs. [Kubernetes](index.md#where-the-blocks-run) tells how to reach a private cluster.

A Block that moves a lot of data, such as a long list, a log or a copy, runs at the speed of the network. Other runs and the rest of WAVE keep their normal speed meanwhile.

::: design
**REQ-5.1.1**

**Proxy**: When Settings > Network > Proxy is on, the REST client and the exec WebSocket client reach the API server from the WAVE host through the proxy or directly, as the setting's route decision says for the server's address. Through the proxy the connection is a tunnel the proxy opens to the server, so TLS and its checks stay end to end. A server URL on a local address, an SSH tunnel's local port included, connects directly unless the setting sends local addresses through the proxy too, and a block on a remote host never uses the proxy (REQ-4.7.14).

**Remote Execution Fitness**: The clients and the verb cores above them import nothing outside the standard library and WAVE's TLS engine, carry no framework types, and are vendored source-identical into the Remote Execution bundle. The run also carries the `cryptography` build that fits the host (REQ-3.4.1.3), so a large transfer runs at the same speed there as on WAVE; on a host where no carried build fits, the block runs on the pure-Python ciphers with the same wire bytes and no message. A verb answers in plain structured data, which WAVE turns back into its own runtime values on return, registering the secrets the verb found before any of those values is handed on. A Kubernetes block inside a remote container therefore behaves byte-for-byte like the same block on WAVE, differing only in network vantage point - which is the point of running it there.

WAVE connects to Kubernetes API servers through its own Python client layer: a narrow REST client, a WebSocket stream client, and the per-verb operation cores the Kubernetes blocks run on, built on WAVE's TLS engine and the standard library only. The TLS engine is the one the HTTP client plugin uses (REQ-3.4.1.4): the handshake and every wire decision are WAVE's own, and the bulk encryption of the records runs on the compiled `cryptography` library where it loads and on pure-Python ciphers where it does not, with the same bytes on the wire. A block that moves a large body over HTTPS (a Get of a long list, Logs, Copy) therefore runs at the speed of the network, and the API, other runs and MCP keep their normal response times while it runs. The layer speaks Kubernetes REST conventions directly - API group/version/resource paths, standard HTTP verbs, JSON bodies - for exactly the operations the Kubernetes blocks need. It deliberately does not embed a generated Kubernetes client library: the surface is small, and a self-contained client is what lets the identical client run on the WAVE host and inside a pushed Remote Execution bundle with the same TLS behavior in both places.
:::

## Cluster versions

::: basics
WAVE works with Kubernetes 1.19 or newer. K8s Connect checks the version when it connects.

::: details
K8s Connect refuses a cluster older than 1.19. WAVE uses only the parts of the API that Kubernetes keeps stable, so newer versions work too. Only [K8s Script](04-run-and-copy-in-pods.md#run-a-command-or-a-script) needs more: a cluster of version 1.30 or newer.

The cluster itself tells WAVE which kinds of objects it serves, with the kinds that an add-on brings. See how to [pick a kind](index.md#pick-a-kind) in the other Blocks.

::: design
**REQ-5.1.1**

**Discovery and Version Alignment**: The layer reads the cluster's version endpoint and its API discovery documents. The version read enforces the 1.19 minimum at connect time; discovery maps resource kinds to their serving endpoints and scopes (namespaced or cluster-wide) and validates author-supplied API versions before any operation, producing a plain "this cluster does not serve X" failure instead of a raw HTTP error. Resolution follows the cluster's own precedence, so a kind, its plural, its singular form and its kubectl short name all reach the same endpoint, and a group whose discovery document the cluster refuses to serve is skipped rather than treated as fatal - the same tolerance kubectl shows. Aggregated API groups, the ones an add-on serves through the API server rather than the API server itself, are reached over the same paths with the same credential; the resource metrics group is read that way, and its presence is established by asking for the group root, so a cluster without it is reported as missing that API rather than as a failed read. Operations pin generally-available endpoints only, which Kubernetes guarantees stable, so compatibility with new cluster versions requires no WAVE changes.

K8s Script needs a cluster of version 1.30 or newer.
:::

## Errors

::: basics
When K8s Connect cannot connect or sign in, the Block fails. The message tells you where to look: the credentials, the permissions or the connection.

::: details
K8s Connect has no setting 'On error', so every error fails the Block. To handle the error in the Test, put the Block in a [Try / Catch](../02-controls/06-try-catch.md).

The message starts with what K8s Connect tried: `Could not read the Kubernetes version from`, or `Could not get a run token for service account`. The rest tells you the cause:

| What went wrong | What the message says |
|---|---|
| The cluster does not accept the credentials. | `failed (401)`, with the text of the cluster. |
| The identity does not have the permission, for example to create a token. | `failed (403)`, with the explanation of the cluster. |
| The connection fails. | `Could not connect to the Kubernetes API`, with the address and the cause. |
| WAVE does not trust the certificate of the server. | `Could not verify the TLS certificate`, with the address and the cause. |
| The time runs out. | `timed out after`, with the time. |

For a cluster that is too old, the message is `WAVE needs Kubernetes 1.19 or newer`, with the version of the cluster.

The other Blocks have messages for the objects that they work on. [Kubernetes](index.md#errors) lists them.

::: design
**REQ-5.1.1**

**Error Classification**: API failures map to exact, distinguishable messages: authentication failures (rejected credentials), authorization denials (RBAC, carrying the cluster's explanation), missing objects (named, with namespace), write conflicts, transport and TLS failures (attributed to the connection), and deadline expiries. A write conflict is told apart by its HTTP status, 409, rather than by the reason word the cluster puts beside it, and carries the cluster's text once: `Kubernetes refused the change: <cluster message>`. Three answers keep rows of their own ahead of it: a create of an object that already exists, a manifest whose fields the cluster rejects, and a 409 with no text, which names the verb, kind, object and status. The classification keeps configuration problems, permission problems, and product-under-test problems apart at a glance, and every message is stable enough to assert on.

K8s Connect has no 'On error' setting, so every error fails the Block.

Every message of K8s Connect starts with what it tried: `Could not read the Kubernetes version from` and the address, or `Could not get a run token for service account` and its name. Refused credentials then read `failed (401)`, and a missing permission reads `failed (403)`, both with the text of the cluster.
:::

::: design
## Design decisions

### K8s Connect

| ID | Decision |
|----|----------|
| K8SCON-1 | Modeless credentials - no auth-mode selector exists. The optional Bearer Token (Authentication) and the optional TLS client certificate pair (TLS / Certificates) are simultaneously visible; any combination is valid, including neither (anonymous or proxied access) |
| K8SCON-2 | SA-token acquisition lives inside Authentication as a "Get SA Token" toggle - there is no separate group. Ticking the toggle reveals Service Account, SA Namespace, and Duration (s). The exchange explanation (a cluster-minted service-account token lasting the run, the kubectl create token mechanism, the minted token replacing the bearer token in the session) lives in the toggle's info badge, never in a group footer |
| K8SCON-3 | Labels: "Bearer Token" (not "Token"), "Get SA Token", "Verify Server Certificate" (not "Verify SSL"). The shared TLS / Certificates section keeps one label set across plugins, so the HTTP plugin carries the same "Verify Server Certificate" label (labels only; parameter names are each plugin's own) |
| K8SCON-4 | The K8s Session secret output's Secret checkbox renders checked by default with no lock; unchecking is a deliberate reveal |
| K8SCON-5 | Connect outputs are minimal: K8s Session and Cluster Version only. It offers no other outputs, such as a version-minor integer, the granted token lifetime, the raw SA token or the authenticated identity |
| K8SCON-6 | Text rendered inside a config sheet is shippable product copy only. Pinned footers - Authentication: "How WAVE identifies itself to the cluster: an optional bearer token, a TLS client certificate, or neither (anonymous or proxied access)"; TLS / Certificates: "Server trust and TLS behavior. A client certificate the cluster's client CA recognizes is also the identity WAVE presents" |
| K8SCON-7 | Server trust: with Verify Server Certificate on, a CA Certificate set on Connect is the only certificate the session trusts; left blank, the session trusts the Additional Certificates and the public authorities chosen in Settings > Network > Certificates, so a blank CA verifies like kubectl falling back to system roots instead of failing. Every K8s block and Helm's cluster connection use the session's trust, and the CA Certificate help states the rule. |

### Kubernetes profile

| ID | Decision |
|----|----------|
| K8SPROF-1 | The Kubernetes profile stores explicit fields, never a kubeconfig document. It has no kubeconfig or context field, the API server field is named the way the Connect block names it, and the profile carries the client certificate pair the block accepts. A kubeconfig is what a connection produces, not what a profile stores |
| K8SPROF-2 | There is no kubeconfig import that fills the fields in one step. The cost is accepted: a minikube, kind or k3s cluster means digging the client certificate and key out of a kubeconfig by hand |
| K8SPROF-3 | A profile field's declared starting value is what a new profile opens with. Without it, a namespace declared to start at "default" would open blank, and a certificate check declared to start on would open neither on nor off, which is the worst of the three states for a security setting |
| K8SPROF-4 | Profile creation opens on the custom type, with an empty parameter list to fill by hand, so a new profile can be named and created without first choosing a type |
| K8SPROF-5 | There is no ldap profile type, because nothing behind that type answers a connection, and a profile type with no working block behind it is a form that leads nowhere <!-- repo-only --> |
| K8SPROF-6 | An empty profile field means the value was not provided, and profiles never change what was typed. Emptiness carries the meaning exactly as an omitted flag does, and no profile strips, canonicalizes or reformats a stored value where the author cannot see it happen. A value that is only whitespace is the author's own doing and is not rescued |
| K8SPROF-7 | A profile type's fields mirror the plugin that type exists for, under the plugin's own names, and carry what describes the target - where it is, how it is trusted, who WAVE is to it - and never per-request tuning. Applied to all three live types, it rules out an HTTP auth field whose name is off by a prefix, and an SSH or HTTP timeout whose profile default is a thousand times its plugin default, so that binding it would turn thirty seconds into eight hours |
| K8SPROF-8 | A profile carries no choice fields. The mode an author picks on a block is not stored on the profile, because a bound profile does not configure the block's controls - the author still ticks the switch and picks the mode by hand, so the stored value buys nothing while costing a field whose legal values the form cannot show. A binding supplies values only |
| K8SPROF-9 | Every profile type whose plugin ships is proven by a test where the profile's own fields drive that plugin through a real execution. A test that only feeds the profile to Log blocks, or asserts autocomplete text without running a request, does not count |
:::
