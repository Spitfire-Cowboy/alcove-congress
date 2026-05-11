"""Command-line entry point for alcove-congress."""

from __future__ import annotations

import argparse

from .billsum import CONGRESS_SUMMARIES_COLLECTION, ingest_billsum
from .billstatus import CONGRESS_BILLSTATUS_COLLECTION, ingest_billstatus


def cmd_billsum(args: argparse.Namespace) -> None:
    count = ingest_billsum(
        source=args.source,
        source_url=args.source_url,
        collection_name=args.collection,
        jsonl_out=args.jsonl_out,
    )
    print(f"indexed {count} Congress summary records into {args.collection}")


def cmd_billstatus(args: argparse.Namespace) -> None:
    count = ingest_billstatus(
        source=args.source,
        source_url=args.source_url,
        congress=args.congress,
        bill_type=args.bill_type,
        collection_name=args.collection,
        jsonl_out=args.jsonl_out,
        limit=args.limit,
    )
    print(f"indexed {count} Congress bill status records into {args.collection}")


def main() -> None:
    parser = argparse.ArgumentParser(
        prog="alcove-congress",
        description="Load public GovInfo Congress data into Alcove indexes.",
    )
    sub = parser.add_subparsers(dest="command", required=True)

    billsum = sub.add_parser("billsum", help="Ingest GovInfo BILLSUM XML, ZIP, directory, JSONL, or source URL")
    billsum.add_argument("source", nargs="?", default=None, help="Local BILLSUM path")
    billsum.add_argument("--source-url", default=None, help="Caller-provided public BILLSUM URL")
    billsum.add_argument("--collection", default=CONGRESS_SUMMARIES_COLLECTION)
    billsum.add_argument("--jsonl-out", default=None, help="Optional normalized JSONL output path")
    billsum.set_defaults(func=cmd_billsum)

    billstatus = sub.add_parser(
        "billstatus",
        help="Ingest GovInfo BILLSTATUS XML, ZIP, directory, JSONL, source URL, or sitemap scope",
    )
    billstatus.add_argument("source", nargs="?", default=None, help="Local BILLSTATUS path")
    billstatus.add_argument("--source-url", default=None, help="Caller-provided public BILLSTATUS URL")
    billstatus.add_argument("--congress", type=int, default=None, help="Congress number for GovInfo sitemap loading")
    billstatus.add_argument("--bill-type", default=None, help="Bill type for GovInfo sitemap loading, e.g. hr")
    billstatus.add_argument("--collection", default=CONGRESS_BILLSTATUS_COLLECTION)
    billstatus.add_argument("--jsonl-out", default=None, help="Optional normalized JSONL output path")
    billstatus.add_argument("--limit", type=int, default=None, help="Maximum records to load")
    billstatus.set_defaults(func=cmd_billstatus)

    args = parser.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
