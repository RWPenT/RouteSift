"""Target validation and safe request construction."""

from __future__ import annotations

import ipaddress
import re
from urllib.parse import quote, urlsplit, urlunsplit


class InputError(ValueError):
    """Raised when a target or wordlist entry has an unsupported format."""


_LABEL = re.compile(r"^[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?$")


def _valid_dns_name(value: str) -> bool:
    if not value or len(value) > 253:
        return False
    try:
        ipaddress.ip_address(value)
        return True
    except ValueError:
        pass
    labels = value.rstrip(".").split(".")
    return bool(labels) and all(_LABEL.fullmatch(label) for label in labels)


def normalize_url(value: str) -> str:
    raw = value.strip()
    try:
        parts = urlsplit(raw)
        port = parts.port
    except ValueError as exc:
        raise InputError(f"Invalid URL: {exc}") from exc

    if parts.scheme.lower() not in {"http", "https"}:
        raise InputError("Enter a URL that starts with http:// or https://.")
    if not parts.hostname:
        raise InputError("The URL must include a hostname.")
    if parts.username is not None or parts.password is not None:
        raise InputError("Do not include credentials in the target URL.")
    if parts.query or parts.fragment:
        raise InputError("The base URL cannot include a query or fragment.")

    try:
        hostname = parts.hostname.encode("idna").decode("ascii").lower()
    except UnicodeError as exc:
        raise InputError("The hostname is not a valid internationalized domain.") from exc
    if not _valid_dns_name(hostname):
        raise InputError("The target hostname is not valid.")

    host_part = f"[{hostname}]" if ":" in hostname else hostname
    netloc = host_part + (f":{port}" if port is not None else "")
    path = parts.path.rstrip("/")
    return urlunsplit((parts.scheme.lower(), netloc, path, "", ""))


def normalize_domain(value: str) -> str:
    raw = value.strip().rstrip(".")
    if not raw or any(ch in raw for ch in "/:@?#"):
        raise InputError("Enter a domain name only, such as example.com.")
    try:
        domain = raw.encode("idna").decode("ascii").lower()
    except UnicodeError as exc:
        raise InputError("The target is not a valid internationalized domain.") from exc
    try:
        ipaddress.ip_address(domain)
    except ValueError:
        pass
    else:
        raise InputError("Subdomain Search requires a domain name, not an IP address.")
    if not _valid_dns_name(domain):
        raise InputError("The target domain is not valid.")
    return domain


def normalize_candidate(value: str) -> str:
    candidate = value.strip().rstrip(".")
    try:
        normalized = candidate.encode("idna").decode("ascii").lower()
    except UnicodeError as exc:
        raise InputError("The wordlist entry is not a valid DNS-style name.") from exc
    if not _valid_dns_name(normalized):
        raise InputError("The wordlist entry is not a valid DNS-style name.")
    return normalized


def build_path_url(base_url: str, value: str) -> str:
    path = value.strip().lstrip("/")
    if not path:
        raise InputError("The path entry is empty.")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in path):
        raise InputError("The path entry contains control characters.")
    if any(ch in path for ch in ("?", "#", "\\", "%")) or "://" in path:
        raise InputError("The path entry contains a URL, query, fragment, or encoded value.")
    if any(segment == ".." for segment in path.split("/")):
        raise InputError("Path traversal entries are not supported.")

    encoded = quote(path, safe="/:@!$&'()*+,;=-._~")
    return base_url.rstrip("/") + "/" + encoded