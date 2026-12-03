"""Sequential web path discovery."""

from __future__ import annotations

from threading import local
from pathlib import Path

from routesift.concurrency import DEFAULT_WORKERS, iter_concurrent, validate_workers
from routesift.http_client import HTTPClient, RequestError
from routesift.output import ProgressBar
from routesift.scope import InputError, build_path_url
from routesift.wordlists import iter_words


def parse_status_filter(value: str) -> set[int] | None:
    value = value.strip()
    if not value or value.lower() == "all":
        return None

    selected: set[int] = set()
    for raw_token in value.split(","):
        token = raw_token.strip().lower()
        if len(token) == 3 and token.endswith("xx") and token[0] in "12345":
            first = int(token[0]) * 100
            selected.update(range(first, first + 100))
        elif token.isdigit() and 100 <= int(token) <= 599:
            selected.add(int(token))
        else:
            raise ValueError(
                f"Invalid status filter {raw_token!r}. Use a code such as 403 or a group such as 3xx."
            )
    return selected


def _iter_candidates(files: list[Path], base_url: str):
    for wordlist in files:
        for candidate in iter_words(wordlist):
            try:
                url = build_path_url(base_url, candidate)
            except InputError:
                continue
            yield candidate, url


def count_candidates(files: list[Path], base_url: str) -> int:
    return sum(1 for _ in _iter_candidates(files, base_url))


def scan_paths(
    base_url: str,
    files: list[Path],
    total: int,
    pause_seconds: float,
    timeout_seconds: float,
    status_filter: set[int] | None,
    workers: int = DEFAULT_WORKERS,
) -> dict[str, int]:
    validate_workers(workers)
    summary = {"checked": 0, "displayed": 0, "errors": 0, "invalid": 0}
    if total == 0:
        print("No valid path entries were found in the selected wordlists.")
        return summary

    progress = ProgressBar(total)
    client_state = local()

    def request(item: tuple[str, str]):
        _, url = item
        client = getattr(client_state, "client", None)
        if client is None:
            client = HTTPClient()
            client_state.client = client
        try:
            return client.get(url, timeout_seconds)
        except RequestError as exc:
            return exc

    candidates = _iter_candidates(files, base_url)
    for (_, url), response in iter_concurrent(
        candidates, request, workers, pause_seconds
    ):
        summary["checked"] += 1
        if isinstance(response, RequestError):
            summary["errors"] += 1
        elif status_filter is None or response.status in status_filter:
            location = f" -> {response.location}" if response.location else ""
            progress.message(f"[{response.status}] {url}{location}")
            summary["displayed"] += 1
        progress.update(summary["checked"])

    progress.finish(summary["checked"])
    return summary
