"""
Browser fingerprint helpers for curl_cffi impersonation.
"""

import re

from curl_cffi.requests.impersonate import BrowserType, REAL_TARGET_MAP

from app.core.logger import logger

_SUPPORTED_BROWSER_TYPES = {item.value for item in BrowserType}
_GENERIC_BROWSER_TYPES = set(REAL_TARGET_MAP)
_FAMILY_PATTERNS = (
    ("chrome_android", re.compile(r"^chrome\d+[a-z]?_android$")),
    ("safari_ios", re.compile(r"^safari\d+_ios$")),
    ("safari", re.compile(r"^safari\d+$")),
    ("edge", re.compile(r"^edge\d+$")),
    ("firefox", re.compile(r"^firefox\d+$")),
    ("tor", re.compile(r"^tor\d+$")),
    ("chrome", re.compile(r"^chrome\d+[a-z]?$")),
)
_LOGGED_NORMALIZATIONS: set[tuple[str, str]] = set()


def normalize_browser_fingerprint(browser: str | None) -> str:
    """Return a curl_cffi-supported browser fingerprint or generic alias."""
    normalized = (browser or "").strip().lower()
    if not normalized:
        return ""

    if (
        normalized in _SUPPORTED_BROWSER_TYPES
        or normalized in _GENERIC_BROWSER_TYPES
    ):
        return normalized

    for family, pattern in _FAMILY_PATTERNS:
        if pattern.fullmatch(normalized):
            _log_normalization_once(normalized, family)
            return family

    return normalized


def _log_normalization_once(raw: str, normalized: str) -> None:
    state = (raw, normalized)
    if state in _LOGGED_NORMALIZATIONS:
        return

    _LOGGED_NORMALIZATIONS.add(state)
    logger.warning(
        "Unsupported browser fingerprint '{}'; falling back to '{}'",
        raw,
        normalized,
    )


__all__ = ["normalize_browser_fingerprint"]
