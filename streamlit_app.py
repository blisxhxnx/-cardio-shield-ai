"""Root entry point for Streamlit Community Cloud.

Streamlit Cloud auto-detects `streamlit_app.py` at the repo root, so deploying this
repo needs NO custom main-file path. This launcher just runs the real app at
app/frontend/streamlit_app.py (single source of truth).
"""
import runpy
from pathlib import Path

_APP = Path(__file__).resolve().parent / "app" / "frontend" / "streamlit_app.py"
runpy.run_path(str(_APP), run_name="__main__")
