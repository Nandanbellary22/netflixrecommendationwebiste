import streamlit as st
from app.recommender import get_recommendations, movies
from app.sentiment import classify_mood, MOOD_GENRES, EMOJI_TO_MOOD
import datetime

st.set_page_config(page_title="Personalized Netflix Recommendation Engine", page_icon="🎬", layout="wide")

# ---- Title ----
st.markdown("""
<h1 style='text-align: center; color: #E50914; font-family:Arial, Helvetica, sans-serif;'>
🎬 Personalized Netflix Recommendation Engine
</h1>
""", unsafe_allow_html=True)

# ---- CSS for Netflix-style red cards and mood badges ----
st.markdown("""
<style>
body {
    background: linear-gradient(to right, #FFEFEF, #FFF5F5);
    color: #333333;
    font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
}
.recommend-card {
    background: linear-gradient(135deg, #E50914, #FF6F61);
    padding: 18px;
    border-radius: 12px;
    margin-bottom: 20px;
    text-align: center;
    color: white;
    box-shadow: 0px 4px 12px rgba(0,0,0,0.3);
    transition: transform 0.2s, box-shadow 0.2s;
}
.recommend-card:hover {
    transform: translateY(-3px);
    box-shadow: 0px 8px 20px rgba(0,0,0,0.4);
}
.movie-title {
    font-size: 18px;
    font-weight: bold;
    margin-bottom: 6px;
    color: #FFD700;
}
.movie-genres {
    font-size: 14px;
    color: #FFEB99;
    margin-bottom: 5px;
}
.movie-info {
    font-size: 13px;
    color: #FFE4B5;
}
.mood-badge {
    display: inline-block;
    padding: 4px 10px;
    font-size: 12px;
    border-radius: 10px;
    color: white;
    margin-bottom: 5px;
    font-weight: bold;
}
.mood-uplifting { background-color: #FFB74D; }
.mood-romantic { background-color: #F06292; }
.mood-thrilling { background-color: #BA68C8; }
.mood-comedy { background-color: #FFD54F; }
.mood-drama { background-color: #64B5F6; }
</style>
""", unsafe_allow_html=True)

# ---- Mood selection ----
emoji = st.radio(
    "💡 Select your current mood:",
    list(EMOJI_TO_MOOD.keys()),
    format_func=lambda x: f"{x} {EMOJI_TO_MOOD[x].capitalize()}",
    horizontal=True
)
mood_label = classify_mood(emoji)

# ---- Dependent dropdown for genres ----
available_genres = MOOD_GENRES.get(mood_label, [])
selected_genres = st.multiselect(
    f"Select specific genres for '{mood_label}' mood:",
    options=available_genres,
    default=available_genres
)

# ---- Optional reference movie ----
ref_movie = st.selectbox("🎥 Pick a reference movie (optional):", [""] + movies["title"].tolist())
ref_movie = ref_movie if ref_movie else None

# ---- Number of recommendations ----
top_n = st.slider("🔢 How many recommendations?", 4, 12, 8)

# ---- Time-of-day ----
hour = datetime.datetime.now().hour
tod = "morning" if hour < 12 else "afternoon" if hour < 18 else "evening"
st.markdown(f"🌅 **Good {tod.capitalize()}!** Recommendations are tailored for this time of day.")

# ---- Get Recommendations ----
if st.button("🚀 Get Recommendations"):
    recs = get_recommendations(
        mood=mood_label,
        time_of_day=tod,
        title=ref_movie,
        top_n=top_n,
        allowed_genres=selected_genres
    )

    st.subheader("🍿 Your Recommendations:")
    cols = st.columns(4)
    for i, rec in enumerate(recs):
        with cols[i % 4]:
            with st.container():
                st.markdown("<div class='recommend-card'>", unsafe_allow_html=True)
                st.markdown(f"<div class='mood-badge mood-{mood_label}'>{mood_label.capitalize()}</div>", unsafe_allow_html=True)
                st.markdown(f"<div class='movie-title'>{rec['title']}</div>", unsafe_allow_html=True)
                st.markdown(f"<div class='movie-genres'>{rec['genres']}</div>", unsafe_allow_html=True)
                st.markdown(f"<div class='movie-info'>Perfect for a {mood_label} mood this {tod}!</div>", unsafe_allow_html=True)
                st.markdown("</div>", unsafe_allow_html=True)
