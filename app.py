"""AI-Powered Recommendation System Streamlit application.

Run with:
    streamlit run app.py
"""

from __future__ import annotations

import time
from pathlib import Path

import pandas as pd
import streamlit as st

from authentication.auth_service import AuthService
from data.sample_data import create_sample_dataset
from database.db_manager import DatabaseManager
from recommendation.engine import RecommendationContext, RecommendationEngine
from utils.config import APP_NAME, ASSETS_DIR, STYLE_PATH, ensure_project_directories
from utils.exporter import RecommendationExporter
from visualizations.charts import (
    confidence_chart,
    popular_categories_chart,
    top_recommended_chart,
    trending_chart,
    user_activity_chart,
)


st.set_page_config(page_title=APP_NAME, page_icon="AI", layout="wide")


@st.cache_resource(show_spinner=False)
def get_database() -> DatabaseManager:
    return DatabaseManager()


@st.cache_resource(show_spinner=False)
def get_engine(_db: DatabaseManager) -> RecommendationEngine:
    return RecommendationEngine(_db)


@st.cache_resource(show_spinner=False)
def get_exporter() -> RecommendationExporter:
    return RecommendationExporter()


def load_css(path: Path) -> None:
    if path.exists():
        st.markdown(f"<style>{path.read_text(encoding='utf-8')}</style>", unsafe_allow_html=True)


def initialize_session() -> None:
    defaults = {
        "authenticated": False,
        "user": None,
        "current_recommendations": pd.DataFrame(),
        "light_mode": False,
    }
    for key, value in defaults.items():
        st.session_state.setdefault(key, value)


def logout() -> None:
    st.session_state["authenticated"] = False
    st.session_state["user"] = None
    st.session_state["current_recommendations"] = pd.DataFrame()
    st.rerun()


