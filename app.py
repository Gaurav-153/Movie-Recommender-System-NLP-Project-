import os
import pickle
import requests
from flask import Flask, request, render_template, url_for

app = Flask(__name__)

# --- Load model data ---
movies = pickle.load(open('movies.pkl', 'rb'))      
similarity = pickle.load(open('similarity.pkl', 'rb'))

# --- Poster cache file ---
POSTER_CACHE_PATH = 'posters.pkl'
try:
    posters_cache = pickle.load(open(POSTER_CACHE_PATH, 'rb'))
except Exception:
    posters_cache = {} 

# TMDB settings
TMDB_API_KEY = os.getenv('TMDB_API_KEY')  
TMDB_IMAGE_BASE = "https://image.tmdb.org/t/p/w500"  
PLACEHOLDER = "https://via.placeholder.com/300x450?text=No+Image"

def save_posters_cache():
    try:
        pickle.dump(posters_cache, open(POSTER_CACHE_PATH, 'wb'))
    except Exception as e:
        print("Warning: could not save poster cache:", e)

def fetch_poster_from_tmdb(title):
    """
    Query TMDB search endpoint to find poster_path for the given title.
    Returns full poster URL or PLACEHOLDER on failure.
    """
    if not TMDB_API_KEY:
        return PLACEHOLDER

    url = "https://api.themoviedb.org/3/search/movie"
    params = {"api_key": TMDB_API_KEY, "query": title, "include_adult": False}
    try:
        r = requests.get(url, params=params, timeout=5)
        r.raise_for_status()
        data = r.json()
        results = data.get("results", [])
        if not results:
            return PLACEHOLDER
        poster_path = None
        for res in results:
            if res.get("title") and title.lower() in res.get("title","").lower():
                poster_path = res.get("poster_path")
                break
        if not poster_path:
            poster_path = results[0].get("poster_path")
        if poster_path:
            return TMDB_IMAGE_BASE + poster_path
    except Exception as e:
        print("TMDB fetch error:", e)
    return PLACEHOLDER

def get_poster_url(title):
    key = title.strip().lower()
    if key in posters_cache:
        return posters_cache[key]
    url = fetch_poster_from_tmdb(title)
    posters_cache[key] = url
    save_posters_cache()
    return url

def recommend(movie, top_n=6):
    movie_lower = movie.lower().strip()
    try:
        idx = movies[movies['title'].str.lower() == movie_lower].index[0]
    except Exception:
        matches = movies[movies['title'].str.lower().str.contains(movie_lower)]
        if len(matches) > 0:
            idx = matches.index[0]
        else:
            return [] 

    distances = similarity[idx]
    movies_list = sorted(list(enumerate(distances)), reverse=True, key=lambda x: x[1])[1: top_n+1]

    results = []
    for i, score in movies_list:
        title = movies.iloc[i].title
        poster = get_poster_url(title)
        results.append({"title": title, "poster": poster})
    return results

# --- Routes ---
@app.route('/', methods=['GET', 'POST'])
def home():
    recommendations = None
    movie_name = ""
    message = None

    if request.method == "POST":
        movie_name = request.form.get('movie', '').strip()
        if movie_name == "":
            message = "Please enter a movie name."
        else:
            recommendations = recommend(movie_name, top_n=6)
            if not recommendations:
                message = "No movie found. Try a different name or check spelling."

    titles_for_datalist = movies['title'].tolist()[:1000] if hasattr(movies, 'title') else []

    return render_template(
        "index.html",
        data=recommendations,
        movie=movie_name,
        message=message,
        titles=titles_for_datalist
    )

if __name__ == '__main__':
    app.run(debug=True)
