import streamlit as st
import pandas as pd
from src.tmbd import get_poster_url

from src.recommender import recommend, movies


# Page configuration
st.set_page_config(
    page_title="CineMatch",
    page_icon="🎬",
    layout="wide"
)


# Custom CSS
st.markdown("""
<style>

.stApp {
    background-color: #101827;
    color: white;
}

h1 {
    color: #A78BFA;
    text-align: center;
}

.subtitle {
    text-align: center;
    color: #B8C2D1;
    font-size: 18px;
}

.movie-card {
    background-color: #1E293B;
    padding: 15px;
    border-radius: 12px;
    text-align: center;
    margin-bottom: 15px;
}

.movie-title {
    color: white;
    font-size: 17px;
    font-weight: bold;
}

.movie-card {
    background-color: #1E293B;
    padding: 12px;
    border-radius: 12px;
    text-align: center;
}

div[data-testid="stImage"] img {
    border-radius: 10px;
}

.stButton > button {
    background: linear-gradient(90deg, #7C3AED, #4F46E5);
    color: white;
    border: none;
    border-radius: 10px;
    font-weight: bold;
    padding: 12px;
}

.stButton > button:hover {
    border: 1px solid #A78BFA;
    color: white;
}

</style>
""", unsafe_allow_html=True)


# Application heading
st.title("🎬 CineMatch")

st.markdown(
    '<p class="subtitle">Discover your next favourite movie '
    'with Machine Learning</p>',
    unsafe_allow_html=True
)

st.divider()


# Movie selection
st.subheader("Find Movies You'll Love")

movie_list = sorted(movies['title'].dropna().unique())

selected_movie = st.selectbox(
    "Select a movie",
    movie_list
)


# Recommendation button

if st.button("✨ Recommend Movies", use_container_width=True):

    recommendations = recommend(selected_movie)

    if recommendations:
        st.success(f"Movies similar to {selected_movie}")

        st.subheader("🍿 Your Recommendations")

        cols = st.columns(5)

        for i, title in enumerate(recommendations):

            # Find the recommended movie in the dataset
            movie_data = movies[movies["title"] == title].iloc[0]

            movie_id = int(movie_data["id"])
            poster_url = get_poster_url(movie_id)

            release_date = str(movie_data.get("release_date", ""))
            year = release_date[:4] if release_date else "N/A"

            rating = movie_data.get("vote_average", 0)
            rating = float(rating) if pd.notna(rating) else 0

            with cols[i]:

                if poster_url:
                    st.image(
                        poster_url,
                        width="stretch"
                    )
                else:
                    st.markdown(
                        "🎬 Poster unavailable"
                    )

                st.markdown(f"**{title}**")
                st.caption(f"📅 {year}  ·  ⭐ {rating:.1f}/10")

    else:
        st.warning("No recommendations found.")
