import streamlit as st
import pandas as pd
import pickle
import requests
import numpy as np


# --- Fetch Poster ---
@st.cache_data
def fetch_poster(movie_id: int) -> str:
    """Fetches a movie poster URL from the TMDb API."""
    url = f"https://api.themoviedb.org/3/movie/{movie_id}?api_key=8265bd1679663a7ea12ac168da84d2e8&language=en-US"
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        data = response.json()
        poster_path = data.get("poster_path")
        if poster_path:
            return f"https://image.tmdb.org/t/p/w500/{poster_path}"
        else:
            return "https://via.placeholder.com/500x750.png?text=No+Poster"
    except requests.exceptions.RequestException as e:
        # Debugging log (will show in terminal, not Streamlit UI)
        print(f"API Error fetching poster for movie_id {movie_id}: {e}")
        return "https://via.placeholder.com/500x750.png?text=API+Error"


# --- Recommend Function ---
def recommend(movie: str):
    """Recommends 5 similar movies based on the selected movie."""
    try:
        movie_index = movies[movies["title"].str.lower() == movie.lower()].index[0]
    except IndexError:
        st.error("Movie not found in the dataset.")
        return [], []

    distances = similarity[movie_index]

    # Get top 5 similar movies (excluding itself)
    top_indices = np.argpartition(distances, -6)[-6:]
    top_indices = top_indices[np.argsort(distances[top_indices])][::-1][1:6]

    recommended_movies = []
    recommended_posters = []

    for idx in top_indices:
        movie_id = movies.iloc[idx].movie_id
        recommended_movies.append(movies.iloc[idx].title)
        recommended_posters.append(fetch_poster(movie_id))

    return recommended_movies, recommended_posters


# --- Main App ---
st.title("🎬 Movie Recommendation System")

# Load model files
try:
    movies_dict = pickle.load(open("movie_dict.pkl", "rb"))
    movies = pd.DataFrame(movies_dict)
    similarity = pickle.load(open("similarity.pkl", "rb"))
except FileNotFoundError:
    st.error("❌ Model files not found. Please place 'movie_dict.pkl' and 'similarity.pkl' in the same directory.")
    st.stop()

# Movie selection dropdown
selected_movie_name = st.selectbox(
    "Type or select a movie to get a recommendation",
    movies["title"].values
)

# Recommend button
if st.button("Recommend"):
    with st.spinner("🔎 Finding recommendations for you..."):
        names, posters = recommend(selected_movie_name)

        if names:  # If recommendations found
            cols = st.columns(5)
            for i in range(5):
                with cols[i]:
                    st.text(names[i])
                    st.image(posters[i])
