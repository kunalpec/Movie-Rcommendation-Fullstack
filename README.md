# Movie Recommendation Full Stack App
<img width="1902" height="907" alt="image" src="https://github.com/user-attachments/assets/d13b1fda-03fd-4094-91f6-65170054397b" />
<img width="1901" height="906" alt="image" src="https://github.com/user-attachments/assets/812a40dc-0479-4dea-80b6-0ff4ac07eab6" />
<img width="1900" height="905" alt="image" src="https://github.com/user-attachments/assets/d96c5959-76f1-4c0c-88cc-eb998d7853a3" />

This project is a full-stack movie recommendation web app built with a React frontend and a Django backend. A user can search for a movie title, browse by genre, load more recommendation results, and open trailer-style video links for selected movies.

The idea behind the project is simple: make movie discovery feel quick and visual. The frontend focuses on a card-based browsing experience, while the backend serves recommendation results from precomputed machine learning data stored in local pickle and joblib files.

## Project Story

The app combines two parts:

- A React + Vite frontend that lets users search movies, choose genres, and browse recommendation cards.
- A Django + Django REST Framework backend that loads saved recommendation data and returns movie results through API endpoints.

When a user searches for a movie, the frontend sends the movie title to Django. The backend finds similar titles from its stored vector data and returns a list of recommended movies with poster paths. When a user selects a genre, the backend uses TF-IDF genre vectors to return matching recommendations. When a user clicks watch, the frontend first asks Django for the movie ID, then uses TMDB to fetch available YouTube video keys and opens them in the UI.

## Features

- Search recommendations by movie title
- Browse recommendations by genre
- Load more results with pagination-like behavior
- Show movie posters in a responsive card layout
- Fetch trailer/video links using TMDB data
- Separate frontend and backend codebases for cleaner development

## Tech Stack

### Frontend

- React 19
- Vite
- Axios
- React Icons
- CSS Modules

### Backend

- Django
- Django REST Framework
- django-cors-headers
- pandas
- numpy
- scikit-learn
- joblib
- google-api-python-client

## Folder Structure

```text
FullStack-Moive/
├── Backend/
│   ├── manage.py
│   ├── requirements.txt
│   ├── db.sqlite3
│   ├── static/
│   ├── myapp/
│   └── mymoive/
├── Frontend/
│   ├── src/
│   ├── public/
│   ├── package.json
│   └── vite.config.js
└── README.md
```

## How It Works

### Recommendation flow

1. The user searches a movie title or clicks a genre in the React UI.
2. The frontend calls the Django API.
3. Django loads saved movie data, vectors, and TF-IDF objects from the `Backend/static/` directory.
4. The backend computes similarity and returns recommended titles plus poster paths.
5. The frontend renders the results as movie cards.

### Watch flow

1. The user clicks the watch button on a movie card.
2. The frontend requests the internal movie ID from Django using `/youtube_url/`.
3. The frontend calls TMDB using that ID and the configured API key.
4. YouTube video keys are transformed into embeddable URLs and shown in the UI.

## API Endpoints

The Django backend currently exposes these routes:

- `GET /movies/?name=<movie-title>`: return recommendations based on a movie title
- `GET /genres/?name=<genre-name>`: return recommendations based on a supported genre
- `GET /more_movies/?name=<movie-or-genre>&page=<page-number>`: return more recommendation results
- `GET /youtube_url/?name=<movie-title>`: return the matching TMDB-style movie ID used by the frontend

## Supported Genres

The backend currently maps these genres:

- Action
- Comedy
- Drama
- Horror
- Romance
- Thriller
- Science
- Fantasy
- Animation
- Adventure
- Crime

## Local Setup

### 1. Clone the project

```powershell
git clone <your-repo-url>
cd FullStack-Moive
```

### 2. Start the backend

```powershell
cd Backend
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python manage.py runserver
```

If PowerShell blocks activation, use:

```powershell
.\.venv\Scripts\python manage.py runserver
```

The backend runs at:

```text
http://127.0.0.1:8000/
```

### 3. Start the frontend

Open a second terminal:

```powershell
cd Frontend
npm install
npm.cmd run dev
```

The frontend runs at:

```text
http://localhost:3000/
```

## Environment Variables

The frontend uses `Frontend/.env` for local configuration.

Example:

```env
HOST=0.0.0.0
PORT=3000
VITE_API_BASE_URL=http://127.0.0.1:8000
VITE_TMDB_API_KEY=your_tmdb_api_key
```

## Important Notes

- The backend depends on data files inside `Backend/static/`. If those files are missing, recommendation endpoints will fail.
- The current app stores a TMDB API key in frontend env config. For a public deployment, that should be handled more carefully.
- The machine learning artifacts appear to have been created with an older `scikit-learn` version than the current environment. The app can start, but recommendation behavior may become unstable unless package versions are pinned to match the files used to train and save those models.
- `CORS_ALLOW_ALL_ORIGINS = True` is enabled for development convenience. That is fine for local work, but it should be restricted before production deployment.

## Current Status

What is working now:

- Django starts successfully in the local virtual environment
- React builds successfully with Vite
- Frontend-to-backend URLs are configurable through env variables
- Core recommendation routes are wired between React and Django

What could be improved next:

- Pin backend dependency versions exactly
- Move sensitive API values to a safer server-side flow
- Add tests for recommendation endpoints
- Improve naming consistency such as `movie` vs `moive`
- Add loading, empty, and error states in the frontend UI

## Future Ideas

- User accounts and saved watchlists
- Search suggestions and autocomplete
- Better pagination and filters
- Deployment with Docker
- Admin dashboard for updating recommendation data
- Retraining pipeline for recommendation models

## Screenshots

You can keep project screenshots in the repository root, such as:

- `image1.png`
- `image2.png`
- `image3.png`

If you want, these can be embedded directly in the README later.

## Author Note

This project is a good example of combining a machine learning recommendation workflow with a clean React + Django application structure. It already shows full-stack integration, API communication, local environment setup, and UI-driven recommendation browsing in one project.
