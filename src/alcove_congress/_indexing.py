"""Optional Alcove indexing dependency helpers."""

from __future__ import annotations

_INDEXING_IMPORT_ERROR = (
    "alcove-search is required for indexing. Install the optional indexing extra "
    "with `pip install 'alcove-congress[index]'` or provide `--jsonl-out` to only "
    "write normalized records."
)


def load_indexing_dependencies():
    try:
        from alcove.index.backend import get_backend
        from alcove.index.embedder import get_embedder
    except ModuleNotFoundError as exc:
        missing_root = (exc.name or "").split(".", 1)[0]
        if missing_root != "alcove":
            raise

        def get_embedder(_exc=exc):
            raise ModuleNotFoundError(_INDEXING_IMPORT_ERROR) from _exc

        def get_backend(_embedder=None, _exc=exc):
            raise ModuleNotFoundError(_INDEXING_IMPORT_ERROR) from _exc

    return get_embedder, get_backend
