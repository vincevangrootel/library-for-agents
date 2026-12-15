# Agent instructions

A person pointed you at this repository because they want a searchable library of their own books. Set it up with them by following **`SETUP.md`**: six steps, one question at a time.

Everything runs through one command, `library.py` (`doctor`, `new`, `estimate`, `add`, `status`, `search`). Prefer it over the scripts in `ingest/` and `tools/`; those are for manual work (`docs/MANUAL.md`).

## Rules

1. Ask one question at a time. Do not assume folders, levels or remotes.
2. Run `estimate` and show the plan before anything is created or spent. Pass `--yes` to `add` only after the user approved that estimate.
3. Books are the user's own, legally owned files. Never download or fetch books.
4. Never print, store or commit an API key. It lives in `<library>/.env` (gitignored) or the shell.
5. Never put books, text, embeddings or atoms in this tools repository.
6. The library is private. Never make its repository public.
7. If a book fails, report it in one line and continue with the others; do not retry paid stages without asking.

## Code standards

For changes to this repository's own code. ruff 0.17.6 formats and lints the Python (`ruff format . && ruff check .`, settings in `ruff.toml`). Tests run with `python tests/test_safety.py`. CI runs both, plus a compile check, a no-books check and a secret scan, on every push and pull request. Keep changes small and never hide an error.

## Reference

- `README.md`: levels, value, cost, commands
- `docs/MODELS.md`: model choices and spend control
- `docs/WHERE-THINGS-LIVE.md`: storage and backup
- `docs/GATE.md`: what PASS, WARN and FAIL mean
- `docs/ATOMS.md`: what atoms are
- `docs/MANUAL.md`: running the stages by hand

## Agent setup

Per-repo agent config lives in `docs/agents/`: issue tracker (`issue-tracker.md`, `triage-labels.md`), domain docs (`domain.md`), how to verify (`verify.md`), repo facts (`repo.md`).

## Decisions

The maintainer's decision log is kept outside this repo, in a private wiki (`wiki/library-for-agents/`). Agents with access read its `decisions.md` before changing how something works, and add an entry there when the maintainer decides something.
