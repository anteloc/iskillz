# iskillz

**Turn API docs into API-usage skills for agents.**

**iskillz** is an [agent skill](https://agentskills.io) for making **new skills** from **API docs**, for agents to become **experts** on using those APIs.

 **Main reason** for using this skill would be:

*"I have a project using one or more APIs, and need new skills that will make my coding agents experts on those APIs"*

This skill will make possible generating new skills for:

- Libraries and SDK's
- REST APIs
- AGENTS.md and their referenced documents
- And more... 😉

It also knows the [Agent Skills](https://agentskills.io) format itself, so it can
help you **write skills by hand** from your own workflows, and **review, fix, test
and maintain** the ones you already have.

## From documentation to focused skills

Give your agent one or more documentation sources. It will show the main
sections and standalone pages. Choose which subjects deserve their own skills
and describe what to include or exclude in each.

For example, after seeing **Using the Library**, **Models** and **API Reference**
for Moonshine Voice, you might say

> Create a Models skill that includes licensing and benchmarks. Also create
> an API Reference skill for classes, options, constants and data structures.
> Exclude C functions and memory ownership.

Each skill gets its own `SKILL.md`, directly linked sources and task guides
where they add value. You can also split, rename or merge subjects, including
sections from different sources. The agent can choose heading subtrees or
language tabs within a mixed page. Retained passages may still mention an
excluded topic in passing.

## How it works

```mermaid
graph TD
  docs["One or more sources"] --> map["Fetch and map each source"]
  map --> catalog["Discover subjects"]
  catalog --> select["User selects and refines coverage"]
  select --> plan["Plan each selected skill"]
  plan --> write["Generate roots and optional guides"]
  write --> check["Repair links and validate"]
  check --> skills["Independent installable skills"]
```

Your agent drives the `iskillz` command for you. To see what it does, with local
docs in `docs/`, run

```bash
uv run iskillz build docs/ -o work
uv run iskillz select 1 3 -o work
uv run iskillz build docs/ -o work
```

Use numbers from your own catalog. For refinements use `select --file choices.json`
with the [selection format](skills/iskillz/SKILL.md#refine-each-selection).
Complete the pending prompts and repeat the same build command until each
skill is ready in `work/skills/`. Source maps are shared. Each subject has
separate prompts and answers under `work/builds/`.

## Installation

**iskillz** comes in two parts, installed in the project where you'll use it:

- The **`iskillz` Python package**: the command that fetches docs, builds and checks skills.
- The **iskillz skill**: the instructions that teach your agent to use that command.

You need [Python 3.11+](https://www.python.org/downloads/) with [uv](https://docs.astral.sh/uv/) (or pip),
[git](https://git-scm.com/downloads) to fetch docs from repositories, and a skill-capable
agent (Claude Code, Qwen Code, Codex, ...). [Node.js](https://nodejs.org/) is optional, for `npx`.

Run these in your project:

1. Add the Python package:

   ```sh
   # with uv
   uv add --dev "iskillz @ https://github.com/anteloc/iskillz/releases/download/v0.1.0/iskillz-0.1.0-py3-none-any.whl"

   # or pip
   pip install "iskillz @ https://github.com/anteloc/iskillz/releases/download/v0.1.0/iskillz-0.1.0-py3-none-any.whl"
   ```

   Not a Python project? Install the command for your user instead, with
   `uv tool install` and the same `"iskillz @ ..."` argument.

2. Add the [iskillz skill](skills/iskillz/SKILL.md), using **the same version**:

   ```sh
   npx skills add "anteloc/iskillz#v0.1.0" --skill iskillz
   ```

   Or without Node.js:

   ```sh
   mkdir -p .agents/skills .claude/skills && \
   curl -fsSL https://github.com/anteloc/iskillz/archive/v0.1.0.tar.gz | \
     tar -xz --strip-components=2 -C .agents/skills iskillz-0.1.0/skills/iskillz && \
   ln -sfn ../../.agents/skills/iskillz .claude/skills/iskillz
   ```

   The skill is a folder, not a single file: it also carries guides and the
   Agent Skills documentation.

Every release lists both commands for its version on the
[releases page](https://github.com/anteloc/iskillz/releases).

## Usage Examples

If your agent doesn't detect the new skill, exit your current chat session and start a new one.

These are some different ways to produce new API skills:

### Point to an API index

For example, in a robotics project:

> We're going to simulate our robot arm with MuJoCo. Use **iskillz** to make a
> skill for the MuJoCo API from https://mujoco.readthedocs.io/en/stable/overview.html
> and install it in this project.

### Use a published Markdown or text document

```bash
uv run iskillz build https://docs.typesafe.ai/cookbooks.md -o work
```

Markdown URLs and explicit `llms.txt` indexes follow linked Markdown pages
breadth-first on the same host. A landing page such as `cookbooks.md` that
links into `cookbooks/` stays within that section. Otherwise the crawl stays
under the starting page's directory. Extensionless links try the published
`.md` version first. HTML pages use their own crawler. Other text URLs
supply one document.

Use `--max-pages 1` for just the starting page, or `--refresh` to update a
cached mirror. The default limit of 500 includes the starting page.

### Point to docs in a GitHub repo

It will find the API index and move forward from there:

> Use **iskillz** to make a skill for the Click API from
> https://github.com/pallets/click/tree/main/docs and install it in this project.

### Let the agent find the docs

The agent will scan a repo to find and collect the required API docs:

> Find the API docs for the Moonshine Voice SDK in
> https://github.com/moonshine-ai/moonshine and their entry point. Then use
> **iskillz** to make an API skill from them and install it in this project.

### Just give it a task

When a need for a missing API skill is detected, it will offer to build one before starting:

> Add a script that loads models/arm.xml with mujoco and steps the simulation
> for 5 seconds.

### Turn a workflow into a skill

No API docs needed, just a task you keep repeating:

> Turn our release checklist into a reusable skill with a verification step.

### Fix or improve an existing skill

> Our review skill opens on every Markdown edit. Can you narrow it and test the fix?


## Structure

```
iskillz/
├── src/iskillz/             # the Python package: the `iskillz` command
│   ├── cli.py               # CLI, generation, validation and installation
│   ├── subjects.py          # subject catalog, scope and per-skill workspaces
│   ├── documents.py         # section selection and source link rewriting
│   ├── docsource.py         # fetch: local / git / website docs -> markdown (pandoc)
│   └── prompts/
│       ├── planning.md      # agent rules: docs taxonomy -> skill plan
│       └── writing.md       # agent rules: writing SKILL.md or a topic guide
├── skills/iskillz/          # the skill: what agents read
│   ├── SKILL.md             # build from docs, write by hand, maintain and verify
│   ├── references/
│   │   ├── authoring.md     # turning a worked task into a skill
│   │   ├── validation.md    # frontmatter, layout and check failures
│   │   ├── triggers.md      # testing when a skill activates
│   │   ├── scripts.md       # bundling commands agents can run and retry
│   │   ├── evaluation.md    # comparing a skill revision with a baseline
│   │   └── docs/            # Agent Skills documentation (agentskills.io)
│   ├── evals/evals.json     # sample cases for testing changes to the skill
│   ├── LICENSE              # copy of the root license, shipped with the skill
│   └── CC-BY-SA-4.0         # copy of the root license, shipped with the skill
├── examples/                # skills built with iskillz: clingo, clintest, ldraw-xray,
│                            # moonshine-voice, mujoco, pyldraw3, typesafe-cookbooks
│                            # and typesafe-docs
├── tests/                   # offline regression tests
│   └── fixtures/moonshine/  # frozen Moonshine Voice build, the tests' baseline
├── docs/adding-tools.md     # how to add a subcommand to the CLI
├── .github/workflows/
│   └── release.yml          # builds and publishes the wheel for each version tag
├── pyproject.toml           # package metadata; the version comes from the git tag
├── uv.lock                  # locked dependencies (uv)
├── LICENSE                  # AGPL-3.0 (code)
└── CC-BY-SA-4.0             # CC BY-SA 4.0 (documentation/research)
```

## Develop

```bash
git clone https://github.com/anteloc/iskillz.git
cd iskillz
uv run python -m unittest discover -s tests -v   # offline regression tests
uv run iskillz check skills/iskillz              # validate the skill itself
```

`uv run` installs the package in editable mode, so code changes take effect
right away. To add a subcommand, see [adding tools](docs/adding-tools.md).

Use the [sample evaluation cases](skills/iskillz/evals/evals.json) to test changes
to the skill in a disposable checkout. Give the agent only the case prompt and keep
the expected output for grading.

## Release

Push a version tag on a `master` commit:

```bash
git tag v0.1.0 && git push origin v0.1.0
```

The [release workflow](.github/workflows/release.yml) runs the tests, builds the
wheel (its version is the tag) and attaches it to the GitHub release for that tag.
A release candidate such as `v0.1.0rc1` can be tagged on any branch and becomes a
pre-release. Then update the version in the install commands above.

## License

- Code: [AGPL-3.0](LICENSE)
- Documentation and research material: [CC BY-SA 4.0](CC-BY-SA-4.0)
- Agent Skills documentation bundled in `skills/iskillz/references/docs/`, by
  [Agent Skills contributors](https://github.com/agentskills/agentskills):
  [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)
