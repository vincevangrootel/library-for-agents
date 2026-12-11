# Verify

How to prove a change in this repo. Read by agents before they say "done", and by `/setup-repo` for its dry run.

## Checks

Run these, in this order. They are the commands CI runs (`.github/workflows/ci.yml`).

```sh
pip install -r requirements.txt ruff==0.17.6
ruff format --check .
ruff check .
python -m compileall -q library.py ingest tools scripts template/tools example tests
python tests/test_safety.py
git ls-files | grep -E '\.(epub|npz|jsonl|pdf|mobi|azw3?)$' | grep -v '^example/'   # no books or generated data: must print nothing
```

CI also runs a gitleaks secret scan; there is no local command for it.

## Site

No website.
