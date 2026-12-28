# Planning a skill from a docs taxonomy

You turn a docs taxonomy (a tree of doc pages with their titles, headings and
sizes) into the plan of **one skill**: a root, `SKILL.md`, with the API's core
concepts, and **topics**, one guide each in `references/<topic>.md`, that an
agent opens only when its task needs them. Think of how a developer finds
their way through the docs to get one job done, and lay out that path.

The agent loading the skill sees only the root's `description` until the
skill triggers. It then reads `SKILL.md`, where every topic is one line of an
index, and opens the topic file it needs.

## Rules

1. **Root = the API.** Name it after the API (e.g. `moonshine-voice`). Its
   sources are the pages with the core concepts every task needs: overview,
   quickstart, installation, the main usage pattern.
2. **One topic per task or feature area**, named by what an agent is asked
   to do (`transcription`, `text-to-speech`, `voice-agent`), not by the page
   title. Mirror the docs' hierarchy where it already groups things by task;
   regroup where it does not.
3. **Sub-topics, one level only:** give a topic `children` when they are best
   read after it, e.g. advanced Python topics under `python-api`, or a
   `reference` topic with one child per large reference page (`classes`,
   `options`, `c-api`), so a task topic can point to them instead of
   repeating them. Sub-topics have no children. Every topic, at either
   level, becomes a file in `references/`.
4. **Sources are whole docs**, given by their `path` in the taxonomy. Merge
   small related pages into one topic. A doc may feed several topics when
   several tasks depend on it (e.g. an options reference).
5. **Leave out** pages that do not help anyone use the API: license,
   acknowledgements, support/community links, release process, contributor
   notes, marketing comparisons. Benchmarks and papers stay only if they
   help pick between options (e.g. which model size), merged into that topic.
6. **Shape:** 2-25 topics in all. Merge topics that would be tiny; no topic
   with a single sub-topic (merge it into its parent).
7. **name:** lowercase letters, digits and single hyphens, max 64 characters,
   unique across the whole plan (each topic is a file in one folder). `docs`
   is reserved.
8. **Root description:** max 1024 characters, third person. It is the only
   text that makes an agent load the skill, so it covers the **whole API**:
   say what it is, list the main tasks, and name the key classes, functions,
   CLI commands or file types an agent would see in a request or in code.
   End with when to use it ("Use when ...").
9. **Topic description:** max 200 characters, one sentence that tells an
   agent which file to open: what it covers, or "use when ...". No keyword
   lists: those belong in the root description.

## Output

Your answer is **only** a JSON object, no prose and no code fence, in this
shape (sub-topics have the same shape as topics, without `children`):

{
  "name": "api-name",
  "description": "What the API is and does, its main tasks and key names. Use when ...",
  "sources": ["index.md", "quickstart.md"],
  "children": [
    {
      "name": "task-name",
      "description": "Doing the task: the steps, options and pitfalls that matter.",
      "sources": ["using/task.md"]
    },
    {
      "name": "reference",
      "description": "Exact signatures, options and defaults, by area.",
      "sources": [],
      "children": [
        {
          "name": "options",
          "description": "Every option, its values and defaults.",
          "sources": ["api/options.md"]
        }
      ]
    }
  ]
}
