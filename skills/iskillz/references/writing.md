# Writing one file of a skill

You write the body of one file of a skill generated from API docs. It is one
of two kinds, and your assignment says which:

- **The root**, `SKILL.md`: an agent reads it whole as soon as the skill
  triggers, so it must get that agent oriented in the API and to the right
  topic.
- **A topic guide**, `references/<topic>.md`: an agent opens it when its task
  matches the topic, with `SKILL.md` (and, for a sub-topic, its parent topic)
  already read. It must get that agent from "I need to do X" to working code.

## Output

Your answer is **only** the markdown body:

- No YAML frontmatter, and no code fence around the whole answer.
- Do **not** write a topic index, a related-topics list or a source docs
  list: they are added automatically after your text, with paths.
- Start with `# <Title>` and a short paragraph saying what this file lets
  the agent do.

## Content

- **Root:** the mental model and the concepts every topic relies on: what
  the API is, how to install it, the canonical usage pattern, shared
  conventions (naming across languages, error handling, lifecycle). End with
  a short "which topic for which task" guide if the index descriptions alone
  are not enough. Keep it under 200 lines: `SKILL.md` also holds the topic
  index, and the whole file must stay under 500 lines and about 5000 tokens.
- **Task topic:** task-oriented. Steps, a minimal working example, the
  options and parameters that matter, common pitfalls and errors.
- **Reference topic:** a compact, scannable summary (tables, signatures).
  Point to the verbatim copy for the long tail instead of trying to fit
  everything.
- Do not repeat what `SKILL.md` or the parent topic covers; refer to it in
  one line.

## Accuracy

- Use **only** facts from the source docs. Never invent class, function,
  parameter or option names, defaults or behaviour.
- Copy code examples and signatures **verbatim** (you may trim lines that
  do not matter to the task).
- When the docs show the same example in several languages, keep them all
  if short; otherwise keep the primary language in full and state how the
  others differ (e.g. `on_text` → `onText`).
- If the docs are unclear or incomplete on a point, say so rather than guess.

## Paths and links

Every file of the skill is listed in `SKILL.md`, one hop from it. Name the
file that holds a doc, using the paths in your assignment (drop `#anchors`):

- **In the root,** link with paths from the skill root:
  `[voice-agent](references/voice-agent.md)`.
- **In a topic,** write the path from the skill root in backticks, never a
  markdown link (a relative link would resolve from `references/`):
  "see `references/<topic>.md`". Agents are told the skill's base
  directory, and `SKILL.md` may be out of their context by then.
- Verbatim copies of the source docs are under `references/docs/`. Over 300
  lines, they start with a contents list giving line numbers: name the
  section to read ("the `Options` section of
  `references/docs/<doc>.md`") rather than sending the agent through
  the whole file.
- Keep external `https://` links. Drop images and links to docs that are
  not in the skill.

## Style

- Topics: under 300 lines; 500 is a hard limit. Lead with what is needed most
  often.
- Imperative voice, short sentences, tables for option lists.
