"""Discovery of extension-specific path wordlists."""

from __future__ import annotations

import re
from pathlib import Path

_EXTENSION_FILE = re.compile(
    r"^assetnote_([a-z0-9]+)_\d{4}_\d{2}_\d{2}\.txt$",
    re.IGNORECASE,
)


def extension_wordlists(directory: Path) -> list[tuple[str, Path]]:
    """Return nonempty Assetnote wordlists labeled by their file extension."""
    if not directory.is_dir():
        return []

    found: list[tuple[str, Path]] = []
    for path in directory.iterdir():
        match = _EXTENSION_FILE.fullmatch(path.name)
        if match and path.is_file() and path.stat().st_size:
            found.append((f".{match.group(1).lower()}", path))
    return sorted(found, key=lambda item: item[0])
