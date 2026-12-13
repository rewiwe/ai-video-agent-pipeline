# AGENTS.md

Instructions for AI coding agents working in this repository.

## Project

AI Video Agent Pipeline: documents and small tools for planning, generating, stitching, and QA-checking short AI videos, plus the coding-agent workflow used to build them.

## Layout

- `docs/` — workflow documents (prompt template, consistency lock, stitch/QA, coding-agent workflow, references)
- `tools/` — dependency-free Python CLIs
- `tests/` — `unittest` tests for `tools/`
- `examples/` — example inputs

## Commands

- Run tests: `python3 -m unittest discover -s tests -v`
- Try the CLI: `python3 tools/shotlist.py examples/shots.json`

## Rules

- Python standard library only; no new dependencies without asking.
- Keep docs truthful: describe the real process, attribute adapted ideas, never claim a tool integration that has not been run.
- Small, reviewable changes; one concern per commit.
- Never commit secrets, tokens, subscription links, or personal data.
- Run the tests before calling any change done, and report what was actually verified.