def auth_screen(auth: AuthService) -> None:
    st.markdown(
        """
        <div class="auth-container">
            <div class="auth-hero">
                <div class="app-title" style="font-size: 3.2rem; font-weight: 800; text-align: center;">CINEMATCH AI</div>
                <div class="auth-tagline" style="text-align: center; margin-top: 0.5rem; font-size: 1.15rem; color: #8b96a5;">Your Intelligent Gateway to Cinematic Wonders</div>
            </div>
        """,
        unsafe_allow_html=True,
    )

    login_tab, signup_tab = st.tabs(["Login", "Signup"])
    with login_tab:
        with st.form("login_form"):
            username = st.text_input("Username")
            password = st.text_input("Password", type="password")
            submitted = st.form_submit_button("Login", use_container_width=True)
        if submitted:
            result = auth.login(username, password)
            if result.success:
                st.session_state["authenticated"] = True
                st.session_state["user"] = result.user
                st.success(result.message)
                time.sleep(0.4)
                st.rerun()
            else:
                st.error(result.message)

    with signup_tab:
        with st.form("signup_form"):
            new_username = st.text_input("Create username")
            email = st.text_input("Email")
            new_password = st.text_input("Create password", type="password")
            submitted = st.form_submit_button("Create account", use_container_width=True)
        if submitted:
            result = auth.signup(new_username, email, new_password)
            if result.success:
                st.success(result.message)
            else:
                st.error(result.message)

    st.markdown(
        """
            <div class="auth-features" style="display: grid; grid-template-columns: repeat(3, 1fr); gap: 1.2rem; margin-top: 2rem;">
                <div class="feature-card" style="padding: 1.2rem; text-align: center; border-radius: 14px; background: rgba(20, 20, 35, 0.45); border: 1px solid rgba(212, 168, 83, 0.1);">
                    <div style="font-size: 1.8rem; margin-bottom: 0.4rem;">🎬</div>
                    <div style="font-weight: 700; color: #d4a853; font-size: 0.95rem; text-transform: uppercase; letter-spacing: 0.05em;">Curated Library</div>
                    <div style="font-size: 0.82rem; color: #7a8599; margin-top: 0.3rem; line-height: 1.4;">Thousands of handpicked premium cinematic works.</div>
                </div>
                <div class="feature-card" style="padding: 1.2rem; text-align: center; border-radius: 14px; background: rgba(20, 20, 35, 0.45); border: 1px solid rgba(212, 168, 83, 0.1);">
                    <div style="font-size: 1.8rem; margin-bottom: 0.4rem;">🧠</div>
                    <div style="font-weight: 700; color: #d4a853; font-size: 0.95rem; text-transform: uppercase; letter-spacing: 0.05em;">AI Hybrid Engine</div>
                    <div style="font-size: 0.82rem; color: #7a8599; margin-top: 0.3rem; line-height: 1.4;">Advanced NLP & collaborative filtering vectors.</div>
                </div>
                <div class="feature-card" style="padding: 1.2rem; text-align: center; border-radius: 14px; background: rgba(20, 20, 35, 0.45); border: 1px solid rgba(212, 168, 83, 0.1);">
                    <div style="font-size: 1.8rem; margin-bottom: 0.4rem;">📊</div>
                    <div style="font-weight: 700; color: #d4a853; font-size: 0.95rem; text-transform: uppercase; letter-spacing: 0.05em;">Taste Telemetry</div>
                    <div style="font-size: 0.82rem; color: #7a8599; margin-top: 0.3rem; line-height: 1.4;">Real-time interaction matrix metrics.</div>
                </div>
            </div>
            <div class="auth-footer" style="text-align: center; color: #555568; font-size: 0.8rem; margin-top: 2.2rem; letter-spacing: 0.1em; text-transform: uppercase;">
                Cinematch AI • Premium Entertainment Systems
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def sidebar(engine: RecommendationEngine) -> tuple[str, RecommendationContext, int]:
    user = st.session_state["user"]
    st.sidebar.markdown(
        f"""
        <div class="sidebar-user-card">
            <div style="font-size: 0.72rem; text-transform: uppercase; letter-spacing: 0.08em; color: #7a8599;">Active Session</div>
            <div style="font-weight: 700; font-size: 1.2rem; color: #d4a853; margin-top: 2px; overflow: hidden; text-overflow: ellipsis; white-space: nowrap;">{user['username']}</div>
            <div style="font-size: 0.75rem; color: #7a8599; margin-top: 1px; text-transform: uppercase; letter-spacing: 0.03em;">Role: {user['role']}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )
    st.sidebar.toggle("🌞 Light Mode", key="light_mode")
    if st.sidebar.button("Logout", use_container_width=True):
        logout()

    page = st.sidebar.radio(
        "Navigation",
        ["Recommendations", "Search", "Similar Items", "Dashboard", "History", "Favorites", "Profile", "Admin"],
    )
    if page == "Admin" and user["role"] != "admin":
        page = "Profile"
        st.sidebar.warning("Admin panel is available only for admin users.")

    st.sidebar.divider()
    st.sidebar.subheader("Real-time Filters")
    vector_type = st.sidebar.segmented_control("Vectorizer", ["tfidf", "count"], default="tfidf")
    selected_categories = st.sidebar.multiselect("Categories", engine.categories())
    min_rating = st.sidebar.slider("Minimum rating", 0.0, 10.0, 7.0, 0.1)
    min_year, max_year = int(engine.df["year"].min()), int(engine.df["year"].max())
    year_range = st.sidebar.slider("Release year", min_year, max_year, (min_year, max_year))
    top_n = st.sidebar.slider("Number of results", 5, 25, 10)

    context = RecommendationContext(
        user_id=int(user["id"]),
        vector_type=vector_type,
        categories=selected_categories,
        min_rating=min_rating,
        year_range=year_range,
    )
    return page, context, top_n


