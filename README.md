# Canadian HS Code Assistant

This project provides a prototype web interface and API that suggests Canadian Harmonized System (HS) codes for import classifications. It uses a lightweight keyword-based model and an example dataset to demonstrate the workflow for an AI-assisted classification experience.

## Getting started

1. Create and activate a virtual environment.
2. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

3. Run the FastAPI server:

   ```bash
   uvicorn app.main:app --reload
   ```

4. Open <http://127.0.0.1:8000> in a browser to access the interface.

## Running tests

```bash
pytest
```

## Project structure

- `app/main.py` – FastAPI application with HTTP endpoints and HTML rendering.
- `app/classifier.py` – Keyword-based HS code suggestion logic.
- `app/data/hs_reference.json` – Example HS reference records.
- `app/templates/index.html` – Minimal interface for submitting product descriptions.
- `app/static/styles.css` – Styling for the interface.
- `tests/` – Unit tests for the classifier.

## Disclaimer

This tool is for demonstration purposes only. HS classifications must be confirmed against the latest Canadian Border Services Agency resources and, when appropriate, reviewed by a customs professional.
