"""Compatibility import for the shared attachment implementation."""
import sys
from app.common import attachments as _implementation
sys.modules[__name__] = _implementation
