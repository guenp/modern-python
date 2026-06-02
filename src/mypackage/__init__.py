"""mypackage — a modern Python package."""

from importlib.metadata import PackageNotFoundError, version

try:
    __version__ = version("mypackage")
except PackageNotFoundError:  # pragma: no cover
    __version__ = "0.0.0"

__all__ = ["__version__", "add"]


def add(a: int, b: int) -> int:
    """Return the sum of two integers."""
    return a + b
