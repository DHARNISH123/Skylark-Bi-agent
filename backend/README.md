# Skylark BI Agent Backend

## Run locally

1. Copy `.env.example` to `.env` and replace the placeholder tokens.
2. Create a virtual environment and install dependencies:

   ```powershell
   py -m venv .venv
   .\.venv\Scripts\Activate.ps1
   pip install -r requirements.txt
   ```

3. Start the API from the `backend` directory:

   ```powershell
   uvicorn app.main:app --reload --port 8000
   ```

Open `http://localhost:8000/docs` for the interactive API documentation.

