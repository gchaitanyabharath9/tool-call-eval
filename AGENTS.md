# AGENTS.md

`tool-call-eval` runs JSONL test cases through an agent tool-call guard. Python 3.10+, no runtime dependencies.

## Build, test, lint

```
python -m pip install --require-hashes -r .github/requirements/test.txt
python -m pip install --require-hashes -r .github/requirements/lint.txt
ruff check .
python -I -m pytest -q
python -m pip install --no-deps -e .
python -m tool_call_eval --version
```

CI (`.github/workflows/ci.yml`) runs lint, tests on Linux, Windows and macOS, and coverage; `codeql.yml` and `scorecard.yml` run as well.

## Scan

Tools recorded in [SECURITY.md](SECURITY.md): Gitleaks and TruffleHog (secrets, full history), Trivy and OSV-Scanner (dependencies and configuration) and Semgrep `p/default` (static analysis), plus Bandit (Python).
A scan finds known patterns; it does not show that the code has no flaws.

## Layout

- `tool_call_eval/`: `cases.py` (case file loading), `guards.py` (callable and subprocess guards), `report.py` (evaluation, text/JSON/JUnit), `cli.py`.
- `tests/`: pytest. `test_real_mcp_guard.py` is skipped unless `mcp-guard-cli` is on PATH.
- `examples/`: sample cases, a deliberately naive toy guard and a policy file.
- `.github/requirements/`: hash-pinned requirement files used by the workflows.

## Rules for AI agents

- Work on a branch. Do not push, merge, tag, release or publish without the maintainer's approval.
- Add a test for every behaviour change. Do not remove or weaken tests to get a pass.
- Report a check you did not run as "not run". Do not claim the code is secure or free of alerts.
- Say "mapped to" a standard, never "compliant with".
- No secrets, real personal data, or employer or client names in code, tests or docs; use made-up data.
- No network access in tests; no new runtime dependencies without discussion.
- Errors and timeouts must never count as allow.
- README claims need a test or real command output behind them.
