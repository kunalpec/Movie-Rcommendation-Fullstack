from googleapiclient.discovery import build
from django.http import HttpResponse
from sklearn.metrics.pairwise import cosine_similarity
from rest_framework.decorators import api_view
from rest_framework.response import Response
import pandas as pd
import pickle
import joblib
import numpy as np

# ----------------------------
# Load data
# ----------------------------
genre_data = pickle.load(open('static/genre_data_new.pkl', 'rb'))
movie_data = pickle.load(open('static/movies_data_new.pkl', 'rb'))

# ----------------------------
# Load vectors
# ----------------------------
genre_vector = joblib.load('static/vectors_genre_file_new.pkl').astype(np.float32)
movie_vector = joblib.load('static/vectors_movie_file_new.pkl').astype(np.float32)

# ----------------------------
# Load TF-IDF matrices
# ----------------------------
genre_tfidf = pickle.load(open('static/genre_tfidf.pkl', 'rb'))
movie_tfidf = pickle.load(open('static/movie_tfidf.pkl', 'rb'))

# Supported genres
sending_genre_list = [
    "action","comedy","drama","horror","romance",
    "thriller","science","fantasy","animation","adventure","crime"
]

sending_genre = {
    "Action": "action","Comedy": "comedy","Drama": "drama","Horror": "horror",
    "Romance": "romance","Thriller": "thriller","Science": "science",
    "Fantasy": "fantasy","Animation": "animation","Adventure": "adventure","Crime": "crime",
}

# ----------------------------
# Django Views
# ----------------------------
def index(request):
    return HttpResponse("hello")

@api_view(['GET'])
def movie_detail(request):
    name = request.GET.get('name', '').strip()
    if not name:
        return Response({"error": "Movie name is required."}, status=400)
    data = recommend_movie(name, top_n=20)
    results = [{"title": title, "poster": poster} for title, poster in data[:20]]
    return Response(results)

@api_view(['GET'])
def genre_detail(request):
    name = request.GET.get('name', '').strip()
    if not name or name not in sending_genre:
        return Response({"error": "Invalid genre name."}, status=400)

    genre_key = sending_genre[name]
    data = recommend_movie_genre(genre_key, top_n=20)
    results = [{"title": title, "poster": poster} for title, poster in data[:20]]
    return Response(results)

@api_view(['GET'])
def more_detail(request):
    name = request.GET.get('name', '').strip()
    page = int(request.GET.get('page', 1))
    if not name:
        return Response({"error": "Name is required."}, status=400)

    top_n = page * 10
    name_simple = sending_genre.get(name, '')

    if name_simple in sending_genre_list:
        data = recommend_movie_genre(name_simple, top_n=top_n)
    else:
        data = recommend_movie(name, top_n=top_n)

    # Take last 10 results for this page
    results_slice = data[-10:] if len(data) >= 10 else data
    results = [{"title": title, "poster": poster} for title, poster in results_slice]
    return Response(results)

@api_view(['GET'])
def youtube_url(request):
    name = request.GET.get('name', '').strip()
    if not name:
        return Response({"error": "Movie name is required."}, status=400)

    # First try movie_data
    movie_matches = movie_data[movie_data['title'].str.contains(name, case=False, na=False)]
    if not movie_matches.empty:
        return Response({"id": int(movie_matches.iloc[0]['id'])})

    # Then try genre_data
    genre_matches = genre_data[genre_data['title'].str.contains(name, case=False, na=False)]
    if not genre_matches.empty:
        return Response({"id": int(genre_matches.iloc[0]['id'])})

    return Response({"error": f"No movie or genre found for '{name}'"}, status=404)

# ----------------------------
# Helper Functions
# ----------------------------
def get_top_similar(query_vector, vectors, top_n=10, batch_size=5000):
    scores = []
    for start in range(0, vectors.shape[0], batch_size):
        end = min(start + batch_size, vectors.shape[0])
        batch = vectors[start:end]
        sim = cosine_similarity(query_vector, batch)[0]
        for i, s in enumerate(sim, start=start):
            scores.append((i, s))
    scores.sort(key=lambda x: x[1], reverse=True)
    return scores[:top_n]

def recommend_movie(title, top_n=10):
    filtered = movie_data[movie_data["title"].str.lower() == title.lower()]
    if filtered.empty:
        filtered = movie_data[movie_data["title"].str.lower().str.contains(title.lower(), na=False)]
    if filtered.empty:
        return []

    index = int(filtered.iloc[0]["index"])
    query_vector = movie_vector[index].reshape(1, -1)
    similar_scores = get_top_similar(query_vector, movie_vector, top_n+1, batch_size=5000)

    recommendations = []
    for i, score in similar_scores:
        movie = movie_data.iloc[i]
        recommendations.append((movie["title"], movie["poster_path"]))
        if len(recommendations) >= top_n:
            break
    return recommendations

def recommend_movie_genre(genre, top_n=10):
    query_vector = genre_tfidf.transform([genre.lower()])
    similar_scores = get_top_similar(query_vector, genre_vector, top_n, batch_size=5000)
    recommendations = []
    for i, score in similar_scores:
        movie = genre_data.iloc[i]
        recommendations.append((movie["title"], movie["poster_path"]))
    return recommendations
