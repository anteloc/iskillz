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

The CLI uses Python 3.11+. For example, with local docs in `docs/`, run

```bash
python3 skills/iskillz/scripts/skilltree.py build docs/ -o work
python3 skills/iskillz/scripts/skilltree.py select 1 3 -o work
python3 skills/iskillz/scripts/skilltree.py build docs/ -o work
```

Use numbers from your own catalog. For refinements use `select --file choices.json`
with the [selection format](skills/iskillz/SKILL.md#refine-each-selection).
Complete the pending prompts and repeat the same build command until each
skill is ready in `work/skills/`. Source maps are shared. Each subject has
separate prompts and answers under `work/builds/`.

## Installation

These are required both for installing and using **iskillz**:

- [Python 3.11+](https://www.python.org/downloads/), used for running the python scripts on the skill.
- [git](https://git-scm.com/downloads), to fetch docs from repositories.
- A skill-capable agent (Claude Code, Qwen Code, Codex, ...). 

The installation process will copy the required **iskillz** files and scripts to agents skills directories, and run a `bootstrap.py` script  **when first used**, in order to **install** the required python dependencies on a private `~/.cache/iskillz/venv.

### Method 1: installer (recommended)

Needs `curl` (preinstalled on macOS and most Linux).

**For a single project,** run at your project's directory:

```sh
curl -fsSL https://raw.githubusercontent.com/anteloc/iskillz/master/install.sh | sh
```

This will copy **iskillz** skill under every `.<agent>/skills` directory present, like e.g. `.claude/skills` or `.codex/skills`.

If no skills directory present, it will create a new `.claude/skills` by default.

**For all your projects,** add a `--global` flag, run from any directory:

```sh
curl -fsSL https://raw.githubusercontent.com/anteloc/iskillz/master/install.sh | sh -s -- --global
```

This installs **iskillz**  globally to your personal skill directories (`~/.claude/skills/`, ...), making it available to your agents on every project.

**For a specific agent**, like e.g. Qwen Code:

```sh
curl -fsSL https://raw.githubusercontent.com/anteloc/iskillz/master/install.sh | sh -s -- --agent qwen
```

All installer options, passed after `sh -s --`:

| Option         | Does                                                                          |
| -------------- | ----------------------------------------------------------------------------- |
| `DIR`          | install into that project instead of the current directory                    |
| `--global`     | install into your personal skill directories                                  |
| `--agent NAME` | repeatable, add one per target agent: `agents`, `claude`,  `qwen`, `codex`... |
| `--ref REF`    | install a branch, tag or commit (default: `master`)                           |
| `--force`      | replace a pre-existing `.<agent>/skills/iskillz/` installation                |

### Method 2: skills CLI

Needs [Node.js](https://nodejs.org/) (for `npx`). 

Run from your project's root:

```sh
npx skills add anteloc/iskillz
```

This will install the skill under `.agents/skills`

Then, symlink from other agents dirs if you need to, like e.g.:

```
mkdir -p .claude/skills && cd .claude/skills
ln -s ../../.agents/skills/iskillz iskillz
```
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
python3 skills/iskillz/scripts/skilltree.py build https://docs.typesafe.ai/cookbooks.md -o work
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
├── skills/iskillz/          # the skill itself: all that gets installed
│   ├── SKILL.md             # build from docs, write by hand, maintain and verify
│   ├── scripts/
│   │   ├── skilltree.py     # CLI, generation, validation and installation
│   │   ├── subjects.py      # subject catalog, scope and per-skill workspaces
│   │   ├── documents.py     # section selection and source link rewriting
│   │   ├── docsource.py     # fetch: local / git / website docs -> markdown (pandoc)
│   │   ├── bootstrap.py     # first run: installs requirements.txt into a private virtualenv
│   │   └── requirements.txt # runtime Python packages
│   ├── references/
│   │   ├── planning.md      # agent rules: docs taxonomy -> skill plan
│   │   ├── writing.md       # agent rules: writing SKILL.md or a topic guide
│   │   ├── adding-tools.md  # how to add and register new tools
│   │   ├── authoring.md     # turning a worked task into a skill
│   │   ├── validation.md    # frontmatter, layout and check failures
│   │   ├── triggers.md      # testing when a skill activates
│   │   ├── scripts.md       # bundling commands agents can run and retry
│   │   ├── evaluation.md    # comparing a skill revision with a baseline
│   │   └── docs/            # Agent Skills documentation (agentskills.io)
│   ├── evals/evals.json     # sample cases for testing changes to iskillz (not installed)
│   ├── LICENSE              # copy of the root license, shipped with the skill
│   └── CC-BY-SA-4.0         # copy of the root license, shipped with the skill
├── install.sh               # one-line installer into a project
├── examples/ldraw-nova/     # worked example on the ldraw-nova toolkit docs
├── examples/ldraw-xray/     # worked example on the ldraw-xray CLI docs
├── examples/moonshine/      # historical Moonshine Voice baseline before subject selection
├── examples/mujoco/         # worked example on the MuJoCo docs
├── examples/pyldraw3/       # worked example on the pyldraw3 docs
├── examples/typesafe-jev/   # worked example on the TypeSafe Jev API docs
│                            # (all but moonshine predate the one-SKILL.md layout:
│                            #  they still nest a SKILL.md per topic)
├── pyproject.toml           # dev environment (optional, uv)
├── uv.lock                  # lockfile for the dev environment (uv)
├── LICENSE                  # AGPL-3.0 (code)
└── CC-BY-SA-4.0             # CC BY-SA 4.0 (documentation/research)
```

## Develop

Run the offline regression tests and skill validation from the repository root.

```bash
uv run python -m unittest discover -s tests -v
uv run python skills/iskillz/scripts/skilltree.py check skills/iskillz
```

Use the [sample evaluation cases](skills/iskillz/evals/evals.json) to test changes
to the skill in a disposable checkout. Give the agent only the case prompt and keep
the expected output for grading.

## License

- Code: [AGPL-3.0](LICENSE)
- Documentation and research material: [CC BY-SA 4.0](CC-BY-SA-4.0)
- Agent Skills documentation bundled in `skills/iskillz/references/docs/`, by
  [Agent Skills contributors](https://github.com/agentskills/agentskills):
  [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)
