"""Check that the source package is installed in the project environment."""

from importlib.util import find_spec


def test_package_is_installed() -> None:
    assert find_spec("rail_display") is not None
