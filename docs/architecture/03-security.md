# Security

::: basics
WAVE needs passwords and keys to reach the systems that you test. This page tells how it stores them, where it hides them, and what a Test can reach.

::: details
This page tells how WAVE protects credentials in its files and in what it shows. It also tells what a Test can reach on the WAVE host, and why a Test can use old versions of TLS. The last part names the one known weakness in the packages of WAVE.

::: design
The system implements a secure credential management pipeline:
:::

## Stored credentials

::: basics
WAVE encrypts a password before it stores it, and opens it only when it needs the real value. A Test can name a [connection profile](../guide/12-connection-profiles.md), so the password itself is not in the Test.

::: details
WAVE encrypts each credential with AES-256-GCM before it stores it. This method also shows if someone changed the stored value. WAVE opens the value only when it needs it, such as when a run uses it.

A Test can name the [connection profile](../guide/12-connection-profiles.md) that holds a credential. The credential itself is then not in the Test.

The key for the encryption comes from a key provider, a part of the code that can be replaced. The one in WAVE reads the key that you set, as [The secret key](../guide/07-secrets/02-secret-key.md#make-and-set-the-key) tells.

::: design
**Storage Flow**:
- User credentials are encrypted before storage
- Profile-based credential references avoid hardcoding
- Runtime decryption only when needed

**Data Protection**
- AES-256-GCM authenticated encryption for credentials at rest
- Pluggable encryption key provider (swappable key source)
:::

## Hidden secrets

::: basics
Mark a variable as secret, and WAVE masks its value in what it shows about a run. You can choose to show secrets.

::: details
By default, WAVE masks the value of each variable that you mark as secret. It does so in all of these places:

- the logs of a run
- the Console
- HTML reports
- JSON artifacts
- WebSocket messages

The switches in Settings > General can show secrets, and so can the 'Secrets' part of a Block, for that Block alone. [Masking and reveal](../guide/07-secrets/01-masking-and-reveal.md) tells how.

[Secrets](../guide/07-secrets/index.md) tells what counts as a secret.

::: design
**Access Control**
- Profile-based credential isolation
- Secret masking in all output channels (execution logs, console output, HTML reports, JSON artifacts, WebSocket messages) for explicitly marked secret variables

Masking is the default. The switches in Settings > General can show secrets, and so can the 'Secrets' part of a Block, for that Block alone.
:::

## Safe connections

::: basics
WAVE can encrypt its connections to other systems. It checks certificates, and it keeps a list of the SSH hosts that you trust.

::: details
Three things protect the connections that WAVE makes:

- **Encryption**: A Block can use TLS or SSH for its connection.
- **Certificates**: For TLS, WAVE checks the certificate of the server. [Certificates](../guide/14-settings/03-certificates.md) tells which ones it trusts.
- **SSH keys**: WAVE has its own list of SSH hosts with their keys. [Trusted SSH hosts](../guide/14-settings/02-trusted-ssh-hosts.md) tells how to make a Block check a host against it.

::: design
**Network Security**
- Certificate validation
- SSH key management
- Connection encryption
:::

## What a Test can reach on the WAVE host

::: basics
WAVE runs as its own user on the WAVE host. A Test can read and write only the files that this user can.

::: details
WAVE runs as a dedicated user of the operating system. This user account is the only limit on a Test. A Test has the same files, network access and process rights as this user, no more and no less. So a Block that takes a path on the WAVE host reaches each file that this user can read or write.

WAVE has no setting of its own that limits files. To give a Test more or less access, change the rights of the user in the operating system:

- the permissions of the user
- the groups that the user is in
- the disks and folders that are mounted where the user can see them

::: design
WAVE executes as a dedicated operating-system user, and that account is the sandbox: every filesystem path, network capability, and process right available to a workflow is exactly what the operating system grants that user. Plugins that accept host paths therefore reach precisely the files the WAVE user can read or write - no more, no less. Granting or reducing that reach is an operating-system administration act (user permissions, group membership, mount visibility), not an application setting; WAVE deliberately maintains no second, application-level filesystem policy that could drift from the real one.
:::

## TLS versions and known vulnerabilities

::: basics
An HTTP Block can use old versions of TLS on purpose. So you can test how a server answers a client that is not up to date.

WAVE ships its backend packages at versions with no known vulnerability. There is one exception, in a package that WAVE's own TLS client needs.

::: details
The HTTP Block uses a TLS client of WAVE's own. In its [TLS settings](../blocks/03-network/01-http.md#certificates-and-tls), you can set the TLS versions, from 1.0 to 1.3, and the list of ciphers that the Block offers. A client with strict rules refuses the old versions. WAVE allows them, so you can check how the server under test responds.

This covers only the requests that the HTTP Block sends. It changes nothing for the API of WAVE itself.

**Known vulnerabilities.** WAVE ships backend packages, and sends some packages to a remote host. All of them stay at versions with no known vulnerability, except one. A dependency audit reads the lock files and names every package that has a known vulnerability.

The exception is `ecdsa`, a package that WAVE's own TLS client needs. Its signing with a P-256 key has a known timing weakness, and no version fixes it. WAVE accepts this risk. Without `ecdsa`, WAVE would need another TLS client, and a Test could no longer control the TLS versions and the ciphers.

The weakness matters most for a connection that uses a client certificate with a P-256 key.

::: design
A workflow's outbound TLS is likewise a controllable test capability, not a hardened client posture. The HTTP client plugin uses WAVE's own TLS client, whose handshake and wire decisions WAVE makes itself (bulk encryption runs on the `cryptography` library where it loads, with the same bytes on the wire), so a test can pin any protocol version from TLS 1.0 to 1.3 and offer a specific cipher list - deliberately including legacy versions a hardened client would refuse - in order to exercise and verify how a server-under-test responds. This is scoped to the plugin's outbound test traffic and is independent of WAVE's own control-plane API.

**Known Vulnerabilities in Shipped Packages**

The backend packages WAVE ships, and the wheels it sends to a remote host, are kept at releases that carry no known vulnerability. A dependency audit reads the lock files and names every package that has one.

One package is an accepted risk: `ecdsa`. It has a known timing weakness in signing with a P-256 key and no fixed version. The library under WAVE's own TLS client needs it, so removing it would mean replacing the TLS client, and with it the control over protocol versions and ciphers that tests rely on. The weakness matters most for a connection that presents a client certificate with a P-256 key.
:::
