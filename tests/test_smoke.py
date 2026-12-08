"""Smoke tests for medical_imaging_ml."""

from medical_imaging_ml import __version__


def test_version_is_available() -> None:
    assert __version__
