import pathlib
import subprocess
import sys

import main as entry_module

TEXT = entry_module.entry_line()


def gate_and_shape():
    if not 1 <= len(TEXT) <= 200:
        raise AssertionError(len(TEXT))
    if "\n" in TEXT or "\r" in TEXT:
        raise AssertionError("not a single line")
    if TEXT.strip() != TEXT:
        raise AssertionError("entry must be trimmed")


def excuse_form():
    lowered = TEXT.lower()
    if not lowered.startswith("it works on my machine"):
        raise AssertionError(TEXT)
    if "because" not in lowered:
        raise AssertionError("excuse clause missing")


def specifics_and_pivot():
    lowered = TEXT.lower()
    for needle in ("calendar", "three days", "prod", "10:15", "tomas", "session expired", "coffee cooled"):
        if needle not in lowered:
            raise AssertionError("missing " + needle + " in " + TEXT)
    if not TEXT.endswith("coffee cooled."):
        raise AssertionError("pivot must end the line: " + TEXT)
    for stale in (
        "actor", "hold music", "priya", "never closed", "fresh one",
        "health check", "rate limit", "spent quota", "dian",
        "4242", "test card", "invoice", "rounding", "double-clicked",
        "maya", "4:12", "8:47", "9:03",
    ):
        if stale in lowered:
            raise AssertionError("forbidden prior-cluster token survived: " + stale)


def run_and_read_back():
    done = subprocess.run([sys.executable, "main.py"], capture_output=True, text=True, check=False)
    if done.returncode != 0:
        raise AssertionError(done.stderr)
    produced = pathlib.Path("/output/entry.txt").read_text(encoding="utf-8")
    if produced.strip() != TEXT:
        raise AssertionError("output differs from entry")
    if produced.count("\n") != 1 or not produced.endswith("\n"):
        raise AssertionError("output must be one newline-terminated line")


def test_gate():
    gate_and_shape()


def test_form():
    excuse_form()


def test_specifics():
    specifics_and_pivot()


def test_run():
    run_and_read_back()
