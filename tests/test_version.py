"""Unit tests for __version__.py."""

import ecm_demo  # noqa


def test_package_version():
    """Ensure the package version is defined and not set to the initial
    placeholder."""
    assert hasattr(ecm_demo, "__version__")
    assert ecm_demo.__version__ != "0.0.0"
