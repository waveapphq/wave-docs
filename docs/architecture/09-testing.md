# Testing

::: basics
This page is about the tests that check WAVE itself, not the Tests that you build in it. Some of them check that WAVE works with other systems, such as an SSH server. They use a real server, because only a real server shows how WAVE and that system behave together.

::: details
WAVE has end-to-end tests of three kinds: functional, integration and visual. This page tells how the integration tests work. An integration test checks a protocol that WAVE speaks with another system, such as SSH. [How WAVE is built](01-overview.md#technology) names the tools of all tests.

Integration tests run against real services, because a fake proves at most that the parts are connected. A real server also proves these points:

- WAVE speaks the protocol in the way that the server expects.
- The work really runs on the other side.
- WAVE and the server behave as they should when something fails.

::: design
Integration end-to-end tests exercise an external protocol and run against real backing services, never against in-process protocol fakes. A fake proves plumbing at best; only a real server proves protocol compatibility, real execution semantics, and failure behavior.
:::

## The services

::: basics
The real servers run in containers. All integration tests of a run share them. Some servers are hidden behind others, to test connections that go through a tunnel.

::: details
The services run as one stack of containers, which Compose starts. A service catalog among the end-to-end tests defines each service once: its image, its setup and its variants.

There are two kinds of services:

| Kind | Who can reach it | Used for |
|---|---|---|
| Published | The host, on a loopback port | What a test connects to directly, such as the SSH server of an [SSH Session Open](../blocks/04-remote/01-ssh-sessions.md) |
| Internal | Only the private network of the stack | A host behind a jump host, or a server that a test reaches only through a tunnel or from a remote host |

An internal service proves that a tunnel or a jump host works, because no other way leads to it.

::: design
**Service stack**: real services run as a compose-orchestrated container stack shared by every integration test of a run. Each service is defined once (image, provisioning, configuration variants) in a service catalog under the E2E tree. Services come in two visibility classes:

- **Published services** listen on host loopback ports and are the direct targets of
  workflow fixtures (for example the SSH endpoint a Session Open connects to).
- **Internal services** are reachable only on the stack's private network. They exist to
  prove genuine reachability boundaries: a nested host that can only be reached through a
  jump hop, and a traffic target that can only be reached through a tunnel or from a
  remote execution context.
:::

## Servers with another setup

::: basics
Some tests need a server with a special setup, such as an SSH server without SFTP. Each setup is a server of its own.

::: details
Each special setup runs as a separate service on its own port. For example, one SSH server has no SFTP, and another one forbids TCP forwarding. A test picks the behavior by the address that it connects to. No test changes the setup of a shared server.

::: design
**Configuration-variant services** express server-side test dimensions (for example an SSH endpoint without an SFTP subsystem, or one that forbids TCP forwarding) as separate service instances on distinct ports, so tests select a server behavior by endpoint rather than by mutating shared server state.
:::

## Failures on request

::: basics
A healthy server does not fail when a test needs it to. So a second, special server gives the wrong answers on request.

::: details
A fault-injection endpoint speaks the real protocol, but answers with a failure that a healthy server does not give:

- A status that says the service is not available.
- A page of a gateway where the answer of an API belongs.
- A wait so long that the time limit runs out.
- An add-on API that is not there.

It stands beside the real service and never replaces it. The real server always proves the case that works, and the endpoint proves only the failures.

A test picks the failure by the address that it connects to. So nothing changes on the server, and tests that run at the same time can ask for different failures.

The endpoint for Kubernetes is an example. It tells WAVE which APIs exist, and fails only when WAVE reads a resource. No real cluster can be made to do this.

::: design
**Fault-injection endpoints** speak the real protocol on the wire but answer, on request, with the failures a healthy server will not produce: an unavailable status, a gateway page where an API answer belongs, a stall long enough to expire a deadline, or an add-on API that is not there. They stand beside the real service, never in place of it: the happy path is always proved against the real server, and only the failure path is asked of the injector, so a client's error classification is tested without pretending a fake proves compatibility. The fault wanted is selected by the endpoint the fixture connects to, the same way a configuration variant is, so nothing is mutated and parallel shards ask for different faults at the same time. The Kubernetes endpoint is the worked example: it answers API discovery successfully and fails only the resource read, a split no real cluster can be talked into, which is the only way to reach the read-error paths at all.
:::

## Start and stop the services

::: basics
The script that starts the tests also starts the services before them and stops them at the end. A test never starts a service itself.

::: details
The host starts and stops the services, never a test:

| Run | What starts |
|---|---|
| A CI run with integration tests | The full stack, before the first test. It stops at the end, also when the run fails. |
| A run of a few chosen tests on your machine | Only the services that these tests need. |
| Functional and visual tests | No service. |

When the stack already runs, the start finds it and uses it again. The tests are split into shards that run at the same time. A shard waits until the health checks say that the services are ready, and then uses them.

::: design
**Lifecycle**: the host side owns the stack lifecycle. When a run holds integration tests, the CI entry point brings the full stack up before test shards launch and guarantees teardown on every exit path, and a local targeted run brings up only the services its specs need; functional and visual tests start no service. Bring-up is idempotent, so an already-running stack is detected and reused. Test shards themselves never manage services - they detect readiness through health gates and consume endpoints.
:::

## Keep tests apart

::: basics
Many tests run at the same time and share the services. A test that changes something there uses a folder, a login or a connection of its own. So no test disturbs another.

::: details
Each shard is a container of its own. The services are the only thing that the shards share. A shared service is safe for one of two reasons:

- The tests mostly read from it.
- Each test has something of its own on it. This is a remote path, a login made for the run, or a session of its own connection.

Some tests check a Block that works with files on a remote host. Each of them uses a folder of its own on the SSH server, and removes it at the end.

Each run must give the same result. So the host keys, the logins and the host names are fixed in the images of the services. The key files are in the repository, like the other test certificates.

::: design
**Isolation model**: test shards are fully isolated containers; the service stack is the one deliberately shared surface. Shared services are therefore either read-mostly by design, or consumed through per-test unique state (unique remote paths, per-run credentials, connection-scoped sessions) so parallel shards cannot interfere. Test determinism requirements (fixed host keys, fixed credentials, pinned hostnames) are baked into the service images, and the deterministic key material lives in the repository like other test certificates. File-addressed blocks prove their remote path against the SSH host of the stack under a per-test scratch directory the test itself removes.
:::

## The address of a service

::: basics
A service has one address when the tests run on the host, and another one when they run in a container. Shared helpers give each test the right one.

::: details
| Where the tests run | How they reach a service |
|---|---|
| On the host | Directly, on a loopback port |
| In a shard container of CI | Through the gateway from the container to the host |

Tests and their fixtures get the address from shared helpers. A fixture holds the address for the host. The step that imports the fixture into WAVE puts in the right address for the place where the tests run.

::: design
**Endpoint resolution**: tests and fixtures resolve service endpoints through shared configuration helpers that account for execution mode - direct loopback when the suite runs on the host, the container-to-host gateway when the suite runs inside CI shard containers. Fixtures carry the host-mode default; the import path injects the mode-correct endpoint.
:::

## Test a new feature

::: basics
When you add a feature that talks to another system, test it against a real server. If the stack does not have that server, add it.

::: details
The tests of the feature are part of the work on the feature:

1. Look for the service in the catalog.
2. If it is not there, add it.
3. Write the integration tests against it.

Do not add a simulated server for a protocol that a real service in the stack can serve. A fault-injection endpoint is allowed, because it only gives the failures that the real service cannot give.

::: design
**Coverage discipline**: when a feature that talks to an external system lands, its integration tests target the corresponding stack service; if the service does not exist yet, adding it to the catalog is part of that feature's test scope. Simulated servers are not added for protocols the stack can serve for real; a fault-injection endpoint is not one of them, because it exists for the failures the real service cannot be made to produce and never answers for it on the happy path.
:::
