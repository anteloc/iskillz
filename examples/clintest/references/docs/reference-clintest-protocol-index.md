<!-- Generated contents. Numbers are lines in this file. -->
- 39: Model
  - 49: cost <span class="small">`abstractmethod`</span> <span class="small">`property`</span>
  - 55: number <span class="small">`abstractmethod`</span> <span class="small">`property`</span>
  - 61: optimality_proven <span class="small">`abstractmethod`</span> <span class="small">`property`</span>
  - 67: priority <span class="small">`abstractmethod`</span> <span class="small">`property`</span>
  - 73: type <span class="small">`abstractmethod`</span> <span class="small">`property`</span>
  - 79: contains <span class="small">`abstractmethod`</span>
  - 97: symbols <span class="small">`abstractmethod`</span>
- 119: PersistedModel
  - 129: \_\_init\_\_
  - 146: from_str <span class="small">`classmethod`</span>
  - 166: modify
  - 184: of <span class="small">`classmethod`</span>
  - 202: symbols
- 230: PersistedSolveResult
  - 238: \_\_init\_\_
  - 253: modify
  - 271: of <span class="small">`classmethod`</span>
- 291: SolveResult
  - 301: exhausted <span class="small">`abstractmethod`</span> <span class="small">`property`</span>
  - 307: interrupted <span class="small">`abstractmethod`</span> <span class="small">`property`</span>
  - 313: satisfiable <span class="small">`abstractmethod`</span> <span class="small">`property`</span>
  - 321: unknown <span class="small">`property`</span>
  - 329: unsatisfiable <span class="small">`abstractmethod`</span> <span class="small">`property`</span>
<!-- Source starts below. -->

# Module `clintest.protocol`

Protocols for clingo's classes.

