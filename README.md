# WhereToLive 🏙️

> A locality livability comparison API — compare cities on cost of living, safety, air quality, and healthcare, then get an AI-powered recommendation on where to live.

WhereToLive works like a real-estate advisor's desk: it collects data on cities (cost, safety, air quality, healthcare), lets you compare them side by side, and uses Google's Gemini AI to turn the numbers into a plain-language recommendation.

## Features

- **Cities & Metrics** — base city data with yearly metrics history (cost of living, air quality, safety, healthcare), seeded from CSV
- **Auth** — JWT-based signup/login with protected routes
- **CRUD** — list cities, view a single city profile, add/update cities (admin)
- **Relationships** — city-wise metrics history via join queries
- **Aggregation** — overall rankings, state-wise rankings, and side-by-side comparisons with a weighted livability score
- **AI Integration** — Gemini-generated comparison summaries and personalized recommendations
- **Saved Comparisons** — logged-in users can save their city comparisons

## Tech Stack

| Layer          | Tool                              |
|----------------|------------------------------------|
| Framework      | FastAPI                            |
| Database       | PostgreSQL + SQLModel              |
| Auth           | JWT (`python-jose`) + `passlib` (bcrypt) |
| External calls | `httpx` (async)                    |
| LLM            | Gemini API (`gemini-3.5-flash`)    |
| Deployment     | Render                             |

## Project Structure

```
wheretolive/
├── app/
│   ├── main.py             # app creation + router includes
│   ├── database.py         # engine + session
│   ├── config.py           # .env values
│   ├── models/              # SQLModel tables
│   ├── schemas/             # request/response shapes
│   ├── routers/              # route definitions
│   ├── services/             # business logic (auth, rankings, LLM)
│   ├── middlewares/           # logging, etc.
│   └── seed/
│       ├── cities_seed.csv
│       └── seed_runner.py
├── .env
├── .gitignore
├── requirements.txt
└── README.md
```

## Getting Started

### Prerequisites

- Python 3.10+
- PostgreSQL running locally (or a hosted instance)
- A Gemini API key

### Installation

```bash
python -m venv venv
venv\Scripts\activate        # on Windows
# source venv/bin/activate   # on macOS/Linux

pip install fastapi uvicorn sqlmodel psycopg2-binary python-dotenv
pip install python-jose[cryptography] passlib[bcrypt] python-multipart
pip install httpx google-genai

pip freeze > requirements.txt
```

### Environment Variables

Create a `.env` file in the project root:

```env
DB_USER=postgres
DB_PASSWORD=yourpassword
DB_HOST=localhost
DB_PORT=5432
DB_NAME=wheretolive_db
JWT_SECRET=your-secret-key
GEMINI_API_KEY=your-gemini-key
```

> ⚠️ Make sure `.env` is listed in `.gitignore` — it should never be pushed to GitHub.

### Seed the Database

```bash
python -m app.seed.seed_runner
```

### Run the Server

```bash
uvicorn app.main:app --reload
```

Visit `http://127.0.0.1:8000/docs` for interactive API documentation.

## API Overview

| Resource      | Endpoint                              | Description                          |
|---------------|-----------------------------------------|---------------------------------------|
| Auth          | `POST /auth/signup`                     | Create a new account                  |
| Auth          | `POST /auth/login`                      | Log in, receive a JWT                 |
| Auth          | `GET /auth/profile`                     | Get current user (protected)          |
| Cities        | `GET /cities/`                          | List all cities                       |
| Cities        | `GET /cities/{city_id}`                 | Get a single city profile             |
| Cities        | `POST /cities/` / `PUT /cities/{id}`    | Add/update a city (admin)             |
| Cities        | `GET /cities/{city_id}/history`         | Yearly metrics history for a city     |
| Rankings      | `GET /rankings/`                        | Overall livability rankings           |
| Rankings      | `GET /rankings/state/{state}`           | State-wise rankings                   |
| Rankings      | `GET /rankings/compare?city1=&city2=`   | Compare two cities                    |
| AI            | `POST /ai/summary`                      | AI-generated comparison summary       |
| AI            | `POST /ai/recommend`                    | AI-generated personalized recommendation |
| Comparisons   | `POST /comparisons/`                    | Save a comparison (logged-in users)   |
| Comparisons   | `GET /comparisons/mine`                 | View your saved comparisons           |

## Livability Score

Overall rankings use a weighted score computed from average city metrics:

```
score = (safety * 0.35) + (air_quality * 0.25) + (healthcare * 0.25) - (cost_of_living * 0.15)
```

## Deployment (Render)

1. Push your code to GitHub (double-check `.env` is in `.gitignore`)
2. Render → **New +** → **PostgreSQL** → create a database, copy the Internal URL
3. Render → **New +** → **Web Service** → select your repo
4. **Build Command:** `pip install -r requirements.txt`
5. **Start Command:** `uvicorn app.main:app --host 0.0.0.0 --port $PORT`
6. Add environment variables (`DB_*`, `JWT_SECRET`, `GEMINI_API_KEY`)
7. Deploy, then verify `/docs` on your live URL

## Build Roadmap

This project was built over 5 days, each building on the last:

1. **Day 1** — Folder structure, `.env`, server setup, DB connection
2. **Day 2** — Route skeletons for all resources
3. **Day 3** — SQLModel tables, relationships, seed data, real DB logic
4. **Day 4** — Middleware, services layer, JWT auth, aggregation logic
5. **Day 5** — Gemini AI integration and deployment to Render

## License

Distributed under the MIT License. See `LICENSE` for details.
