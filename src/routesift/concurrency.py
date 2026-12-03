"""Shared controls for bounded parallel scans."""

from __future__ import annotations

import time
from collections.abc import Callable, Iterable, Iterator
from concurrent.futures import FIRST_COMPLETED, Future, ThreadPoolExecutor, wait
from typing import TypeVar

DEFAULT_WORKERS = 10
MAX_WORKERS = 20

Item = TypeVar("Item")
Result = TypeVar("Result")


def validate_workers(workers: int) -> int:
    if not 1 <= workers <= MAX_WORKERS:
        raise ValueError(f"Parallel workers must be between 1 and {MAX_WORKERS}.")
    return workers


def iter_concurrent(
    items: Iterable[Item],
    worker: Callable[[Item], Result],
    workers: int,
    pause_seconds: float,
) -> Iterator[tuple[Item, Result]]:
    """Run a bounded number of jobs, spacing their submissions globally."""
    validate_workers(workers)
    iterator = iter(items)
    pending: dict[Future[Result], Item] = {}
    exhausted = False
    last_submitted: float | None = None
    executor = ThreadPoolExecutor(max_workers=workers, thread_name_prefix="routesift")

    try:
        while pending or not exhausted:
            while not exhausted and len(pending) < workers:
                try:
                    item = next(iterator)
                except StopIteration:
                    exhausted = True
                    break

                if last_submitted is not None and pause_seconds:
                    wait_seconds = last_submitted + pause_seconds - time.monotonic()
                    if wait_seconds > 0:
                        time.sleep(wait_seconds)

                future = executor.submit(worker, item)
                pending[future] = item
                last_submitted = time.monotonic()

            if pending:
                completed, _ = wait(pending, return_when=FIRST_COMPLETED)
                for future in completed:
                    item = pending.pop(future)
                    yield item, future.result()
    finally:
        for future in pending:
            future.cancel()
        executor.shutdown(wait=True, cancel_futures=True)
