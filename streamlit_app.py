"""
Streamlit Community Cloud standard entry point.
Redirects execution to app.py.
"""
import runpy

if __name__ == "__main__":
    runpy.run_path("app.py", run_name="__main__")
