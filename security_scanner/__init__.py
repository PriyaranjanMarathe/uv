"""Security scanner for detecting suspicious code patterns."""

from .scanner import SecurityScanner
from .patterns import SUSPICIOUS_PATTERNS

__all__ = ["SecurityScanner", "SUSPICIOUS_PATTERNS"]
