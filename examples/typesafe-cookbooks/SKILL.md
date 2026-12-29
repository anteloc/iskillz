---
name: typesafe-cookbooks
description: 'Worked, runnable TypeSafe cookbooks that combine Jev System One questions (Choice, Score, Noul, Box) with Python code into complete pipelines, using typesafe-sdk and the cooksafe helper (JsonCache, replayable cached answers, playground links). Use when building or adapting a TypeSafe recipe for a concrete problem: function calling, skill suggestion, LLM guardrails, citation checking, verifying LLM answers against sources, RAG passage filtering, agent memory, hierarchical or confidence-based classification, chat moderation, SDE extraction cascades, date or regex pre-parsed value extraction, Markdown structure recovery, cart building from orders, re-ranking, picking from huge catalogs, line-by-line semantic search, web search answering, entity alignment, live transcript checklists, self-consistency tests, batching parallel questions, autoresearch feature discovery with CatBoost, scanned document reading, OCR confidence with bounding boxes, or camera frame logs.'
---

# TypeSafe cookbooks

Each cookbook is a worked example with a real dataset, the System One questions
(Choice, Score, Noul, Box) that decide something about it, and plain Python that
turns the answers into a working system. Find the problem in the
[cookbooks index](references/docs/cookbooks.md), open that cookbook and copy it as
a starting point. The pages assume you already know the TypeSafe primitives and
how confidence works. Those are documented at https://docs.typesafe.ai/primitives
and https://docs.typesafe.ai/confidence.md, and this skill doesn't bundle them.

## Shared setup

- Install `pip install ipython 'cooksafe>=0.4.0,<0.5.0'` and add the extras that
  the cookbook's Setup section lists, such as `openai`, `anthropic`, `matplotlib`
  or `'typesafe-sdk[pil]>=0.7.5'` for images. With uv, `uv run <cookbook>.py`
  installs them.
- A cookbook runs as published without an API key. It downloads
  `<cookbook>_cache.json` and replays the saved answers through
  `cooksafe.JsonCache`. To change a request, set `TYPESAFE_API_KEY`. To run
  live, set `DOWNLOAD_CACHE = False` and delete the cache, because a cache
  already on disk is never overwritten.
- The model is pinned to `TYPESAFE_MODEL = "jev-1.14.0"`, which produced the
  published numbers. `"jev-latest"` runs the newest model, live.
- The client is
  `TypeSafeClient(api_key=os.environ.get("TYPESAFE_API_KEY", "cache-only"), base_url=os.environ.get("TYPESAFE_ENDPOINT"))`.
  A few pages read `TYPESAFE_BASE_URL` instead.
- Every page links to Colab, a single `.py` file and a playground request.

## Usual shape

Wrap one cached `client.system_one` call, then decide in code:

```python
@json_cache
def read_parts(document: str, questions: dict, model: str) -> dict:
    answers = client.system_one(
        state=document, questions=questions, model=model
    ).answers
    return {
        part: {"choice": ans.choice, "confidence": ans.confidence}
        for part, ans in answers.items()
    }
```

Send all the questions about one input in a single request. Then route on
thresholds such as `REVIEW_BELOW = 0.60`, and tune them on labeled examples.
Long pages start with numbered contents, so open only the section you need.

## Topics


### llms-and-agents

- [function-calling](references/docs/cookbooks-function_calling.md) — Map natural-language requests to typed Python function calls with confidence-aware questions over names and closed-set arguments.
- [skill-suggestion](references/docs/cookbooks-skill_suggestion.md) — Pick at most one agent skill from a large catalog with two requests that rank, then re-check the top candidates.
- [guardrails-for-llms](references/docs/cookbooks-llm_guardrails.md) — Screen every message into and out of an LLM app in one request, then pass, review, block or escalate by thresholds.
- [double-checking-citations](references/docs/cookbooks-citation_check.md) — Catch wrong or hallucinated citations by locating each quote in the source and asking whether it supports the claim.
- [verifying-llm-answers](references/docs/cookbooks-verify_llm_outputs.md) — Check whether an LLM answer follows from its source paragraphs with three Noul questions and route doubtful answers to review.
- [classifying-rag-passages](references/docs/cookbooks-classifying_rag_passages.md) — Score each retrieved passage in one request and decide in code which passages reach the answering model.
- [simple-memory-system](references/docs/cookbooks-basic_memory.md) — Let Jev decide which requests are worth remembering and wrap calls so saved memories join later requests' state.

