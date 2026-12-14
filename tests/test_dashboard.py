"""Exercise the dashboard without external data or credentials."""

from pathlib import Path

from streamlit.testing.v1 import AppTest


def test_dashboard():
    app = AppTest.from_file(
        str(Path(__file__).resolve().parents[1] / "app.py"), default_timeout=45
    ).run()
    assert not app.exception, [e.message for e in app.exception]
    assert not app.error, [e.value for e in app.error]
    assert len(app.get("plotly_chart")) > 0
