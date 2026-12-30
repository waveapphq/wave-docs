# WAVE documentation

This doc covers what this repo holds, how to read the docs, how to change them and how they go online.

This repo holds the docs of WAVE, the Workflow Automation and Validation Engine. Read them at https://waveapp.dev/docs/. The code is in [waveapphq/wave](https://github.com/waveapphq/wave).

The docs are a [nerDDocs](https://github.com/true-byte/nerDDocs) site: Markdown files in `docs/`, and a slider on each page that changes how deep the page reads. People who use WAVE and people who build it work from the same pages.

| Level | Reader | What it holds |
|---|---|---|
| Basics | A person who meets this part of WAVE for the first time | What it is, what it is for and what you do with it, in plain words. |
| Details | A person who works with WAVE every day | Each setting, choice, limit and message, and what each one does. |
| Design | A person or an AI session that builds WAVE | The full design, with the IDs of its requirements and design decisions. |

Each level holds every fact of the levels before it, so a reader picks one level and stays there.

| Folder | What it holds |
|---|---|
| `docs/guide/` | How to build, run and organize tests, read results, connect an AI assistant and set up WAVE. |
| `docs/blocks/` | One page for each Block or group of Blocks. |
| `docs/architecture/` | How WAVE is built: storage, plugins, the run engine, the REST API and the web app. |
| `docs/ui-design/` | Who WAVE is for, the design system and the patterns of its screens. |
| `docs/requirements/` | What WAVE must do. Each requirement has an ID, such as REQ-3.1.3.14. |
| `site/` | The checks on the docs and the build for the website. |

## Read the docs on your machine

Run this command in your clone. It needs Node 22.12 or later:

```sh
npx nerddocs@1
```

Your browser opens the docs, and shows each change as you save it. In the bar at the foot of a page, 'Defaults' sets the level that every page opens at.

To find the text of a requirement or a design decision, search for its ID on the site, or in the files:

```sh
grep -rn 'CANVAS-72' docs/
```

## Change the docs

The requirements are the source of truth. The design follows the requirements, and the code follows the design. Code and tests name the IDs, so an ID never changes and never gets a second meaning.

1. **Find the page of the subject.** One subject has one page, so add to it before you make a new one. Name a new page with a two-digit order prefix, such as `04-log.md`. An address of the REST API belongs to its page under `docs/architecture/07-rest-api/`, a setting of WAVE to its page under `docs/guide/14-settings/`, and a field of a Block to the page of the Block. Another page that needs it tells it in one sentence and links there.
2. **Write the change at Design first**, in the section of its topic: what the system does and why. Write no code, no class names and no plans.
3. **Name the requirement.** Each section at Design starts with a line of the requirement that it answers, such as `**REQ-3.1.1.2** Sequential flow connections between blocks`. The title stands at the first place on the page. After that, the ID alone is enough: `**REQ-3.1.1.2**`. A new requirement also gets its line in `docs/requirements/`.
4. **Give a design decision a row.** A choice that a user can see, such as a look, a text or a behavior, gets a row in the table under 'Design decisions' on its page, with the next free number of its prefix. When two branches took the same number, the check names both after the merge. The later one then takes the next free number.
5. **Change the same facts at Details and at Basics** in the same edit. Details holds what a user can see, set or meet. Basics holds only what a new reader needs.
6. **Look for the old fact on other pages.** Search for its words too, because Basics and Details have no IDs.
7. **Run the checks.**

This is a section with three levels:

```md
## Time limits

::: basics
You can give a time limit to one branch, or to the whole Parallel. When the time runs out, the Parallel fails.

::: details
Set 'Time limit (ms)' on the card of the branch: a whole number of milliseconds, 1 or more. An empty limit means no limit.

::: design
**REQ-3.2.3.7** Optional time limit per branch and per section

**Branch limit**: A branch that exceeds its own limit is stopped at once and ends as failed, so it ends the section under the failure rule (REQ-3.2.3.8).
:::
```

A line such as `::: details design` starts text for those levels, and `:::` ends it. A heading that two levels share stays outside the fences. [Write levels](https://github.com/true-byte/nerDDocs/blob/master/docs/guide/03-write/01-write-levels.md) gives every rule. The language rules are in [CONTRIBUTING.md of WAVE, section "Write docs"](https://github.com/waveapphq/wave/blob/master/CONTRIBUTING.md#write-docs).

At Basics and Details, write no ID, no color code, no pixel size and no name from the code. Basics has one to four short sentences for a section. The website makes a link of each ID at Design by itself, so write IDs as plain text.

These names hold at Basics and Details:

| Write | For | Never |
|---|---|---|
| Block | Each item on the canvas: a plugin, a control or a Function | node, element |
| Test, Suite, Regression, Function | These four, with a capital letter | workflow, test case |
| connection | The line between two Blocks | edge, wire |
| lane, branch | A way out of a Block, and the Blocks that follow it | handle, port |
| window | What opens over the page to set something up | dialog, sheet, modal |
| notice | The small card in the corner of the page | toast |
| run | One time that a Test, a Suite or a Regression runs | execution, except in the label 'Executions' |
| tracked run | A run from a list or from the page of an item | historical run |
| WAVE host, remote host | The machine that WAVE runs on, and one that WAVE reaches over SSH | server, target |

A picture stands in the folder `pictures/` of its part of the docs, such as `docs/guide/pictures/console.webp`, or is a file of the website, such as `https://waveapp.dev/media/workflow-poster.webp`. Give it a text that says what it shows. The site shows no picture from another host.

The website leaves out each line that holds the mark `<!-- repo-only -->`. The mark in a heading leaves out its whole section.

## Check your change

```sh
python3 site/check.py
npx nerddocs@1 check docs
python3 site/words.py
```

The first command finds an ID with no definition or with two, a section that lacks a level, a picture that the site would not show, and a long dash. The second finds broken links, missing headings and empty pages. Both must say 0 problems, or the build stops. The third lists long sentences and words that Basics and Details do not use. It can be wrong about a word, so read each line that it prints.

To see what to read again after your change, name the branch that yours started from:

```sh
python3 site/check.py --changed origin/master
```

It lists each section that you changed at Design alone, and each section that links to a changed one. Change what is no longer right there.

## How the docs go online

`site/build.py` builds the site into `.out/site`. It stops on the first check that fails. It puts the header of waveapp.dev on each page, from `site/header.html`, a copy of the one in the website repo:

```sh
python3 site/build.py
```

GitHub runs it on each pull request, and the check fails when a link is broken or a page has another problem. A maintainer publishes the docs of `master` to https://waveapp.dev/docs/ after each release.

## License

MIT. See [LICENSE](LICENSE).
