# FastAPI Backend

A FastAPI backend application with PostgreSQL database.

## Setup

1. Clone the repository
2. Create virtual environment: `python -m venv venv`
3. Activate virtual environment: `venv\Scripts\activate` (Windows)
4. Install dependencies: `pip install -r requirements.txt`
5. Copy environment file: `cp .env.example .env` (and update values if needed)
6. Start PostgreSQL: `docker-compose up -d`
7. Run the application: `uvicorn app.main:app --reload`

## API Documentation

Once running, visit `http://localhost:8000/docs` for interactive API documentation.

## Database

The application uses PostgreSQL running in Docker. Database configuration is loaded from environment variables in `.env` file.