# alcove-congress

Standalone public GovInfo Congress loaders for Alcove.

This package keeps Congress-specific source parsing outside `alcove-search` core. It reads local BILLSUM/BILLSTATUS files, optional caller-provided public URLs, or GovInfo BILLSTATUS sitemap inputs, normalizes them into Alcove retrieval records, and can index those records through an installed Alcove backend.

## Install

```bash
pip install -e .
```

## Usage

```bash
alcove-congress billsum data/raw/BILLSUM-118hr42.xml --jsonl-out data/processed/congress_summaries.jsonl
alcove-congress billstatus data/raw/BILLSTATUS-118hr42.xml --collection congress_billstatus
alcove-congress billstatus --congress 118 --bill-type hr --limit 25
```

The package depends on `alcove-search` for indexing and keeps `defusedxml` scoped to this domain loader instead of adding it to core dependencies.
