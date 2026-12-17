import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# Load processed movie data
movies = pd.read_csv("data/processed_movies.csv")

# Handle missing values
movies['combined_features'] = (
    movies['combined_features'].fillna('')
)

# TF-IDF Vectorization
tfidf = TfidfVectorizer(stop_words='english')

tfidf_matrix = tfidf.fit_transform(
    movies['combined_features']
)

print("TF-IDF completed successfully!")
print("Matrix shape:", tfidf_matrix.shape)

# Calculate cosine similarity
similarity = cosine_similarity(tfidf_matrix)

print("Cosine similarity calculated successfully!")
print("Similarity matrix shape:", similarity.shape)



def recommend(movie_title):

    # Find matching movie
    matches = movies[
        movies['title'].str.lower() == movie_title.lower()
    ]

    # Check whether movie exists
    if matches.empty:
        print("Movie not found!")
        return []

    movie_index = matches.index[0]

    # Get similarity scores
    distances = similarity[movie_index]

    # Sort by similarity score
    movie_list = sorted(
        enumerate(distances),
        reverse=True,
        key=lambda x: x[1]
    )

    recommendations = []

    for movie in movie_list[1:6]:
        recommendations.append(
            movies.iloc[movie[0]]['title']
        )

    return recommendations


