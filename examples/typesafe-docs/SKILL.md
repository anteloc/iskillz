---
name: typesafe-docs
description: 'Core TypeSafe documentation for Jev, the System One model: send state and typed questions (Choice, Score, Noul, Box) and act in code on calibrated probabilities and confidence. Covers the quick start, state design, question types and structured instructions or criteria, images, confidence, architectural patterns (speculative fan-out, Noul screen, companion Noul, routing by confidence or probability, composite scoring, collapse duplicates), models, aliases, pinning, context length and model jaggedness, the HTTP System One and list-models endpoints, request rules, compression, errors, rate limits and regional endpoints, and the Python SDK typesafe-sdk (TypeSafeClient, AsyncTypeSafeClient, system_one, attach_assets, Image, RetryPolicy, typed responses, exceptions, constants, http2 and zstd extras). Use when writing, designing or debugging TypeSafe or Jev requests and System One workflows, or when looking up typesafe_sdk classes, answers and errors.'
---

# TypeSafe and Jev

Jev is TypeSafe's System One model. A request sends a `state` (text, JSON or
images) and named, typed questions. Each question is answered independently
and in parallel, with typed values and probabilities that code branches on:

- Choice (pick an option)
- Score (place on ordered levels)
- Noul (probability of yes)
- Box (locate in an image)

Jev doesn't generate text or choose actions. Code owns the workflow.

## Setup

Get a key at https://console.typesafe.ai/keys and export it as
`TYPESAFE_API_KEY`. Install with `pip install typesafe-sdk` or
`uv add typesafe-sdk` (Python 3.10+). Raw HTTP clients call
`POST https://api.typesafe.ai/v1/systemone` with
`Authorization: Bearer <API_KEY>`.

```python
from typesafe_sdk import Choice, Noul, Score, TypeSafeClient

with TypeSafeClient(model="jev-latest") as client:  # reads TYPESAFE_API_KEY
    response = client.system_one(
        state=ticket,
        questions={
            "department": Choice(
                instructions="Which team should handle this",
                criteria={
                    "billing": "Payment or subscription issues",
                    "technical": "Bugs or integration problems",
                },
            ),
            "frustration": Score(
                instructions="How frustrated the customer appears",
                criteria=["Calm, just stating facts", "Frustrated but civil",
                          "Very angry, strong language"],
            ),
            "is_urgent": Noul(instructions="The message conveys urgency"),
        },
    )
print(response.choices["department"].choice,
      response.scores["frustration"].score,   # 0..2, can be fractional
      response.nouls["is_urgent"].noul)        # P(yes)
```

## Rules that matter most

- Ask atomic questions, each a judgment someone could make in seconds.
  Split broad judgments and combine the answers in code.
- Put every question about one state in a single request. Adding questions
  barely changes latency.
- Keep arithmetic, counting, date comparison and fixed rules in code.
- Act on probabilities with thresholds, and send uncertain answers to a
  person. A Noul typically starts at yes > 0.7 and no < 0.3.
- Send only the state the questions need, and reference fields with
  backticked paths.
- In production, pin a versioned model such as `jev-1.16.0` rather than an
  alias, and re-tune thresholds when you change versions.
- Images and Box questions need the `TypeSafe-Danger-Zone-Images: true`
  header.

Read the guides first, then the source documents for exact fields.

