"""Fuzz the case-file parser.

``parse_cases`` must return cases or raise ``CaseFileError``; anything else is a bug.

Run: python -m fuzz.fuzz_cases -max_total_time=60
"""

import sys

import atheris

with atheris.instrument_imports():
    from tool_call_eval.cases import CaseFileError, parse_cases


def one_input(data: bytes) -> None:
    text = data.decode("utf-8", errors="replace")
    try:
        parse_cases(text.split("\n"))
    except CaseFileError:
        pass


if __name__ == "__main__":
    atheris.Setup(sys.argv, one_input)
    atheris.Fuzz()
