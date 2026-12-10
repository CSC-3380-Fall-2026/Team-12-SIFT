# SIFT : Team 12
# Members
- Project Manager: Sam Adler (Aucious1)
- Communications Lead: John Mason Ramirez (Static176)
- Git Master: Aditya Baisakh (AdityaB2007)
- Design Lead: Morgan Solis (msoli11)
- Quality Assurance Tester: Madeline Broussard (mbro469)

# About Our Software

<b>SIFT</b> is a visual note-taking web app that brings text and images together in a single organized workspace. Built with React, TypeScript, FastAPI, and PostgreSQL, this app allows users to create accounts, manage corkboard-style workspaces, and handle text notes, images, and PDF files as draggable, resizable pins. Within each workspace, users can also sketch and erase markups directly on the board, make Quick Notes, and run text extraction on uploaded images and PDFs to generate new note pins. Our goal is to make note-taking a more visual, flexible, and organized experience for students, rather than plain lumps of text.

## Platforms Tested on
- MacOS
- Windows
# Important Links
- [Kanban Board](https://team-12-sift.atlassian.net/jira/software/projects/SIFT/boards/1)
- [Designs](https://www.figma.com/design/mdFBcEATp1xZB7UNB1WiUA/SIFT-Prototype-Design?node-id=0-1&p=f&t=V6kU8jxAU6t2uI0s-0)
- [Code Standards](https://docs.google.com/document/d/1ByXrPcLHV-MMsJ0VlGDlJC1B3GkvtXflCOoDePGGwH0/edit?tab=t.0#heading=h.q9go3rfanrxa)

# How to Run Dev and Test Environment

## Dependencies
- Git `2.51.0` (any recent Git 2.x)
- Python `3.13.5` (3.11 or newer)
- Node.js `22.20.0` with npm `10.9.3`
- PostgreSQL `18.6` (14 or newer, with `psql`)
- An OCR.space free API key (for image and PDF text extraction)

Backend Python packages (`backend/requirements.txt`):

| Package | Version | Purpose |
| --- | --- | --- |
| fastapi | 0.128.0 | REST API backend framework |
| uvicorn[standard] | 0.40.0 | ASGI web server |
| psycopg[binary] | 3.3.6 | PostgreSQL database driver |
| pydantic[email] | 2.12.5 | data models and email validation |
| pwdlib[argon2] | 0.3.1 | password hashing |
| python-dotenv | 1.2.3 | reading the `.env` file |
| python-multipart | 0.0.22 | handling file uploads |
| httpx | 0.28.1 | OCR.space API calls and FastAPI tests |
| PyJWT | 2.12.1 | JWT authentication tokens |
| pytest | 9.2.0 | backend unit and API tests |

Frontend packages (`frontend/package.json`):

| Package | Version | Purpose |
| --- | --- | --- |
| react | ^19.2.8 | frontend UI library |
| react-dom | ^19.2.8 | React DOM rendering |
| react-router-dom | ^7.18.4 | page routing |
| lucide-react | ^1.67.0 | workspace toolbar icons |
| vite | ^8.3.0 | frontend dev server and build tool |
| typescript | ~6.0.2 | static typing |
| eslint | ^10.10.0 | code linting |

- Root dev dependency (package.json): concurrently ^9.2.1 (runs backend and frontend together)

### Downloading Dependencies
- Git: https://git-scm.com/install/
- Python: https://www.python.org/downloads/
- Node.js (includes npm): https://nodejs.org/en/download
- PostgreSQL: https://www.postgresql.org/download/
- OCR.space Free API Key: https://ocr.space/ocrapi/freekey
- Visual Studio Code (free): https://code.visualstudio.com/download

Everything else is installed with `pip` and `npm` by the commands below. No paid IDE extensions required.

## Commands
Follow these steps (in order) from a fresh clone to run both the backend and frontend locally.

### 1. Cloning the repository

```sh
git clone https://github.com/CSC-3380-Fall-2026/Team-12-SIFT.git
cd Team-12-SIFT
git checkout main
```

### 2. Create PostgreSQL database and tables

Make sure that PostgreSQL is running locally, then run these commands from the repository root (enter your `postgres` password when prompted):

```sh
psql -U postgres -c "CREATE DATABASE sift;"
psql -U postgres -d sift -f backend/database_schema.sql
```

### 3. Set up environment variables (`.env`)

Copy `.env.example` in the repository root to `.env`:

```sh
# macOS, Linux, or Git Bash
cp .env.example .env

# Windows PowerShell
Copy-Item .env.example .env
```

Open `.env` and fill in three required values:
- `POSTGRES_PASSWORD` -- your local PostgreSQL password for the `postgres` user
- `OCR_SPACE_API_KEY` -- your free API key from [here](https://ocr.space/ocrapi/freekey) (check your Spam/Junk folder for the confirmation email; if it is delayed, OCR.space's rate-limited public demo key `helloworld` can be used for quick testing, and all other features work without it)
- `JWT_SECRET_KEY` -- this can be any random secret string for signing auth tokens

<b>Note:</b> You can leave `DB_HOST`, `DB_PORT`, `DB_NAME`, `DB_USER`, and `JWT_EXPIRE_MINUTES` at their default values unless your local PostgreSQL setup uses different values.

### 4. Installing dependencies

From the repository root (`Team-12-SIFT/`), install backend, root, and frontend packages:

```sh
python -m pip install -r backend/requirements.txt
npm install
npm install --prefix frontend
```

<b>Note:</b> If macOS/Linux gives an `externally-managed-environment` error on `pip install`, create and activate a virtual environment first with `python3 -m venv .venv && source .venv/bin/activate`, then run `pip install -r backend/requirements.txt`. (If `python` is not found, `python3` will suffice. If that also somehow does not work, `py -m pip install -r backend/requirements.txt`). Also, if `npm` fails because running scripts is disabled, use `npm.cmd` instead (e.g., `npm.cmd install`, `npm.cmd run dev`) or run the commands in Git Bash / Command Prompt.

### 5. Launching the app (backend + frontend simultaneously)

From the repository root (`Team-12-SIFT/`):

```sh
npm run dev
```

This runs both servers concurrently:
- <b>Backend (FastAPI):</b> http://127.0.0.1:8000 (API docs at http://127.0.0.1:8000/docs)
- <b>Frontend (Vite):</b> http://localhost:5173

<b>Note:</b> If `uvicorn` is not on your system PATH, or there is still a network error when trying to register/login,
run these commands in two terminals instead:
- First terminal: run `python -m uvicorn backend.app.main:app --reload`
- Second terminal: run `npm run dev --prefix frontend`

### 6. Run Tests and Build Check

Backend unit and API tests (from the repository root):

```sh
python -m pytest backend/tests -v
```

Frontend TypeScript and production build check:

```sh
npm run build --prefix frontend
```
