import pickle
import pandas as pd

# Load data
genre_data = pickle.load(open('static/genre_data (1).pkl', 'rb'))
movie_data = pickle.load(open('static/movies_data_new.pkl', 'rb'))

print(movie_data.head())
print(genre_data.head())
def youtube_url(name):
    try:
        # 🔹 1) First search in movie_data by title
        try:
            movie_ids = movie_data[movie_data['title'].str.contains(name, case=False, na=False)]["id"].tolist()
            print("movie")
            if movie_ids:
                return movie_ids[0]  # return first movie match
        except Exception as e:
            print(f"Error in movie search: {e}")

        # 🔹 2) If not found, search in genre_data by genre name
        try:
            genre_ids = genre_data[genre_data['title'].str.contains(name, case=False, na=False)]["id"].tolist()
            if genre_ids:
                return genre_ids[0]  # return first genre match
        except Exception as e:
            print(f"Error in genre search: {e}")

        # 🔹 3) No match found
        return f"No movie or genre found for '{name}'"

    except Exception as e:
        return {"error": str(e)}

# Test
print(youtube_url("Crayon Shin-chan: Unkokusai's Ambition"))
