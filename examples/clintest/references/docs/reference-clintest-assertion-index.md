# Module `clintest.assertion`

Statements about individual models.

- Symbols: [`Contains`](#clintest.assertion.Contains), [`Equals`](#clintest.assertion.Equals), [`SubsetOf`](#clintest.assertion.SubsetOf), [`SupersetOf`](#clintest.assertion.SupersetOf)
- Optimality: [`Optimal`](#clintest.assertion.Optimal)
- Logic: [`True_`](#clintest.assertion.True_), [`False_`](#clintest.assertion.False_), [`Not`](#clintest.assertion.Not), [`And`](#clintest.assertion.And), [`Or`](#clintest.assertion.Or), [`Implies`](#clintest.assertion.Implies), [`Equivalent`](#clintest.assertion.Equivalent)

To write your own assertion, extend [`Assertion`](#clintest.assertion.Assertion). For an introduction, see [Assertions](guide-building_tests-index.md#assertions) in the guide.

## And

Bases: [`Assertion`](#clintest.assertion.Assertion)

The conjunction of a list of given assertions.

This assertion holds if all `args` hold.

### \_\_init\_\_

    __init__(*args: Assertion) -> None

Initialize the conjunction with `args`.

Parameters:

| Name | Type | Description | Default |
|----|----|----|----|
| `*args` | [`Assertion`](#clintest.assertion.Assertion) | The assertions to combine. | `()` |

## Assertion

Bases: `ABC`

An assertion is a statement that may or may not hold for a certain model.

Assertions operate on any object implementing the [`Model`](reference-clintest-protocol-index.md#clintest.protocol.Model) protocol, including `clingo.solving.Model` and [`PersistedModel`](reference-clintest-protocol-index.md#clintest.protocol.PersistedModel) instances. An assertion is necessary to assemble the [`Assert`](reference-clintest-test-index.md#clintest.test.Assert) test.

### holds_for <span class="small">`abstractmethod`</span>

    holds_for(model: Model) -> bool

Return whether this assertion holds for `model`.

Parameters:

| Name | Type | Description | Default |
|----|----|----|----|
| `model` | [`Model`](reference-clintest-protocol-index.md#clintest.protocol.Model) | The model to evaluate the assertion against. | *required* |

Returns:

| Type   | Description                               |
|--------|-------------------------------------------|
| `bool` | Whether this assertion holds for `model`. |

## Contains

Bases: [`Assertion`](#clintest.assertion.Assertion)

An assertion that holds if a model contains a given `symbol`.

This checks atom membership, independently of which symbols are shown.

### \_\_init\_\_

    __init__(symbol: Symbol | str) -> None

Initialize the assertion with `symbol`.

Parameters:

| Name | Type | Description | Default |
|----|----|----|----|
| `symbol` | `Symbol | str` | The symbol to check for. Strings are parsed using `clingo.symbol.parse_term`. | *required* |

## Equals

Bases: [`Assertion`](#clintest.assertion.Assertion)

An assertion that holds if a model's shown symbols equal the given set of `symbols`.

### \_\_init\_\_

    __init__(symbols: set[Symbol | str]) -> None

Initialize the assertion with `symbols`.

Parameters:

| Name | Type | Description | Default |
|----|----|----|----|
| `symbols` | `set[Symbol | str]` | The symbols that must exactly match the model's shown symbols. Strings are parsed using `clingo.symbol.parse_term`. | *required* |

## Equivalent

Bases: [`Assertion`](#clintest.assertion.Assertion)

The equivalence of a list of given assertions.

This assertion holds if all `args` simultaneously hold or not hold.

### \_\_init\_\_

    __init__(*args: Assertion) -> None

Initialize the equivalence with `args`.

Parameters:

| Name | Type | Description | Default |
|----|----|----|----|
| `*args` | [`Assertion`](#clintest.assertion.Assertion) | The assertions to combine. | `()` |

## False\_

Bases: [`Assertion`](#clintest.assertion.Assertion)

The assertion that is false for each model.

## Implies

Bases: [`Assertion`](#clintest.assertion.Assertion)

The implication of two given assertions.

This assertion holds if `antecedent` holds implies that `consequent` holds. In other words, this assertion holds if `antecedent` does not hold or `consequent` holds.

### \_\_init\_\_

    __init__(antecedent: Assertion, consequent: Assertion) -> None

Initialize the implication with `antecedent` and `consequent`.

Parameters:

| Name | Type | Description | Default |
|----|----|----|----|
| `antecedent` | [`Assertion`](#clintest.assertion.Assertion) | The condition of the implication. | *required* |
| `consequent` | [`Assertion`](#clintest.assertion.Assertion) | The assertion required when the condition holds. | *required* |

## Not

Bases: [`Assertion`](#clintest.assertion.Assertion)

The negation of a given assertion.

This assertion holds if `operand` does not hold and vice versa.

### \_\_init\_\_

    __init__(operand: Assertion) -> None

Initialize the negation with `operand`.

Parameters:

| Name | Type | Description | Default |
|----|----|----|----|
| `operand` | [`Assertion`](#clintest.assertion.Assertion) | The assertion to negate. | *required* |

## Optimal

Bases: [`Assertion`](#clintest.assertion.Assertion)

An assertion that holds if the optimality of a model is proven.

## Or

Bases: [`Assertion`](#clintest.assertion.Assertion)

The disjunction of a list of given assertions.

This assertion holds if any `args` hold.

### \_\_init\_\_

    __init__(*args: Assertion) -> None

Initialize the disjunction with `args`.

Parameters:

| Name | Type | Description | Default |
|----|----|----|----|
| `*args` | [`Assertion`](#clintest.assertion.Assertion) | The assertions to combine. | `()` |

## SubsetOf

Bases: [`Assertion`](#clintest.assertion.Assertion)

An assertion that holds if a model's shown symbols are a subset of the given set of `symbols`.

### \_\_init\_\_

    __init__(symbols: set[Symbol | str]) -> None

Initialize the assertion with `symbols`.

Parameters:

| Name | Type | Description | Default |
|----|----|----|----|
| `symbols` | `set[Symbol | str]` | The symbols allowed among the model's shown symbols. Strings are parsed using `clingo.symbol.parse_term`. | *required* |

## SupersetOf

Bases: [`Assertion`](#clintest.assertion.Assertion)

An assertion that holds if a model's shown symbols are a superset of the given set of `symbols`.

### \_\_init\_\_

    __init__(symbols: set[Symbol | str]) -> None

Initialize the assertion with `symbols`.

Parameters:

| Name | Type | Description | Default |
|----|----|----|----|
| `symbols` | `set[Symbol | str]` | The symbols required among the model's shown symbols. Strings are parsed using `clingo.symbol.parse_term`. | *required* |

## True\_

Bases: [`Assertion`](#clintest.assertion.Assertion)

The assertion that is true for each model.

