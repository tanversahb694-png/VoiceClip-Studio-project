# Streamlit Cloud looks for this file by default.
# It simply runs the web app, so deployment works even if the main-file
# path is left as the default. (You can also point Streamlit directly at
# app_streamlit.py — both do the same thing.)
import app_streamlit  # noqa: F401  (importing runs the Streamlit UI)
