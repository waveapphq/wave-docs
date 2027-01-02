# Design process

::: basics
This page tells how a screen of WAVE is designed, from the need of a user to the finished screen. The design comes first, and the code follows it.

::: details
The design of a screen comes before its code and guides it. The design says who uses the screen, what they see, why each part is there and how it behaves. The code then builds that.

These parts hold the results of the design work:

| What | What it holds |
|---|---|
| [Who WAVE is for](01-who-wave-is-for.md) | The people who use WAVE, and the jobs that they do |
| [Find your way around](../guide/04-find-your-way-around.md) | The map of all screens and the navigation |
| [User flows](#describe-a-user-flow) | The steps of each important job |
| Design decisions | The choices that were made |
| [The design system](03-design-system/01-look-and-colors.md) | Everything that all screens share, such as colors and spacing |

::: design
This subsection establishes a rigorous, user-centered design methodology for WAVE's user interface. While [Web app](../architecture/08-web-app/index.md) and the pages of the [design system](03-design-system/01-look-and-colors.md) document the technical implementation (components, APIs, state management), this section focuses on the **design discipline** that must precede and guide that implementation.

This subsection covers:

| Document | Purpose |
|----------|---------|
| [User Research](01-who-wave-is-for.md) | Personas, jobs-to-be-done, success metrics |
| [Information Architecture](../guide/04-find-your-way-around.md) | Site map, navigation spec, screen inventory |
| [User Flows](#describe-a-user-flow) | Step-by-step workflows for key tasks |
| Design Decisions | Design decisions |

**Note**: Cross-cutting concerns live in the [design system](03-design-system/01-look-and-colors.md), not here. This section is about the *process*, not the *artifacts*.

```
┌─────────────────────────────────────────────────────────────────┐
│                       UI design                                 │
├─────────────────────────────────────────────────────────────────┤
│                                                                 │
│  ┌─────────────────────┐    ┌─────────────────────────────────┐ │
│  │ Design process      │    │  Other Pages                    │ │
│  │  (THIS PAGE)        │    │                                 │ │
│  │                     │    │  Web app                        │ │
│  │  • WHO uses it      │--->│  Design system                  │ │
│  │  • WHAT they see    │    │  Find your way around           │ │
│  │  • WHY it's there   │    │  Feedback                       │ │
│  │  • HOW it behaves   │    │  ...                            │ │
│  │                     │    │                                 │ │
│  │  DESIGN DECISIONS   │    │  TECHNICAL IMPLEMENTATION       │ │
│  └─────────────────────┘    └─────────────────────────────────┘ │
│                                                                 │
│  Design informs implementation, not the other way around.       │
└─────────────────────────────────────────────────────────────────┘
```
:::

## Start from the user

::: basics
Each screen and each button is there because a user needs it. The reason is never that the API can do it.

::: details
Every design decision must go back to the need of a user. The API is never the reason. Ask these questions:

| Question | A good answer |
|---|---|
| Why does this screen exist? | The user has a job to do there. |
| Why is this button here? | It is the next logical action. |
| Why are these items in the navigation? | They lead to the main jobs. |

::: design
**User-First, Not API-First**

Every design decision must trace back to a user need:
- "Why does this screen exist?" → Because the user needs to accomplish X
- "Why is this button here?" → Because it's the next logical action after Y
- "Why these navigation items?" → Because these are the primary workflows
:::

## Draw before you code

::: basics
First, draw the screen and have the drawing reviewed. Then write down how the screen behaves, and write a test for it. Write the code last.

::: details
Do these steps in order, before you write any production code:

1. Draw a wireframe of the screen. A wireframe is a simple drawing of the layout. Start with a desktop screen of 1280 by 800.
2. Have the wireframe reviewed.
3. Write down each interaction.
4. Write down each state of the screen.
5. Write a Playwright test from that description. Playwright is a tool that tests a web app in a browser.

::: design
**Visual Before Code**

No production code should be written until:
1. The screen has been wireframed
2. The wireframe has been reviewed
3. The interactions have been specified
4. The states have been documented
5. A Playwright test has been written from the spec

Design decisions. Desktop-first 1280x800.
:::

## Use the design system

::: basics
Take every color, size and space from the design system. Do not make up your own.

::: details
- **Numbers**: Use a design token, which is a named value of the design system.
- **Colors**: Use the palette in [Look and colors](03-design-system/01-look-and-colors.md).
- **Spacing**: Use the scale in [Type, spacing and motion](03-design-system/02-type-spacing-and-motion.md).
- **Any other choice**: Write down the reason for it.

::: design
**Design System Discipline**

Every visual element must trace to the design system:
- No magic numbers (use tokens)
- No one-off colors (use palette)
- No custom spacing (use scale)
- No arbitrary decisions (document rationale)
:::

## Know when a design is complete

::: basics
A design is complete when every screen has a reason, a drawing, a description and a test. A last check compares the finished screen with the design system.

::: details
A design is complete when all of this is true:

- Every screen has a written reason that goes back to the work of a user.
- Every item in the navigation has a written reason. 'The API exists' is not a reason.
- Every screen has a wireframe that was reviewed before the code was written.
- Every screen has a description of its states, its interactions and its content.
- Every screen has Playwright tests that come from the description, not from the finished code.
- A check of the finished screens shows that they follow the design system.

::: design
The UI design process is complete when:

1. **Every screen has a documented reason to exist** - traced to user workflow
2. **Every navigation item has a documented rationale** - not "because the API exists"
3. **Every screen has a wireframe** - reviewed before implementation
4. **Every screen has a specification** - states, interactions, content
5. **Every screen has Playwright tests** - written from spec, not reverse-engineered
6. **Visual QA passes** - design system compliance verified
:::

## Aim for professional quality

::: basics
WAVE should feel calm and clear. You always know where you are and what to do next, and test engineers like to use it.

::: details
WAVE must be as good as other professional tools for engineers:

| Quality | What it means |
|---|---|
| Calm | The screen does not shout, and it is not crowded. |
| Dense | The screen shows much information, because its users are experts. |
| Predictable | The same action gives the same result everywhere. |
| Clear | The user always knows where they are and what to do next. |

It is not enough that the UI works. Test engineers must love to use it.

::: design
WAVE's UI must meet the standard of professional engineering tools:

- **Calm confidence** - Not flashy, not cluttered; quietly competent
- **Information density** - Respect user expertise; don't oversimplify
- **Predictable behavior** - Same action, same result, everywhere
- **Zero confusion** - User always knows where they are and what to do next

The goal is not "a UI that works" but "a UI that test engineers love to use."
:::

## Describe a user flow

::: basics
A user flow shows the steps that a person takes to do one job in WAVE. It also shows what can go wrong on the way.

::: details
Each flow has these parts:

| Part | What it says |
|---|---|
| Who | The people whom the flow serves. |
| Job | What the person wants to get done. |
| Entry points | Where the person starts. |
| Diagram | The way through WAVE, as a flowchart. |
| Decision points | Where the way splits, and what decides it. |
| Success state | What the person sees when the job is done. |
| Error recovery | What to do when something goes wrong. |

This table shows which flow serves each job. 'JTBD' stands for 'jobs to be done':

::: design
> **Purpose**: Document the paths users take through WAVE.

Each flow includes:
- **Who**: Primary persona(s) this flow serves
- **Job**: The JTBD (jobs to be done) this flow accomplishes
- **Entry Points**: Where does the user start?
- **Diagram**: Mermaid flowchart showing the path
- **Decision Points**: Branches and their triggers
- **Success State**: What does "done" look like?
- **Error Recovery**: What if something goes wrong?

::: details design
| JTBD | Primary Flow | Supporting Flows |
|------|--------------|------------------|
| Create a test | [Create a Test](../guide/03-create-a-test.md) | [Debug a Test](../guide/09-run-and-debug/05-debug-a-test.md) (live debug) |
| Build automation | [Create a Test](../guide/03-create-a-test.md) | [Debug a Test](../guide/09-run-and-debug/05-debug-a-test.md) (live debug), [Suites](../guide/10-organize-tests/02-suites.md) (organization) |
| Run a regression | [Run Suites and Regressions](../guide/09-run-and-debug/03-run-suites-and-regressions.md) | [Reports](../guide/11-results/02-reports.md) (history), [Environments](../guide/09-run-and-debug/02-environments.md) (environment) |
| Debug a failure | [Past runs](../guide/11-results/01-past-runs.md#find-out-why-a-test-failed) | [Create a Test](../guide/03-create-a-test.md#find-and-open-a-test) (find test) |
| Iterate on a test | [Debug a Test](../guide/09-run-and-debug/05-debug-a-test.md) | [Create a Test](../guide/03-create-a-test.md) (building) |
| Analyze impact | [Reports](../guide/11-results/02-reports.md) | [Run Suites and Regressions](../guide/09-run-and-debug/03-run-suites-and-regressions.md) (execution context) |
| Plan a release | [Run Suites and Regressions](../guide/09-run-and-debug/03-run-suites-and-regressions.md) | [Reports](../guide/11-results/02-reports.md) (reports) |
| Find past results | [Reports](../guide/11-results/02-reports.md) | [Create a Test](../guide/03-create-a-test.md#find-and-open-a-test) (find test) |
| Configure environments | [Environments](../guide/09-run-and-debug/02-environments.md) | [Run Suites and Regressions](../guide/09-run-and-debug/03-run-suites-and-regressions.md) (execution) |
:::

## Give every job a clear way

::: basics
For each job, you follow a few screens in order. For example, to run a Regression, you open 'Regressions', pick one and click 'Run'.

::: details
These are the ways to the main jobs:

| Job | The way through WAVE |
|---|---|
| Create a Test | Open 'Tests', click 'New Test' and build the Test on the canvas. |
| Find out why a Test failed | Open 'Executions', then the run, then the Test. Its canvas opens, and you cannot change it. |
| Run a Regression before a release | Open 'Regressions', then the Regression, and click 'Run'. |
| Find a Test | Open 'Tests' and use the filters. |
| Put Tests into groups | Open 'Suites' and click 'New Suite'. Or select Tests under 'Tests' and use 'Add to Suite'. |
| See past runs | Open 'Reports' and filter by date or type. |

::: design
Every job has a clear screen path:

| Job | Screen Path |
|-----|-------------|
| "Create a test for [feature]" | Tests → + New Test → Canvas |
| "Debug why this test failed" | Executions → {Execution} → {Test} → Canvas (read-only) |
| "Run a regression before release" | Regressions → {Regression} → ▶ Run |
| "Find a specific test" | Tests → filter |
| "Organize tests into groups" | Suites → + New Suite OR Tests → select Tests → Add to Suite |
| "See execution history" | Reports → filter by date/type |
:::

## Link related screens

::: basics
Screens that belong together have links to each other. For example, you can go from a report to the canvas of a Test that ran.

::: details
- **From a run to a Test**: On the page of a [run](../guide/11-results/01-past-runs.md) of a Suite or a Regression, click the eye icon of a Test. The canvas of the Test in that run opens.
- **From a report to a Test**: In the [report](../guide/11-results/02-reports.md) of a Suite or a Regression, click the name of a Test. The same canvas opens.

::: design
The system supports contextual navigation between related entities:

**Execution → Source Test**

```
Execution #12345
├── Test: "API Health 200" → [Open Test]
└── Click navigates to Test canvas
```

**Report → Drill-down**

```
Report "Regression 26.1 - 2024-01-15"
├── Test: "API Health 200" → its name is a link
└── Click navigates to the canvas of that run
```
:::
