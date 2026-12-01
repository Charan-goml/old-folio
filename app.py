"""Old Folio: read any PDF as a bound book with aged, sun-browned pages."""
import base64
import json
from pathlib import Path

import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(page_title="Old Folio", page_icon="📖", layout="wide")

# Trim Streamlit's default padding so the book gets the room.
st.markdown(
    """
    <style>
      .block-container {padding-top: 1rem; padding-bottom: 0; max-width: 100%;}
      header[data-testid="stHeader"] {background: transparent;}
    </style>
    """,
    unsafe_allow_html=True,
)

TEMPLATE = (Path(__file__).parent / "old_folio.html").read_text(encoding="utf-8")

with st.sidebar:
    st.header("Old Folio")
    st.write(
        "Upload a PDF here, or use **Open a PDF** inside the viewer. "
        "Turn pages with the arrow keys or by clicking a page."
    )
    st.link_button(
        "Open the full-screen reader",
        "https://charan-goml.github.io/old-folio/",
        use_container_width=True,
    )
    st.caption("Opens the book on its own page, where Full screen fills your whole screen.")
    uploaded = st.file_uploader("PDF file", type=["pdf"])
    height = st.slider("Viewer height (px)", 600, 1400, 900, step=50)

html = TEMPLATE
if uploaded is not None:
    payload = {
        "name": uploaded.name,
        "b64": base64.b64encode(uploaded.getvalue()).decode("ascii"),
    }
    html = TEMPLATE.replace(
        "/*__PDF_INJECT__*/", f"window.__PDF__ = {json.dumps(payload)};", 1
    )

components.html(html, height=height, scrolling=False)
