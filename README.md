# Smart Portfolio Builder

Smart Portfolio Builder is a full-stack app that collects user profile data, generates portfolio-ready content with AI assistance, and exports portfolio websites in multiple templates.

## Project Structure

```text
smart-portfolio-builder/
|-- backend/
|   |-- config.py
|   |-- main.py
|   |-- database.py
|   |-- models/
|   |-- routers/
|   |-- schemas/
|   |-- services/
|   |-- templates/
|   |-- uploads/
|   `-- generated_portfolios/
|-- frontend/
|   |-- package.json
|   |-- public/
|   `-- src/
`-- README.md
```

## Backend Setup

1. Create and activate a virtual environment.
2. Install dependencies:

```bash
pip install -r backend/requirements.txt
```

3. Create `backend/.env` from `backend/.env.example` and fill in your real values.
4. Start the API:

```bash
cd backend
uvicorn main:app --reload
```

## Frontend Setup

```bash
cd frontend
npm install
npm run dev
```

## GitHub Safety

- Do not commit `backend/.env`.
- Do not commit uploaded files or generated portfolios.
- Do not commit local virtual environments, build output, or cache files.
- The root `.gitignore` already excludes these paths.
