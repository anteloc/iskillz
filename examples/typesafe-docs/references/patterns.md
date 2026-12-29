# Choose an architectural pattern

Every pattern splits a decision into small System One questions. Jev returns
probabilities, and your code decides what happens. Start from what you need.
`references/docs/patterns.md` has the summary table.

| Need | Pattern | Doc |
| --- | --- | --- |
| Fewer requests, lower latency | Speculative fan-out | `references/docs/patterns-fan-out.md` |
| Skip an expensive step for most inputs | Screen with a Noul first | `references/docs/patterns-noul-screen.md` |
| Know when no Choice option (or no Box target) applies | Companion Noul | `references/docs/patterns-companion-noul.md` |
| Send unclear Score answers to a person | Routing by confidence | `references/docs/patterns-confidence-routing.md` |
| Stricter bars for riskier actions | Routing by probability | `references/docs/patterns-probability-routing.md` |
| Rank on several criteria | Composite scoring | `references/docs/patterns-composite-scoring.md` |
| Drop near-copies from results | Collapse duplicates | `references/docs/patterns-collapse-duplicates.md` |

## Fan-out versus screening

Use **fan-out** when every later question would use the same state. Questions
are evaluated in parallel and the state is read once, so adding speculative
questions, such as bug severity asked alongside the category, costs little
time. Ignore the answers that turn out not to apply. Use a **Noul screen**
only when the next step needs more than this state: a bigger state that code
must fetch, an LLM call, or a person. The pages start with thresholds of
yes > 0.7 and no < 0.3, and an answer in between gets its own outcome, such as
a quick look, rather than being rounded. A screen can also check a cheap
step's output before you escalate, or several screens can be chained.

## Make Choice and Box answers trustworthy

- A Choice always picks an option, even when none fits. A Box always returns
  a location. Add a Noul to the same request that asks whether anything fits.
  Read that Noul first: below 0.3, ignore the Choice. Above 0.7, use the
  Choice only if `probabilities[choice]` is also high. Send anything else to
  a person with the Choice as a hint.
- An `other` option competes with the real options for probability, so a
  companion Noul usually works better. When several options can apply at
  once, ask one Noul per option instead.
- The options can be candidates your code extracted from the text.

## Route on probability or confidence

- **Choice:** act when `probabilities[choice]` clears a threshold set for that
  action, for example 0.7 for showing a balance and 0.9 before opening a
  transfer confirmation. Thresholds pick a workflow, and risky actions still
  need explicit user confirmation. For a Choice, `confidence` is derived from
  the top probability, so a threshold on it adds nothing.
- **Score:** check `confidence` first, for example sending anything under 0.5
  to triage, then route on `score`. Confidence treats probability split
  between neighboring levels as only a small spread. When the decision depends
  on a level boundary, add up the probabilities on the side that matters, for
  example `probabilities[3] + probabilities[4] >= 0.3`.
- How confidence is calculated is in `references/docs/confidence.md`.

## Combine and clean up

- **Composite scoring:** ask one Score per independent dimension in one
  request. Normalize each score by its maximum level index and combine them
  with weights in code. Separate weight sets, such as for an IC and a manager,
  reuse the same answers. Adjusting weights doesn't need new requests.
- **Collapse duplicates:** handle exact copies in code first, such as URLs
  with tracking parameters stripped or byte-identical text. Then ask one Noul
  per ordered pair, "is the later item a copy of the earlier one?", with a
  `false` criterion saying that pages agreeing on the facts are not copies.
  Walk the results in rank order and drop an item that is a copy of a kept one
  above 0.7. Pairs add up fast: 10 items make 45 pairs and 20 make 190. Every
  question counts against the context length, so about 25 short snippets fit
  in one request. For bigger sets, let code pick likely pairs, or check each
  new batch against the items kept so far.

Each pattern page ends with "Where this pattern is used", which links to
worked cookbooks on docs.typesafe.ai. The `typesafe-cookbooks` skill covers
those cookbooks.

## Source docs

- `references/docs/patterns.md`
- `references/docs/patterns-fan-out.md`
- `references/docs/patterns-noul-screen.md`
- `references/docs/patterns-companion-noul.md`
- `references/docs/patterns-confidence-routing.md`
- `references/docs/patterns-probability-routing.md`
- `references/docs/patterns-composite-scoring.md`
- `references/docs/patterns-collapse-duplicates.md`
