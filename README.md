# Smart Inventory 📦

A full-stack asset tracking system built with **FastAPI**, **SQLite**, and **React + Vite**.

---

## Tech Stack

| Layer     | Technology                     |
|-----------|--------------------------------|
| Backend   | Python · FastAPI · SQLAlchemy  |
| Database  | SQLite                         |
| Frontend  | React · TypeScript · Vite      |
| Styling   | Tailwind CSS v4                |
| Container | Docker · Docker Compose        |

---

## Getting Started

### Prerequisites
- [Docker Desktop](https://www.docker.com/products/docker-desktop/) (recommended), **or**
- Python 3.12+ and Node.js 20+

---

### Run with Docker (recommended)

```bash
docker compose up --build
```

| Service  | URL                          |
|----------|------------------------------|
| Frontend | http://localhost:5173        |
| Backend  | http://localhost:8000        |
| API Docs | http://localhost:8000/docs   |

---

### Run Locally (without Docker)

**Backend**
```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

**Frontend**
```bash
cd frontend
npm install
npm run dev
```

---

## Project Structure

```
smart-inventory/
├── app/                  # FastAPI backend
│   ├── main.py           # Routes & app entry point
│   ├── models.py         # SQLAlchemy ORM models
│   ├── schemas.py        # Pydantic schemas
│   ├── crud.py           # Database operations
│   ├── database.py       # DB session & engine
│   └── Dockerfile
├── frontend/             # React + Vite frontend
│   ├── src/
│   │   ├── App.tsx
│   │   ├── services/api.ts   # Axios API client
│   │   └── types/asset.ts    # TypeScript types
│   └── Dockerfile
├── docker-compose.yaml
└── requirements.txt
```

---

## API Reference

| Method | Endpoint         | Description         |
|--------|------------------|---------------------|
| GET    | `/assets`        | List all assets     |
| GET    | `/assets/{id}`   | Get single asset    |
| POST   | `/assets`        | Create asset        |
| PATCH  | `/assets/{id}`   | Update asset        |
| DELETE | `/assets/{id}`   | Delete asset        |

Full interactive docs: **http://localhost:8000/docs**

---

## License

MIT
