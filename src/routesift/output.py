"""Terminal progress display and scan output."""

from __future__ import annotations

import shutil
import sys
import time


def format_duration(seconds: float) -> str:
    seconds = max(0, int(seconds))
    days, remainder = divmod(seconds, 86_400)
    hours, remainder = divmod(remainder, 3_600)
    minutes, seconds = divmod(remainder, 60)
    if days:
        return f"{days}d {hours:02}:{minutes:02}:{seconds:02}"
    return f"{hours:02}:{minutes:02}:{seconds:02}"


class ProgressBar:
    def __init__(self, total: int) -> None:
        self.total = total
        self._started = time.monotonic()
        self._tty = sys.stdout.isatty()
        self._last_draw = 0.0
        self._last_non_tty = 0
        self._non_tty_step = max(1, total // 100)

    def message(self, text: str) -> None:
        if self._tty:
            width = max(20, shutil.get_terminal_size((80, 20)).columns - 1)
            sys.stdout.write("\r" + (" " * width) + "\r")
            sys.stdout.flush()
        print(text)
        if self._tty:
            self._last_draw = 0.0

    def update(self, completed: int, force: bool = False) -> None:
        if self.total <= 0:
            return
        now = time.monotonic()
        if self._tty and not force and now - self._last_draw < 0.1:
            return
        if not self._tty and not force:
            if completed != self.total and completed - self._last_non_tty < self._non_tty_step:
                return
            self._last_non_tty = completed

        percent = min(100.0, completed * 100.0 / self.total)
        remaining = max(0, self.total - completed)
        elapsed = max(now - self._started, 0.001)
        throughput = completed / elapsed if completed else 0.0
        eta = remaining / throughput if throughput else 0.0
        bar_width = 24
        filled = int(bar_width * completed / self.total)
        bar = "#" * filled + "-" * (bar_width - filled)
        line = (
            f"Progress: [{bar}] {percent:5.1f}% "
            f"{completed:,}/{self.total:,} | ETA {format_duration(eta)}"
        )

        if self._tty:
            width = max(20, shutil.get_terminal_size((80, 20)).columns - 1)
            line = line[:width].ljust(width)
            sys.stdout.write("\r" + line)
            sys.stdout.flush()
            self._last_draw = now
        else:
            print(line)

    def finish(self, completed: int) -> None:
        self.update(completed, force=True)
        if self._tty:
            sys.stdout.write("\n")
            sys.stdout.flush()
