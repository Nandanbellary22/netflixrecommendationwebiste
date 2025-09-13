# ---- Mood → genres mapping ----
MOOD_GENRES = {
    "uplifting": ["Adventure", "Animation", "Family", "Fantasy"],
    "romantic": ["Romance", "Romantic Comedy"],
    "thrilling": ["Thriller", "Action", "Crime", "Mystery", "Horror"],
    "comedy": ["Comedy", "Musical"],
    "drama": ["Drama", "Biography", "History", "War"]
}

# ---- Emoji → mood mapping ----
EMOJI_TO_MOOD = {
    "😊": "uplifting",
    "❤️": "romantic",
    "😱": "thrilling",
    "😂": "comedy",
    "🎭": "drama"
}

def classify_mood(mood_input: str) -> str:
    """Convert emoji selection to mood key."""
    return EMOJI_TO_MOOD.get(mood_input, "uplifting")
