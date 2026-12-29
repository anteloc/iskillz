# Model problems for clingo

ASP is declarative. Describe what a solution looks like and let gringo and
clasp search for it. Never encode a search algorithm. Every worked example is
in `references/docs/guide.md`: Towers of Hanoi (section 2), and n-coloring,
traveling salesperson and blocks world (sections 6.1–6.3).

## 1. Separate instance and encoding

- Put the problem data in an instance file of facts, for example `node/1`,
  `edge/2` and `cost/3`. Put the rules in a uniform encoding that works for
  every instance, and solve with `clingo encoding.lp instance.lp`.
- Choosing the instance predicates is already part of modeling. Keep the facts
  flat and easy to join on.
- Write facts compactly with intervals and pools: `disk(1..4).`,
  `peg(a;b;c).` and `edge(1,(2;3;4)).`.
- Arguments can be compound terms, such as `init(on(b1,table)).`. Variables
  can then range over them: `holds(F,0) :- init(F).`
- Parameterize sizes with `#const n = 3.` and override them with `-c n=4`.

## 2. Generate, define, test, display

| Part | Purpose | Typical form |
| --- | --- | --- |
| Generate | Candidate solutions | `{ color(X,C) : col(C) } = 1 :- node(X).` |
| Define | Auxiliary predicates derived from a candidate | `reached(Y) :- cycle(X,Y), reached(X).` |
| Test | Remove invalid candidates | `:- edge(X,Y), color(X,C), color(Y,C).` |
| Display | Show only characteristic atoms | `#show color/2.` |

- Generate with choice rules and bounds, such as `= 1`, `1 { ... } 3` or
  `{ ... }`. Prefer them over disjunction `a;b.`, which can raise complexity.
- Define derived properties with ordinary rules. A projection such as
  `move(D,T) :- move(D,_,T).` saves enumerating cases you don't care about.
- Test with integrity constraints `:- body.`, which reject candidates and
  derive nothing. Constraints that are redundant but explicit can still speed
  up solving. Towers of Hanoi adds "each disk is on exactly one peg at each
  time step" for this reason.
- Make constraints over amounts aggregate comparisons, as in
  `:- #sum { H,C : enroll(C), hours(C,H) } > 20.` Don't bind the aggregate's
  value to a variable and then compare it: when the elements aren't domain
  predicates, that unwraps every possible value (Remark 3.9 in 3.1.12).

## 3. Patterns from the worked examples

- **Assign exactly one value:** `{ color(X,1..n) } = 1 :- node(X).`
- **Different values for neighbors:**
  `:- edge(X,Y), color(X,C), color(Y,C).`
- **Exactly one successor and one predecessor:** two choice rules, one per
  node as source and one per node as target (traveling salesperson, 6.2.2).
- **Connectivity or reachability:** recursive rules from a start node plus
  `:- node(Y), not reached(Y).` Answer sets need acyclic derivations, so this
  rules out disconnected subcycles, which is awkward to express in SAT or CP.
- **Direct successor in an ordered set:**
  `next(X,Z) :- set(X), #false : X < Y, set(Y), Y < Z; set(Z), X < Z.`
  (Example 3.14).
- **Counting or summing with duplicates:** aggregates work on sets, so put
  identifying terms in the tuple, as in `#sum { C,X,Y : cycle(X,Y), cost(X,Y,C) }`.
  Otherwise equal weights count only once.

## 4. Optimize

- Add `#minimize { W@P,T : body }` or `#maximize`, or write weak constraints
  `:~ body. [W@P,T]`. Higher priorities `P` matter more, and the default is 0.
- Several statements at different priorities give lexicographic optimization.
  The hotel example in 3.1.13 puts noise at priority 3, cost per star at 2
  and stars at 1.
- clingo prints better answer sets one after another, and the last one is
  optimal. Use `--opt-mode=optN` to enumerate every optimal answer set. See
  `references/running-and-debugging.md`.

## 5. Plan over time steps

- **Fixed horizon:** generate one action per step,
  `{ move(D,P,T) : disk(D), peg(P) } = 1 :- moves(M), T = 1..M.`
- **Effects and inertia (the frame axiom):**
  `on(D,P,T) :- move(D,P,T).` and
  `on(D,P,T+1) :- on(D,P,T), not move(D,T+1), not moves(T).`
  The `not moves(T)` guard stops atoms from being derived past the horizon.
- **Goal:** `:- goal_on(D,P), not on(D,P,M), moves(M).`
- **Shortest plans with incremental mode:** start the file with
  `#include <incmode>.` and split it into `#program base.` (static facts and
  the initial state), `#program step(t).` (actions and effects at `t` from
  `t-1`) and `#program check(t).` (goal tests guarded by `query(t)`). clingo
  grounds and solves step after step until it finds an answer set. Every head
  atom in `step(t)` must contain `t` so that the steps stay disjoint (6.3.2).

## Checks before solving

- Every variable must appear in a positive body literal. See
  `references/language.md` for what binds a variable.
- Run `clingo --text` on a tiny instance to see the ground rules before you
  scale up.

## Source docs

- `references/docs/guide.md`
