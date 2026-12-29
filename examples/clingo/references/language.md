# gringo and clingo language reference

Section numbers refer to `references/docs/guide.md`.

## Terms (3.1.1)

- Constants start lowercase, such as `peter`, and variables start uppercase,
  such as `X`. A leading `_` is allowed. A bare `_` is an anonymous variable.
- Other terms: integers, `"strings"`, functions such as `time(12)` and
  tuples such as `(a,b)`. A one-element tuple needs a trailing comma: `(42,)`.
- `#sup` and `#inf` are the greatest and smallest terms.
- Term order: integers < constants < functions (3.1.8).

## Rules (3.1.2–3.1.6)

| Construct | Syntax |
| --- | --- |
| Fact | `p(a).` |
| Rule | `h :- b1, not b2.` |
| Integrity constraint | `:- b1, b2.` |
| Classical negation | `-fly(X)` (implies `:- fly(X), -fly(X).`) |
| Disjunction | `a ; b :- body.` (prefer choice rules) |
| Boolean constants | `#true`, `#false` |

**Safety.** Every variable must occur in a positive body literal. These do
**not** bind a variable:

- Comparisons `!=`, `<`, `<=`, `>` and `>=`.
- Interval bounds, such as `S` in `1..S`.
- Arguments of `@` functions.
- Non-simple arithmetic, such as `X+X` or `X*X`. Simple arithmetic does bind:
  `p(2*(X+1))` binds `X`.
- Variables inside conditions, as seen from outside the condition.

`X = term` binds `X` only when it can be solved in one direction, so
`X = Y, Y = X` fails.

## Arithmetic and comparison (3.1.7–3.1.8)

- Arithmetic is evaluated during grounding: `+`, `-`, `*`, `/` (integer
  division), `\` (modulo), `**`, `|X|`, `&`, `?` (bitwise or), `^` and `~`.
- Comparisons are `=`, `!=`, `<`, `<=`, `>` and `>=`, also evaluated during
  grounding. `=` works as an abbreviation or unification, for example
  `XX = X*X` or `f(a,X,X+1) = F`.

## Intervals and pools (3.1.9–3.1.10)

- `1..n` and `(a;b;c)` expand conjunctively in heads, so `grid(1..3,1..3).`
  gives 9 facts. In bodies they expand disjunctively: `X = 1..S`.

## Conditional literals (3.1.11)

- `L : C1, C2` means "for each instance satisfying the condition". In a body
  it is a conjunction, as in `meet :- available(X) : person(X).` In a head
  outside an aggregate it is a **disjunction**, so wrap it in braces to get a
  choice instead.
- End a condition with `;` when more body literals follow:
  `next(X,Z) :- set(X), #false : X < Y, set(Y), Y < Z; set(Z), X < Z.`
- A condition variable with a global variable's name gets bound to it. Use
  domain predicates or built-ins in conditions.

## Aggregates (3.1.12)

- Body form: `low <= #count { T : L1, L2; ... } <= high`. Either guard can be
  left out, and a guard without an operator means `<=`. The aggregates are
  `#count`, `#sum`, `#sum+`, `#min` and `#max`. The weight is the first term
  of each tuple.
- Elements form a **set**, so identical tuples count once. Add identifying
  terms to keep duplicates: `#sum { C,X,Y : cycle(X,Y), cost(X,Y,C) }`.
- `{ a; b }` in a head is a choice rule, with optional bounds as in
  `1 { ... } 2` or `{ ... } = 1`. In a body it is a `#count` shortcut.
- `N = #count { ... }` binds `N`. Only do this over domain predicates;
  otherwise every possible value gets unwrapped. Prefer
  `:- #sum { ... } > 3.` to binding the sum and comparing it afterwards.
- An empty `#min` is `#sup`, and an empty `#max` is `#inf`.

## Optimization (3.1.13)

- Weak constraint: `:~ body. [W@P, T1, ...]`.
- `#minimize { W@P,T : body; ... }.` `#maximize` negates the weights.
- `@P` is optional and defaults to 0. Higher priorities are compared first.
  Each `W,T` tuple counts once per priority level.

## External functions (3.1.14)

- Define the function between `#script (python)` and `#end.`, then call it as
  `gcd(X,Y,@gcd(X,Y)) :- p(X,Y).` (Example 3.17).
- `Symbol` objects expose `.number`, `.string`, `.name` and `.arguments`.
  Build new terms with `Number`, `String` and `Function`. A function can
  yield several values. `#script (lua)` works the same way.
- Functions must be deterministic. If one fails, that rule instance is
  dropped with a message.
- Python scripting needs a Python-enabled build. The guide suggests conda.

## Directives (3.1.15)

- **Comments:** `% line` and `%* block *%`.
- **`#show p/n.`** hides every atom except those listed.
  **`#show T : body.`** shows terms. **`#show.`** hides all atoms.
- **`#const n = 3.`** sets a default that `-c n=5` overrides. The value can't
  contain variables, pools or intervals.
- **`#include "file.lp".`** looks up the file relative to the working
  directory, then relative to the including file. `#include <incmode>.`
  enables incremental mode (6.3).
- **`#program name(params).`** starts a program part. Rules outside any part
  go to `base`, which is the only part grounded by default.
- **`#external a : cond.`** keeps atoms open for scripting.

## Source docs

- `references/docs/guide.md`
