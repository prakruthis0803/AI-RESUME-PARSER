# AI Resume Parser & Skill Matcher

A lightweight Streamlit app that extracts text from a PDF resume, parses basic details (name, email, skills), and computes a role-based match score for a target role. Designed for quick screening and experimentation.

**Demo entry point:** [streamlit_app.py](streamlit_app.py)

---

## What It Does
- Extracts text from uploaded PDF resumes via [scripts/extractor.py](scripts/extractor.py).
- Parses name, email, and a simple skill list via [scripts/processor.py](scripts/processor.py) using spaCy.
- Lets a user enter a Target Role (e.g., “software developer”).
- Computes a match score using role-specific required skills; falls back to basic text similarity when the role isn't recognized.
- Displays parsed info and suggestions for missing skills.

---

## Project Structure
- [streamlit_app.py](streamlit_app.py): Streamlit UI and scoring logic
- [app.py](app.py): Placeholder/legacy entry (not required for the Streamlit app)
- [scripts/extractor.py](scripts/extractor.py): PDF text extraction
- [scripts/processor.py](scripts/processor.py): spaCy NLP-based parsing
- [data/](data/): Optional data assets folder
- [requirements.txt](requirements.txt): Python dependencies

---

## How It Works
1. Upload a PDF resume.
2. The app reads text from the PDF and runs spaCy to detect entities; simple regex is used as a fallback for names and emails.
3. Skills are detected from a small, configurable “skill bank”.
4. Enter a Target Role; the app looks up a corresponding skill list and computes the overlap to produce a percentage score.
   - If the role isn’t in the built-in mapping, it falls back to a basic text-similarity score (requires scikit-learn).

---

## Quickstart (Windows)
From the project root [c:\Users\hp\resume](.)

```powershell
# 1) Create & activate a virtual environment (if you don't have one)
python -m venv .venv
.\.venv\Scripts\activate

# 2) Install dependencies
python -m pip install -U pip
pip install -r requirements.txt

# 3) Download spaCy English model
python -m spacy download en_core_web_sm

# 4) Run the app (recommended to use your venv's Python)
python -m streamlit run streamlit_app.py
# or explicitly
.\.venv\Scripts\python.exe -m streamlit run streamlit_app.py
```

Then open the local URL printed by Streamlit (usually http://localhost:8501).

---

## Configuration
- Role → skills mapping lives in [streamlit_app.py](streamlit_app.py) under `ROLE_SKILLS`.
  - Add or edit roles and required skills to tune the scoring.
- Skill extraction keywords live in [scripts/processor.py](scripts/processor.py) under `skill_bank`.

---

## Extending
- Add DOCX support (e.g., `python-docx`) and branch on file type in [scripts/extractor.py](scripts/extractor.py).
- Add OCR for scanned PDFs (e.g., Tesseract via `pytesseract` and `pdf2image`).
- Enhance NLP: enrich the skill bank and entity recognition; use phrase matchers or domain ontologies.
- Export results: add “Download CSV/JSON” for parsed details and scores.

---

## Troubleshooting
- "ModuleNotFoundError: No module named 'sklearn'"
  - Cause: Streamlit is running with a different interpreter than where deps were installed.
  - Fix: Run Streamlit using the project venv Python:
    ```powershell
    .\.venv\Scripts\python.exe -m streamlit run streamlit_app.py
    ```
  - Or install requirements into the interpreter you are using:
    ```powershell
    python -m pip install -r requirements.txt
    ```

- spaCy model error (cannot load `en_core_web_sm`)
  - Install the model:
    ```powershell
    python -m spacy download en_core_web_sm
    ```

- Blank/garbled text from some PDFs
  - Some PDFs are scanned images, not text. Add OCR (see Extending) for reliable extraction.

---

## Roadmap Ideas
- Better skill extraction (phrase matching, embeddings)
- JD ingestion alongside role-based scoring
- Resume tips with concrete suggestions and examples
- Persistent history and exports

---

## Notes
- This is a minimal educational tool, not a full ATS. Validate outputs before making decisions.