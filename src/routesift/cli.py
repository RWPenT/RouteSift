"""Interactive English-language RouteSift menu."""

from __future__ import annotations

import math
import sys

from routesift.concurrency import DEFAULT_WORKERS, MAX_WORKERS
from routesift.modes.paths import count_candidates as count_path_candidates
from routesift.modes.paths import parse_status_filter, scan_paths
from routesift.modes.subdomains import count_candidates as count_subdomain_candidates
from routesift.modes.subdomains import scan_subdomains
from routesift.scope import InputError, normalize_domain, normalize_url
from routesift.wordlists import WordlistError, path_wordlists, resolve_wordlist


def _ask_target_url() -> str:
    while True:
        value = input("Target URL: ")
        try:
            return normalize_url(value)
        except InputError as exc:
            print(f"Invalid URL: {exc}")


def _ask_domain() -> str:
    while True:
        value = input("Target domain: ")
        try:
            return normalize_domain(value)
        except InputError as exc:
            print(f"Invalid domain: {exc}")


def _ask_pause() -> float:
    print("This is the global gap between request starts, even with parallel workers.")
    while True:
        raw = input("How long should the pause between two requests be? [0 seconds]: ").strip()
        if not raw:
            return 0.0
        try:
            value = float(raw)
        except ValueError:
            print("Enter a number such as 0, 1, or 0.5.")
            continue
        if not math.isfinite(value) or value < 0:
            print("Enter a finite number that is zero or greater.")
            continue
        return value


def _ask_workers() -> int:
    while True:
        raw = input(
            f"How many requests or DNS lookups should run in parallel? [{DEFAULT_WORKERS}, 1-{MAX_WORKERS}]: "
        ).strip()
        if not raw:
            return DEFAULT_WORKERS
        try:
            value = int(raw)
        except ValueError:
            print(f"Enter a whole number from 1 to {MAX_WORKERS}.")
            continue
        if 1 <= value <= MAX_WORKERS:
            return value
        print(f"Choose a number from 1 to {MAX_WORKERS}.")


def _ask_status_filter() -> set[int] | None:
    while True:
        raw = input(
            "Status codes to show (e.g. 200, 403, 3xx, 4xx; press Enter for all): "
        )
        try:
            return parse_status_filter(raw)
        except ValueError as exc:
            print(exc)


def _choose_path_wordlists() -> list:
    available = path_wordlists()
    if not available:
        print("No additional path wordlists were found; using directories.txt only.")
        return []

    print()
    print("Available path wordlists:")
    for number, (label, _) in enumerate(available, start=1):
        print(f"{number}. {label}")
    print("Select one or more numbers separated by commas.")
    print("Press Enter to use directories.txt only.")

    while True:
        raw = input("Wordlist selection: ").strip()
        if not raw:
            return []

        try:
            numbers = [int(part.strip()) for part in raw.split(",")]
        except ValueError:
            print("Enter numbers separated by commas, or press Enter.")
            continue

        if not numbers or any(number < 1 or number > len(available) for number in numbers):
            print(f"Choose numbers from 1 to {len(available)}.")
            continue

        selected = sorted(set(numbers))
        return [available[number - 1][1] for number in selected]


def _show_summary(summary: dict[str, int], mode: str) -> None:
    if mode == "paths":
        print()
        print(
            f"Finished: {summary['checked']:,} requests, "
            f"{summary['displayed']:,} responses displayed, "
            f"{summary['errors']:,} request errors."
        )
    else:
        print()
        print(
            f"Finished: {summary['checked']:,} names checked, "
            f"{summary['found']:,} resolved, "
            f"{summary['possible_wildcard']:,} possible wildcard matches, "
            f"{summary['resolver_errors']:,} temporary resolver errors."
        )


def _run_directory_search() -> None:
    print()
    print("=== Directory Search ===")
    target = _ask_target_url()
    base_wordlist = resolve_wordlist("paths")
    selected_wordlists = _choose_path_wordlists()
    workers = _ask_workers()
    pause = _ask_pause()
    status_filter = _ask_status_filter()
    files = [base_wordlist, *selected_wordlists]

    print()
    print("Counting valid path entries...")
    total = count_path_candidates(files, target)
    print(f"Starting scan of {total:,} entries with {workers} parallel workers.")
    summary = scan_paths(target, files, total, pause, 10.0, status_filter, workers)
    _show_summary(summary, "paths")


def _run_subdomain_search() -> None:
    print()
    print("=== Subdomain Search ===")
    domain = _ask_domain()
    wordlist = resolve_wordlist("subdomains")
    workers = _ask_workers()
    pause = _ask_pause()

    print()
    print("Counting valid subdomain entries...")
    total = count_subdomain_candidates(domain, wordlist)
    print(f"Starting DNS checks for {total:,} entries with {workers} parallel workers.")
    summary = scan_subdomains(domain, wordlist, total, pause, workers)
    _show_summary(summary, "subdomains")


def _run_menu() -> int:
    print("RouteSift")
    print("1. Directory Search")
    print("2. Subdomain Search")

    while True:
        choice = input("Select an option [1-2]: ").strip()
        if choice == "1":
            _run_directory_search()
            return 0
        if choice == "2":
            _run_subdomain_search()
            return 0
        print("Enter 1 or 2.")


def main() -> int:
    """Run the CLI and report expected operational errors cleanly."""
    try:
        return _run_menu()
    except KeyboardInterrupt:
        print("\nScan interrupted.")
        return 130
    except (WordlistError, OSError, ValueError) as exc:
        print(f"\nRouteSift error: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
