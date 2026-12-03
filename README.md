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
processed in the app session and are not uploaded to an external AI service.
Scanned/image-only PDFs require OCR and are not supported.

## Run tests

```powershell
python -m unittest discover -s tests
```
