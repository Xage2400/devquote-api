# DevQuote API 🚀

A public REST API serving developer & programming quotes. Built with **FastAPI**, **DynamoDB**, and deployed serverlessly on **AWS Lambda + API Gateway**.

## Features

- 🔐 JWT Authentication (register, login)
- 📖 Browse quotes with category filtering
- 🎲 Get a random quote
- ❤️ Like quotes
- ✍️ Submit quotes (authenticated users)
- 🗑️ Delete quotes (admin only)

## Tech Stack

| Layer | Technology |
|---|---|
| Framework | FastAPI |
| Database | AWS DynamoDB |
| Deployment | AWS Lambda + API Gateway |
| Auth | JWT (python-jose) |
| Runtime | Python 3.11 |

## Local Development

### 1. Clone & install dependencies
```bash
git clone https://github.com/ash/devquote-api.git
cd devquote-api
pip install -r requirements.txt
```

### 2. Set up environment variables
```bash
cp .env.example .env
# Fill in your values
```

### 3. Run locally
```bash
uvicorn app.main:app --reload
```

Visit `http://localhost:8000/docs` for the interactive API docs.

## API Endpoints

| Method | Endpoint | Auth | Description |
|---|---|---|---|
| GET | `/quotes` | No | Get all quotes (filterable by category) |
| GET | `/quotes/random` | No | Get a random quote |
| GET | `/quotes/{id}` | No | Get a specific quote |
| POST | `/quotes` | ✅ User | Submit a new quote |
| PUT | `/quotes/{id}/like` | No | Like a quote |
| DELETE | `/quotes/{id}` | ✅ Admin | Delete a quote |
| POST | `/auth/register` | No | Register a new user |
| POST | `/auth/login` | No | Login and get JWT token |

## Deployment (AWS Lambda)

Coming soon — full deployment guide with AWS SAM.

## Project Structure

```
devquote-api/
├── app/
│   ├── main.py          # FastAPI app + Lambda handler
│   ├── routers/
│   │   ├── quotes.py    # Quote endpoints
│   │   └── auth.py      # Auth endpoints
│   ├── models/
│   │   ├── quote.py     # Quote schemas
│   │   └── user.py      # User schemas
│   └── core/
│       ├── auth.py      # JWT logic
│       └── database.py  # DynamoDB connection
├── requirements.txt
└── .env.example
```

## License
MIT
