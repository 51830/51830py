"""Tests for the main module."""


def test_app_imports() -> None:
    """Verify the main module can be imported and app instance exists."""
    from app.main import app

    assert app is not None
    assert app.title == "51830py"