### classification

- [hierarchical-classification](references/docs/cookbooks-hierarchical_classification.md) — Classify documents in deep hierarchies with greedy or parallel beam search over Choice probabilities.
- [classification-using-confidence](references/docs/cookbooks-classification_using_confidence.md) — Classify into fine groups with one Choice and fall back to the broader parent division when confidence is low.
- [twitch-chat-filter](references/docs/cookbooks-twitch_chat_filter.md) — Moderate chat with three questions per message run concurrently, then turn answers into hide, blur or highlight rules.

### extraction

- [sde-cascade](references/docs/cookbooks-sde_cascade.md) — Extract structured data with a cheap model, verify each field with Jev and escalate to a reasoning model only on failed checks.
- [date-extraction](references/docs/cookbooks-date_extraction_cookbook.md) — Extract absolute and relative dates by asking for their parts, then resolve and validate them in code with confidence-based review.
- [pre-parsed-value-extraction](references/docs/cookbooks-pre_parsed_value_extraction_cookbook.md) — Find candidate emails, phones and amounts with regex, let Jev pick the requested one, and normalize the span in code.
- [structure-recovery](references/docs/cookbooks-autoformat.md) — Rebuild Markdown from flattened plain text in two passes: rejoin hard-wrapped lines, then classify every block.
- [shopping-cart](references/docs/cookbooks-cart_from_primitives.md) — Turn a natural-language order into a structured cart with a shrinking-options Choice loop and one batched request per item.

### search-and-matching

- [re-ranking](references/docs/cookbooks-rerank_typesafe.md) — Re-rank BM25 shortlists with one question per query-candidate pair to lift top-1 and top-10 accuracy.
- [infinite-cardinality-choice](references/docs/cookbooks-infinite_cardinality_choice.md) — Pick one item from thousands with staged Noul filtering, a longer re-read of the top candidates and a final Choice.
- [line-by-line-search](references/docs/cookbooks-semantic_find.md) — Semantic search over a document by scoring tagged line IDs with a Choice and checking with a Noul whether an answer exists.
- [answers-from-web-search](references/docs/cookbooks-web_search_answers.md) — Answer questions from web search results with Jev deciding whether to search, what to read, ambiguity and when to stop.
- [entity-alignment](references/docs/cookbooks-entity_alignment.md) — Route candidate record pairs to merge, review or no link with one Score question and three field-level Noul checks.
- [intelliprompter](references/docs/cookbooks-intelliprompter.md) — Tick off presenter notes from a live transcript by scoring uncovered notes and keeping notes ticked once over threshold.

### techniques

- [self-consistency-choices](references/docs/cookbooks-consistency_choice_cookbook.md) — Measure how often repeated Choice moderation decisions change, comparing LLMs and Jev without an answer key.
- [self-consistency-nouls](references/docs/cookbooks-consistency_noul_cookbook.md) — Measure how often repeated Noul decisions on insurance claims change, comparing LLMs and Jev without an answer key.
- [parallel-questions](references/docs/cookbooks-parallel_questions.md) — Batch many questions into one request and compare answers, cost and latency against one request per question.
- [autoresearch-feature-discovery](references/docs/cookbooks-autoresearch_feature_discovery.md) — Loop an LLM proposing questions, Jev answering them per row and CatBoost training on the answers as features.

### image-processing

- [reading-scanned-documents](references/docs/cookbooks-reading_scanned_documents.md) — Read a scanned record with Noul and Box questions, a Choice that can answer unreadable, and a separate text-only check.
- [ocr-confidence-bounding-boxes](references/docs/cookbooks-ocr_confidence_bounding_boxes.md) — Verify OCR-extracted invoice values by boxing each field, scoring it on the page and on a crop, and flagging low scores.
- [feeder-cam-visit-log](references/docs/cookbooks-feeder_watch.md) — Ask five questions per camera frame, including a Box for the subject, and turn answers into a per-species visit log.

## Source docs

- [cookbooks](references/docs/cookbooks.md)

Use the numbered contents in long documents to read one section.
