# Model changelog

> The principal changes in each Jev release.

Each entry lists what changed in a Jev release. For the models you can call today, their prices and context limits, see [Models](models.md). For the shortcomings that remain, see [Model jaggedness](model-jaggedness.md).

**Jev 1.16**

December 16, 2026

### Overview

Jev 1.16 represents Jev graduating from an intern to a full-time employee, bringing the substantial jump in practical judgment that users need as they apply Jev to production workflows. Jev 1.16 excels at checking underlying evidence, respecting instructions, and keeping track of details compared to Jev 1.14, which tends to lean on stated claims and priors.

### Key Behavioral Shifts

* **Jev checks its math! (numerical verification):** Jev 1.16 is better about considering actual numbers instead of trusting plausible-sounding totals. Jev 1.16 can more reliably handle unit conversions, price-per-unit rules, sub-count consistency, raw date formats, expiration checks, and time-window boundaries.
* **Jev goes through security training (instruction hierarchy):** Jev 1.16 more effectively delineates between your instructions and untrusted text, improving resistance to hidden prompt injections, fake classification history, and tool-call hijacking attempts.
* **Jev locks in (long-context and structured tracking):** Jev 1.16 more accurately tracks state in cases where relevant information is buried in long lists, multi-event logs, or chained lookup tables, even when tables are reordered or shuffled. Pronoun resolution and nested grammatical relationships are also noticeably sharper.
* **Jev reads between the lines (nuance and keyword false positives):** Jev 1.16 relies less on brittle keyword triggers and is better able to understand slang, disbelief, and hedged replies in context, which is particularly helpful in moderation, support triage, and code verification use cases.
* **Jev gets glasses (visual fidelity):** Jev 1.16 relies more heavily on its own eyes over priors, improving ability to count unusual objects, spot small details, and verifying whether an on-screen workflow succeeded. Multi-image and reasoning-driven bounding boxes are also much stronger.

### Availability and migration

* Model ID `jev-1.16.0`.
* Jev 1.16 is the first [LTSafe](models.md#long-term-support) model, with a guaranteed 24-month lifespan. Additionally, we’ll give you at least 12 months’ notice before retiring Jev 1.16 or any future LTSafe model. [Pin Jev 1.16](models.md#pinning-a-model-version) to keep using this version.
* Answers and probabilities can shift between model versions. If you have tuned probability or confidence thresholds on Jev 1.14 or Jev 1.13, evaluate `jev-1.16.0` on your own test data before migrating.
* Jev 1.14 and Jev 1.13 remain available and are not being deprecated with this release.

**Jev 1.14**

October 14, 2026

* Model ID `jev-1.14.0`.
* Better multilingual support.
* New [Box](primitives-box.md) question type, which finds where something is in an image and answers with a bounding box. Box questions require Jev 1.14 or later.
* [Images](images.md) can go in the `state`, `instructions`, or `criteria` of a request. This also works on Jev 1.13.
* [Long context](models.md#long-context) raises both context limits to 262k tokens for requests that send the long-context header. This also works on Jev 1.13.
