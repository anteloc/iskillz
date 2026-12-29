# Call the TypeSafe HTTP API

The full OpenAPI schemas are in `references/docs/api-system-one.md` and
`references/docs/api-list-models.md`. The SDKs wrap this API. Call it directly
from other languages, or to work with raw requests.

## POST /v1/systemone

- Send `Authorization: Bearer $TYPESAFE_API_KEY` and a JSON body with
  `model`, `state`, `questions` and optional `assets`.
- `model` can also go in the `?model=` query. If you send both, they must
  match exactly.
- `state` is a string, an object or an array. Every question refers to it.
- `questions` maps names you choose to question objects, discriminated by
  `type`:
  - `noul`: `instructions`, plus optional `criteria` such as
    `{"true": "...", "false": "..."}`.
  - `choice`: `criteria` maps each option to a description or `null`, with at
    most 255 options.
  - `score`: `criteria` is an ordered list of 1 to 10 levels, lowest first.
  - `box`: `instructions` say what to locate in an image.
- The response has `model` (the versioned ID that answered, even when you sent
  an alias), `answers` keyed by question name, and
  `usage.input_tokens`/`output_tokens`.
- The answer shapes are:
  - `noul`: the probability of yes, from 0 to 1. Near 0.5 means uncertain.
  - `choice`: `choice`, `confidence` and `probabilities` per option.
  - `score`: `score`, the probability-weighted expected level, which can fall
    between levels. Also `confidence`, `legend` (index to level text) and
    `probabilities`.
  - `box`: `box.top`, `bottom`, `left` and `right` as fractions of the image,
    plus `confidence`, which can be `null`.
- Meanings and thresholds are covered in `references/question-types.md` and
  `references/docs/confidence.md`.

## Opt-in headers

| Header | Needed for |
| --- | --- |
| `TypeSafe-Danger-Zone-Images: true` | Any `assets` or Box question |
| `TypeSafe-Danger-Zone-Long-Context: true` | Raising both context limits to 262k tokens |

## Images

- Key each asset by an opaque placeholder, ideally a per-image UUID. Wherever
  the placeholder appears in a string in `state`, `instructions` or
  `criteria`, it is replaced by the image.
- In a JSON request, an asset is
  `{"type": "image", "format": "png" | "jpg" | "jpeg", "data_base64": "..."}`.
- In a `multipart/form-data` request, the first part is named `request` and
  holds the JSON. Each image follows as its own part, and its asset sets
  `"part": "<name>"`. Every part name must be unique and used by exactly one
  asset. When `part` is set, `data_base64` is ignored.
- Placement, limits and preparation are covered in `references/docs/images.md`.

## GET /v1/models

This returns `models[]`, each with `name`, `description` and `release_date`.
It currently lists aliases. Versioned IDs such as `jev-1.16.0` are accepted
even if they aren't listed. See `references/models.md` for which model to pin.

## Request rules

- The body can be at most 32 MiB, measured both compressed and decompressed.
- It must be UTF-8 JSON without a BOM.
- Each of `state`, `instructions` and `criteria` can nest at most 64 levels.
- Numbers must be finite. Send identifiers and exact large quantities as
  strings.
- Optional compression: `Content-Encoding: gzip`, `x-gzip` or `zstd`, with one
  layer only and a zstd window of at most 8 MiB.

## Errors

| Status | Cause | Action |
| --- | --- | --- |
| `400` | A request rule is broken, or the compressed body is malformed. `max_tokens_exceeded` means the request exceeds the context length. | Fix the body, trim the state or split the questions |
| `401` | The API key is missing or invalid | Check `Authorization` |
| `413` | The body is over 32 MiB | Shrink the state or images |
| `415` | Unsupported or layered `Content-Encoding` | Use one supported encoding |
| `422` | Schema validation failed. `detail[]` gives `loc`, `msg` and `type`. | Fix the named field |
| `429` | Rate limit exceeded | Retry with exponential backoff |
| `529` | TypeSafe is overloaded | Retry with exponential backoff |

The SDKs already retry `429` and `529` with backoff. Raw HTTP clients must do
this themselves and should not retry immediately.

## Regions

| Base URL | Processing | Price |
| --- | --- | --- |
| `https://api.typesafe.ai` | Automatic, and successive requests can land in different regions | 1× |
| `https://api.us.typesafe.ai` | United States only | 1.1× |

Only the host changes. The SDKs read `TYPESAFE_BASE_URL`, and an explicit
`base_url` argument overrides it.

## Source docs

- `references/docs/api-system-one.md`
- `references/docs/api-list-models.md`
- `references/docs/api-errors.md`
- `references/docs/api-regional-endpoints.md`
