# Module `clintest.quantifier`

Requirements on which models an assertion must hold for.

- All or some models: [`All`](#clintest.quantifier.All), [`Any`](#clintest.quantifier.Any)
- Position: [`First`](#clintest.quantifier.First), [`Last`](#clintest.quantifier.Last)
- Count: [`Exact`](#clintest.quantifier.Exact), [`Less`](#clintest.quantifier.Less), [`LessEqual`](#clintest.quantifier.LessEqual), [`Greater`](#clintest.quantifier.Greater), [`GreaterEqual`](#clintest.quantifier.GreaterEqual)
- Logic: [`Not`](#clintest.quantifier.Not), [`And`](#clintest.quantifier.And), [`Or`](#clintest.quantifier.Or)

[`Finished`](#clintest.quantifier.Finished) is used by [`Assert`](reference-clintest-test-index.md#clintest.test.Assert) once solving ends; you rarely need it directly.

To write your own quantifier, extend [`Quantifier`](#clintest.quantifier.Quantifier). For an introduction, see [Quantifiers](guide-building_tests-index.md#quantifiers) in the guide.

## All

Bases: [`Quantifier`](#clintest.quantifier.Quantifier)

A quantifier demanding that an assertion holds for all models.

With no models, the current value is true. The outcome becomes certainly false as soon as the assertion fails for a model; otherwise it remains uncertain until computation finishes.

### \_\_init\_\_

    __init__() -> None

Initialize the quantifier before any models have been consumed.

## And

Bases: [`Quantifier`](#clintest.quantifier.Quantifier)

The conjunction of a list of given quantifiers.

The current value is true if the current values of all `args` are true. The outcome becomes certainly false as soon as one of `args` is certainly false, and certainly true once all `args` are certainly true. With no `args`, the outcome is certainly true.

Quantifiers are stateful, so each of `args` must be a separate instance.

### \_\_init\_\_

    __init__(*args: Quantifier) -> None

Initialize the conjunction with `args`.

Parameters:

| Name | Type | Description | Default |
|----|----|----|----|
| `*args` | [`Quantifier`](#clintest.quantifier.Quantifier) | The quantifiers to combine. | `()` |

## Any

Bases: [`Quantifier`](#clintest.quantifier.Quantifier)

A quantifier demanding that an assertion holds for at least one model.

With no models, the current value is false. The outcome becomes certainly true as soon as the assertion holds for a model; otherwise it remains uncertain until computation finishes.

### \_\_init\_\_

    __init__() -> None

Initialize the quantifier before any models have been consumed.

## Exact

Bases: [`Quantifier`](#clintest.quantifier.Quantifier)

A quantifier demanding that an assertion holds for an exact number of models.

The current value is true when the count equals `target`. Reaching `target` does not make the outcome certain: another matching model can make it false. The outcome becomes certainly false when the count exceeds `target`. With no models, the current value is true only for `target` zero.

### \_\_init\_\_

    __init__(target: int) -> None

Initialize the quantifier with the target number of models `target`.

Parameters:

| Name | Type | Description | Default |
|----|----|----|----|
| `target` | `int` | The exact number of models the assertion should hold for. | *required* |

## Finished

Bases: [`Quantifier`](#clintest.quantifier.Quantifier)

A wrapper around the quantifier `inner` indicating that computation has finished.

The wrapper captures the current value of `inner` at construction and makes it certain, even if no models have been consumed. Calling [`Finished.consume`](#clintest.quantifier.Finished.consume) will not alter the outcome of this or the `inner` quantifier.

### \_\_init\_\_

    __init__(inner: Quantifier) -> None

Initialize the wrapper with `inner`.

Parameters:

| Name | Type | Description | Default |
|----|----|----|----|
| `inner` | [`Quantifier`](#clintest.quantifier.Quantifier) | The quantifier that should be finished. | *required* |

### consume

    consume(value: bool) -> Outcome

Return the finished outcome without consuming `value`.

## First

Bases: [`Quantifier`](#clintest.quantifier.Quantifier)

A quantifier demanding that an assertion holds for the first model.

With no models, the current value is false and uncertain. The first consumed result determines the certain outcome; subsequent results are ignored.

### \_\_init\_\_

    __init__() -> None

Initialize the quantifier before any models have been consumed.

## Greater

Bases: [`Quantifier`](#clintest.quantifier.Quantifier)

A quantifier demanding that an assertion holds for a number of models greater than `infimum`.

The bound is exclusive: the outcome becomes certainly true when the count exceeds `infimum`. Below or at the bound, the current value is false and uncertain. With no models, the outcome is certainly true only for a negative `infimum`.

### \_\_init\_\_

    __init__(infimum: int) -> None

Initialize the quantifier with `infimum`.

Parameters:

| Name | Type | Description | Default |
|----|----|----|----|
| `infimum` | `int` | The exclusive lower bound on the number of models the assertion holds for. | *required* |

## GreaterEqual

Bases: [`Quantifier`](#clintest.quantifier.Quantifier)

A quantifier demanding that an assertion holds for a number of models greater than or equal to `minimum`.

The bound is inclusive: the outcome becomes certainly true when the count reaches or exceeds `minimum`. Below the bound, the current value is false and uncertain. With no models, the outcome is certainly true for a nonpositive `minimum`.

### \_\_init\_\_

    __init__(minimum: int) -> None

Initialize the quantifier with `minimum`.

Parameters:

| Name | Type | Description | Default |
|----|----|----|----|
| `minimum` | `int` | The inclusive lower bound on the number of models the assertion holds for. | *required* |

## Last

Bases: [`Quantifier`](#clintest.quantifier.Quantifier)

A quantifier demanding that an assertion holds for the last model.

With no models, the current value is false. Each consumed result replaces the current value, which remains uncertain until computation finishes.

### \_\_init\_\_

    __init__() -> None

Initialize the quantifier before any models have been consumed.

## Less

Bases: [`Quantifier`](#clintest.quantifier.Quantifier)

A quantifier demanding that an assertion holds for a number of models less than `supremum`.

The bound is exclusive: the current value is true when the count is less than `supremum`. The outcome becomes certainly false when the count reaches or exceeds `supremum`. With no models, the current value is true only for a positive `supremum`.

### \_\_init\_\_

    __init__(supremum: int) -> None

Initialize the quantifier with `supremum`.

Parameters:

| Name | Type | Description | Default |
|----|----|----|----|
| `supremum` | `int` | The exclusive upper bound on the number of models the assertion holds for. | *required* |

## LessEqual

Bases: [`Quantifier`](#clintest.quantifier.Quantifier)

A quantifier demanding that an assertion holds for a number of models less than or equal to `maximum`.

The bound is inclusive: the current value is true when the count is at most `maximum`. The outcome becomes certainly false when the count exceeds `maximum`. With no models, the current value is true for a nonnegative `maximum`.

### \_\_init\_\_

    __init__(maximum: int) -> None

Initialize the quantifier with `maximum`.

Parameters:

| Name | Type | Description | Default |
|----|----|----|----|
| `maximum` | `int` | The inclusive upper bound on the number of models the assertion holds for. | *required* |

## Not

Bases: [`Quantifier`](#clintest.quantifier.Quantifier)

The negation of a given quantifier.

The current value is the negation of the current value of `operand`. The outcome is certain as soon as the outcome of `operand` is certain.

This negates the quantifier, not the assertion: `Not(All())` demands that the assertion fails for some model, whereas [`All`](#clintest.quantifier.All) with [`assertion.Not`](reference-clintest-assertion-index.md#clintest.assertion.Not) demands that it fails for every model.

### \_\_init\_\_

    __init__(operand: Quantifier) -> None

Initialize the negation with `operand`.

Parameters:

| Name | Type | Description | Default |
|----|----|----|----|
| `operand` | [`Quantifier`](#clintest.quantifier.Quantifier) | The quantifier to negate. | *required* |

## Or

Bases: [`Quantifier`](#clintest.quantifier.Quantifier)

The disjunction of a list of given quantifiers.

The current value is true if the current value of any of `args` is true. The outcome becomes certainly true as soon as one of `args` is certainly true, and certainly false once all `args` are certainly false. With no `args`, the outcome is certainly false.

Quantifiers are stateful, so each of `args` must be a separate instance.

### \_\_init\_\_

    __init__(*args: Quantifier) -> None

Initialize the disjunction with `args`.

Parameters:

| Name | Type | Description | Default |
|----|----|----|----|
| `*args` | [`Quantifier`](#clintest.quantifier.Quantifier) | The quantifiers to combine. | `()` |

## Quantifier

Bases: `ABC`

A quantifier specifies which assertions must hold in order to pass the test.

It is necessary to assemble the [`Assert`](reference-clintest-test-index.md#clintest.test.Assert) test.

Quantifiers are stateful. They consume the return values of [`Assertion.holds_for`](reference-clintest-assertion-index.md#clintest.assertion.Assertion.holds_for) and store all the information necessary to determine the current outcome of the test.

The current outcome describes whether the results consumed so far satisfy the quantifier. A certain outcome means that further results cannot change that value. When computation finishes, [`Assert`](reference-clintest-test-index.md#clintest.test.Assert) wraps the quantifier in [`Finished`](#clintest.quantifier.Finished) to make its current outcome certain.

### consume <span class="small">`abstractmethod`</span>

    consume(value: bool) -> Outcome

Consume `value`, a return value of [`Assertion.holds_for`](reference-clintest-assertion-index.md#clintest.assertion.Assertion.holds_for).

Possibly alters the current outcome of this quantifier.

Parameters:

| Name | Type | Description | Default |
|----|----|----|----|
| `value` | `bool` | The return value of [`Assertion.holds_for`](reference-clintest-assertion-index.md#clintest.assertion.Assertion.holds_for). | *required* |

Returns:

| Type | Description |
|----|----|
| [`Outcome`](reference-clintest-outcome-index.md#clintest.outcome.Outcome) | The outcome of this quantifier after `value` was consumed. |

### outcome <span class="small">`abstractmethod`</span>

    outcome() -> Outcome

Return the current outcome of this quantifier.

