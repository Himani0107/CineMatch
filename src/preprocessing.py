import pandas as pd
import ast

# Load datasets
movies = pd.read_csv("data/tmdb_5000_movies.csv")
credits = pd.read_csv("data/tmdb_5000_credits.csv")


# Extract names from genres and keywords
def extract_names(text):
    result = []

    try:
        items = ast.literal_eval(text)

        for item in items:
            result.append(item['name'])

    except (ValueError, SyntaxError, TypeError):
        pass

    return result


# Extract top 3 actors
def extract_cast(text):
    result = []

    try:
        items = ast.literal_eval(text)

        for item in items[:3]:
            result.append(item['name'])

    except (ValueError, SyntaxError, TypeError):
        pass

    return result


# Extract director
def extract_director(text):
    result = []

    try:
        items = ast.literal_eval(text)

        for item in items:
            if item['job'] == 'Director':
                result.append(item['name'])
                break

    except (ValueError, SyntaxError, TypeError):
        pass

    return result


# Extract useful columns
movies['genres'] = movies['genres'].apply(extract_names)

movies['keywords'] = movies['keywords'].apply(extract_names)

credits['cast'] = credits['cast'].apply(extract_cast)

credits['crew'] = credits['crew'].apply(extract_director)


# Combine credits with movies
credits = credits.rename(columns={'movie_id': 'id'})

movies = movies.merge(credits, on='id')


# Select relevant columns
movies = movies[['id', 'title_x', 'genres',
                 'keywords', 'overview', 'cast', 'crew']]

movies.rename(columns={'title_x': 'title'}, inplace=True)


# Handle missing values
movies.dropna(subset=['title'], inplace=True)
movies['overview'] = movies['overview'].fillna('')

for column in ['genres', 'keywords', 'cast', 'crew']:
    movies[column] = movies[column].apply(
        lambda x: x if isinstance(x, list) else []
    )


# Combine movie features into one text column

def combine_features(row):
    return (
        ' '.join(row['genres']) + ' ' +
        ' '.join(row['keywords']) + ' ' +
        str(row['overview']) + ' ' +
        ' '.join(row['cast']) + ' ' +
        ' '.join(row['crew'])
    )


movies['combined_features'] = movies.apply(
    combine_features,
    axis=1
)


# Save processed data
movies.to_csv("data/processed_movies.csv", index=False)

print("Preprocessing completed successfully!")
print(movies.head())
print("Total movies:", len(movies))
