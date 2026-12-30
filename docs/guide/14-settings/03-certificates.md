# Certificates

::: basics
A server shows a certificate to prove which server it is. Some Blocks check it when they connect. In 'Settings > Network > Certificates', you choose which certificates WAVE trusts for this check.

Open this page when a server uses a certificate from an internal authority, such as one of your own company.

::: details
When a Block connects to a server over TLS, WAVE can check the certificate of that server. The page 'Settings > Network > Certificates' sets which certificates WAVE trusts when the Block names none itself.

One rule holds for every place where WAVE checks a server certificate:

- [HTTP](../../blocks/03-network/01-http.md)
- [SQL](../../blocks/05-databases/01-sql.md), for PostgreSQL, MySQL / MariaDB, Oracle and SQL Server
- [OpenSearch](../../blocks/05-databases/02-opensearch.md)
- Every [Kubernetes](../../blocks/07-kubernetes/index.md) Block
- [Helm](../../blocks/08-helm.md), for the cluster and for the chart repositories
- 'Get Tables' in the SQL editor and 'Get fields' in the OpenSearch editor

::: design
**REQ-4.5.16** Certificate trust

Every place WAVE verifies a server certificate follows one rule: the HTTP block, the SQL block (PostgreSQL, MySQL / MariaDB, Oracle, SQL Server), the OpenSearch block, every Kubernetes block, and Helm for both its cluster and its chart repositories. The editor helpers SQL Get Tables and OpenSearch Get fields follow it too.
:::

## What a Block trusts

::: basics
Some Blocks have the setting 'CA Certificate', for the certificate of the authority that you trust. When you set it, the Block trusts only that certificate. When it is blank, the Block trusts the public authorities, and the certificates that you added in Settings.

::: details
The setting 'CA Certificate' of a Block holds the certificate of the authority that you trust. With 'Verify Server Certificate' on, it decides what the Block trusts:

| 'CA Certificate' | What the Block trusts |
|---|---|
| Set | Only that certificate. |
| Blank | The Additional Certificates in Settings, and the public authorities that you chose there. |

A Kubernetes or Helm Block takes 'CA Certificate' for the cluster from its session.

A trusted certificate can be a root or an intermediate. The check stops at the first certificate that WAVE trusts, so an intermediate that you add needs no root beside it. The certificate that you add decides how far the check goes.

Environment variables of the WAVE host that name certificate files or folders never change what a Block trusts. The same holds for variables that change the settings of the TLS library.

A PostgreSQL connection with TLS off is a plain connection. WAVE does not ask the server for TLS at all.

::: design
**REQ-4.5.16**

**The rule**: With Verify Server Certificate on, a CA Certificate set on the block, or on its session for the Kubernetes and Helm blocks, is the only certificate the block trusts, as curl's own CA option behaves. With it blank, the block trusts the Additional Certificates in Settings plus the public certificate authorities chosen there. Any trusted certificate completes a chain, whether it is a root or an intermediate: a certificate an admin adds is a complete trust point on its own and the check stops there, as curl does, so there is no separate chain setting and the certificate added decides how far the check goes. Environment variables of the WAVE host that name certificate files or folders, log TLS secrets or change the TLS library's configuration never change trust.

**Certificate files**: The HTTP, OpenSearch and SQL blocks take their CA Certificate, Client Certificate and Client Key as files or as PEM text, and one shared reader reads them for all three. Each row is a plain text row that takes the PEM text itself or names a file in one of three forms:

| Form | Which file |
|------|------------|
| A path | A file on the machine where the block runs |
| `testdata://folder/name` | A Test Data file of the running test (REQ-3.4.3.2) |
| `artifact://folder/name` | A file an earlier block of the run wrote |

**TLS off**: A PostgreSQL connection with its TLS row off is a plain connection: WAVE asks the server for no TLS at all rather than trying it unverified.
:::

## Certificate files in a Block

::: basics
In the HTTP, OpenSearch and SQL Blocks, you can paste the text of a certificate in PEM format. You can also name a file that holds this text, such as a file from Test Data. With a file in another format, the Block fails before it connects.

::: details
In the HTTP, OpenSearch and SQL Blocks, 'CA Certificate', 'Client Certificate' and 'Client Key' each take the PEM text itself or the name of a file. You can name a file in three ways:

