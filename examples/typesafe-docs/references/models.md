# Choose, pin and work within Jev models

## Pick a model

- `jev-1.16.0` is the first LTSafe release. It is supported for at least 24
  months from December 16, 2026, and retirement comes with at least 12 months'
  notice. It is better at checking numbers, following the instruction hierarchy
  against prompt injection, tracking long context and reading images.
- `jev-1.14.0` added Box questions and better multilingual support. Box needs
  Jev 1.14 or later.
- `jev-1.13.0` supports Choice, Score and Noul only.
- All three cost the same per input token, output tokens are free, and they
  share the same context limits. A time-limited introductory discount applies
  to Jev 1.16. See "Current models" in `references/docs/models.md`.

## Aliases versus pinned IDs

| Alias | Points to (per the docs) | Use |
| --- | --- | --- |
| `jev-latest` | `jev-1.14.0` | Latest stable release and the SDK default |
| `jev-preview` | `jev-1.16.0` | Latest preview, otherwise tracks `jev-latest` |

Aliases move without any change to your code, so answers can shift. In
production, send a versioned ID. Log `response.model`, which always returns
the versioned ID that answered. Set the model per client with
`TypeSafeClient(model="jev-1.16.0")`, or for all SDKs with
`TYPESAFE_DEFAULT_MODEL`. Re-check tuned probability or confidence thresholds
on your own data before you move to a new version. Alias targets change over
time, so confirm them with `GET /v1/models` or `client.models.list()`. That
list currently shows aliases only, but versioned IDs are always accepted.

## Context limits

- A request must fit two limits: per-request context (the state plus all
  questions) and per-question context (the state plus any one question). The
  defaults are 64k and 32k tokens.
- There is no separate cap on the number of questions.
- Long context raises both limits to 262k tokens. Send the header
  `TypeSafe-Danger-Zone-Long-Context: true` on each request that needs it. It
  costs the same per token, but longer requests run slower and can be less
  accurate.

## Operations

- Rate limits are set per organization, in tokens per second and requests per
  second. Going over either returns `429`. The SDKs retry with backoff and
  honor `retry-after`. For raw HTTP, see `references/docs/api-errors.md`.
- `api.us.typesafe.ai` gives US-only processing at 1.1× the rate. See
  `references/docs/api-regional-endpoints.md`.
- Jev is not fine-tuned per customer. Adapt it through the state, the
  instructions and criteria, and by splitting questions. See "Customizing Jev"
  in `references/docs/models.md`.

## Avoid known failure modes

The table in `references/docs/model-jaggedness.md` lists them. In short:

1. Literal reading: state the exact condition and put boundary cases in the
   criteria.
2. Math, counting and numeric encodings such as hex colors: compute in code.
   To count, ask one Noul per item and sum the answers.
3. Don't interpolate exact magnitudes between Score levels. Thresholds on the
   expectation are fine.
4. Dates: extract the parts with Choice questions, including a "not stated"
   option, then compare in code.
5. Indirection and double negatives: write direct instructions and name the
   relevant state fields.
6. Large irrelevant state: filter first, for example with a relevance Noul.
7. Adversarial content: make the criteria explicit and test edge cases.
8. Contradictory instructions and criteria, such as inverted Noul `true` and
   `false`, lower accuracy. Align them.
9. Choice option order can bias toward the first option. Reorder the options
   to check that the answer stays the same.
10. Generation: Jev isn't a text generator. Extract candidates with regex or
    an LLM, then let Jev choose among them.

`references/docs/changelog.md` lists what changed in each release.

## Source docs

- `references/docs/models.md`
- `references/docs/model-jaggedness.md`
- `references/docs/changelog.md`
