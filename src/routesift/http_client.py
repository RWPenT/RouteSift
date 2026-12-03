"""HTTP requests that return redirects without following them."""

from __future__ import annotations

import http.client
import socket
import time
from dataclasses import dataclass
from urllib.error import HTTPError, URLError
from urllib.request import HTTPRedirectHandler, Request, build_opener


class RequestError(RuntimeError):
    """Raised when a request fails before receiving an HTTP response."""


@dataclass(frozen=True)
class HTTPResponse:
    status: int
    location: str | None
    content_type: str | None
    content_length: int | None
    elapsed_seconds: float


class _DoNotFollowRedirects(HTTPRedirectHandler):
    def redirect_request(self, request, response, code, message, headers, new_url):
        return None


class HTTPClient:
    def __init__(self) -> None:
        self._opener = build_opener(_DoNotFollowRedirects())

    def get(self, url: str, timeout: float = 10.0) -> HTTPResponse:
        request = Request(
            url,
            method="GET",
            headers={"User-Agent": "RouteSift/0.1.0", "Accept": "*/*"},
        )
        started = time.perf_counter()
        try:
            response = self._opener.open(request, timeout=timeout)
        except HTTPError as exc:
            # HTTP errors and redirects are valid responses for path discovery.
            response = exc
        except (URLError, socket.timeout, TimeoutError, OSError, ValueError, http.client.HTTPException) as exc:
            raise RequestError(str(exc)) from exc

        try:
            raw_length = response.headers.get("Content-Length")
            try:
                content_length = int(raw_length) if raw_length is not None else None
            except ValueError:
                content_length = None
            return HTTPResponse(
                status=response.getcode(),
                location=response.headers.get("Location"),
                content_type=response.headers.get("Content-Type"),
                content_length=content_length,
                elapsed_seconds=time.perf_counter() - started,
            )
        finally:
            response.close()