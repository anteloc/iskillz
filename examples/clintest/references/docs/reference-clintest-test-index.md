<!-- Generated contents. Numbers are lines in this file. -->
- 43: And
  - 51: \_\_init\_\_
- 65: Assert
  - 73: \_\_init\_\_
- 86: Context
  - 94: \_\_init\_\_
- 108: False\_
  - 114: \_\_init\_\_
- 126: Not
  - 134: \_\_init\_\_
- 146: Or
  - 154: \_\_init\_\_
- 168: Record
  - 176: \_\_init\_\_
- 188: Recording
  - 194: \_\_init\_\_
  - 200: amend
  - 212: append
  - 224: subsumes
- 242: Test
  - 252: assert\_
  - 266: on_core
  - 278: on_finish <span class="small">`abstractmethod`</span>
  - 292: on_model
  - 310: on_statistics
  - 323: on_unsat
  - 335: outcome <span class="small">`abstractmethod`</span>
- 347: True\_
  - 353: \_\_init\_\_
<!-- Source starts below. -->

# Module `clintest.test`

Tests and the means to combine them.

- Checking models: [`Assert`](#clintest.test.Assert)
- Logic: [`True_`](#clintest.test.True_), [`False_`](#clintest.test.False_), [`Not`](#clintest.test.Not), [`And`](#clintest.test.And), [`Or`](#clintest.test.Or)
- Debugging: [`Record`](#clintest.test.Record) with its [`Recording`](#clintest.test.Recording), [`Context`](#clintest.test.Context)

To write your own test, extend [`Test`](#clintest.test.Test). For an introduction, see [Building Tests](guide-building_tests-index.md#building-tests) and [Debugging Tests](guide-debugging_tests-index.md#debugging-tests) in the guide.

## And

Bases: [`Test`](#clintest.test.Test)

The conjunction of a list of given tests.

This test succeeds if all `args` succeed.

### \_\_init\_\_

    __init__(*args: Test, short_circuit: bool = True, ignore_certain: bool = True) -> None

Initialize the conjunction with `args`, `short_circuit`, and `ignore_certain`.

Parameters:

| Name | Type | Description | Default |
|----|----|----|----|
| `*args` | [`Test`](#clintest.test.Test) | The tests to combine. | `()` |
| `short_circuit` | `bool` | Whether this test should employ short circuit optimization, i.e., abort all remaining tests once the outcome of a test is certainly false. | `True` |
| `ignore_certain` | `bool` | Whether this test should employ the ignore certain optimization, i.e., not send artifacts to test that are already certain. | `True` |

## Assert

Bases: [`Test`](#clintest.test.Test)

A test that asserts certain properties about the models of a program.

This test can be highly customized using a [`Quantifier`](reference-clintest-quantifier-index.md#clintest.quantifier.Quantifier) and an [`Assertion`](reference-clintest-assertion-index.md#clintest.assertion.Assertion).

### \_\_init\_\_

    __init__(quantifier: Quantifier, assertion: Assertion) -> None

Initialize the test with `quantifier` and `assertion`.

Parameters:

| Name | Type | Description | Default |
|----|----|----|----|
| `quantifier` | [`Quantifier`](reference-clintest-quantifier-index.md#clintest.quantifier.Quantifier) | The rule used to aggregate assertion results across models. | *required* |
| `assertion` | [`Assertion`](reference-clintest-assertion-index.md#clintest.assertion.Assertion) | The property to check for each model. | *required* |

## Context

Bases: [`Test`](#clintest.test.Test)

A test that behaves identically to a given `test` but permits changes to its string representation.

This can be helpful to create human-readable error messages.

### \_\_init\_\_

    __init__(test: Test, str_: Callable[[Test], str] = str, repr_: Callable[[Test], str] = repr)

Initialize the wrapper with `test` and the representation functions `str_` and `repr_`.

Parameters:

| Name | Type | Description | Default |
|----|----|----|----|
| `test` | [`Test`](#clintest.test.Test) | The wrapped test whose representations should be customized. | *required* |
| `str_` | `Callable[[`[`Test`](#clintest.test.Test)`], str]` | The function used to produce `test`'s string representation. | `str` |
| `repr_` | `Callable[[`[`Test`](#clintest.test.Test)`], str]` | The function used to produce `test`'s debugging representation. | `repr` |

## False\_

Bases: [`Test`](#clintest.test.Test)

The test which always fails.

### \_\_init\_\_

    __init__(lazy: bool = True) -> None

Initialize the test with the laziness setting `lazy`.

Parameters:

| Name | Type | Description | Default |
|----|----|----|----|
| `lazy` | `bool` | Whether this test should be lazy, i.e., not consume any models. | `True` |

## Not

Bases: [`Test`](#clintest.test.Test)

The negation of a given test.

This test fails if `operand` succeeds and vice versa.

### \_\_init\_\_

    __init__(operand: Test) -> None

Initialize the negation with `operand`.

Parameters:

| Name | Type | Description | Default |
|----|----|----|----|
| `operand` | [`Test`](#clintest.test.Test) | The test whose outcome should be negated. | *required* |

## Or

Bases: [`Test`](#clintest.test.Test)

The disjunction of a list of given tests.

This test succeeds if any `args` succeed.

### \_\_init\_\_

    __init__(*args: Test, short_circuit: bool = True, ignore_certain: bool = True) -> None

Initialize the disjunction with `args`, `short_circuit`, and `ignore_certain`.

Parameters:

| Name | Type | Description | Default |
|----|----|----|----|
| `*args` | [`Test`](#clintest.test.Test) | The tests to combine. | `()` |
| `short_circuit` | `bool` | Whether this test should employ short circuit optimization, i.e., abort all remaining tests once the outcome of a test is certainly true. | `True` |
| `ignore_certain` | `bool` | Whether this test should employ the ignore certain optimization, i.e., not send artifacts to test that are already certain. | `True` |

## Record

Bases: [`Test`](#clintest.test.Test)

A test that behaves identically to a given `test` but records every call to one of its `on_*`-methods.

This can be very helpful for debugging.

### \_\_init\_\_

    __init__(test: Test | None = None)

Initialize the recording test with the wrapped `test`.

Parameters:

| Name | Type | Description | Default |
|----|----|----|----|
| `test` | [`Test`](#clintest.test.Test)` | None` | The wrapped test whose behavior should be recorded. | `None` |

## Recording

A recording of the calls to the `on_*`-methods of a [`Test`](#clintest.test.Test).

This class is mainly used inside of [`Record`](#clintest.test.Record).

### \_\_init\_\_

    __init__(entries: Sequence[dict[str, Any]] | None = None)

Initialize the recording with `entries` or an empty sequence.

### amend

    amend(changes: dict[str, Any])

Update the last entry of this recording with `changes`.

Parameters:

| Name      | Type             | Description  | Default    |
|-----------|------------------|--------------|------------|
| `changes` | `dict[str, Any]` | The changes. | *required* |

### append

    append(entry: dict[str, Any])

Append `entry` at the end of this recording.

Parameters:

| Name    | Type             | Description | Default    |
|---------|------------------|-------------|------------|
| `entry` | `dict[str, Any]` | The entry.  | *required* |

### subsumes

    subsumes(other: Recording) -> bool

Determine whether this recording subsumes `other`.

Parameters:

| Name | Type | Description | Default |
|----|----|----|----|
| `other` | [`Recording`](#clintest.test.Recording) | The other recording. | *required* |

Returns:

| Type | Description |
|----|----|
| `bool` | Whether each entry contains all items in the corresponding entry of `other`. |

## Test

Bases: `ABC`

An abstract test consuming solver artifacts to compute an outcome.

Artifacts are provided by a [`Solver`](reference-clintest-solver-index.md#clintest.solver.Solver) to compute an [`Outcome`](reference-clintest-outcome-index.md#clintest.outcome.Outcome).

Tests accumulate state as solver callbacks are consumed; solving does not reset that state. Use a fresh test instance for each independent solve. Inspect the result with [`Test.outcome`](#clintest.test.Test.outcome), or check that it is certainly true with [`Test.assert_`](#clintest.test.Test.assert_).

### assert\_

    assert_() -> None

Assert the outcome of this test to be certainly true.

This checks the current outcome; it does not run a solver or finish an incomplete test.

Raises:

| Type             | Description                                     |
|------------------|-------------------------------------------------|
| `AssertionError` | If the test is either incomplete or has failed. |

### on_core

    on_core(core: Sequence[int]) -> None

Consume the unsat core `core` and possibly alter the current outcome of this test.

Parameters:

| Name   | Type            | Description     | Default    |
|--------|-----------------|-----------------|------------|
| `core` | `Sequence[int]` | The unsat core. | *required* |

### on_finish <span class="small">`abstractmethod`</span>

    on_finish(result: SolveResult) -> None

Consume the final solve result `result` and possibly alter the current outcome of this test.

This should be the last `on_*`-method ever called on a test. Afterwards the outcome must be certain.

Parameters:

| Name | Type | Description | Default |
|----|----|----|----|
| `result` | [`SolveResult`](reference-clintest-protocol-index.md#clintest.protocol.SolveResult) | The final solve status used to complete this test. | *required* |

### on_model

    on_model(_model: Model) -> bool

Consume `_model` and possibly alter the current outcome of this test.

Parameters:

| Name | Type | Description | Default |
|----|----|----|----|
| `_model` | [`Model`](reference-clintest-protocol-index.md#clintest.protocol.Model) | The model to consume when updating this test's outcome. | *required* |

Returns:

| Type   | Description                                            |
|--------|--------------------------------------------------------|
| `bool` | Whether further models are needed to decide this test. |

### on_statistics

    on_statistics(step: StatisticsMap, accumulated: StatisticsMap) -> None

Consume `step` and `accumulated` statistics and possibly alter the current outcome of this test.

Parameters:

| Name          | Type            | Description                 | Default    |
|---------------|-----------------|-----------------------------|------------|
| `step`        | `StatisticsMap` | The step statistics.        | *required* |
| `accumulated` | `StatisticsMap` | The accumulated statistics. | *required* |

### on_unsat

    on_unsat(lower_bound: Sequence[int]) -> None

Consume `lower_bound` during optimization and possibly alter the current outcome of this test.

Parameters:

| Name          | Type            | Description      | Default    |
|---------------|-----------------|------------------|------------|
| `lower_bound` | `Sequence[int]` | The lower bound. | *required* |

### outcome <span class="small">`abstractmethod`</span>

    outcome() -> Outcome

Return the current [`Outcome`](reference-clintest-outcome-index.md#clintest.outcome.Outcome) of this test.

Returns:

| Type | Description |
|----|----|
| [`Outcome`](reference-clintest-outcome-index.md#clintest.outcome.Outcome) | The current outcome of this test. |

## True\_

Bases: [`Test`](#clintest.test.Test)

The test which always succeeds.

### \_\_init\_\_

    __init__(lazy: bool = True) -> None

Initialize the test with the laziness setting `lazy`.

Parameters:

| Name | Type | Description | Default |
|----|----|----|----|
| `lazy` | `bool` | Whether this test should be lazy, i.e., not consume any models. | `True` |

