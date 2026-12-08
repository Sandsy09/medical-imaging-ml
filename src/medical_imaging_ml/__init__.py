"""Machine Learning platform that compares different approaches for medical image classification."""

from importlib.metadata import PackageNotFoundError, version

try:
    __version__ = version("medical-imaging-ml")
except PackageNotFoundError:  # pragma: no cover
    __version__ = "0.0.0"

__all__ = ["__version__"]
