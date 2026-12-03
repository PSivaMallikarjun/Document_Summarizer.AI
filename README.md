# Document Summarizer

A free, local-first document summarizer built with Streamlit. It extracts text from
PDF, DOCX, and TXT files, then selects the most relevant sentences to create an
extractive summary. No paid API, account, or downloaded language model is required.

## Run locally

1. Install Python 3.10 or later.
2. Create and activate a virtual environment:

   ```powershell
   py -m venv .venv
   .venv\Scripts\Activate.ps1
   ```

3. Install dependencies:

   ```powershell
   python -m pip install -r requirements.txt
   ```

4. Start the app:

   ```powershell
   streamlit run app.py
   ```

The app opens in your browser. Upload a PDF, DOCX, or TXT file up to 25 MB,
adjust the summary length, and download the result as a text file. Files are
processed by the app server for the session; the app does not send them to an
external AI service or save them. Scanned/image-only PDFs require OCR and are
not supported.

## Deploy to Streamlit Community Cloud

1. Sign in at [share.streamlit.io](https://share.streamlit.io/) with GitHub.
2. Select **Create app**, then choose the `PSivaMallikarjun/Document_Summarizer.AI`
   repository, the `main` branch, and `app.py` as the entry point.
3. Select **Deploy**. Community Cloud installs dependencies from
   `requirements.txt`.

The deployed app is public. Uploaded files are processed by the hosted app
server, not on the visitor's device; do not upload sensitive documents.

## Run tests

```powershell
python -m unittest discover -s tests
```
