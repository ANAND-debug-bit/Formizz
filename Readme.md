# Formizz

An AI-powered quiz application built with Flask and the Google Gemini API.

## Features

- Create and manage custom quizzes
- AI-powered quiz grading using Google Gemini
- User authentication and session management
- Database storage for users, quizzes, and test history

### Screenshots

[![Screenshot 1](docs/1.png)](docs/1.png)
[![Screenshot 2](docs/2.png)](docs/2.png)

## Requirements

- Docker Desktop
- Google Gemini API key

## Configuration

Create a `.env` file in the project folder:

```env
GEMINI_API_KEY=your_api_key
SECRET_KEY=your_secret_key
```

Replace both values with your real keys.

## Deployment

### Render

Formizz can run on Render with a free web service and a free Postgres database. The public `onrender.com` link stays the same and does not depend on your computer.

1. Push this repository to GitHub.
2. In Render, create a new Blueprint and select this repository. Render reads `render.yaml`.
3. When Render asks for `GEMINI_API_KEY`, paste your Gemini key.
4. Wait for the deploy to finish, then open the `https://formizz.onrender.com` address Render shows. The exact name can include a suffix if `formizz` is taken.

Render's free Postgres database expires after 30 days. After that, create a new database or upgrade it if you want to keep the accounts and quizzes.

### Local Docker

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
- Database: SQLAlchemy, with SQLite locally and Postgres on Render
- AI: Google Gemini 3 Flash
- Deployment: Docker and Render
