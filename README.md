# Old Folio

Read any PDF as a bound book with aged, sun-browned pages and page-turn animation.

## Run locally

```
pip install -r requirements.txt
streamlit run app.py
```

## Deploy on Streamlit Community Cloud

1. Push this folder to a GitHub repository (`app.py`, `old_folio.html`, `requirements.txt`, `.streamlit/config.toml`).
2. Go to https://share.streamlit.io, click **Create app**, pick the repository and branch, and set the main file to `app.py`.
3. Click **Deploy**. You get a public `*.streamlit.app` link.

## Notes

- Pages are rendered and aged in the visitor's browser. The PDF reader (pdf.js) and fonts load from public CDNs.
- PDFs uploaded through the sidebar are sent to the Streamlit server for that session only; PDFs opened with the in-viewer button never leave the browser.
