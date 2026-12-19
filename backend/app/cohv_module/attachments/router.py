"""Compatibility import for shared attachment HTTP routes."""
import sys
from app.common import attachment_routes as _implementation
sys.modules[__name__] = _implementation
