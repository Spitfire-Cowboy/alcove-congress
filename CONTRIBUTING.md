# Contributing

Thanks for your interest in `alcove-congress`.

## Development setup

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -e '.[dev]'
pytest -q
```

If you want to exercise Alcove indexing locally, install the optional extra:

```bash
pip install -e '.[dev,index]'
```

## Contribution guidelines

- Keep the package standalone and domain-focused.
- Prefer small, well-tested changes.
- Preserve the ability to parse and export JSONL without requiring a local Alcove checkout.
- Add or update tests for behavior changes.
