# Formizz

An AI-powered quiz application built with Flask and the Google Gemini API.

## Features

- Create and manage custom quizzes
- AI-powered quiz grading using Google Gemini
- User authentication and session management
- SQLite database for persistence

### Screenshots

[![Screenshot 1](docs/1.png)](docs/1.png)
[![Screenshot 2](docs/2.png)](docs/2.png)

## Requirements

- Docker Desktop
- Google Gemini API key

## Link -- https://interactions-government-wait-groove.trycloudflare.com

## Configuration

Create a `.env` file in the project folder:

```env
GEMINI_API_KEY=your_api_key
SECRET_KEY=your_secret_key
```

Replace both values with your real keys.

## Deployment

From the Formizz folder, with Docker Desktop running:

```bash
docker compose up --build
```

Then open http://localhost

Or run the published image directly:

```bash
docker run -p 5000:5000 \
  -e GEMINI_API_KEY=your_api_key \
  -e SECRET_KEY=your_secret_key \
  ghcr.io/anand-debug-bit/formizz:main
```

Then open http://localhost:5000

## Stack

- Backend: Flask
- Database: SQLAlchemy + SQLite
- AI: Google Gemini 3 Flash
- Deployment: Docker
