"""Default wordlist discovery and streaming readers."""

from __future__ import annotations

import os
from pathlib import Path
from typing import Iterator

from routesift.modes.extensions import extension_wordlists as discover_extension_wordlists
from routesift.modes.json_api import json_api_wordlists as discover_json_api_wordlists


class WordlistError(ValueError):
    """Raised when a wordlist cannot be opened or is empty."""


def wordlists_dir() -> Path:
    override = os.environ.get("ROUTESIFT_WORDLIST_DIR")
    if override:
        return Path(override).expanduser().resolve()
    return Path(__file__).resolve().parent / "data" / "wordlists"


def resolve_wordlist(mode: str, custom_path: str | None = None) -> Path:
    defaults = {
        "paths": wordlists_dir() / "directories.txt",
        "subdomains": wordlists_dir() / "subdomains.txt",
    }
    if custom_path:
        path = Path(custom_path).expanduser()
    else:
        try:
            path = defaults[mode]
        except KeyError as exc:
            raise WordlistError(f"No default wordlist is configured for {mode}.") from exc

    if not path.is_file():
        raise WordlistError(f"Wordlist file not found: {path}")
    if path.stat().st_size == 0:
        raise WordlistError(f"Wordlist file is empty: {path}")
    return path.resolve()


def path_wordlists() -> list[tuple[str, Path]]:
    """Return all selectable extension, API, and JSON path wordlists."""
    directory = wordlists_dir() / "file_paths"
    return discover_extension_wordlists(directory) + discover_json_api_wordlists(directory)


def iter_words(path: Path) -> Iterator[str]:
    """Yield entries one by one so large lists do not fill memory."""
    try:
        with path.open("r", encoding="utf-8-sig", errors="replace") as stream:
            for raw_line in stream:
                value = raw_line.strip()
                if value and not value.startswith("#"):
                    yield value
    except OSError as exc:
        raise WordlistError(f"Could not read {path}: {exc}") from exc
