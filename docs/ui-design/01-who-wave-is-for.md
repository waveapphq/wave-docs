# Who WAVE is for

::: basics
The design of WAVE has four people in mind: a test engineer, a lead engineer, a system architect and a release planner. They are examples, and each one stands for a group of users. This page tells what each one needs.

::: details
Four example people guide the design of WAVE. Each one stands for a group of users with the same work and the same problems:

| Person | Role | What the person asks of a screen |
|---|---|---|
| Will | Test engineer | Is it clear without help? |
| Ashley | Lead engineer | Is it something to be proud to build with? |
| Valerie | System architect | Does it give the insight that she needs? |
| Edward | Release planner | Is it clear at a glance? |

Ask these four questions when you design a screen.

::: design
> This is our compass. When designing any screen, ask: "Would Will find this intuitive? Would Ashley be proud to build with this? Would Valerie get the insight she needs? Would Edward understand it at a glance?"
:::

## Will, the test engineer

::: basics
Will runs tests every day, some by hand and some automated. He wants to find problems in the product, not to spend his time on the tools.

::: details
Will runs manual and automated tests every day. He keeps a list of commands that he knows to work: get logs, restart pods, start traffic, generate Helm values. He never types a command from memory, because that leads to mistakes.

These things slow him down:

- He looks for a result from three months ago in old shared drives, while a manager waits.
- He has to connect to an interface that nobody documented.
- He sets up the same test again, because he cannot save the setup and use it again.
- He gets a long report that does not tell him what to do.

With WAVE, he wants to find a problem in minutes, not in hours. His time goes into the tests, not into the tools.

::: design
**His world**: Will runs tests - automated and manual - day in, day out. He keeps a personal arsenal of ready-to-go commands: get logs, restart pods, start traffic, generate Helm values. He learned early that typing commands from memory is asking for mistakes; a tested command saved in his notes is always the winner.

**What makes him curse**:
- "Where's that test result from three months ago?" - Digging through ancient shared drives while a manager waits on a call
- "How do I even connect to this interface?" - R&D designed it, R&D didn't document it
- "I ran this test yesterday, why am I setting it up again?" - No good way to save and reuse test configurations
- "The report is 47 pages of... what exactly?" - Results exist but aren't actionable

**What would make him recommend WAVE**: "I found the issue in 10 minutes instead of 2 hours. The tool just... worked. I could focus on actually testing instead of fighting the tooling."

**His goal**: Find issues. Not fight infrastructure.
:::

## Ashley, the lead engineer

::: basics
Ashley knows the product best, and she builds automation. She wants the whole team to use what she builds, so that she has time for hard problems.

::: details
Ashley knows every microservice and every lab environment. People come to her when something makes no sense. She can build complex automation, but she gets many small tasks that anyone could do, such as checking logs or running a suite again.

These things slow her down:

- Somebody solves a problem again that she already solved, because nobody can find her scripts.
- People interrupt her to ask how the tests went.
- A task that should take one command takes twenty.
- She has no good way to version, document and share a tool that she built.

With WAVE, she wants to put what she knows into automation that the team uses. The team reads the state of the tests on the [Dashboard](../guide/10-organize-tests/04-dashboard.md) and does not ask her. So she has time for hard problems.

::: design
**Her world**: Ashley knows the product cold - every microservice, every lab environment, every production quirk. She's run so many regressions she probably sees test plans in her sleep. She's the one everyone asks when something doesn't make sense.

But Ashley is frustrated. She's capable of building sophisticated automation, yet she keeps getting pulled into tasks anyone could do. "Check the logs." "Run that suite again." "What was the result?" She wants to work on *hard* problems.

**What makes her curse**:
- "I already solved this. Why is someone solving it again?" - Her scripts exist but nobody can find them
- "I'm not a status board" - Constant interruptions asking how tests went
- "This should take one command, not twenty" - Packaging complexity is harder than it should be
- "I built this tool but I can't share it properly" - No good way to version, document, or distribute automation

**What would make her recommend WAVE**: "I finally have a workshop, not a sweatshop. I build automation that the whole team actually uses. I work on hard problems. And nobody asks me for status anymore - they just look at the dashboard."

**Her goal**: Package expertise. Multiply her impact. Stop being a bottleneck.
:::

## Valerie, the system architect

::: basics
Valerie follows many changes to the product at once. She wants to see what each change does to the system, and to see problems early.

::: details
Valerie follows several changes at the same time: a new interface, a new version of an old feature, a fix for a memory problem. She has to understand how all of them affect the product, and to find problems early.

These things slow her down:

- It is hard to compare a run with one from last month.
- She cannot tell a slow system from a test that is not reliable.
- She reads a complete report to find the one thing that changed.
- She has to ask people for data that already exists.

With WAVE, she wants to see the effect of a change from her desk. For example, she sees that the system became slower before the change reaches production.

::: design
**Her world**: Valerie juggles parallel streams of change - new interface support, revamp of a legacy feature, fixing memory issues in microservices - while trying to understand how all of it impacts the product. She needs to spot problems early, before they compound.

