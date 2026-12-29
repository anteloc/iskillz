# Module `clintest.solver`

Solvers that run tests.

- [`Clingo`](#clintest.solver.Clingo): runs clingo on a program
- [`Iterate`](#clintest.solver.Iterate): iterates over given models instead of running clingo

To write your own solver, extend [`Solver`](#clintest.solver.Solver). For an introduction, see [Solvers](guide-building_tests-index.md#solvers) in the guide.

## Clingo

Bases: [`Solver`](#clintest.solver.Solver)

A solver using clingo's control object.

See `clingo.control.Control`.

Each solve creates a new control object, adds `program`, loads `files`, and grounds the `base` part. If the test's outcome is already certain, the solve call and its callbacks are skipped. Otherwise, clingo's defaults apply unless overridden by `arguments`; pass `["0"]` to request all models.

### \_\_init\_\_

    __init__(arguments: Sequence[str] | None = None, program: str | None = None, files: Sequence[str] | None = None) -> None

Initialize the solver with `arguments`, `program`, and `files`.

Parameters:

| Name | Type | Description | Default |
|----|----|----|----|
| `arguments` | `Sequence[str] | None` | The command-line options passed to clingo. `None` supplies no options, leaving clingo's defaults. | `None` |
| `program` | `str | None` | The program source to solve. `None` supplies an empty program. | `None` |
| `files` | `Sequence[str] | None` | The paths from which to load additional program source. `None` loads no files. | `None` |

## Iterate

Bases: [`Solver`](#clintest.solver.Solver)

A solver iterating over an [`Iterable`](https://docs.python.org/3/library/typing.html#typing.Iterable) of models.

Models implement the [`Model`](reference-clintest-protocol-index.md#clintest.protocol.Model) protocol.

The iterable is stored without copying it. A one-shot iterator remains consumed across solve calls; use a re-iterable collection, such as a list, to replay the models for fresh tests. Iteration stops when [`Test.on_model`](reference-clintest-test-index.md#clintest.test.Test.on_model) returns `False` or the iterable is exhausted. In either case, [`Test.on_finish`](reference-clintest-test-index.md#clintest.test.Test.on_finish) receives the final solve result.

### \_\_init\_\_

    __init__(models: Iterable[Model]) -> None

Initialize the solver with `models` to iterate over.

## Solver

Bases: `ABC`

An initialized solver that may solve any test.

### solve <span class="small">`abstractmethod`</span>

    solve(test: Test) -> None

Use this solver to solve a given `test`.

`test` is updated in place, not reset. Use a fresh test for each independent solve, then inspect [`Test.outcome`](reference-clintest-test-index.md#clintest.test.Test.outcome) or call [`Test.assert_`](reference-clintest-test-index.md#clintest.test.Test.assert_).

Parameters:

| Name | Type | Description | Default |
|----|----|----|----|
| `test` | [`Test`](reference-clintest-test-index.md#clintest.test.Test) | The test to evaluate using this solver. | *required* |

