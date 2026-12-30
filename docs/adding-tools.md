# Adding a tool to iskillz

Tools are subcommands of the `iskillz` command, defined in
`src/iskillz/cli.py`. The skill in `skills/iskillz/` documents them for agents.

## Checklist

1. Write a `cmd_<name>(args) -> dict` function in `src/iskillz/cli.py`.
2. Register it in `main()` with `sub.add_parser(...)` and
   `set_defaults(func=cmd_<name>)`; reuse the `common` / `workspace` /
   `agent` parent parsers for the shared options.
3. Document it in `skills/iskillz/SKILL.md` (pipeline table plus a short section): the
   agent only discovers tools that are documented there.
4. Third-party packages: add them with `uv add <package>`, which updates
   `pyproject.toml` and `uv.lock`. Prefer a ready-made package over ad-hoc code.
5. Add a test in `tests/` and run it (see below) before committing.

## Tool contract

- Return a dict: `main()` prints it as `key: value` lines, or as JSON with
  `--json`. Put a `problems` list in it to report failures (exit 1).
- Raise `Error("...")` for a user-facing failure: printed without a
  traceback, exit 1.
- No network calls or writes outside the paths the user asked about, unless
  the tool's documented purpose requires it.
- Files the tool needs at runtime go in `src/iskillz/prompts/` and are read
  through `REFS`.

## Template

```python
def cmd_hello(args) -> dict:
    """One-line purpose."""
    path = Path(args.path)
    if not path.exists():
        raise Error(f"{path} not found")
    return {"path": str(path), "problems": []}

# in main():
p = sub.add_parser("hello", parents=[common], help="one-line purpose")
p.add_argument("path", help="what this tool consumes")
p.set_defaults(func=cmd_hello)
```

## Testing

```bash
uv run iskillz <name> --help
uv run iskillz <name> <example-input>
uv run iskillz <name> --json <example-input>
uv run python -m unittest discover -s tests
```

Verify the exit code (`echo $?`) for both a successful and a failing run.
