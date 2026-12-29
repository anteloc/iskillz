# Module `clintest.outcome`

The outcome of a test.

Every test has an [`Outcome`](#clintest.outcome.Outcome), accessible via [`Test.outcome()`](reference-clintest-test-index.md#clintest.test.Test.outcome). It is one of the following:

- `F?` (possibly false),
- `T?` (possibly true),
- `F!` (certainly false), or
- `T!` (certainly true).

These four options are represented using two booleans within [`Outcome`](#clintest.outcome.Outcome):

- [`current_value`](#clintest.outcome.Outcome.current_value) stores the actual result of the test.
- [`is_certain`](#clintest.outcome.Outcome.is_certain) indicates whether the result is certain.

For an introduction, see [Tests and outcomes](guide-building_tests-index.md#tests-and-outcomes) in the guide.

## Outcome

The outcome of a test.

### \_\_init\_\_

    __init__(current_value: bool, is_certain: bool) -> None

Initialize the outcome with current value and certainty.

Parameters:

| Name            | Type   | Description                         | Default    |
|-----------------|--------|-------------------------------------|------------|
| `current_value` | `bool` | The actual result of the test.      | *required* |
| `is_certain`    | `bool` | Whether `current_value` is certain. | *required* |

### as_tuple

    as_tuple() -> tuple[bool, bool]

Return this outcome as a tuple `(self.current_value(), self.is_certain())`.

### current_value

    current_value() -> bool

Return the current value of this outcome.

### is_certain

    is_certain() -> bool

Return whether this outcome is certain.

### is_certainly_false

    is_certainly_false() -> bool

Return whether this outcome is certainly false, i.e., both certain and currently false.

### is_certainly_true

    is_certainly_true() -> bool

Return whether this outcome is certainly true, i.e., both certain and currently true.

