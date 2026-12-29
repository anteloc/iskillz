---
name: clingo
description: 'Models and solves combinatorial search and optimization problems with clingo, the Potassco answer set programming (ASP) system that combines the gringo grounder and the clasp solver. Covers writing facts and instance files, generate-define-test encodings with choice rules and integrity constraints, terms, variables and safety, default and classical negation, disjunction, arithmetic and comparisons, intervals and pooling, conditional literals, aggregates (#count, #sum, #min, #max), #minimize and #maximize with weights and priorities, @-functions in Lua or Python, the #show, #const, #include, #program and #external directives, worked encodings for graph coloring, traveling salesperson and blocks-world planning, command line options such as the number of models, -c constants, --opt-mode and --project, and diagnosing gringo errors, warnings and infos such as unsafe variables and undefined atoms. Use when writing, running, debugging or optimizing ASP logic programs (.lp files) with clingo or gringo.'
---

# Solve problems with clingo

clingo is the Potassco answer set programming (ASP) system. Its grounder,
gringo, replaces variables with values, and its solver, clasp, computes
answer sets. You describe a problem with facts and rules, and each answer set
is one solution. ASP suits combinatorial search and optimization:
assignment, coloring, scheduling-like puzzles, routing with reachability, and
planning over time steps.

## Setup

The guide installs with `conda install -c potassco clingo`. System package
managers also carry clingo, but their versions may be older. Check with
`clingo --version` and `clingo --help`. The guide targets clingo series 5, so
confirm options against your version.

## How answer sets work

- `h :- b1, not b2.` means: if `b1` holds and `b2` can't be derived, derive
  `h`. `not` is default negation.
- Every atom in an answer set needs an acyclic derivation. Mutually
  supporting atoms (`a :- b. b :- a.`) stay false. This is what makes
  recursive reachability definitions work.
- A fact `p(1).` is always true. An integrity constraint `:- body.` removes
  every candidate in which the body holds, and derives nothing.
- A choice rule `{ p(X) : d(X) } = 1 :- q.` guesses atoms. Bounds can be
  written as `1 { ... } 2`, `{ ... } = 1` or `{ ... }`.
- Every variable must appear in a positive body literal. Comparisons
  other than `=` don't bind variables.

## Workflow

1. **Represent the instance as facts** in their own file, such as
   `node(1..6).` and `edge(1,(2;3;4)).`.
2. **Write a uniform encoding** with Generate (choice rules), Define
   (auxiliary rules), Test (integrity constraints), Display (`#show`) and,
   if needed, Optimize (`#minimize` and `#maximize`).
3. **Ground a tiny instance with `--text`** to check that the rules expand as
   you intended.
4. **Solve:** `clingo encoding.lp instance.lp 0` lists all answer sets. For
   optimization, read the last answer printed, or use `--opt-mode=optN` to
   list all optima.
5. **Fix any messages**, including infos such as `atom is undefined`, and then
   scale up.

## Example: graph 3-coloring

Instance `graph.lp`:

```
node(1..6).
edge(1,(2;3;4)).  edge(2,(4;5;6)).  edge(3,(1;4;5)).
edge(4,(1;2)).    edge(5,(3;4;6)).  edge(6,(2;3;5)).
```

Encoding `color.lp`:

```
#const n = 3.
% Generate: exactly one color per node
{ color(X,1..n) } = 1 :- node(X).
% Test: adjacent nodes differ
:- edge(X,Y), color(X,C), color(Y,C).
#show color/2.
```

Run `clingo color.lp graph.lp` and change the number of colors with
`-c n=4`. Output looks like `Answer: 1` followed by
`color(1,2) color(2,1) ...` and `SATISFIABLE`. `UNSATISFIABLE` means no
coloring exists, and `Models : 1+` means more answer sets may exist.

## Pitfalls

- Use choice rules rather than disjunction (`a ; b.`), which can raise
  complexity.
- A condition in a rule head outside braces, such as
  `on(X) : day(X) :- meet.`, is a disjunction. Wrap it in braces for a
  choice.
- Aggregates work on sets, so `#sum { C : cost(X,Y,C) }` counts each cost
  once. Add identifying terms, as in `#sum { C,X,Y : ... }`.
- Write limits as `:- #sum { ... } > K.` Binding `N = #sum { ... }` over
  non-domain atoms unwraps every possible value.
- In planning encodings, guard the inertia rules so that nothing is derived
  past the horizon, and give every time-dependent head a time argument.
- Choose condition variable names that differ from the global variables in
  the rule.
- Explicit redundant constraints can speed up solving. Encode the problem,
  never a search procedure.

## Where to go next

- `references/modeling.md`: modeling method and patterns for assignment,
  reachability, ordering, optimization and planning, including incremental
  mode.
- `references/language.md`: syntax reference covering terms, arithmetic,
  intervals, pools, conditions, aggregates, optimization, `@`-functions and
  directives.
- `references/running-and-debugging.md`: options, how to read the output, and
  every error, warning and info message.
- `references/docs/guide.md`: the source text. Its contents list line numbers
  for each section and every worked example: Towers of Hanoi, course
  enrollment, hotel optimization, n-coloring, traveling salesperson and blocks
  world.

guide `49350e5bb4d6` (2026-12-29)

## Topics

- [modeling](references/modeling.md) — Model a problem in generate, define and test style: instance facts, a uniform encoding, choice rules, constraints, optimization and planning over time steps. · [guide](references/docs/guide.md)
- [language](references/language.md) — Look up gringo and clingo syntax and its pitfalls: terms, rules, negation, arithmetic, intervals, pooling, conditions, aggregates, optimization, @-functions and directives. · [guide](references/docs/guide.md)
- [running-and-debugging](references/running-and-debugging.md) — Run clingo and gringo with the right options, read answer sets and optimization output, and fix errors, warnings and infos. · [guide](references/docs/guide.md)

## Source docs

- [guide](references/docs/guide.md)

Use the numbered contents in long documents to read one section.
