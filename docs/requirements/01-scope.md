# Scope

The requirements tell what WAVE must do. The [Guide](../guide/01-what-is-wave.md) and the [Blocks](../blocks/01-about-blocks.md) tell what WAVE does today.

::: basics
WAVE is a tool to test systems that have many parts. You design a Test on a canvas, run it, and look into a problem step by step.

::: details
WAVE automates tests of distributed systems. The name stands for Workflow Automation and Validation Engine. It works well with Kubernetes, and with systems that process events.

In WAVE, you do these things:

- Design a Test on a canvas.
- Run it, and debug it step by step.
- Check more than one layer of a system.

::: design
This document specifies the engineering requirements for WAVE (Workflow Automation and Validation Engine), a comprehensive automation and testing framework for distributed systems, with strong support for Kubernetes environments and event processing pipelines.

The system provides dual-interface (CLI/GUI) test orchestration with visual workflow design, interactive debugging, and comprehensive validation across multiple system layers.
:::

## Find a requirement

| Requirements for | Read |
|---|---|
| The canvas, Functions and variables | [Build tests](02-build-tests.md) |
| Runs, and the checks in a Test | [Run and check](03-run-and-check.md) |
| Plugins, controls and other Blocks | [Plugins and Blocks](04-plugins-and-blocks.md) |
| Text editors, artifacts and reports | [Editors and reports](05-editors-and-reports.md) |
| Speed, security and settings | [Qualities, security and settings](06-qualities-and-settings.md) |
| The web app, the REST API and AI assistants | [Interfaces](07-interfaces.md) |
| Files, versions and limits | [Data and constraints](08-data-and-constraints.md) |

The number in the title of a page starts the number of each requirement on it.

## Words to know

::: basics
You build a Test from Blocks. A plugin is a Block that does one job, such as a call over HTTP. A Function is a group of Blocks that you can use again. A Suite holds Tests that belong together, and a Regression holds Suites.

::: details
| Word | What it means |
|---|---|
| Plugin | A Block that does one specific job, such as SSH, a call to the Kubernetes API, or HTTP. |
| [Function](../guide/08-functions/index.md) | A flow that you can use again, built from plugins, [controls](04-plugins-and-blocks.md#how-controls-are-built) and other Functions. |
| Test | A flow of Blocks that run one after another or at the same time. |
| [Suite](../guide/10-organize-tests/02-suites.md) | A collection of related Tests. |
| [Regression](../guide/10-organize-tests/03-regressions.md) | A collection of Suites that checks a release. It has a version number. |

A Function is separate from the flow around it. Each Function Block has input fields for the values that go in, and it sends the outputs to the variables that you choose. A Function belongs to one Test, or it is in the shared library. A version in the library never changes.

::: design
- **Plugin**: Core executor providing specific functionality (SSH, K8s API, HTTP)
- **Function**: Parameterized, reusable, isolated subgraph component built from plugins, controls, and child functions; configured per-instance through the Function Block's input fields and output bindings; available as either a Test-local definition or an immutable shared-library entry.
- **Test**: Composable workflow of blocks with sequential/parallel execution
- **Suite**: Collection of related tests
- **Regression**: Version-controlled collection of test suites for release validation
:::

## The parts of WAVE

::: basics
You work with WAVE in your browser. The web pages talk to a backend, each plugin does one kind of work, and WAVE keeps its data in files.

::: details
| Part | What it is |
|---|---|
| Web app | The pages that you use in the browser, built with React and React Flow. |
| Backend | The API that the web pages talk to, written in Python with FastAPI. |
| Plugin system | The plugins, which each do one kind of work. |
| Storage | The files that hold the data of WAVE. |

To see how the parts work together, read [How WAVE is built](../architecture/01-overview.md).

::: design
- Backend API (Python/FastAPI)
- Web Frontend (React/React Flow)
- CLI Interface
- Plugin System
- Storage Layer (File-based, DB-ready)
:::

## Where WAVE runs

::: basics
WAVE runs on a Linux machine, which these docs call the WAVE host. To test a system in a cluster, the WAVE host must reach the cluster. You change nothing in the cluster for it.

::: details
The WAVE host is a Linux machine. To test a system in a cluster, it also needs these things:

- Access to the Kubernetes API and to the ingress, where traffic enters the cluster.
- SSH access to the machines of the cluster, when a Test captures network packets there.

WAVE needs no changes in the cluster. For the programs that WAVE needs, see [Data and constraints](08-data-and-constraints.md#what-wave-needs-around-it).

::: design
- Runs on Linux host with K8s API and ingress access
- No in-cluster modifications
- SSH access to nodes for packet capture
:::