Many classes in clingo are neither designed to be created manually nor to be persisted. The most notable example is `clingo.solving.Model`, which is only valid during the solve call that produced it. Since a more hands-on approach is often desired for testing, this module provides placeholders (aka [protocols](https://typing.python.org/en/latest/spec/protocol.html)) for these classes.

- Models: [`Model`](#clintest.protocol.Model), implemented by [`PersistedModel`](#clintest.protocol.PersistedModel)
- Solve results: [`SolveResult`](#clintest.protocol.SolveResult), implemented by [`PersistedSolveResult`](#clintest.protocol.PersistedSolveResult)

The persisted classes can be created by hand, for example to run tests on given models with [`Iterate`](reference-clintest-solver-index.md#clintest.solver.Iterate).

## Model

Bases: `Protocol`

A protocol for clingo's model class.

See `clingo.solving.Model`.

This protocol allows tests to operate on models without being tied to the clingo implementation of a model. As a side effect, it enables users to persist models beyond the lifetime of the solve call that produced them using [`PersistedModel`](#clintest.protocol.PersistedModel).

### cost <span class="small">`abstractmethod`</span> <span class="small">`property`</span>

    cost: list[int]

Return the list of integer values of the cost vector.

### number <span class="small">`abstractmethod`</span> <span class="small">`property`</span>

    number: int

Return the running number of the model.

### optimality_proven <span class="small">`abstractmethod`</span> <span class="small">`property`</span>

    optimality_proven: bool

Return whether the optimality of the model has been proven.

### priority <span class="small">`abstractmethod`</span> <span class="small">`property`</span>

    priority: list[int]

Return the priority vector of the model.

### type <span class="small">`abstractmethod`</span> <span class="small">`property`</span>

    type: ModelType

Return the type of the model.

### contains <span class="small">`abstractmethod`</span>

    contains(atom: Symbol) -> bool

Return whether `atom` is contained in the model.

Parameters:

| Name   | Type     | Description                                    | Default    |
|--------|----------|------------------------------------------------|------------|
| `atom` | `Symbol` | The atom to check for membership in the model. | *required* |

Returns:

| Type   | Description                               |
|--------|-------------------------------------------|
| `bool` | Whether `atom` is contained in the model. |

### symbols <span class="small">`abstractmethod`</span>

    symbols(atoms: bool = False, terms: bool = False, shown: bool = False, theory: bool = False, complement: bool = False) -> Sequence[clingo.Symbol]

Return the symbols in the model filtered by the given flags.

Parameters:

| Name | Type | Description | Default |
|----|----|----|----|
| `atoms` | `bool` | Whether to include atoms. | `False` |
| `terms` | `bool` | Whether to include terms. | `False` |
| `shown` | `bool` | Whether to include shown atoms. | `False` |
| `theory` | `bool` | Whether to include theory atoms. | `False` |
| `complement` | `bool` | Whether to return the complement of the selected symbols. | `False` |

Returns:

| Type               | Description                              |
|--------------------|------------------------------------------|
| `Sequence[Symbol]` | The symbols selected by the given flags. |

## PersistedModel

Bases: [`Model`](#clintest.protocol.Model)

A model that persists beyond the lifetime of the solve call that produced it.

Instances can be created directly or from any [`Model`](#clintest.protocol.Model) using [`PersistedModel.of`](#clintest.protocol.PersistedModel.of).

Unlike clingo models, [`PersistedModel.symbols`](#clintest.protocol.PersistedModel.symbols) does not support `complement=True`.

### \_\_init\_\_

    __init__(cost: list[int] | None = None, number: int = 0, optimality_proven: bool = False, priority: list[int] | None = None, type: ModelType = clingo.ModelType.StableModel, symbols: dict[str, Sequence[Symbol]] | None = None) -> None

Initialize the persisted model with its properties and symbols.

Parameters:

| Name | Type | Description | Default |
|----|----|----|----|
| `cost` | `list[int] | None` | The optimization cost vector. | `None` |
| `number` | `int` | The running number of the model. | `0` |
| `optimality_proven` | `bool` | Whether the optimality of the model has been proven. | `False` |
| `priority` | `list[int] | None` | The priority vector of the model. | `None` |
| `type` | `ModelType` | The type of the model. | `StableModel` |
| `symbols` | `dict[str, Sequence[Symbol]] | None` | The symbols grouped under the keys `"atoms"`, `"terms"`, `"shown"`, and `"theory"`. | `None` |

### from_str <span class="small">`classmethod`</span>

    from_str(repr: str) -> Self

Create a `PersistedModel` from the string representation `repr`.

Note that a conversion from a persisted model to its string representation is a lossy operation. Hence, this method does not guarantee that the resulting model is equal to the original one. Instead, it uses sensible defaults to fill the gaps.

Parameters:

| Name   | Type  | Description                             | Default    |
|--------|-------|-----------------------------------------|------------|
| `repr` | `str` | The string representation of the model. | *required* |

Returns:

| Type | Description |
|----|----|
| `Self` | A model containing the represented symbols, with defaults for the remaining properties. |

### modify

    modify(**kwargs: Any) -> Self

Create a new `PersistedModel` with modified attributes.

Parameters:

| Name | Type | Description | Default |
|----|----|----|----|
| `**kwargs` | `Any` | The attributes to modify. Valid keys are `"cost"`, `"number"`, `"optimality_proven"`, `"priority"`, `"type"`, and `"symbols"`. | `{}` |

Returns:

| Type | Description |
|----|----|
| `Self` | A new model with the requested changes and all other attributes preserved. |

### of <span class="small">`classmethod`</span>

    of(model: Model) -> Self

Create a `PersistedModel` from `model`.

Parameters:

| Name | Type | Description | Default |
|----|----|----|----|
| `model` | [`Model`](#clintest.protocol.Model) | The model whose data should be persisted. | *required* |

Returns:

| Type   | Description                         |
|--------|-------------------------------------|
| `Self` | A persisted copy of `model`'s data. |

### symbols

    symbols(atoms: bool = False, terms: bool = False, shown: bool = False, theory: bool = False, complement: bool = False) -> Sequence[clingo.Symbol]

Return the persisted symbols selected by the given flags.

Parameters:

| Name | Type | Description | Default |
|----|----|----|----|
| `atoms` | `bool` | Whether to include atoms. | `False` |
| `terms` | `bool` | Whether to include terms. | `False` |
| `shown` | `bool` | Whether to include shown atoms. | `False` |
| `theory` | `bool` | Whether to include theory atoms. | `False` |
| `complement` | `bool` | Must be `False`; complements are not supported for persisted models. | `False` |

Returns:

| Type               | Description                              |
|--------------------|------------------------------------------|
| `Sequence[Symbol]` | The symbols selected by the given flags. |

Raises:

| Type                  | Description                |
|-----------------------|----------------------------|
| `NotImplementedError` | If `complement` is `True`. |

## PersistedSolveResult

Bases: [`SolveResult`](#clintest.protocol.SolveResult)

A solve result that persists beyond the lifetime of the solve call that produced it.

Instances can be created directly or from any [`SolveResult`](#clintest.protocol.SolveResult) using [`PersistedSolveResult.of`](#clintest.protocol.PersistedSolveResult.of).

### \_\_init\_\_

    __init__(exhausted: bool = False, interrupted: bool = False, satisfiable: bool | None = None, unsatisfiable: bool | None = None) -> None

Initialize the `PersistedSolveResult` with its search status.

Parameters:

| Name | Type | Description | Default |
|----|----|----|----|
| `exhausted` | `bool` | Whether the search space was exhausted. | `False` |
| `interrupted` | `bool` | Whether the search space was interrupted. | `False` |
| `satisfiable` | `bool | None` | Whether the problem is satisfiable, unsatisfiable, or unknown. | `None` |
| `unsatisfiable` | `bool | None` | Whether the problem is unsatisfiable, satisfiable, or unknown. | `None` |

### modify

    modify(**kwargs: Any) -> Self

Create a new `PersistedSolveResult` with modified attributes.

Parameters:

| Name | Type | Description | Default |
|----|----|----|----|
| `**kwargs` | `Any` | The attributes to modify. Valid keys are `"exhausted"`, `"interrupted"`, `"satisfiable"`, and `"unsatisfiable"`. | `{}` |

Returns:

| Type | Description |
|----|----|
| `Self` | A new solve result with the requested changes and all other attributes preserved. |

### of <span class="small">`classmethod`</span>

    of(result: SolveResult) -> Self

Persist the data of `result`.

The result is a `PersistedSolveResult`.

Parameters:

| Name | Type | Description | Default |
|----|----|----|----|
| `result` | [`SolveResult`](#clintest.protocol.SolveResult) | The solve result whose data should be persisted. | *required* |

Returns:

| Type   | Description                          |
|--------|--------------------------------------|
| `Self` | A persisted copy of `result`'s data. |

## SolveResult

Bases: `Protocol`

A protocol for clingo's solve result class.

See `clingo.solving.SolveResult`.

This protocol allows tests to operate on the result of a solve call without being tied to its clingo implementation.

### exhausted <span class="small">`abstractmethod`</span> <span class="small">`property`</span>

    exhausted: bool

Return whether the search space was exhausted.

### interrupted <span class="small">`abstractmethod`</span> <span class="small">`property`</span>

    interrupted: bool

Return whether solving was interrupted.

### satisfiable <span class="small">`abstractmethod`</span> <span class="small">`property`</span>

    satisfiable: bool | None

Return the satisfiability status of the problem.

The value is `True` if satisfiable, `False` if unsatisfiable, and `None` if satisfiability is unknown.

### unknown <span class="small">`property`</span>

    unknown: bool

Return whether satisfiability is unknown.

This is equivalent to `self.satisfiable is None`.

### unsatisfiable <span class="small">`abstractmethod`</span> <span class="small">`property`</span>

    unsatisfiable: bool | None

Return the unsatisfiability status of the problem.

The value is `True` if unsatisfiable, `False` if satisfiable, and `None` if satisfiability is unknown.
