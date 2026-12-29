# Use the typesafe-sdk Python client

## Install and configure

- `uv add typesafe-sdk` or `pip install typesafe-sdk`. The extras are `http2`,
  `pil` (to send Pillow images) and `zstd`. Install `zstd` on Python 3.13 and
  earlier so request compression works.
- The SDK reads `TYPESAFE_API_KEY` (required), `TYPESAFE_BASE_URL` (default
  `https://api.typesafe.ai`), `TYPESAFE_DEFAULT_MODEL` (default `jev-latest`)
  and `TYPESAFE_LOG_LEVEL`. See "Environment variables" in
  `references/docs/sdk-python-usage-basic.md`.
- Keys are stripped of surrounding whitespace. Empty or malformed keys raise
  `TypeSafeError` when the client is created, before any request. An
  explicitly empty `api_key` doesn't fall back to the environment.
- `base_url` can point at any API that follows the TypeSafe OpenAPI spec. The
  docs give examples for OpenRouter, Vercel AI Gateway and Pydantic AI
  Gateway, each with its own key and model ID. See "Configuring the base URL".

## Sync or async

`TypeSafeClient` and `AsyncTypeSafeClient` have the same API:
`system_one(state, questions, *, model, assets, retry, timeout, extra_headers, extra_body, response_model)`
plus `models.list()` and `attach_assets()`. Use them as context managers, or
call `close()` or `aclose()`. Set the model per client with
`TypeSafeClient(model=...)` or per call with `model=`. Exact signatures are in
`references/docs/sdk-python-api-clients-sync.md` and
`references/docs/sdk-python-api-clients-async.md`.

## Read answers

`response.nouls[...]`, `.choices[...]`, `.scores[...]` and `.boxes[...]` give
typed answers, and `response.answers` holds all of them. Each response also
carries `model`, `usage` and `request_id`. For attribute access, pass
`response_model=` with a `SystemOneResponse` subclass that declares fields
such as `billing: NoulAnswer`. Any Pydantic model with an `answers` field also
works. Answer fields are in `references/docs/sdk-python-api-types-responses.md`.

## Images

- The SDK usage page says images are opt-in as of November 14, 2026, through
  `headers={"TypeSafe-Danger-Zone-Images": "true"}` on the client. Check
  "Turning on images" in `references/docs/images.md` for the current rule.
- Requests with assets are sent as `multipart/form-data`.
- There are three ways to reference an image:
  1. Put `Image(path)` directly inside `state`, `instructions` or `criteria`
     lists. The SDK generates the reference.
  2. Write `str(image)` into text inside `with client.attach_assets(image):`.
     Without that block, the reference can't be linked to the image data.
  3. Pass `assets={"<product>": Image(path)}` and use the name in text. Pick
     delimiters that can't appear in ordinary text.
- `Image.from_base64` and `Image.from_pil` are in
  `references/docs/sdk-python-api-types-assets.md`.

## Retries and errors

- The SDK retries rate limits and transient failures by default, with backoff
  and `retry-after`. Pass a `RetryPolicy(max_retries=..., backoff_max=..., timeout=...)`
  as `retry=` on the client or per call. All its fields are in
  `references/docs/sdk-python-api-retries.md`.
- Catch `TypeSafeAPIError` and read `error.status` and `error.request_id`. The
  full hierarchy, including the rate-limit `retry_after_ms`, connection,
  timeout and response-validation errors, is in
  `references/docs/sdk-python-api-exceptions.md`.

## Performance at high request rates

- Reuse clients, and under heavy threaded load use one `TypeSafeClient` per
  thread.
- Bodies of 1 KiB or more are compressed with zstd. Configure or disable this
  with `compression=`.
- For async code at high rates, pass
  `http_client=Httpx2AiohttpClient()` from `httpx-aiohttp[httpx2]`.
- Keep HTTP/1.1 for high rates. HTTP/2, enabled with
  `http_client=httpx2.Client(http2=True)` and the `http2` extra, multiplexes
  everything over one connection. That suits proxies that limit connections,
  but it caps throughput.
- The default pool is 100 connections with 30 s keepalive. Set your own
  `httpx2.Limits` when you pass a custom client.

## Logging and forward compatibility

- The logger is `typesafe_sdk`. `info` logs one line per request. `debug` also
  logs headers and bodies. Secret headers are redacted, but bodies are not.
- `extra_body=` sends fields the SDK doesn't model yet. Raw question
  dictionaries are also accepted.
- Unknown answer kinds are skipped with a warning. Read them from
  `response.raw_http_response.json()`.
- `references/docs/sdk-python-changelog.md` lists breaking changes by version.

## Source docs

- `references/docs/sdk.md`
- `references/docs/sdk-python.md`
- `references/docs/sdk-python-usage-basic.md`
- `references/docs/sdk-python-usage-advanced.md`