def item_card(row: pd.Series, db: DatabaseManager, favorite_ids: set[int], key_prefix: str) -> None:
    item_id = int(row["item_id"])
    confidence = float(row.get("confidence_score", 0))
    rating_val = float(row["rating"])
    stars_num = min(5, max(0, int(round(rating_val / 2.0))))
    stars_html = "★" * stars_num + "☆" * (5 - stars_num)
    tags = "".join(f"<span class='badge'>{part}</span>" for part in str(row["category"]).split())
    st.markdown(
        f"""
        <div class="card">
            <div class="card-title">{row['title']}</div>
            <div class="star-rating">{stars_html} <span style="font-size:0.82rem; font-weight:normal; opacity:0.75;">({rating_val:.1f}/10)</span></div>
            <div class="muted" style="margin-top:0.3rem;">{row['year']} | {row['creator']}</div>
            <div style="margin-top:0.6rem; min-height:48px;">{tags}</div>
            <p class="muted" style="min-height:72px; margin-top:0.6rem; margin-bottom:0.8rem; overflow:hidden; text-overflow:ellipsis; display:-webkit-box; -webkit-line-clamp:3; -webkit-box-orient:vertical;">{row['description']}</p>
            <div class="confidence">Match Confidence: {confidence:.1f}%</div>
            <div class="confidence-bar">
                <div class="confidence-fill" style="width: {confidence}%;"></div>
            </div>
            <div class="muted" style="margin-top:0.6rem; font-size:0.8rem;">Popularity: {int(row['popularity']):,}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )
    col_a, col_b = st.columns(2)
    with col_a:
        if st.button("View", key=f"{key_prefix}_view_{item_id}", use_container_width=True):
            db.log_interaction(st.session_state["user"]["id"], item_id, "view")
            st.toast(f"Added {row['title']} to recently viewed.")
    with col_b:
        is_favorite = item_id in favorite_ids
        label = "Remove" if is_favorite else "Favorite"
        if st.button(label, key=f"{key_prefix}_fav_{item_id}", use_container_width=True):
            if is_favorite:
                db.remove_favorite(st.session_state["user"]["id"], item_id)
            else:
                db.add_favorite(st.session_state["user"]["id"], item_id)
            st.rerun()


def render_cards(items: pd.DataFrame, db: DatabaseManager, key_prefix: str) -> None:
    if items.empty:
        st.info("No items matched the current filters. Try broadening the search or rating range.")
        return
    favorite_ids = db.get_favorite_ids(st.session_state["user"]["id"])
    for start in range(0, len(items), 3):
        cols = st.columns(3)
        for col, (_, row) in zip(cols, items.iloc[start : start + 3].iterrows()):
            with col:
                item_card(row, db, favorite_ids, f"{key_prefix}_{start}")


def recommendation_page(engine: RecommendationEngine, db: DatabaseManager, context: RecommendationContext, top_n: int) -> None:
    st.markdown(
        """
        <div class="hero-banner" style="background: linear-gradient(135deg, rgba(20,20,35,0.75) 0%, rgba(10,10,20,0.85) 100%); border: 1px solid rgba(212, 168, 83, 0.18); border-radius: 16px; padding: 2.2rem 2.5rem; margin-bottom: 2rem; box-shadow: 0 12px 40px rgba(0,0,0,0.5);">
            <div style="font-size: 0.78rem; text-transform: uppercase; letter-spacing: 0.18em; color: #d4a853; font-weight: 700; display: inline-flex; align-items: center; gap: 6px;">
                <span style="height: 8px; width: 8px; background-color: #d4a853; border-radius: 50%; display: inline-block; box-shadow: 0 0 8px #d4a853;"></span>
                AI recommendation engine active
            </div>
            <h1 class="app-title" style="margin: 0.4rem 0 0.6rem 0;">Recommendation Studio</h1>
            <p style="color: #8b96a5; font-size: 1.05rem; margin: 0; max-width: 700px; line-height: 1.5;">
                Welcome to your cinematic dashboard. Toggle models below to get hybrid, personalized, collaborative, trending, or category-based recommendations calibrated in real-time.
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    mode = st.segmented_control(
        "Recommendation mode",
        ["Hybrid", "Personalized", "Collaborative", "Trending", "Category"],
        default="Hybrid",
    )
    with st.spinner("Ranking recommendations..."):
        if mode == "Hybrid":
            recommendations = engine.hybrid(context, top_n)
        elif mode == "Personalized":
            recommendations = engine.personalized(context, top_n)
        elif mode == "Collaborative":
            recommendations = engine.collaborative(context.user_id, top_n)
        elif mode == "Category":
            recommendations = engine.category_recommendations(context.categories or engine.categories(), top_n, context.min_rating)
        else:
            recommendations = engine.trending(top_n)

    st.session_state["current_recommendations"] = recommendations
    metric_cols = st.columns(4)
    metric_cols[0].metric("Results", len(recommendations))
    metric_cols[1].metric("Avg confidence", f"{recommendations['confidence_score'].mean():.1f}%" if not recommendations.empty else "0%")
    metric_cols[2].metric("Avg rating", f"{recommendations['rating'].mean():.1f}" if not recommendations.empty else "0.0")
    metric_cols[3].metric("Mode", mode)
    render_cards(recommendations, db, "rec")


def search_page(engine: RecommendationEngine, db: DatabaseManager) -> None:
    st.markdown(
        """
        <div class="hero-banner" style="background: linear-gradient(135deg, rgba(20,20,35,0.75) 0%, rgba(10,10,20,0.85) 100%); border: 1px solid rgba(212, 168, 83, 0.18); border-radius: 16px; padding: 2.2rem 2.5rem; margin-bottom: 2rem; box-shadow: 0 12px 40px rgba(0,0,0,0.5);">
            <div style="font-size: 0.78rem; text-transform: uppercase; letter-spacing: 0.18em; color: #6366f1; font-weight: 700; display: inline-flex; align-items: center; gap: 6px;">
                <span style="height: 8px; width: 8px; background-color: #6366f1; border-radius: 50%; display: inline-block; box-shadow: 0 0 8px #6366f1;"></span>
                Natural language processing active
            </div>
            <h1 class="app-title" style="margin: 0.4rem 0 0.6rem 0;">Semantic Search</h1>
            <p style="color: #8b96a5; font-size: 1.05rem; margin: 0; max-width: 700px; line-height: 1.5;">
                Describe exactly what you are in the mood for. Our advanced TF-IDF search interprets directors, genres, themes, and concepts seamlessly.
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )
    query = st.text_input("Search movies, creators, actors, themes, or categories", placeholder="Example: AI thriller, space survival, data analytics")
    if query:
        db.add_search(st.session_state["user"]["id"], query)
        results = engine.search(query)
        st.session_state["current_recommendations"] = results
        st.write(f"Found {len(results)} relevant items.")
        render_cards(results, db, "search")
    else:
        st.info("Enter a search query to discover catalog items using TF-IDF similarity.")


def similar_items_page(engine: RecommendationEngine, db: DatabaseManager, top_n: int) -> None:
    st.markdown("<div class='app-title'>Similar Item Suggestions</div>", unsafe_allow_html=True)
    titles = engine.df.sort_values("title")["title"].tolist()
    selected = st.selectbox("Choose an item", titles)
    item_id = int(engine.df.loc[engine.df["title"] == selected, "item_id"].iloc[0])
    method = st.radio("Lookup method", ["Cosine Similarity", "Nearest Neighbors"], horizontal=True)
    if method == "Nearest Neighbors":
        results = engine.nearest_neighbors(item_id, top_n)
    else:
        results = engine.similar_items(item_id, top_n)
    st.session_state["current_recommendations"] = results
    render_cards(results, db, "similar")


def dashboard_page(engine: RecommendationEngine, db: DatabaseManager) -> None:
    st.markdown("<div class='app-title'>Analytics Dashboard</div>", unsafe_allow_html=True)
    interactions = pd.DataFrame(db.get_user_interactions(st.session_state["user"]["id"]))
    global_stats = engine.recommendation_stats()
    trending = engine.trending(12)

    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Catalog items", len(engine.df))
    col2.metric("Your actions", len(interactions))
    col3.metric("Favorites", len(db.get_favorite_ids(st.session_state["user"]["id"])))
    col4.metric("Searches", len(db.get_search_history(st.session_state["user"]["id"], 100)))

    chart_a, chart_b = st.columns(2)
    with chart_a:
        st.plotly_chart(popular_categories_chart(engine.df), use_container_width=True)
        st.plotly_chart(user_activity_chart(interactions), use_container_width=True)
    with chart_b:
        st.plotly_chart(top_recommended_chart(global_stats), use_container_width=True)
        st.plotly_chart(trending_chart(trending), use_container_width=True)

    current = st.session_state.get("current_recommendations", pd.DataFrame())
    if not current.empty:
        st.plotly_chart(confidence_chart(current), use_container_width=True)


def history_page(engine: RecommendationEngine, db: DatabaseManager) -> None:
    st.markdown("<div class='app-title'>Recommendation History</div>", unsafe_allow_html=True)
    user_id = st.session_state["user"]["id"]
    recent_ids = db.get_recently_viewed(user_id, limit=20)
    searches = db.get_search_history(user_id, limit=20)
    st.subheader("Recently Viewed")
    recent = engine.get_items_by_ids(recent_ids)
    if not recent.empty:
        recent["score"] = 1.0
        recent["confidence_score"] = 100.0
    render_cards(recent, db, "history")
    st.subheader("Search History")
    if searches:
        st.dataframe(pd.DataFrame(searches), use_container_width=True, hide_index=True)
    else:
        st.info("No searches recorded yet.")


def favorites_page(engine: RecommendationEngine, db: DatabaseManager) -> None:
    st.markdown("<div class='app-title'>Favorites and Watchlist</div>", unsafe_allow_html=True)
    favorite_ids = db.get_favorite_ids(st.session_state["user"]["id"])
    favorites = engine.get_items_by_ids(favorite_ids)
    if not favorites.empty:
        favorites["score"] = 1.0
        favorites["confidence_score"] = 100.0
    render_cards(favorites, db, "favorites")


def profile_page(db: DatabaseManager, exporter: RecommendationExporter) -> None:
    st.markdown("<div class='app-title'>User Profile</div>", unsafe_allow_html=True)
    user = st.session_state["user"]
    st.write(f"Username: **{user['username']}**")
    st.write(f"Email: **{user['email']}**")
    st.write(f"Role: **{user['role']}**")

    recommendations = st.session_state.get("current_recommendations", pd.DataFrame())
    st.subheader("Export Current Recommendations")
    col1, col2 = st.columns(2)
    with col1:
        if st.button("Export CSV", disabled=recommendations.empty, use_container_width=True):
            path = exporter.to_csv(recommendations, user["username"])
            st.success(f"CSV exported to {path}")
    with col2:
        if st.button("Export PDF", disabled=recommendations.empty, use_container_width=True):
            path = exporter.to_pdf(recommendations, user["username"])
            st.success(f"PDF exported to {path}")

    st.subheader("Account Activity")
    st.json(db.admin_summary() if user["role"] == "admin" else {"your_interactions": len(db.get_user_interactions(user["id"]))})


def admin_page(engine: RecommendationEngine, db: DatabaseManager) -> None:
    st.markdown("<div class='app-title'>Admin Panel</div>", unsafe_allow_html=True)
    summary = db.admin_summary()
    cols = st.columns(4)
    for col, (label, value) in zip(cols, summary.items()):
        col.metric(label.title(), value)

    st.subheader("Catalog Management")
    st.dataframe(engine.df, use_container_width=True, hide_index=True)
    if st.button("Retrain and refresh recommendation cache", use_container_width=True):
        with st.spinner("Training vectorizers and similarity matrices..."):
            engine.train()
        st.success("Recommendation cache rebuilt.")

    st.subheader("All Interactions")
    interactions = pd.DataFrame(db.get_user_interactions())
    if interactions.empty:
        st.info("No interaction data yet.")
    else:
        st.dataframe(interactions.sort_values("created_at", ascending=False), use_container_width=True, hide_index=True)


def main() -> None:
    ensure_project_directories()
    create_sample_dataset()
    initialize_session()
    
    if st.session_state.get("light_mode", False):
        load_css(ASSETS_DIR / "style-light.css")
    else:
        load_css(STYLE_PATH)

    db = get_database()
    auth = AuthService(db)
    engine = get_engine(db)
    exporter = get_exporter()

    if not st.session_state["authenticated"]:
        auth_screen(auth)
        return

    page, context, top_n = sidebar(engine)
    if page == "Recommendations":
        recommendation_page(engine, db, context, top_n)
    elif page == "Search":
        search_page(engine, db)
    elif page == "Similar Items":
        similar_items_page(engine, db, top_n)
    elif page == "Dashboard":
        dashboard_page(engine, db)
    elif page == "History":
        history_page(engine, db)
    elif page == "Favorites":
        favorites_page(engine, db)
    elif page == "Admin":
        admin_page(engine, db)
    else:
        profile_page(db, exporter)


if __name__ == "__main__":
    main()
