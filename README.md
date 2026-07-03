# AI-Powered Recommendation System

A complete Python-only intelligent recommendation platform built with Streamlit, SQLite, Pandas, NumPy, Scikit-learn, Plotly, Matplotlib, Pickle, and Requests.

The project demonstrates a resume-ready recommendation system with authentication, content-based filtering, collaborative filtering, hybrid ranking, recommendation caching, analytics, favorites, search history, exports, and an admin panel.

## Features

- Secure signup, login, logout, password hashing, and Streamlit session handling
- SQLite storage for users, interactions, favorites, watchlist, and search history
- Content-based filtering with TF-IDF, CountVectorizer, cosine similarity, and nearest neighbors
- Collaborative filtering from implicit user feedback
- Hybrid recommendation ranking from content, collaboration, and trending signals
- Trending, category-based, personalized, similar-item, and semantic search recommendations
- Confidence scores, dynamic filters, recently viewed items, favorites, and watchlist
- Streamlit dark dashboard with cards, sidebar navigation, metrics, and charts
- Admin panel with platform metrics, interaction data, catalog view, and model retraining
- CSV and PDF recommendation exports
- Automatic sample movie dataset generation if `data/movies.csv` is missing

## Project Structure

```text
movie/
├── app.py
├── requirements.txt
├── README.md
├── assets/
│   └── style.css
├── authentication/
│   ├── __init__.py
│   └── auth_service.py
├── data/
│   ├── __init__.py
│   ├── movies.csv
│   └── sample_data.py
├── database/
│   ├── __init__.py
│   ├── db_manager.py
│   └── schema.sql
├── exports/
├── models/
├── recommendation/
│   ├── __init__.py
│   └── engine.py
├── utils/
│   ├── __init__.py
│   ├── config.py
│   └── exporter.py
└── visualizations/
    ├── __init__.py
    └── charts.py
```

## Setup

1. Create and activate a virtual environment.

```bash
python -m venv .venv
.venv\Scripts\activate
```

2. Install dependencies.

```bash
pip install -r requirements.txt
```

3. Run the Streamlit app.

```bash
streamlit run app.py
```

4. Open the local Streamlit URL shown in the terminal.

## Usage

- Create a new user from the Signup tab.
- Login and browse recommendations from the sidebar.
- Use `View` to add items to recently viewed history.
- Use `Favorite` to add items to the watchlist.
- Try Search with prompts like `AI thriller`, `space survival`, or `data analytics`.
- Export current recommendations from the Profile page.
- Create a username named `admin` to access the Admin panel.

## Machine Learning Design

The recommendation engine trains and caches:

- `TfidfVectorizer` for semantic text similarity
- `CountVectorizer` for token-count similarity
- `cosine_similarity` matrices for fast item-to-item lookup
- `NearestNeighbors` for nearest item search
- implicit collaborative filtering using user interaction weights
- hybrid ranker combining content, collaborative, and trending scores

The cache is saved to `models/recommendation_cache.pkl` and rebuilt automatically when the dataset changes or manually from the Admin panel.

## Database

SQLite is used for local persistence. The database file is created at:

```text
database/recommendation_platform.db
```

The schema is documented in `database/schema.sql` and initialized automatically by `database/db_manager.py`.

## Dataset

The project ships with a sample movie catalog. If `data/movies.csv` is deleted, the app recreates it automatically using `data/sample_data.py`.

To replace the dataset, keep these columns:

```text
item_id,title,category,creator,cast,description,year,rating,popularity
```

## Notes

- The project uses only Python technologies.
- The UI is implemented entirely in Streamlit.
- No JavaScript, React, Node.js, or external frontend frameworks are required.
