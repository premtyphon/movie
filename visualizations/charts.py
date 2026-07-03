"""Plotly charts with cinematic movie-industry styling."""

from __future__ import annotations

import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import plotly.io as pio


# ── Cinematic Plotly template ──────────────────────────────────────
_CINEMA_COLORS = [
    "#d4a853",  # gold
    "#6366f1",  # indigo
    "#a78bfa",  # lavender
    "#f472b6",  # pink
    "#34d399",  # emerald
    "#38bdf8",  # sky
    "#fb923c",  # orange
    "#c084fc",  # purple
    "#facc15",  # yellow
    "#94a3b8",  # slate
]

_cinema_template = go.layout.Template()
_cinema_template.layout = go.Layout(
    paper_bgcolor="rgba(0,0,0,0)",
    plot_bgcolor="rgba(0,0,0,0)",
    font=dict(family="Inter, sans-serif", color="#c8c8d5", size=13),
    title=dict(font=dict(family="Outfit, sans-serif", size=20, color="#e8e8f0")),
    colorway=_CINEMA_COLORS,
    xaxis=dict(
        gridcolor="rgba(212,168,83,0.08)",
        zerolinecolor="rgba(212,168,83,0.12)",
        title_font=dict(color="#a0a0b0"),
        tickfont=dict(color="#8b96a5"),
    ),
    yaxis=dict(
        gridcolor="rgba(212,168,83,0.08)",
        zerolinecolor="rgba(212,168,83,0.12)",
        title_font=dict(color="#a0a0b0"),
        tickfont=dict(color="#8b96a5"),
    ),
    legend=dict(font=dict(color="#a0a0b0")),
    hoverlabel=dict(
        bgcolor="rgba(15,15,28,0.9)",
        font_color="#e8e8f0",
        font_size=13,
        bordercolor="rgba(212,168,83,0.3)",
    ),
)

pio.templates["cinema"] = _cinema_template
PLOT_TEMPLATE = "cinema"


def popular_categories_chart(items: pd.DataFrame):
    category_counts = (
        items.assign(category_token=items["category"].str.split())
        .explode("category_token")
        .groupby("category_token")
        .size()
        .reset_index(name="count")
        .sort_values("count", ascending=False)
        .head(12)
    )
    fig = px.bar(
        category_counts,
        x="category_token",
        y="count",
        template=PLOT_TEMPLATE,
        title="Popular Categories",
        labels={"category_token": "Category", "count": "Items"},
        color_discrete_sequence=["#d4a853"],
    )
    fig.update_traces(marker_line_width=0, opacity=0.9)
    return fig


def top_recommended_chart(stats: pd.DataFrame):
    frame = stats.head(10).sort_values("recommendations")
    fig = px.bar(
        frame,
        x="recommendations",
        y="title",
        orientation="h",
        template=PLOT_TEMPLATE,
        title="Most Recommended / Interacted Items",
        labels={"recommendations": "Activity", "title": "Item"},
        color_discrete_sequence=["#6366f1"],
    )
    fig.update_traces(marker_line_width=0, opacity=0.9)
    return fig


def user_activity_chart(interactions: pd.DataFrame):
    if interactions.empty:
        fig = go.Figure()
        fig.update_layout(template=PLOT_TEMPLATE, title="User Activity")
        return fig
    interactions = interactions.copy()
    interactions["created_at"] = pd.to_datetime(interactions["created_at"], errors="coerce")
    activity = (
        interactions.dropna(subset=["created_at"])
        .set_index("created_at")
        .resample("D")
        .size()
        .reset_index(name="activity")
    )
    fig = px.line(
        activity,
        x="created_at",
        y="activity",
        markers=True,
        template=PLOT_TEMPLATE,
        title="User Activity Over Time",
        labels={"created_at": "Date", "activity": "Actions"},
        color_discrete_sequence=["#d4a853"],
    )
    fig.update_traces(line_width=3, marker_size=8)
    return fig


def confidence_chart(recommendations: pd.DataFrame):
    frame = recommendations.head(10).sort_values("confidence_score")
    fig = px.bar(
        frame,
        x="confidence_score",
        y="title",
        orientation="h",
        template=PLOT_TEMPLATE,
        title="Recommendation Confidence",
        labels={"confidence_score": "Confidence (%)", "title": "Recommended Item"},
        range_x=[0, 100],
        color_discrete_sequence=["#a78bfa"],
    )
    fig.update_traces(marker_line_width=0, opacity=0.9)
    return fig


def trending_chart(trending: pd.DataFrame):
    fig = px.scatter(
        trending,
        x="rating",
        y="popularity",
        size="confidence_score",
        color="category",
        hover_name="title",
        template=PLOT_TEMPLATE,
        title="Trending Items: Rating vs Popularity",
    )
    fig.update_traces(marker=dict(line=dict(width=1, color="rgba(212,168,83,0.3)")))
    return fig
