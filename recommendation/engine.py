"""Machine learning recommendation engine.

This module contains the full recommendation pipeline:
- dataset loading and cleaning
- CountVectorizer and TF-IDF vectorization
- cosine similarity matrices
- nearest-neighbor search
- content, collaborative, and hybrid recommendation strategies
"""

from __future__ import annotations

import pickle
from dataclasses import dataclass
from pathlib import Path
from typing import Iterable

import numpy as np
import pandas as pd
from sklearn.feature_extraction.text import CountVectorizer, TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from sklearn.neighbors import NearestNeighbors
from sklearn.preprocessing import MinMaxScaler

from data.sample_data import create_sample_dataset
from database.db_manager import DatabaseManager
from utils.config import DATASET_PATH, DEFAULT_TOP_N, MODEL_CACHE_PATH, SUPPORTED_VECTOR_TYPES


ACTION_WEIGHTS = {
    "view": 1.0,
    "search_click": 1.5,
    "favorite": 3.0,
    "rate": 2.5,
    "unfavorite": -2.0,
}


@dataclass
class RecommendationContext:
    user_id: int
    vector_type: str = "tfidf"
    categories: list[str] | None = None
    min_rating: float = 0.0
    year_range: tuple[int, int] | None = None


class RecommendationEngine:
    """Production-style recommender with cached vector matrices."""

    def __init__(
        self,
        db: DatabaseManager,
        dataset_path: Path = DATASET_PATH,
        cache_path: Path = MODEL_CACHE_PATH,
    ) -> None:
        self.db = db
        self.dataset_path = Path(dataset_path)
        self.cache_path = Path(cache_path)
        self.cache_path.parent.mkdir(parents=True, exist_ok=True)
        self.df = self._load_dataset()
        self.indices = pd.Series(self.df.index, index=self.df["title"].str.lower()).drop_duplicates()
        self.tfidf_vectorizer: TfidfVectorizer
        self.count_vectorizer: CountVectorizer
        self.tfidf_matrix = None
        self.count_matrix = None
        self.tfidf_similarity = None
        self.count_similarity = None
        self.neighbor_model: NearestNeighbors | None = None
        self._fit_or_load()

    def _load_dataset(self) -> pd.DataFrame:
        if not self.dataset_path.exists():
            df = create_sample_dataset()
        else:
            df = pd.read_csv(self.dataset_path)

        required = {"item_id", "title", "category", "creator", "cast", "description", "year", "rating", "popularity"}
        missing = required.difference(df.columns)
        if missing:
            raise ValueError(f"Dataset is missing required columns: {', '.join(sorted(missing))}")

        df = df.copy()
        text_columns = ["title", "category", "creator", "cast", "description"]
        for column in text_columns:
            df[column] = df[column].fillna("").astype(str)
        df["tags"] = (
            df["title"]
            + " "
            + df["category"]
            + " "
            + df["creator"]
            + " "
            + df["cast"]
            + " "
            + df["description"]
        ).str.lower()
        df["rating"] = pd.to_numeric(df["rating"], errors="coerce").fillna(0.0)
        df["popularity"] = pd.to_numeric(df["popularity"], errors="coerce").fillna(0)
        df["year"] = pd.to_numeric(df["year"], errors="coerce").fillna(0).astype(int)

        scaler = MinMaxScaler()
        df[["rating_norm", "popularity_norm"]] = scaler.fit_transform(df[["rating", "popularity"]])
        return df.sort_values(["popularity", "rating"], ascending=False).reset_index(drop=True)

    def _dataset_signature(self) -> tuple[float, int]:
        stat = self.dataset_path.stat()
        return stat.st_mtime, stat.st_size

    def _fit_or_load(self) -> None:
        """Load cached matrices when possible; otherwise fit the ML pipeline."""
        signature = self._dataset_signature()
        if self.cache_path.exists():
            try:
                with self.cache_path.open("rb") as fh:
                    payload = pickle.load(fh)
                if payload.get("signature") == signature:
                    self.tfidf_vectorizer = payload["tfidf_vectorizer"]
                    self.count_vectorizer = payload["count_vectorizer"]
                    self.tfidf_matrix = payload["tfidf_matrix"]
                    self.count_matrix = payload["count_matrix"]
                    self.tfidf_similarity = payload["tfidf_similarity"]
                    self.count_similarity = payload["count_similarity"]
                    self.neighbor_model = payload["neighbor_model"]
                    return
            except (OSError, pickle.PickleError, KeyError):
                pass
        self.train()

    def train(self) -> None:
        """Train vectorizers, similarity matrices, and nearest-neighbor index."""
        self.tfidf_vectorizer = TfidfVectorizer(stop_words="english", ngram_range=(1, 2), min_df=1)
        self.count_vectorizer = CountVectorizer(stop_words="english", max_features=5000)
        self.tfidf_matrix = self.tfidf_vectorizer.fit_transform(self.df["tags"])
        self.count_matrix = self.count_vectorizer.fit_transform(self.df["tags"])
        self.tfidf_similarity = cosine_similarity(self.tfidf_matrix)
        self.count_similarity = cosine_similarity(self.count_matrix)
        self.neighbor_model = NearestNeighbors(metric="cosine", algorithm="brute")
        self.neighbor_model.fit(self.tfidf_matrix)

        payload = {
            "signature": self._dataset_signature(),
            "tfidf_vectorizer": self.tfidf_vectorizer,
            "count_vectorizer": self.count_vectorizer,
            "tfidf_matrix": self.tfidf_matrix,
            "count_matrix": self.count_matrix,
            "tfidf_similarity": self.tfidf_similarity,
            "count_similarity": self.count_similarity,
            "neighbor_model": self.neighbor_model,
        }
        with self.cache_path.open("wb") as fh:
            pickle.dump(payload, fh)

    def categories(self) -> list[str]:
        tokens = set()
        for value in self.df["category"]:
            tokens.update(part.strip() for part in str(value).split() if part.strip())
        return sorted(tokens)

    def _similarity_matrix(self, vector_type: str) -> np.ndarray:
        if vector_type not in SUPPORTED_VECTOR_TYPES:
            vector_type = "tfidf"
        return self.count_similarity if vector_type == "count" else self.tfidf_similarity

    def _item_index(self, item_id: int) -> int | None:
        matches = self.df.index[self.df["item_id"] == int(item_id)].tolist()
        return int(matches[0]) if matches else None

    def _apply_filters(
        self,
        frame: pd.DataFrame,
        categories: Iterable[str] | None = None,
        min_rating: float = 0.0,
        year_range: tuple[int, int] | None = None,
    ) -> pd.DataFrame:
        result = frame.copy()
        if categories:
            selected = [category.lower() for category in categories]
            result = result[
                result["category"].str.lower().apply(lambda text: any(cat in text for cat in selected))
            ]
        if min_rating:
            result = result[result["rating"] >= float(min_rating)]
        if year_range:
            start, end = year_range
            result = result[(result["year"] >= int(start)) & (result["year"] <= int(end))]
        return result

    @staticmethod
    def _with_confidence(frame: pd.DataFrame, score_column: str = "score") -> pd.DataFrame:
        result = frame.copy()
        if result.empty:
            result["confidence_score"] = []
            return result
        max_score = max(float(result[score_column].max()), 1e-9)
        result["confidence_score"] = (result[score_column] / max_score * 100).clip(5, 100).round(1)
        return result

    def search(self, query: str, top_n: int = 20) -> pd.DataFrame:
        """Search catalog text using TF-IDF query similarity."""
        query = query.strip().lower()
        if not query:
            return self.df.head(0)
        query_vector = self.tfidf_vectorizer.transform([query])
        scores = cosine_similarity(query_vector, self.tfidf_matrix).flatten()
        best = scores.argsort()[::-1][:top_n]
        result = self.df.iloc[best].copy()
        result["score"] = scores[best]
        result = result[result["score"] > 0]
        return self._with_confidence(result, "score")

    def similar_items(self, item_id: int, top_n: int = DEFAULT_TOP_N, vector_type: str = "tfidf") -> pd.DataFrame:
        """Return nearest content neighbors for a selected item."""
        idx = self._item_index(item_id)
        if idx is None:
            return self.df.head(0)
        similarity = self._similarity_matrix(vector_type)
        scores = list(enumerate(similarity[idx]))
        scores = sorted(scores, key=lambda item: item[1], reverse=True)
        scores = [item for item in scores if item[0] != idx][:top_n]
        indices = [item[0] for item in scores]
        result = self.df.iloc[indices].copy()
        result["score"] = [item[1] for item in scores]
        return self._with_confidence(result, "score")

    def nearest_neighbors(self, item_id: int, top_n: int = DEFAULT_TOP_N) -> pd.DataFrame:
        """NearestNeighbors implementation for fast lookup demonstrations."""
        idx = self._item_index(item_id)
        if idx is None or self.neighbor_model is None:
            return self.df.head(0)
        distances, indices = self.neighbor_model.kneighbors(self.tfidf_matrix[idx], n_neighbors=top_n + 1)
        item_indices = indices.flatten()[1:]
        result = self.df.iloc[item_indices].copy()
        result["score"] = 1 - distances.flatten()[1:]
        return self._with_confidence(result, "score")

    def trending(self, top_n: int = DEFAULT_TOP_N) -> pd.DataFrame:
        """Rank items by popularity, rating, and recent platform interactions."""
        interactions = pd.DataFrame(self.db.get_user_interactions())
        frame = self.df.copy()
        if not interactions.empty:
            item_activity = interactions.groupby("item_id").size().rename("activity").reset_index()
            frame = frame.merge(item_activity, on="item_id", how="left")
        else:
            frame["activity"] = 0
        frame["activity"] = frame["activity"].fillna(0)
        frame["score"] = (
            frame["popularity_norm"] * 0.5
            + frame["rating_norm"] * 0.35
            + (frame["activity"] / max(frame["activity"].max(), 1)) * 0.15
        )
        result = frame.sort_values("score", ascending=False).head(top_n)
        return self._with_confidence(result, "score")

    def category_recommendations(
        self, categories: list[str], top_n: int = DEFAULT_TOP_N, min_rating: float = 0.0
    ) -> pd.DataFrame:
        frame = self._apply_filters(self.df, categories=categories, min_rating=min_rating)
        frame = frame.copy()
        frame["score"] = frame["rating_norm"] * 0.6 + frame["popularity_norm"] * 0.4
        return self._with_confidence(frame.sort_values("score", ascending=False).head(top_n), "score")

    def collaborative(self, user_id: int, top_n: int = DEFAULT_TOP_N) -> pd.DataFrame:
        """Simple user-user collaborative filtering from implicit feedback."""
        interactions = pd.DataFrame(self.db.get_user_interactions())
        if interactions.empty or user_id not in interactions["user_id"].unique():
            return self.trending(top_n)

        interactions["weight"] = interactions["action"].map(ACTION_WEIGHTS).fillna(0.5)
        interactions["rating_value"] = interactions["rating"].fillna(0) / 5.0
        interactions["preference"] = interactions["weight"] + interactions["rating_value"]
        matrix = interactions.pivot_table(
            index="user_id", columns="item_id", values="preference", aggfunc="sum", fill_value=0
        )
        if user_id not in matrix.index or len(matrix.index) < 2:
            return self.trending(top_n)

        user_vector = matrix.loc[[user_id]]
        similarities = cosine_similarity(user_vector, matrix)[0]
        similar_users = pd.Series(similarities, index=matrix.index).drop(user_id).sort_values(ascending=False)
        seen_items = set(matrix.columns[matrix.loc[user_id] > 0])
        weighted_scores = matrix.loc[similar_users.index].T.dot(similar_users)
        recommendations = weighted_scores.drop(labels=list(seen_items), errors="ignore").sort_values(ascending=False)
        if recommendations.empty or recommendations.max() <= 0:
            return self.trending(top_n)

        result = self.df[self.df["item_id"].isin(recommendations.head(top_n).index)].copy()
        score_map = recommendations.to_dict()
        result["score"] = result["item_id"].map(score_map).fillna(0)
        return self._with_confidence(result.sort_values("score", ascending=False), "score")

    def personalized(self, context: RecommendationContext, top_n: int = DEFAULT_TOP_N) -> pd.DataFrame:
        """Content-based personalization from the user's recent views and favorites."""
        recent_ids = self.db.get_recently_viewed(context.user_id, limit=8)
        favorite_ids = list(self.db.get_favorite_ids(context.user_id))
        seed_ids = favorite_ids + recent_ids
        if not seed_ids:
            return self.trending(top_n)

        similarity = self._similarity_matrix(context.vector_type)
        candidate_scores: dict[int, float] = {}
        for rank, item_id in enumerate(seed_ids):
            idx = self._item_index(item_id)
            if idx is None:
                continue
            seed_weight = 1.3 if item_id in favorite_ids else 1.0
            freshness_weight = 1 / (rank + 1)
            for candidate_idx, score in enumerate(similarity[idx]):
                candidate_id = int(self.df.iloc[candidate_idx]["item_id"])
                if candidate_id in seed_ids:
                    continue
                candidate_scores[candidate_id] = candidate_scores.get(candidate_id, 0.0) + float(score) * seed_weight * freshness_weight

        if not candidate_scores:
            return self.trending(top_n)

        frame = self.df[self.df["item_id"].isin(candidate_scores.keys())].copy()
        frame["score"] = frame["item_id"].map(candidate_scores).fillna(0)
        frame["score"] = frame["score"] * 0.75 + frame["rating_norm"] * 0.15 + frame["popularity_norm"] * 0.10
        frame = self._apply_filters(frame, context.categories, context.min_rating, context.year_range)
        return self._with_confidence(frame.sort_values("score", ascending=False).head(top_n), "score")

    def hybrid(self, context: RecommendationContext, top_n: int = DEFAULT_TOP_N) -> pd.DataFrame:
        """Blend content personalization, collaborative filtering, and trending score."""
        content = self.personalized(context, top_n=top_n * 2)
        collab = self.collaborative(context.user_id, top_n=top_n * 2)
        trend = self.trending(top_n=top_n * 2)

        score_frame = self.df[["item_id"]].copy()
        score_frame["content_score"] = score_frame["item_id"].map(
            dict(zip(content["item_id"], content.get("confidence_score", pd.Series(dtype=float))))
        ).fillna(0)
        score_frame["collab_score"] = score_frame["item_id"].map(
            dict(zip(collab["item_id"], collab.get("confidence_score", pd.Series(dtype=float))))
        ).fillna(0)
        score_frame["trend_score"] = score_frame["item_id"].map(
            dict(zip(trend["item_id"], trend.get("confidence_score", pd.Series(dtype=float))))
        ).fillna(0)
        score_frame["score"] = (
            score_frame["content_score"] * 0.55
            + score_frame["collab_score"] * 0.25
            + score_frame["trend_score"] * 0.20
        )

        seen = set(self.db.get_recently_viewed(context.user_id, limit=100)) | self.db.get_favorite_ids(context.user_id)
        score_frame = score_frame[~score_frame["item_id"].isin(seen)]
        frame = self.df.merge(score_frame[["item_id", "score"]], on="item_id", how="inner")
        frame = self._apply_filters(frame, context.categories, context.min_rating, context.year_range)
        frame = frame[frame["score"] > 0].sort_values("score", ascending=False).head(top_n)
        if frame.empty:
            frame = self.trending(top_n)
        return self._with_confidence(frame, "score")

    def get_items_by_ids(self, item_ids: Iterable[int]) -> pd.DataFrame:
        return self.df[self.df["item_id"].isin([int(item_id) for item_id in item_ids])].copy()

    def recommendation_stats(self) -> pd.DataFrame:
        interactions = pd.DataFrame(self.db.get_user_interactions())
        if interactions.empty:
            frame = self.df[["item_id", "title", "category"]].copy()
            frame["recommendations"] = 0
            return frame.head(10)
        counts = interactions.groupby("item_id").size().rename("recommendations").reset_index()
        return (
            self.df[["item_id", "title", "category"]]
            .merge(counts, on="item_id", how="left")
            .fillna({"recommendations": 0})
            .sort_values("recommendations", ascending=False)
        )