| What you enter | Which file the Block reads |
|---|---|
| A path | A file on the machine where the Block runs. A relative path starts at the home folder of the account that the Block runs as. |
| `testdata://folder/name` | A [Test Data](../11-results/04-test-data.md) file of the Test that runs. |
| `artifact://folder/name` | A file that an earlier Block of the run [wrote](../11-results/03-artifacts.md#write-files-from-a-test). |

'Get Tables' in the SQL editor and 'Get fields' in the OpenSearch editor take the same.

When a `testdata://` or `artifact://` file does not exist, the Block fails, and the message names the file. Inside a [Remote Execution](../../blocks/04-remote/04-remote-execution.md), the Block refuses both references, because they name files on the WAVE host. Use a path on the remote host there, or the PEM text.

The file must hold PEM text. With a file in another format, such as DER, the Block fails before it connects. In SQL and OpenSearch, the reason is `Validation`. The message names the setting and the path of the file:

- `CA Certificate is not PEM text: {path}`
- `Client Certificate is not PEM text: {path}`
- `Client Key is not PEM text: {path}`

So a wrong file never looks like a server that does not answer.

These Blocks take a certificate only as PEM text, not as a file: [K8s Connect](../../blocks/07-kubernetes/01-connect-to-a-cluster.md) for all its certificates, and [Helm Install and Helm Upgrade](../../blocks/08-helm.md) in 'Repository CA Certificate'.

::: design
**REQ-4.5.16**

SQL Get Tables and the OpenSearch field lookup take the PEM text or the same three forms. A `testdata://` or `artifact://` file that does not exist fails with a message that names the file. Inside a Remote Execution body the two references are refused with the message the other file rows give there, because both name files on WAVE. A file that is not PEM text, a DER certificate for example, fails the block with reason Validation before anything connects, naming the row and the path the block reads: `CA Certificate is not PEM text: {path}`, `Client Certificate is not PEM text: {path}` or `Client Key is not PEM text: {path}`. The block never reaches the server with such a file, so the failure is never reported as a server that does not answer. The K8s Connect block takes its certificates as PEM text, not as files, and is not affected.

A relative path of such a file starts at the home folder of the account that the block runs as.
:::

## Choose the public authorities

::: basics
WAVE comes with a list of public certificate authorities, and uses it by default. You can choose the list of the WAVE host's operating system instead.

::: details
Under 'Public Certificate Authorities', pick one of two cards, with the mouse or the arrow keys. Then click 'Save'.

| Source | What it is | When to use it |
|---|---|---|
| WAVE's built-in list (the default) | Mozilla's public list, which comes with WAVE. The card shows its date and the number of authorities. | You want the same result on every WAVE host. An old or changed system store cannot change it. |
| This WAVE host's store | The certificates of the operating system, which follow its updates. WAVE finds them in the standard places of the system. | Your WAVE is older, and its built-in list is out of date. |

What the page shows below the cards depends on your choice:

- **Built-in Authorities**: A list that you can read but not change, with the name, the organization and the expiry date of each authority.
- **WAVE Host's Store**: The path of the store, the number of certificates in it and the date of its last change.

When the WAVE host has no store, you cannot choose its card. WAVE also refuses that choice at 'Save'. The page then says `No certificate store found on this WAVE host`.

The choice belongs to this WAVE alone, and WAVE keeps it in its [config file](01-config-file-and-data-folder.md).

::: design
**REQ-4.5.16**

**Public certificate authorities**: Settings > Network > Certificates offers two sources. WAVE's built-in list, the default, is Mozilla's public list bundled with WAVE: dated, with a known count, and the same on every WAVE host, so a WAVE host whose system store is old or modified cannot change a result. This WAVE host's store follows the operating system's own certificate bundle and its updates, for the case where the built-in list of an older WAVE falls behind; WAVE reads that bundle from the operating system's standard locations itself, and choosing it is refused at Save when the WAVE host has none. Settings shows the built-in list's date and count and lists its authorities read-only, or, for the host store, shows the store, its certificate count and when it last changed.
:::

## Add your own certificates

::: basics
Click 'Add certificate', then paste the certificate or choose its file. Click 'Add', and then 'Save'. Every Block with a blank 'CA Certificate' now trusts it.

::: details
Under 'Additional Certificates', add the certificates of your internal authorities. WAVE trusts them together with the public authorities, whichever source you chose.

1. Click 'Add certificate'.
2. Paste the text of one or more certificates in PEM format. Or use 'Click or drop file here' to choose a `.pem`, `.crt` or `.cer` file, in PEM or DER format.
3. Read the list of certificates that WAVE found, with their name, type and expiry date. Clear the checkbox of each one that you do not want.
4. Click 'Add'. The checked certificates go into the table on the page.
5. Click 'Save'.

The certificates of a file replace what is in the text area. On the keyboard, press `Enter` or `Space` on 'Click or drop file here' to pick a file.

An expired certificate has the badge 'Expired'. Its checkbox stays selected, and you can add it. A certificate that is in the table already shows 'Already added', and you cannot select it.

These messages tell you what is wrong with the text or the file:

| Message | What it means |
|---|---|
| `Certificate {n}: not a CA certificate` | WAVE takes only certificates of certificate authorities. `{n}` is the number of the certificate in the text. |
| `Certificate {n}: not a valid certificate` | WAVE cannot read this certificate, for example because its text is damaged. |
| `The text contains a private key; paste certificates only` | WAVE refuses a private key. |
| `No certificate found` | The text holds no certificate. |
| `{file name} is not a PEM or DER certificate file` | The file has another format. |
| `Could not read the certificate file. Try again, or paste the certificate text above.` | The read of the file failed, and WAVE cannot say why. |

The table on the page shows the name, the type (Root or Intermediate) and the expiry date of each certificate. With none added, it says `No additional certificates`. You can search the table. To remove one certificate, click its trash icon. To remove several, use 'Delete' under 'Mass Action'. Then click 'Save'.

Expiry dates in the tables use the [time zone](index.md#time-zone) that you chose.

The Additional Certificates are shared work. WAVE keeps them in its data folder, and they are part of [backup and restore](06-backup-and-restore.md).

### Look at a certificate

Click the eye icon in the row of any certificate, built-in or additional. A window opens and shows:

- 'Subject', 'Issuer', 'Type' and 'Path length'.
- 'Valid from' and 'Valid to'. A badge says 'Valid' in green, 'Expires in N days' in amber when 30 days or fewer remain, or 'Expired' in red.
- 'SHA-256 fingerprint', which identifies the certificate, with a button to copy it.
- 'Serial number', 'Key', 'Signature algorithm', 'Key usage', 'Subject Key ID' and 'Authority Key ID'.
- 'PEM', the text of the certificate, with a 'Copy' button.

::: design
**REQ-4.5.16**

**Additional Certificates**: An admin adds the certificates of internal authorities, roots or intermediates, by pasting PEM text or choosing a PEM or DER file. Only certificate authority certificates are accepted, a pasted private key is refused, an expired certificate is marked but allowed, and a certificate already in the list is shown as already added. Each certificate is identified by its SHA-256 fingerprint. The list lives in WAVE's data folder as shared work and is part of backup and restore; the choice of public source is this WAVE's own setting, kept in its config file (REQ-4.7.17).

A certificate that WAVE cannot read lists `Certificate {n}: not a valid certificate` under the table.
:::

## Blocks on a remote host

::: basics
A Block inside a Remote Execution follows the same rule on the remote host. The certificates that you added in Settings go with the run.

::: details
A Block inside a [Remote Execution](../../blocks/04-remote/04-remote-execution.md) checks certificates on the remote host, by the same rule. When its 'CA Certificate' is blank, your choice of public authorities decides what it trusts:

- **WAVE's built-in list**: The built-in list and the Additional Certificates go to the remote host with the run.
- **This WAVE host's store**: The remote host uses its own store, together with the Additional Certificates.

::: design
**REQ-4.5.16**

**Remote hosts**: A block inside a Remote Execution body verifies on the remote host by the same rule. WAVE's built-in list and the Additional Certificates travel with the run; when the source is this WAVE host's store, the remote host uses its own store plus the Additional Certificates.
:::

## See what a run trusted

::: details
When a Block with a blank 'CA Certificate' checks a server certificate, it writes one `DEBUG` line in the run log. A run writes it only at that [log level](../09-run-and-debug/07-console.md#filter-by-level). To see it, set 'Log Level' under 'Runtime Options' in the Workbench to `DEBUG` before the run. For a run outside the Workbench, set 'Run Log Level' in [Settings](index.md#log-levels). The line names the source of the public authorities. It also says how many Additional Certificates the Block trusted, when there are any.

A Block with 'CA Certificate' set writes no such line.

::: design
**REQ-4.5.16**

**Run log**: Each block run that verifies a server certificate with a blank CA writes one DEBUG line naming the source used and, when there are any, how many additional certificates it trusted. A block whose CA is set writes none.
:::

::: design
## Design decisions

| ID | Decision |
|----|----------|
| NET-5 | Certificates opens with Public Certificate Authorities: two option cards, "WAVE's built-in list" (`Mozilla's public list, {Month YYYY}, {N} authorities. Same on every WAVE host.`), selected by default, and "This WAVE host's store" (`Follows this machine's system updates.`). The date and count come from the bundled list itself; the count uses tabular digits. The cards form a radio group that the arrow keys move through. A hovered card shows its border in `--color-border-strong` and its background in `--color-bg-subtle`; keyboard focus draws the focus ring around the whole card. With the built-in list selected, the Built-in Authorities table lists the bundled authorities read-only - Name, Organization, Expires, with an eye icon per row and no selection. Expires uses the shared date display, like Added on SSH Hosts (`Dec 20, 2043 UTC`, following the Time Zone preference, REQ-4.7.19), from the full UTC instant the server sends, in tabular digits. |
| NET-6 | With This WAVE host's store selected, the Built-in Authorities table gives way to WAVE Host's Store, a lock-marked read-only summary of the store WAVE reads: Store (its path), Certificates (the count) and Last changed. When the WAVE host has no store, the summary reads "No certificate store found on this WAVE host" and the host-store card is disabled. |
| NET-7 | Additional Certificates, always shown below the source, lists the certificates an admin added: Name, Type (Root or Intermediate) and Expires, with an eye icon and a trash icon per row. Search sits on the left; Mass Action, with Delete as its only item, and Add certificate sit on the right. Expires uses the shared date display in tabular digits, as in NET-5. Empty, the table reads "No additional certificates" with its Add certificate button and draws no paging footer (LIST-27). |
| NET-8 | Add certificate opens the shared edit dialog titled "Add Certificate" with Cancel and Add, its header and footer in view and its body scrolling with many certificates (NET-4): a monospace text area for pasted PEM, and below it a compact one-row file drop zone ("Click or drop file here", `.pem, .crt, or .cer`), the drop zone the import dialog shares. The drop zone is a button that Enter or Space opens the file picker from; its accessible name stays "Click or drop file here" after a file is chosen, and the chosen file name becomes its description, in the shared drop zone, so the import dialog follows. A chosen file, PEM or DER, is read and its certificates' PEM replaces the text area's content. A file read that fails with no reason from the server shows `Could not read the certificate file. Try again, or paste the certificate text above.` in the error text color. The text is read as it changes, and every certificate found lists as a row of checkbox, Name, Type and Expires, the columns of Additional Certificates, Expires in the shared date display (NET-5). An expired certificate carries the "Expired" badge and stays checked and allowed. A certificate already in the page's staged table reads "Already added" in muted text with its checkbox disabled. Problems list under the table in the error text color: `Certificate {n}: not a CA certificate`, `The text contains a private key; paste certificates only`, `No certificate found`, `{file name} is not a PEM or DER certificate file`. Add adds the checked certificates to the page's table. |
| NET-9 | The eye icon on any certificate row, built-in or additional, opens the certificate dialog: Subject, Issuer, Type, Path length, Valid from, Valid to with a status badge (Valid in green; Expires in N days in amber when 30 days or fewer remain; Expired in red), SHA-256 fingerprint with a copy button, Serial number, Key, Signature algorithm, Key usage, Subject Key ID, Authority Key ID, and the PEM read-only with Copy. A corner X and Close dismiss it. |
:::
