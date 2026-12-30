# Architecture

A small pipeline, standard library only:

```
cases.jsonl -> cases.load_cases -> report.evaluate -> Report -> text | JSON | JUnit XML
                                        |
                     guard: callable_guard (module:function) or SubprocessGuard (--guard-cmd)
```

| Module (`tool_call_eval/`) | Responsibility |
| --- | --- |
| `cases.py` | Strict JSONL parsing; stops at the first problem with `file:line`. |
| `guards.py` | Wraps a Python callable, or runs a command per case with an MCP `tools/call` request on stdin. |
| `report.py` | Runs the cases (optionally on threads), keeps case-file order, builds the reports. |
| `cli.py` | Arguments, thresholds, exit status. |
| `__init__.py` | Library API. |

## Trust boundaries

- Case files are untrusted input and are validated before use.
- A guard is code or a command that you choose; it runs with your permissions. `--guard-cmd` is split with `shlex` and run without a shell.
- A guard's stdout is included in report detail and never parsed.

Exit codes for `--guard-cmd`: `0` allow, `2` deny, anything else error; over `--timeout` is a timeout.
