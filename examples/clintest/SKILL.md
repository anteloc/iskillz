---
name: clintest
description: Writes, runs and debugs tests for clingo answer set programs (ASP) with clintest, the Python test framework that stops the solver as soon as an outcome is certain. Covers the Clingo and Iterate solvers, Assert tests built from quantifiers (All, Any, Exact, First, Last, Finished, Less, LessEqual, Greater, GreaterEqual) and assertions (Contains, Equals, Equivalent, SubsetOf, SupersetOf, Implies, Optimal), combining with And, Or, Not, True_ and False_, reading outcomes such as [F!] and [T?], debugging with Record, Recording and Context, test.assert_() failures, pytest integration, custom assertions, quantifiers and tests, and the protocol classes Model, PersistedModel, SolveResult and Outcome. Use when testing clingo or ASP logic programs in Python, interpreting clintest failure output, or extending clintest.
---

# Test clingo programs with clintest

clintest is a Python test framework for clingo programs. It assembles tests
from ready-made parts and stops the solver as soon as a test's outcome is
certain. It is designed to work alongside a general framework such as pytest.
Install it with `pip install clintest`. It requires Python 3.12 or later.

## The basic recipe

1. Create a solver: `Clingo(arguments, program, files)`. Pass `["0"]` to
   compute all models. Without it, clingo stops after the first model.
2. Build a test: `Assert(quantifier, assertion)`, optionally combined with
   `And`, `Or` and `Not` from `clintest.test`.
3. Run `solver.solve(test)`, then call `test.assert_()`. It raises
   `AssertionError` when the outcome isn't certainly true. That includes
   incomplete tests, so a pytest test function can simply call it.

```python
from clintest.test import Assert, And
from clintest.quantifier import All, Any
from clintest.assertion import Contains
from clintest.solver import Clingo

solver = Clingo(["0"], "a. {b}.")
test = And(
    Assert(Any(), Contains("a")),
    Assert(All(), Contains("b")),
)
solver.solve(test)
test.assert_()   # fails: the model {a} lacks b
```

## Reading outcomes

Every test tracks an outcome: `F?` possibly false, `T?` possibly true, `F!`
certainly false, `T!` certainly true. A certain outcome never changes. Failure
reports print the test tree with each part's outcome. A part left at `F?` or
`T?` was never completed, because clintest stopped once the overall result was
certain. Call `test.outcome()` at any time. The full walkthrough is in
[Getting Started](references/docs/guide-getting_started-index.md).

## Building blocks

The tables are in
[Building Tests](references/docs/guide-building_tests-index.md).

- **Assertions** (`clintest.assertion`) are statements about one model:
  `Contains(symbol)`, `Equals(symbols)`, `SubsetOf(symbols)`,
  `SupersetOf(symbols)` and `Optimal()`, combined with `Not`, `And`, `Or`,
  `Implies`, `Equivalent`, `True_` and `False_`. `Contains` checks all atoms,
  while `Equals`, `SubsetOf` and `SupersetOf` look only at shown symbols,
  which matters with `#show`. Symbols are strings such as `"p(1)"` or
  `clingo.Symbol` objects.
- **Quantifiers** (`clintest.quantifier`) say how many models the assertion
  must hold for: `All()`, `Any()`, `First()`, `Last()`, `Exact(n)`,
  `Less(n)`, `LessEqual(n)`, `Greater(n)` and `GreaterEqual(n)`, combined
  with `Not`, `And` and `Or`. For example, `And(GreaterEqual(2), LessEqual(5))`
  means 2 to 5 models.
- **Tests** (`clintest.test`): `Assert`; `And`/`Or`/`Not`; `True_`/`False_`;
  and the debugging wrappers `Record` and `Context`.
- **Solvers** (`clintest.solver`): `Clingo`, or `Iterate(models)` to replay a
  fixed list of `Model` objects such as `PersistedModel` without running
  clingo.

## Pitfalls

- Quantifiers are stateful. Give every `Assert` its own instance, and never
  reuse one inside `And(q, Not(q))`, because it would count every model twice.
- Tests are updated in place and can't be reset. Create a fresh test for each
  solve. Wrap a test in `Record` *before* solving it.
- Programs with no models: `All` is true and `Any` is false. Use
  `And(All(), Any())` for "all, but at least one", or `Or(Any(), All())` for
  "any, or vacuously true". To require unsatisfiability, use
  `Assert(Exact(0), True_())`.
- Compound tests short-circuit: `And` stops at the first certainly false
  operand and `Or` at the first certainly true one. Pass
  `short_circuit=False` to keep evaluating. Pass `ignore_certain=False` to keep
  sending models to operands that are already certain, for example when
  recording them.
- `assert_()` checks the current outcome only. It doesn't run the solver.

## Debugging and extending

- [Debugging Tests](references/docs/guide-debugging_tests-index.md): `Record(test)`
  lists every solver call (`on_model` with its symbols, `on_statistics`,
  `on_finish`) and the outcome after each one. `Context(test, str_=...)`
  replaces the failure report with your own message.
- [Custom Tests](references/docs/guide-custom_tests-index.md): start with a custom
  `Assertion`, which implements `holds_for(model)`, or a custom `Quantifier`,
  which implements `consume` and `outcome`. Write a full `Test`, which
  implements `outcome` and `on_finish`, plus an optional `on_model` that
  returns whether more models are needed, only when those aren't enough.
  `Outcome(current_value, is_certain)` builds outcomes. Add `__repr__` or
  `__str__` for readable reports.

For exact signatures, see the module references below.

[Documentation](https://docs.potassco.org/clintest/guide/getting_started/index.html)

## Topics

- [debugging-tests](references/docs/guide-debugging_tests-index.md) — Record a whole test or part of it to see which models it saw, and read clintest's failure messages.
- [custom-tests](references/docs/guide-custom_tests-index.md) — Write custom assertions, quantifiers and tests that work alongside the built-in components.

### reference

- [package](references/docs/reference-clintest-__init__-index.md) — See which clintest module holds tests, outcomes, assertions, quantifiers, solvers and protocols.
- [test-module](references/docs/reference-clintest-test-index.md) — Look up Test, Assert, And, Or, Not, True_, False_, Record, Recording and Context in clintest.test.
- [assertion-module](references/docs/reference-clintest-assertion-index.md) — Look up Assertion and Contains, Equals, Equivalent, SubsetOf, SupersetOf, Implies, Optimal and logic combinators.
- [quantifier-module](references/docs/reference-clintest-quantifier-index.md) — Look up Quantifier and All, Any, Exact, First, Last, Finished, Less, LessEqual, Greater, GreaterEqual and combinators.
- [solver-module](references/docs/reference-clintest-solver-index.md) — Look up the Solver protocol and the Clingo and Iterate solvers that run tests.
- [outcome-module](references/docs/reference-clintest-outcome-index.md) — Look up Outcome and its certainty and current-value methods.
- [protocol-module](references/docs/reference-clintest-protocol-index.md) — Look up the Model, PersistedModel, SolveResult and PersistedSolveResult protocols used by tests and solvers.

## Source docs

- [index](references/docs/guide-getting_started-index.md)
- [index](references/docs/guide-building_tests-index.md)

Use the numbered contents in long documents to read one section.
