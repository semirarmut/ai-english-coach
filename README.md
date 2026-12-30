# AI English Coach

An AI-powered English learning application designed to help learners improve their vocabulary, understand grammar, and practice English through interactive exercises.

The project combines AI-powered learning features with a structured vocabulary management and progress-tracking system.

## Features

### Vocabulary Learning
- Daily vocabulary practice.
- Browse words continuously without repeating completed words.
- Mark words as **Learned** or **Review Later**.
- Track learning progress.
- View learned words and words that need further practice.

### AI-Powered Learning
- Generate vocabulary lessons using Google Gemini.
- Get contextual word explanations.
- Receive sentence feedback, including grammar, vocabulary, and naturalness.
- Generate vocabulary sets based on CEFR levels.

### Progress Tracking
- Track learned and review words.
- View overall learning statistics.
- Persist individual vocabulary progress in PostgreSQL.

## Tech Stack

**Backend**
- Python 3.13
- FastAPI
- SQLAlchemy 2.x (Async)
- Pydantic
- PostgreSQL
- Alembic
- Google Gemini API

**Frontend**
- Next.js
- React
- TypeScript
- Tailwind CSS

**Development & Testing**
- Docker & Docker Compose
- Pytest
- HTTPX
- Basedpyright

## Architecture

The application follows a modular architecture that separates API endpoints, business logic, database operations, and AI integrations.

```text
ai-english-coach/
├── backend/
│   ├── app/
│   │   ├── ai/
│   │   │   ├── prompts.py
│   │   │   └── providers/
│   │   ├── api/
│   │   ├── core/
│   │   ├── database/
│   │   │   ├── models/
│   │   │   └── seed.py
│   │   ├── schemas/
│   │   ├── services/
│   │   └── vocabulary/
│   ├── migrations/
│   └── tests/
│
└── frontend/
    └── src/
        ├── api/
        ├── app/
        ├── components/
        ├── hooks/
        └── types/
```

### Key Design Decisions

- **Async database access:** SQLAlchemy async sessions with PostgreSQL and asyncpg.
- **Database migrations:** Alembic manages schema changes.
- **AI provider abstraction:** AI integrations use a common provider interface, keeping business logic independent of the specific AI provider.
- **Schema validation:** Pydantic validates AI-generated data before it is used by the application.
- **Progress persistence:** A separate user-word progress model stores learning status independently of vocabulary data.

## Database Design

The application currently uses three main tables:

| Table | Purpose |
|---|---|
| `users` | Stores user information |
| `words` | Stores vocabulary entries |
| `user_word_progress` | Tracks each user's learning status for each word |

The progress table uses a unique constraint on `(user_id, word_id)` to prevent duplicate progress records.

Supported progress statuses:
- `learned`
- `review`

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/health` | Health check |
| GET | `/api/v1/words/today` | Get today's word |
| GET | `/api/v1/words/next` | Get the next uncompleted word |
| POST | `/api/v1/progress/{word_id}` | Update word progress |
| GET | `/api/v1/progress/learned` | Get learned words |
| GET | `/api/v1/progress/review` | Get words for review |
| GET | `/api/v1/progress/summary` | Get progress statistics |

## Getting Started

### Prerequisites

- Python 3.13+
- Node.js and npm
- Docker and Docker Compose
- Google Gemini API key

### 1. Clone the repository

```bash
git clone https://github.com/semirarmut/ai-english-coach.git
cd ai-english-coach
```

### 2. Start PostgreSQL

```bash
docker compose up -d
```

### 3. Configure the backend

Create `backend/.env`:

```env
DATABASE_URL=postgresql+asyncpg://english_user:YOUR_PASSWORD@localhost:5432/english_coach
GEMINI_API_KEY=your_gemini_api_key
```

### 4. Set up the backend

```bash
cd backend

python -m venv .venv
source .venv/bin/activate

pip install -r requirements.txt

alembic upgrade head
```

Seed the initial vocabulary and demo user:

```bash
python -m app.database.seed
```

Start the API:

```bash
uvicorn app.main:app --reload
```

API documentation:

`http://localhost:8000/docs`

### 5. Configure the frontend

Create `frontend/.env.local`:

```env
NEXT_PUBLIC_API_URL=http://localhost:8000
```

Install dependencies and start the frontend:

```bash
cd frontend

npm install
npm run dev
```

Open `http://localhost:3000`.

## Testing

Backend tests use a separate PostgreSQL test database to avoid modifying development data.

Run the tests:

```bash
cd backend
pytest -q
```

Run static type checking:

```bash
basedpyright
```

## Future Improvements

- User authentication and personalized learning profiles.
- Grammar learning modules.
- Speaking and pronunciation practice.
- Spaced repetition for vocabulary retention.
- More comprehensive AI integration tests.
- Additional AI providers.

## Project Status

This project is actively under development.

The current implementation focuses on vocabulary learning, persistent progress tracking, backend architecture, and AI-powered learning features.