[Documentation](https://docs.typesafe.ai/llms.txt)

## Topics

- [question-types](references/question-types.md) — Choose between Choice, Score, Noul and Box, write each well, read its answer, and add JSON structure to questions. · [primitives](references/docs/primitives.md), [choice](references/docs/primitives-choice.md), [score](references/docs/primitives-score.md), [noul](references/docs/primitives-noul.md), [box](references/docs/primitives-box.md), [advanced](references/docs/primitives-advanced.md)
- [confidence](references/docs/confidence.md) — Understand how confidence derives from probabilities and use it to act, review or decline an answer.
- [images](references/docs/images.md) — Send images in the state, instructions or criteria, upload assets, and respect image limits and errors.
- [patterns](references/patterns.md) — Pick an architectural pattern: fan-out, Noul screen, companion Noul, confidence or probability routing, composite scoring, deduplication. · [patterns](references/docs/patterns.md), [fan-out](references/docs/patterns-fan-out.md), [noul-screen](references/docs/patterns-noul-screen.md), [companion-noul](references/docs/patterns-companion-noul.md), [confidence-routing](references/docs/patterns-confidence-routing.md), [probability-routing](references/docs/patterns-probability-routing.md), [composite-scoring](references/docs/patterns-composite-scoring.md), [collapse-duplicates](references/docs/patterns-collapse-duplicates.md)
- [models](references/models.md) — Choose and pin a Jev model, check context length, rate limits and aliases, and avoid known failure modes. · [models](references/docs/models.md), [model-jaggedness](references/docs/model-jaggedness.md), [changelog](references/docs/changelog.md)
- [http-api](references/http-api.md) — Call the System One and list-models HTTP endpoints, follow request rules and compression, handle errors and pick a region. · [system-one](references/docs/api-system-one.md), [list-models](references/docs/api-list-models.md), [errors](references/docs/api-errors.md), [regional-endpoints](references/docs/api-regional-endpoints.md)

### concepts

- [system-one](references/docs/concepts-system-one.md) — See how System One models differ from LLMs and where fast structured judgments fit in a larger workflow.
- [state](references/docs/concepts-state.md) — Structure the state as a string or JSON value and keep content separate from questions.
- [design-workflows](references/design-workflows.md) — Design a System One workflow step by step and find a matching use case by industry or category. · [how-to-build-with-system-one](references/docs/concepts-how-to-build-with-system-one.md), [use-case-map](references/docs/concepts-use-case-map.md)
- [jev-with-coding-agents](references/docs/introduction-coding-agents.md) — Learn what Jev is and is not when working from a coding agent, and when it is worth reaching for.
- [ai-primer](references/docs/introduction-machine-learning-primer.md) — Read why TypeSafe trains calibrated decision models with RLCD instead of optimizing generated text.

### python-sdk

- [sdk-usage](references/sdk-usage.md) — Install typesafe-sdk, call system_one, attach assets, type responses, configure retries, logging and performance. · [sdk](references/docs/sdk.md), [python](references/docs/sdk-python.md), [basic](references/docs/sdk-python-usage-basic.md), [advanced](references/docs/sdk-python-usage-advanced.md)
- [sdk-changelog](references/docs/sdk-python-changelog.md) — Check typesafe-sdk release notes, breaking changes and fixes by version.

### python-api-reference

- [api-reference-index](references/docs/sdk-python-api.md) — Open the index of typesafe_sdk API reference pages.
- [sync-client](references/docs/sdk-python-api-clients-sync.md) — Look up TypeSafeClient constructor options and its system_one, attach_assets, models and close methods.
- [async-client](references/docs/sdk-python-api-clients-async.md) — Look up AsyncTypeSafeClient constructor options and its system_one, attach_assets, models and aclose methods.
- [question-classes](references/docs/sdk-python-api-types-questions.md) — Look up Noul, NoulCriteria, Choice, Score, Box, Question models and question dictionaries.
- [assets](references/docs/sdk-python-api-types-assets.md) — Look up Asset and Image, including from_base64 and from_pil.
- [answers-and-responses](references/docs/sdk-python-api-types-responses.md) — Look up SystemOneResponse, Usage, NoulAnswer, ChoiceAnswer, ScoreAnswer, BoxAnswer and ListModelsResponse fields.
- [retries](references/docs/sdk-python-api-retries.md) — Look up RetryPolicy fields for backoff, retried statuses, Retry-After and custom predicates.
- [common-types](references/docs/sdk-python-api-types-common.md) — Look up the JSONValue, JSONContent, ContentValue and Content type aliases.
- [exceptions](references/docs/sdk-python-api-exceptions.md) — Look up TypeSafeError and its HTTP, connection, timeout and response-validation subclasses.
- [constants](references/docs/sdk-python-api-constants.md) — Look up typesafe_sdk.constants environment variable names and defaults for base URL, model and timeout.

## Source docs

- [introduction](references/docs/introduction.md)
- [quickstart](references/docs/introduction-quickstart.md)

Use the numbered contents in long documents to read one section.
