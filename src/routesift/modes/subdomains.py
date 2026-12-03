"""Sequential DNS-based subdomain discovery with wildcard checks."""

from __future__ import annotations

import secrets
import socket
import time
from pathlib import Path

from routesift.concurrency import DEFAULT_WORKERS, iter_concurrent, validate_workers
from routesift.output import ProgressBar
from routesift.scope import InputError, normalize_candidate
from routesift.wordlists import iter_words


def _resolve(hostname: str) -> tuple[set[str], float, bool]:
    started = time.perf_counter()
    try:
        results = socket.getaddrinfo(hostname, None, type=socket.SOCK_STREAM)
        addresses = {result[4][0] for result in results}
        return addresses, time.perf_counter() - started, False
    except socket.gaierror as exc:
        temporary = exc.errno == getattr(socket, "EAI_AGAIN", None)
        return set(), time.perf_counter() - started, temporary
    except OSError:
        return set(), time.perf_counter() - started, True


def _iter_hosts(domain: str, wordlist: Path):
    for candidate in iter_words(wordlist):
        try:
            label = normalize_candidate(candidate)
        except InputError:
            continue
        hostname = f"{label}.{domain}"
        if len(hostname) <= 253:
            yield label, hostname


def count_candidates(domain: str, wordlist: Path) -> int:
    return sum(1 for _ in _iter_hosts(domain, wordlist))


def _check_wildcard(domain: str, pause_seconds: float) -> tuple[set[str], int, int]:
    """Probe random names; return wildcard IPs, successful probes, resolver errors."""
    addresses_seen: set[str] = set()
    successful = 0
    errors = 0

    for index in range(3):
        if index and pause_seconds:
            time.sleep(pause_seconds)
        probe = f"routesift-check-{secrets.token_hex(8)}.{domain}"
        addresses, _, temporary_error = _resolve(probe)
        if addresses:
            successful += 1
            addresses_seen.update(addresses)
        elif temporary_error:
            errors += 1

    return addresses_seen, successful, errors


def scan_subdomains(
    domain: str,
    wordlist: Path,
    total: int,
    pause_seconds: float,
    workers: int = DEFAULT_WORKERS,
) -> dict[str, int]:
    validate_workers(workers)
    summary = {
        "checked": 0,
        "found": 0,
        "possible_wildcard": 0,
        "resolver_errors": 0,
        "invalid": 0,
    }
    if total == 0:
        print("No valid subdomain entries were found in the selected wordlist.")
        return summary

    print("Checking wildcard DNS behavior with three random names...")
    wildcard_addresses, wildcard_answers, wildcard_errors = _check_wildcard(domain, pause_seconds)
    summary["resolver_errors"] += wildcard_errors
    wildcard_detected = wildcard_answers >= 2
    if wildcard_detected:
        print("Wildcard DNS may be enabled; matching results will be marked as possible wildcard.")
    else:
        print("Wildcard DNS was not detected by the pre-check.")

    progress = ProgressBar(total)
    if pause_seconds:
        time.sleep(pause_seconds)

    for (label, hostname), (addresses, _, temporary_error) in iter_concurrent(
        _iter_hosts(domain, wordlist),
        lambda item: _resolve(item[1]),
        workers,
        pause_seconds,
    ):
        summary["checked"] += 1
        if temporary_error:
            summary["resolver_errors"] += 1

        if addresses:
            possible_wildcard = wildcard_detected and addresses.issubset(wildcard_addresses)
            if possible_wildcard:
                summary["possible_wildcard"] += 1
                progress.message(
                    f"[POSSIBLE WILDCARD] {hostname} -> {', '.join(sorted(addresses))}"
                )
            else:
                summary["found"] += 1
                progress.message(f"[FOUND] {hostname} -> {', '.join(sorted(addresses))}")

        progress.update(summary["checked"])

    progress.finish(summary["checked"])
    return summary
