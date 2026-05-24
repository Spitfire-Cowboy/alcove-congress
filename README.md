# alcove-congress

Standalone public GovInfo Congress loaders for Alcove.

This package keeps Congress-specific source parsing outside `alcove-search` core. It reads local BILLSUM/BILLSTATUS files, optional caller-provided public URLs, or GovInfo BILLSTATUS sitemap inputs, normalizes them into Alcove retrieval records, and can optionally index those records through an installed Alcove backend.

## Install

Parser-only install:

```bash
pip install -e .
```

With Alcove indexing support:

```bash
pip install -e '.[index]'
```

For local test/dev work:

```bash
pip install -e '.[dev]'
pytest
```

## Usage

Write normalized JSONL without Alcove installed:

```bash
alcove-congress billsum data/raw/BILLSUM-118hr42.xml --jsonl-out data/processed/congress_summaries.jsonl
```

Index into an Alcove backend:

```bash
alcove-congress billstatus data/raw/BILLSTATUS-118hr42.xml --collection congress_billstatus
alcove-congress billstatus --congress 118 --bill-type hr --limit 25
```

If the optional indexing extra is not installed, indexing commands fail with a clear error while JSONL export and record parsing continue to work.