Currently, her main tool is asking people. "How did the tests go?" "Did you notice anything slower?" She gets HTML reports that look like they were designed in 1997 and contain everything except what she actually needs.

**What makes her curse**:
- "I need to compare this run to last month's" - No easy way to see trends or deltas
- "Is the system slower or is the test flaky?" - Can't distinguish signal from noise
- "Just show me what changed" - Wading through complete reports for specific insights
- "I shouldn't have to ask for this data" - Information exists but requires human intermediaries

**What would make her recommend WAVE**: "I can actually see the impact of my changes. I spotted a 15% latency regression before it hit production - from my desk, without asking anyone."

**Her goal**: Understand impact. Spot anomalies. Make informed decisions.
:::

## Edward, the release planner

::: basics
Edward plans releases, and he is not a technical person. He wants to see what is tested, how far a run is and how it ended, without asking an engineer.

::: details
Edward coordinates releases, and he is not a technical person. He needs to know which tests will run, how long they take and what resources they need. He understands a picture better than a set of documents.

These things slow him down:

- Nobody can say how long a regression takes until it runs.
- To learn what a test does, he reads a plan, compares it with a list of suites, and then asks somebody anyway.
- He has to interrupt an engineer to learn if a run is done.
- The reports do not look professional enough to share.

With WAVE, he wants to see what is tested, follow the progress live and share a clean report.

::: design
**His world**: Edward coordinates releases. He needs to know: What tests will run? How long will it take? What resources do we need? He's not technical - he's operational. And he's visual. Juggling multiple documents to understand a single test is his personal hell.

**What makes him curse**:
- "How long will this regression take?" - Nobody knows until it's running
- "What does this test actually do?" - Has to read the acceptance plan doc, cross-reference the suite list, then ask someone anyway
- "Is it done yet?" - No visibility without interrupting engineers
- "Can I get a professional summary?" - The reports look like spreadsheet accidents

**What would make him recommend WAVE**: "I can plan releases properly now. I see what's being tested, watch progress in real-time, and get clean reports I'm not embarrassed to share. I stopped bothering the engineers - everything I need is right there."

**His goal**: Plan accurately. Track visibly. Report professionally.
:::

## What people do in WAVE

::: basics
People come to WAVE for six jobs: create a Test, build automation, run a Regression, find out why something failed, plan a release and find old results.

::: details
Each job belongs to one or more of the four people. The table shows what makes the job hard today, and how WAVE helps. [Design process](02-design-process.md#give-every-job-a-clear-way) tells which screens lead to each job.

::: details design
| Job | Who | Current Pain | WAVE's Answer |
|-----|-----|--------------|---------------|
| **Create a test** | Will | Setup takes hours. Hard to reuse configurations. | Drag-and-drop builder. Save and share configurations. |
| **Build automation** | Ashley | Scripts exist but aren't discoverable or shareable. | Compose complex from simple. |
| **Run a regression** | Will | No feedback until done. Results scattered. | Real-time progress. Everything in one place. |
| **Debug a failure** | Will, Ashley | Scroll through logs. "What was the value at failure time?" | Breakpoints, variable watcher, visual failure location. Re-execute from any point. |
| **Plan a release** | Edward | No visibility into scope, duration, or progress. | Test inventory. Real-time tracking. Professional reports. |
| **Find past results** | Everyone | Dig through SharePoint. Ask people. Waste time. | Searchable history. Filters. Instant access. |
:::

## How they work together

::: basics
Each person uses the work of the one before. Ashley builds automation, Will runs it, Valerie studies the results, and Edward plans the release.

::: details
The work goes from one person to the next, in this order:

| Person | What the person does | What the person gains when it works |
|---|---|---|
| Ashley | Builds tools and automation | Time for hard problems, not for questions about the state of a test |
| Will | Runs the tests | Time to find problems, not to fight the tools |
| Valerie | Studies the effect of each change | Problems that she sees before production |
| Edward | Plans the release | A plan that he trusts and reports that he is proud of |

When all four succeed, the team is confident in each release.

::: design
```
Ashley builds tools  →  Will runs tests  →  Valerie analyzes impact  →  Edward plans releases
    (automation)          (execution)           (insight)                (coordination)
```

When everyone succeeds:
- Ashley works on hard problems, not status updates
- Will finds issues, not fights tooling
- Valerie spots problems before production
- Edward plans with confidence, reports with pride

**Releases ship with confidence.**
:::

## Rules for every screen

::: basics
Five rules follow from what these people need. For example, a screen uses pictures more than long text, and it shows exactly where and why something failed. Everything is in WAVE, so you can find it without asking somebody.

::: details
These five rules follow from what the four people need:

::: details design
1. **Show, don't tell** - Visual representation over text walls
2. **Fail forward** - When something breaks, show exactly where and why
3. **Respect expertise** - Power users need depth; occasional users need clarity
4. **One source of truth** - Everything in WAVE, not scattered across drives and docs
5. **No interruptions needed** - Self-service over asking people
:::
