# Tests, Suites and Regressions

::: basics
A Test checks one thing. You build it from Blocks on a canvas. A Suite groups Tests that belong together, and a Regression groups the Suites for one release. [What a Test is made of](01-what-is-wave.md#what-a-test-is-made-of) explains the Blocks.

::: details
WAVE has three levels to organize your work:

| Level | What it is for | What it contains |
|---|---|---|
| [Regression](10-organize-tests/03-regressions.md) | Holds the Suites for one release version, such as `26.1` | Suites |
| [Suite](10-organize-tests/02-suites.md) | Groups related Tests by feature area | Tests |
| Test | Checks one specific thing | A canvas with the flow of Blocks |

A Test can use every kind of Block, in any mix. [What a Test is made of](01-what-is-wave.md#what-a-test-is-made-of) lists the parts and tells where you find each one.

::: basics details
In this example, a Regression has two Suites, and both Suites use the Test 'Deploy Service':

```mermaid
flowchart TD
  accTitle: A Regression with two Suites that share one Test
  R[Regression 26.1] --> S1[Suite TLS Validation]
  R --> S2[Suite API Health]
  S1 --> T1[Test Check the certificate]
  S1 --> T2[Test Deploy Service]
  S2 --> T2
  S2 --> T3[Test Check the API]
```

::: design
> **Design Principle**: Navigation reflects the user's mental model, not the API structure.

Users think in terms of a natural hierarchy that mirrors their workflow:

```
Regression (release mapping)
└── Suite (feature grouping)
    └── Test (validation)
        └── Canvas (workflow of Blocks & Plugins)
```

| Entity | Purpose | Contains | Belongs To |
|--------|---------|----------|------------|
| **Regression** | Maps Suites to a release version (e.g., "26.1") | Suites (linked) | - |
| **Suite** | Groups related Tests by feature area | Tests | Regression (0..n) |
| **Test** | Defines a specific validation | Workflow canvas | Suite (0..n) |
| **Function** | Reusable composed workflow | Plugins, controls, Functions | Library |
| **Plugin** | Atomic operation (HTTP, SSH, SQL, etc.) | - | Tools Palette |
| **Profile** | Connection configuration bundle | - | Library |
:::

## Use a Test in more than one Suite

::: basics
One Test can be in many Suites. When you change the Test, it changes in all of them. A Test can also be in no Suite.

::: details
A Suite links to its Tests and does not own them. In the same way, a Regression links to its Suites.

- A Test can be in several Suites, or in none. A Test in no Suite is normal, and WAVE shows no warning for it.
- A Suite can be in several Regressions, or in none.
- There is one copy of each Test. When you change the Test, the change applies in every Suite that has it.

This helps in two common cases:

- **Shared preparation and cleanup**: Several Suites can use one Test, such as 'Deploy Service', to prepare a system or to clean up after the other Tests.
- **Small Suites**: A Suite for a quick check can hold only some Tests of a larger Suite.

::: design
- A **Suite** can exist independently (not linked to any Regression)
- A **Suite** can be linked to multiple Regressions
- A **Test** can belong to multiple Suites (playlist model - suites reference tests, not own them)
- A **Test** can also exist independently without any suite membership
- A **Test** workflow can contain any mix of Blocks and Plugins

Tests are independent entities. Suites reference tests like playlists. This enables:

- **Shared prep/teardown tests** - A "Deploy Service" test can be referenced by multiple suites
- **Mini-suites** - A quick smoke suite can reference a subset of a larger regression suite's tests
- **No duplication** - One test definition, many suite memberships. Updating the test updates it everywhere.
:::

## Group with tags

::: basics
A tag is a label that you give to a Test, such as `smoke` or `critical`. Use tags to group Tests that are in different Suites.

::: details
Suites and tags group Tests in two ways, and you can use both at the same time:

- **Suites** group Tests by feature area or purpose, such as 'TLS Validation', 'API Health' or 'Quick Smoke'.
- **Tags** group Tests across all Suites, such as `smoke`, `critical` or `api`. The [list of Tests](10-organize-tests/01-lists.md#find-a-row) has a filter for them.

[Environments](09-run-and-debug/02-environments.md) have tags too. All environments are in one flat list, with no levels.

::: design
Tags provide additional cross-cutting organization alongside suite membership:

| Mechanism | Purpose | Example |
|-----------|---------|---------|
| **Suite membership** | Group tests by feature area or purpose | "TLS Validation", "API Health", "Quick Smoke" |
| **Tags/Labels** | Cross-cutting categorization | `tag:smoke`, `tag:critical`, `tag:api` |
:::

## Run only some Tests

::: basics
You do not have to run every Test of a Suite or a Regression. Before the run starts, choose the Tests that you want.

::: details
Before you start a run of a Suite or a Regression, each of its Tests has a checkbox. Keep only the Tests that you want to run selected. To find a Test in the list, search for its name.

For the steps, see [Run Suites and Regressions](09-run-and-debug/03-run-suites-and-regressions.md#choose-which-tests-run).

::: design
| Mechanism | Purpose | Example |
|-----------|---------|---------|
| **Search at run time** | Find tests by name for a run of a subset | "Run Regression 26.1, only the tests with `smoke` in their name" |
| **Custom selection** | Cherry-pick specific tests | Checkbox selection before run |
:::

::: design
## Design decisions

| ID | Decision |
|----|----------|
| GEN-1 | Tests can exist unassigned (no Suite) without warnings |
| GEN-2 | Environments: flat list with tags, not hierarchical |
:::
