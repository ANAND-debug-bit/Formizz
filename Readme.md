# Formizz

An AI-powered quiz application built with Flask and the Google Gemini API.

## Features

- Create and manage custom quizzes
- AI-powered quiz grading using Google Gemini
- User authentication and session management
- Database storage for users, quizzes, and test history

### Screenshots
<img width="1648" height="954" alt="image" src="https://github.com/user-attachments/assets/de2552f8-35fc-4b0d-b0c5-8ebb0cd3689e" />

<img width="3408" height="1908" alt="image" src="https://github.com/user-attachments/assets/6816475c-c282-4dc6-a99a-9982afdf05c7" />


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

## Deployment --  Vercel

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
- Database: SQLAlchemy, with SQLite locally and Postgres on Neon
- AI: Google Gemini 3 Flash
- Deployment: Docker and Vercel
