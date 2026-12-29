# Run clingo and fix problems

The guide was written for clingo series 5. Where its option spellings differ
from clingo 5.8.3, the table gives both and marks the one checked against 5.8.3.
Run `clingo --help=3` to see every option. Sections 7 and 8 of
`references/docs/guide.md` have the full descriptions.

## Invoke

```
clingo [options] files [number]
gringo [options] files | clasp [options] [number]
```

- The number is the maximum number of answer sets, and `0` means all. The
  default is one. `--models=n` (`-n n`) does the same.
- Options, files and the number can come in any order. With no files, clingo
  reads standard input.

## Read the output

- Each `Answer: k` line is followed by the shown atoms of one answer set. The
  order of atoms and of answer sets carries no meaning.
- The status line is `SATISFIABLE`, `UNSATISFIABLE`, or `UNKNOWN` if the run
  was aborted.
- `Models : 1+` means the search stopped early, so there may be more. Request
  `0` models to enumerate all of them.
- With optimization, each answer set has an `Optimization:` line with one
  value per priority level. Answers improve one after another, and the last
  one printed is optimal. A `#maximize` statement is turned into a minimize
  statement, so its reported value may not equal the objective you wrote.

## Options worth knowing

| Goal | Option |
| --- | --- |
| Set a `#const` | `-c n=5` or `--const n=5` |
| Inspect the ground program | `--text` (no solving) |
| Inspect grounding in incremental mode | `--output-debug=text` in 5.8.3; the guide's `--lparse-debug=plain` |
| All optimal answer sets | `--opt-mode=optN`; add `--quiet=1` to print only optimal ones |
| One optimal answer set | default (prints improving answers, the last is optimal) or `--opt-mode=opt` |
| Enumerate answer sets within a cost bound | `--opt-mode=enum,n` in 5.8.3; the guide's `--opt-bound=n` |
| Ignore optimization | `--opt-mode=ignore` |
| Unique solutions over shown atoms | `--project` |
| Atoms true in some or in all answer sets | `--enum-mode=brave` or `--enum-mode=cautious` |
| Machine-readable output | `--outf=2` (JSON) |
| Less output | `--quiet[=models,costs,calls]`: 0 all, 1 last, 2 none |
| Statistics | `--stats` or `--stats=2` |
| Limits | `--time-limit=t` and `--solve-limit=n[,m]` |
| Parallel solving | `--parallel-mode=n,compete` or `--parallel-mode=n,split` |
| Disable a warning | `-W no-atom-undefined`, for example |
| Behave like gringo or clasp | `--mode=gringo` or `--mode=clasp` in 5.8.3 (the guide says `lparse`) |

The guide lists `-t` both for gringo's `--text` and for clasp's
`--parallel-mode`. In clingo 5.8.3, `-t` means `--parallel-mode`, so always
write `--text` in full.

## Errors (8.1)

Messages have the form `File:Line:Column-Column: error: Message`, sometimes
followed by `note:` lines that point to related locations. At most 20 errors
are printed, followed by `Error: grounding stopped because of errors`.

- **`syntax error, unexpected Token`:** look for a missing period or an
  unbalanced parenthesis at that spot. The parser skips to the next period.
- **`unsafe variables in`:** each `note` names a variable that no positive
  body literal binds. Bind it with a domain atom. Inside aggregate elements or
  conditions, bind it within the condition. Comparisons other than `=`,
  interval bounds, `@`-function arguments and non-simple arithmetic don't
  bind variables.
- **`cyclic constant definition` and `redefinition of constant`:** fix the
  `#const` statements named in the notes.
- **`failed to execute script`:** an error in an embedded Lua or Python
  script. A trace follows.
- **Command line:** `unknown option`, `ambiguous option` (the candidates are
  listed) and `invalid value for`. Abbreviated long options are expanded when
  the expansion is unique.

## Warnings and infos (8.2–8.3)

- **`already included file`:** only the first inclusion of a file counts.
- **`term undefined`:** arithmetic was applied to a symbol, or failed, for
  example division by zero. That rule instance is dropped. Add guards such as
  `Y != 0` rather than disabling the message.
- **`atom is undefined`:** a body atom that no rule head defines. This is
  usually a misspelled predicate or a wrong number of arguments.
- **`global variable in tuple of aggregate element`:** usually a name clash
  between a global variable and a local variable inside the aggregate.

## Debugging approach

1. Run on the smallest instance that shows the problem, using `--text` to
   check that grounding produced the rules you meant.
2. Read every `info` as a possible bug. Undefined atoms and dropped instances
   often explain answer sets that are missing or wrong.
3. Temporarily remove the `#show` statements, or add more, to see the
   auxiliary atoms of an answer set.

## Source docs

- `references/docs/guide.md`
