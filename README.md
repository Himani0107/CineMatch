# 🎬 CineMatch – Content-Based Movie Recommendation System

Deployed link: https://cinematch-eqpxpzifnvhbd3cn5n9mta.streamlit.app/

**Discover your next favourite movie with Machine Learning!**

CineMatch is a content-based movie recommendation system that suggests movies similar to a user's selected movie using Natural Language Processing (NLP) and machine learning techniques.

Built using Python and Streamlit, CineMatch analyzes movie information, transforms textual features into numerical vectors using TF-IDF, and calculates cosine similarity to identify movies with similar content.

---

## ✨ Features

- **Content-Based Recommendations:** Suggests movies based on similarities in their content.
- **TF-IDF Vectorization:** Converts textual movie features into numerical representations.
- **Cosine Similarity:** Measures similarity between movies to generate recommendations.
- **TMDB API Integration:** Fetches movie posters dynamically.
- **Interactive Interface:** Allows users to select a movie and explore recommendations.
- **Movie Information:** Displays movie posters, release years, and ratings.

---

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Pandas | Data processing and manipulation |
| Scikit-learn | TF-IDF vectorization and similarity calculations |
| Streamlit | Interactive web application |
| TMDB API | Movie poster retrieval |
| NLP | Text-based movie feature processing |

---

## ⚙️ How It Works

CineMatch uses a content-based filtering approach.

**1. Data Preprocessing**

Movie information is loaded and processed to prepare textual features for recommendation.

**2. Feature Extraction using TF-IDF**

TF-IDF (Term Frequency–Inverse Document Frequency) converts movie-related textual information into numerical feature vectors.

The resulting TF-IDF matrix contains 4,803 movie records and 28,390 features.

**3. Similarity Calculation**

Cosine similarity measures the similarity between movie feature vectors.

**4. Recommendation Generation**

When a user selects a movie, the system identifies movies with the highest similarity scores and returns relevant recommendations.

**5. Poster Retrieval**

The TMDB API is used to retrieve movie posters using movie IDs.

---

## 📂 Project Structure

```text
CineMatch/
│
├── data/
│   ├── processed_movies.csv
│   ├── tmdb_5000_credits.csv
│   └── tmdb_5000_movies.csv
│
├── src/
│   ├── preprocessing.py
│   ├── recommender.py
│   └── tmbd.py
│
├── .streamlit/
│   └── secrets.toml
│
├── app.py
├── requirements.txt
├── .gitignore
└── README.md
```

---

## 🚀 Installation and Setup

Follow these steps to run CineMatch locally.

**1. Clone the repository**

```bash
git clone https://github.com/YOUR_USERNAME/CineMatch.git
```

**2. Navigate to the project directory**

```bash
cd CineMatch
```

**3. Create a virtual environment**

```bash
python -m venv venv
```

**4. Activate the virtual environment**

Windows:

```bash
venv\Scripts\activate
```

**5. Install dependencies**

```bash
pip install -r requirements.txt
```

**6. Configure TMDB API Key**

Create an account on [The Movie Database (TMDB)](https://www.themoviedb.org/) and obtain an API key.

Create a file named `secrets.toml` inside the `.streamlit` directory.

Add your API key:

```toml
TMDB_API_KEY = "YOUR_TMDB_API_KEY"
```

**Important:** Never upload your API key or `secrets.toml` file to GitHub.

**7. Run the application**

```bash
streamlit run app.py
```

The application will open in your browser.

---

## 📊 Dataset

CineMatch uses the TMDB 5000 Movie Dataset.

The dataset contains movie metadata used for preprocessing and generating content-based recommendations.

---

## 🔮 Future Improvements

- Improve the user interface and movie discovery experience.
- Add genre-based filtering.
- Display additional movie details and descriptions.
- Improve poster availability and retrieval.
- Deploy the application for public access.

---

## 👩‍💻 Author

**Himani Goel**

B.Tech – Artificial Intelligence and Data Engineering

IIIT Kota

---

⭐ If you find this project interesting, consider giving the repository a star!

**CineMatch – Discover. Explore. Watch.**
