import os
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# ==== Load Data ====
DATA_PATH = os.path.join(os.path.dirname(__file__), "..", "data")
movies = pd.read_csv(os.path.join(DATA_PATH, "movies.csv"))

# Ensure genres column exists
if "genres" not in movies.columns:
    movies["genres"] = ""

# ---- Content-based TF-IDF ----
movies["features"] = movies["genres"].fillna("")
tfidf = TfidfVectorizer(stop_words="english")
tfidf_matrix = tfidf.fit_transform(movies["features"])
cosine_sim = cosine_similarity(tfidf_matrix, tfidf_matrix)
indices = pd.Series(movies.index, index=movies["title"].str.lower()).drop_duplicates()

# ---- Recommendation Function ----
def get_recommendations(mood, time_of_day, title=None, top_n=8, allowed_genres=None):
    from app.sentiment import MOOD_GENRES

    # Handle title
    if not title or title.lower() not in indices:
        idx = 0
    else:
        idx = indices[title.lower()]

    # Similarity scores
    sim_scores = list(enumerate(cosine_sim[idx]))
    sim_scores = sorted(sim_scores, key=lambda x: x[1], reverse=True)[1:top_n*5]
    movie_indices = [i[0] for i in sim_scores]
    recs = movies.iloc[movie_indices]

    # Mood filter based on allowed genres
    mood_genres = "|".join(MOOD_GENRES.get(mood, []))
    if mood_genres:
        recs = recs[recs["genres"].str.contains(mood_genres, na=False)]

    # Additional user-selected genres filter
    if allowed_genres:
        genre_pattern = "|".join(allowed_genres)
        recs = recs[recs["genres"].str.contains(genre_pattern, na=False)]

    # Time-of-day limit
    time_limits = {"morning": 3, "afternoon": 5, "evening": 8}
    recs = recs.head(min(time_limits.get(time_of_day, top_n), top_n))

    # Build results
    results = []
    for _, row in recs.iterrows():
        results.append({
            "title": row["title"],
            "genres": row.get("genres", "").replace("|", ", "),
        })
    return results
