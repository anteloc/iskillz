# Choose and write question types

Every question has an ID, a `type` and `instructions`. The ID isn't sent to
the model, so write the complete question in `instructions`. Questions in a
request share the state and are answered independently. Each one should be a
judgment a knowledgeable person could make in a second.
`references/docs/primitives.md` covers the shared rules.

| Type | Use when | Answer | Doc |
| --- | --- | --- | --- |
| Choice | One of a known, unordered set | `choice`, `probabilities`, `confidence` | `references/docs/primitives-choice.md` |
| Score | A position on a spectrum you can describe | `score`, `legend`, `probabilities`, `confidence` | `references/docs/primitives-score.md` |
| Noul | A clean yes/no where the probability is useful | `noul` from 0 to 1, with no `confidence` | `references/docs/primitives-noul.md` |
| Box | Where one thing is in an image | `box` edges as fractions, plus `confidence` | `references/docs/primitives-box.md` |

When two types fit, pick the one your code can act on directly. A Noul is not
a degree scale: 0.5 means yes and no are equally likely, not "medium".

## Choice

- `criteria` maps each option name to a description, or `null` when the name
  says enough, as with tone labels. The model sees both names and
  descriptions. Give it the full list, up to 255 options. Each extra option
  costs only a few tokens.
- `choice` is the option with the highest probability, and the probabilities
  sum to 1. Route on `probabilities[choice]`. A real second-place probability
  can justify notifying a second team.
- Prefer a companion Noul ("does any option fit?") over a `none of the above`
  option. For deep taxonomies, ask one Choice per level and walk the tree in
  code.

## Score

- `criteria` is an ordered list from low to high: at least 2 levels, and the
  API accepts up to 10. A level's number is its index from 0.
- `score` is the sum of each level number times its probability, so it can
  fall between levels. Different distributions can give the same score, so
  read `probabilities` and `confidence` with it. In the Python SDK, these are
  keyed by integer level.
- Describe situations, not degrees. The model judges each level on its own
  and never sees the numbers or neighboring levels. Criteria like
  `["0", "1", "2"]` give split, low-confidence answers.
- Keep each Score to one dimension. Give a rare extreme its own top level.
  Don't add levels you can't describe distinctly.
- To combine Scores, divide each by its top level number to get 0 to 1, then
  weight them in code.
- Low confidence usually means overlapping levels, a question measuring two
  things, or a state that lacks the information.

## Noul

- `criteria` is optional: `{"true": "...", "false": "..."}`, or
  `NoulCriteria(true=..., false=...)` in Python. Add it when the boundary is
  subtle.
- Start at yes > 0.7 and no < 0.3. Raise the yes threshold when a false yes is
  costly, and send in-between values to review.
- Ask one condition per Noul and phrase it so a high value means yes. Avoid
  "free of" wording, and never invert the meaning of `true` and `false`. A
  statement works as well as a question.
- For checklists, ask many Nouls in one request and combine them in code.

## Box

- Opt in by sending `TypeSafe-Danger-Zone-Images: true` with each request that
  has an image or a Box. Box is labeled "dreamer-ready" (prototype quality)
  and needs Jev 1.14 or later.
- Box takes no `criteria`. Name the target and the image path, as in
  "the coffee mug in `photo`". The target can itself be an image reference.
- There's no "not found", so pair the Box with a Noul asking whether the
  target is present.
- Each Box finds one target, so ask one per thing.
- Multiply the edges by the pixel size to crop. When confidence is low, pad
  the box or retry on a larger crop. No threshold is recommended yet.
- Sending images is covered in `references/docs/images.md`.

## Add structure

`instructions`, Choice option descriptions, Score levels and the Noul
`true`/`false` descriptions all accept a string, object, array or `null`. See
`references/docs/primitives-advanced.md`. Start with strings. Switch to
objects with fields you name, such as `question`, `focus`, `compare`, `what`,
`not_for` and `examples`, when:

- two options or levels keep getting confused,
- a question needs a record or a taxonomy subtree alongside it, or
- your code builds part of the question.

None of these field names are reserved, and the model reads them. Examples
help only when they look like your real inputs. Higher confidence alone
doesn't prove an answer is correct. Point questions at state fields with
backticked paths such as `` `ticket.messages[0].text` ``.

Only make a second request when a question needs an earlier answer.

## Source docs

- `references/docs/primitives.md`
- `references/docs/primitives-choice.md`
- `references/docs/primitives-score.md`
- `references/docs/primitives-noul.md`
- `references/docs/primitives-box.md`
- `references/docs/primitives-advanced.md`
