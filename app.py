"""
Real-Time Social Media Sentiment Analyzer
----------------------------------------
A beginner-friendly Streamlit app that simulates social media (tweet-like) posts,
analyzes each post using VADER sentiment analysis, and updates a live chart.
"""

from __future__ import annotations

import pandas as pd
import streamlit as st
import matplotlib.pyplot as plt
from nltk import download
from nltk.sentiment.vader import SentimentIntensityAnalyzer


# -----------------------------
# Page setup
# -----------------------------
st.set_page_config(
    page_title="Real-Time Social Media Sentiment Analyzer",
    page_icon="💬",
    layout="wide",
)

st.title("💬 Real-Time Social Media Sentiment Analyzer")
st.markdown(
    "Analyze simulated social media posts using **VADER Sentiment Analyzer** "
    "and watch sentiment trends update in real time."
)


# -----------------------------
# VADER setup (safe initialization)
# -----------------------------
@st.cache_resource
def get_analyzer() -> SentimentIntensityAnalyzer:
    """Create and return a VADER analyzer (download lexicon if needed)."""
    try:
        return SentimentIntensityAnalyzer()
    except LookupError:
        # Download VADER lexicon only if missing.
        download("vader_lexicon")
        return SentimentIntensityAnalyzer()


analyzer = get_analyzer()


# -----------------------------
# Session state initialization
# -----------------------------
if "posts" not in st.session_state:
    st.session_state.posts = []


# -----------------------------
# Sentiment helper functions
# -----------------------------
def classify_sentiment(compound_score: float) -> tuple[str, str]:
    """
    Classify sentiment label based on VADER compound score.

    VADER standard thresholds:
    - Positive: compound >= 0.05
    - Negative: compound <= -0.05
    - Neutral: between -0.05 and 0.05
    """
    if compound_score >= 0.05:
        return "Positive", "😊"
    if compound_score <= -0.05:
        return "Negative", "😞"
    return "Neutral", "😐"


def analyze_post(text: str) -> dict[str, object]:
    """Analyze one post and return structured result data."""
    scores = analyzer.polarity_scores(text)
    label, icon = classify_sentiment(scores["compound"])

    return {
        "Post": text,
        "Sentiment": label,
        "Icon": icon,
        "Compound Score": round(scores["compound"], 4),
    }


# -----------------------------
# Input section
# -----------------------------
st.subheader("📝 Enter a Post")
post_text = st.text_area(
    "Type your social media post below:",
    placeholder="Example: I love this new phone update! The camera is amazing.",
    height=120,
)

col_add, col_clear = st.columns([1, 1])

with col_add:
    if st.button("Analyze & Add Post", type="primary", use_container_width=True):
        cleaned_post = post_text.strip()

        if not cleaned_post:
            st.warning("Please enter a post before analyzing.")
        else:
            result = analyze_post(cleaned_post)
            st.session_state.posts.append(result)
            st.success("Post analyzed and added successfully.")

with col_clear:
    if st.button("Clear All Posts", use_container_width=True):
        st.session_state.posts = []
        st.info("All posts have been cleared.")


# -----------------------------
# Display section: table + counts + live chart
# -----------------------------
st.markdown("---")
st.subheader("📊 Sentiment Results")

if st.session_state.posts:
    df = pd.DataFrame(st.session_state.posts)

    # Reorder columns for cleaner display.
    df = df[["Post", "Sentiment", "Icon", "Compound Score"]]

    st.dataframe(df, use_container_width=True, hide_index=True)

    # Count sentiment categories.
    positive_count = int((df["Sentiment"] == "Positive").sum())
    negative_count = int((df["Sentiment"] == "Negative").sum())
    neutral_count = int((df["Sentiment"] == "Neutral").sum())

    # Quick stats cards.
    stat_col1, stat_col2, stat_col3 = st.columns(3)
    stat_col1.metric("😊 Positive", positive_count)
    stat_col2.metric("😞 Negative", negative_count)
    stat_col3.metric("😐 Neutral", neutral_count)

    st.subheader("📈 Real-Time Sentiment Distribution")

    # Create dynamic bar chart that refreshes on each new post.
    labels = ["Positive", "Negative", "Neutral"]
    counts = [positive_count, negative_count, neutral_count]
    colors = ["#2ecc71", "#e74c3c", "#f1c40f"]

    fig, ax = plt.subplots(figsize=(8, 4))
    bars = ax.bar(labels, counts, color=colors)
    ax.set_title("Number of Posts by Sentiment")
    ax.set_xlabel("Sentiment")
    ax.set_ylabel("Count")
    ax.set_ylim(0, max(counts) + 1)

    # Add values above bars for readability.
    for bar, value in zip(bars, counts):
        ax.text(
            bar.get_x() + bar.get_width() / 2,
            bar.get_height() + 0.02,
            str(value),
            ha="center",
            va="bottom",
            fontsize=10,
        )

    st.pyplot(fig)
else:
    st.info("No posts yet. Add a post to see the table and chart update in real time.")


# -----------------------------
# Footer/help section
# -----------------------------
with st.expander("How sentiment classification works"):
    st.write(
        "VADER computes a **compound score** between -1 and +1. "
        "This app classifies posts as:\n"
        "- **Positive** if compound >= 0.05\n"
        "- **Negative** if compound <= -0.05\n"
        "- **Neutral** otherwise"
    )
