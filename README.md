# PortfolioTrack

PortfolioTrack is a stock watchlist and price-drop alert application. The initial backend uses FastAPI, SQLAlchemy, PostgreSQL, and AWS SES.

## Local setup

1. Copy `.env.example` to `.env` and change the local database password.
2. Start PostgreSQL with `docker compose up -d db`.
3. Create and activate a Python virtual environment, then install dependencies:

   ```powershell
   python -m venv .venv
   .\.venv\Scripts\Activate.ps1
   pip install -r requirements.txt
   ```

4. Run the API from the project root:

   ```powershell
   python -m uvicorn app.main:app --app-dir backend --reload
   ```

5. Open `http://127.0.0.1:8000/docs` to view the API docs.

The SES sender address must be verified in AWS SES, and AWS credentials must be available through the standard AWS SDK credential chain before sending email.

## Frontend setup

The React frontend lives in `frontend/`. It uses Vite, TypeScript, Tailwind CSS, TanStack Query, and Recharts.

1. Install Node.js LTS, which includes npm.
2. In a terminal, switch to the `frontend` folder and install dependencies:

   ```powershell
   cd frontend
   npm install
   ```

3. Start the development server:

   ```powershell
   npm run dev
   ```

Use `npm run typecheck` to check TypeScript and `npm run build` to create a production build.

`frontend/.env.example` documents the future API URL setting. Vite does not load that example file directly; when the frontend starts using the API, copy it to `frontend/.env.local`. Variables prefixed with `VITE_` are included in browser code and must never contain passwords, database URLs with credentials, or private API keys.

## Current scaffold

- `backend/app/models.py`: initial user, watchlist, price snapshot, and alert history models.
- `backend/app/database.py`: SQLAlchemy engine and session factory.
- `backend/app/services/email_ses.py`: AWS SES price-drop email helper.
- `backend/db/init.sql`: enables the PostgreSQL `vector` extension.
- `docker-compose.yml`: local PostgreSQL with pgvector.
- `frontend/src/`: minimal React and TypeScript application shell, with frontend libraries configured but no product features yet.

The API currently exposes a health endpoint; watchlist routes, market polling, and alert processing are the next implementation steps.
