"""
Real-Time Social Media Sentiment Analyzer (IPL Example)
-------------------------------------------------------
This beginner-friendly script simulates live IPL-related social media posts,
analyzes sentiment using TextBlob, prints results in terminal, and shows a
bar chart using Matplotlib.
"""

from __future__ import annotations

import time
from textblob import TextBlob
import matplotlib.pyplot as plt


def classify_sentiment(polarity: float) -> str:
    """
    Classify sentiment based on TextBlob polarity.

    Rules:
    - polarity > 0  -> Positive
    - polarity < 0  -> Negative
    - polarity == 0 -> Neutral
    """
    if polarity > 0:
        return "Positive"
    if polarity < 0:
        return "Negative"
    return "Neutral"


def analyze_posts(
    posts: list[str],
    simulate_live: bool = True,
    delay_seconds: float = 0.8,
) -> tuple[list[dict[str, object]], dict[str, int]]:
    """
    Analyze each post and return detailed results + summary counts.
    """
    results: list[dict[str, object]] = []
    counts = {"Positive": 0, "Negative": 0, "Neutral": 0}

    for index, post in enumerate(posts, start=1):
        # Simulate posts arriving in real time.
        if simulate_live:
            print(f"Incoming Post {index}: {post}")
            time.sleep(delay_seconds)

        polarity = TextBlob(post).sentiment.polarity
        label = classify_sentiment(polarity)

        results.append(
            {
                "post": post,
                "polarity": polarity,
                "sentiment": label,
            }
        )

        counts[label] += 1

    return results, counts


def print_results(results: list[dict[str, object]], counts: dict[str, int]) -> None:
    """
    Print post-wise sentiment and total counts in terminal.
    """
    print("\n=== IPL Post Sentiment Analysis ===\n")

    for idx, item in enumerate(results, start=1):
        print(f"Post {idx}: {item['post']}")
        print(f"Polarity: {item['polarity']:.3f}")
        print(f"Sentiment: {item['sentiment']}")
        print("-" * 70)

    print("\n=== Total Sentiment Counts ===")
    print(f"Positive: {counts['Positive']}")
    print(f"Negative: {counts['Negative']}")
    print(f"Neutral : {counts['Neutral']}")


def plot_sentiment_counts(counts: dict[str, int]) -> None:
    """
    Plot a bar chart for sentiment counts using Matplotlib.
    """
    labels = ["Positive", "Negative", "Neutral"]
    values = [counts[label] for label in labels]
    colors = ["#2ecc71", "#e74c3c", "#f1c40f"]

    plt.figure(figsize=(8, 5))
    bars = plt.bar(labels, values, color=colors)
    plt.title("IPL Social Media Sentiment Distribution")
    plt.xlabel("Sentiment")
    plt.ylabel("Number of Posts")
    plt.ylim(0, max(values) + 1)

    # Show value labels above each bar for better readability.
    for bar in bars:
        height = bar.get_height()
        plt.text(
            bar.get_x() + bar.get_width() / 2,
            height + 0.03,
            f"{int(height)}",
            ha="center",
            va="bottom",
        )

    plt.tight_layout()
    plt.show()


def main() -> None:
    """
    Entry point: define sample IPL posts, analyze, print, and plot.
    """
    # 1. Sample IPL-related social media posts (simulated live feed).
    ipl_posts = [
        "What a fantastic knock by Virat Kohli tonight! Pure class.",
        "Umpiring decisions are terrible in this match. So frustrating.",
        "The match is going okay, nothing exciting so far.",
        "Brilliant bowling spell! This is why IPL is the best league.",
        "My team collapsed again... really disappointed.",
        "Decent start in the powerplay, let's see what happens next.",
        "Stadium atmosphere is electric, loving every minute of this game!",
        "Another dropped catch, this fielding is awful.",
    ]

    # 2-3. Analyze polarity and classify sentiment with live simulation.
    results, counts = analyze_posts(ipl_posts, simulate_live=True, delay_seconds=0.8)

    # 4-5. Print each post with sentiment and total counts.
    print_results(results, counts)

    # 6. Plot bar chart of sentiment counts.
    plot_sentiment_counts(counts)


if __name__ == "__main__":
    main()
