# Design a System One workflow

Jev is for AI-powered software, not agents. Code owns the control flow, the
deterministic rules and the side effects. Jev answers narrow, typed questions
where common sense or unstructured data is involved. It doesn't generate code
or choose its next action. The full guide is
`references/docs/concepts-how-to-build-with-system-one.md`.

## The eight design steps

1. **Use code when you can.** Date arithmetic, status checks and thresholds
   belong in code. Avoid agent `while` loops when a workflow can express the
   same behavior.
2. **Decompose the input state.** Send only the context the questions need.
   Extra material distracts the model and causes context rot. Supply facts
   from your own data instead of relying on the model's weights.
3. **Use structure in the state.** Nest JSON, and point questions at values
   with backticked paths such as `` `support.tickets[0].message` ``.
4. **Decompose the questions.** The guide calls this the most important step.
   Ask atomic questions that each evaluate one property. Instead of "is this
   spam?", ask about each sign separately. Broad questions hide several
   judgments behind one answer.
5. **Use structure in questions.** Keep the question short. Put context,
   examples and values from your code in named fields of `instructions` or
   `criteria` rather than in string templates. For a Choice, give each option
   an object with the same keys, such as `what`, `not_for` and `examples`. See
   `references/question-types.md` and `references/docs/primitives-advanced.md`.
6. **Ask a lot of questions in one request.** They run in parallel against one
   state, so decomposing doesn't add round trips.
7. **Combine the outputs in code.** Use rules or weighted sums of
   probabilities. For learned composition, feed the probabilities as features
   into a classical ML model. If you have no labels, the guide suggests
   generating them with an ensemble of reasoning models.
8. **Route on uncertainty.** Act on confident answers and escalate the rest
   to a person or a reasoning model. Starting points are 0.7 for yes and 0.3
   for no on a Noul. Tune thresholds by plotting confidence against accuracy
   on your data.

"Putting it all together" in the guide shows a complete ticket triage
function. It returns early in code for closed tickets, filters the state,
asks a structured Choice and several Nouls with `NoulCriteria` in one request,
and routes on thresholds. Adapt that example rather than starting from
scratch.

## Why composition works

Answers are typed and keep to the supplied options, and each question is
evaluated independently. The outputs are comparable, and the guide puts most
calls at about 100 ms. Probabilities are calibrated through RLCD, explained in
`references/docs/introduction-machine-learning-primer.md`. One answer never
becomes hidden context for another, so you can inspect and tune each judgment
on its own.

## Pitfalls

- A single broad question such as "is this invoice fraudulent?" can't be
  tuned. Ask about the signs of fraud instead and apply the rule in code, as
  in the accounts-payable example in the use-case map.
- Splicing database values into instruction strings makes questions hard to
  vary. Put the values in their own fields.
- Skip structure for short, unambiguous questions, where a plain string is
  enough.
- Known model weaknesses such as counting, dates and option-order bias are
  covered in `references/models.md`.

## Find a matching use case

`references/docs/concepts-use-case-map.md` groups use cases into five
categories. Each row lists what Jev judges and what your code does, and links
to an example on docs.typesafe.ai:

- **Business process automation:** paying invoices, checking OCR values,
  extracting values and dates, recovering document structure, classifying SEC
  filings, regulation briefings and security alert triage. There's a worked
  invoice-fraud example, plus ideas for claims, KYC and risk.
- **Real-time apps:** presenter notes, cafe orders, smart home control, chat
  filtering and voice agent ideas.
- **Search and labeling at scale:** line search, legal re-ranking, film
  lookup, listing search, hierarchical classification, entity alignment,
  feature discovery and demand forecasting.
- **Agents and verification:** LLM guardrails, citation checks, answer
  verification, agent-run review, RAG passage classification, model cascades,
  skill suggestion and next-action selection for support assistants.
- **Images and video:** reading scans, photos and video frames.

For the patterns these examples combine, see `references/patterns.md`.

## Source docs

- `references/docs/concepts-how-to-build-with-system-one.md`
- `references/docs/concepts-use-case-map.md`
