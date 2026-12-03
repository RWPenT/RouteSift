"""Discovery of API route and JSON path wordlists."""

from __future__ import annotations

from pathlib import Path

_JSON_API_LISTS = (
    ("API routes", "api_routes.txt"),
    ("JSON paths", "json_paths.txt"),
)


def json_api_wordlists(directory: Path) -> list[tuple[str, Path]]:
    """Return available API and JSON wordlists for Directory Search."""
    if not directory.is_dir():
        return []

    found: list[tuple[str, Path]] = []
    for label, filename in _JSON_API_LISTS:
        path = directory / filename
        if path.is_file() and path.stat().st_size:
            found.append((label, path))
    return found
