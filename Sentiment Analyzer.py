from textblob import TextBlob
import matplotlib.pyplot as plt
import time

# Counters
positive = 0
negative = 0
neutral = 0

# Store history
history = []

# 🎬 Movie Review Simulation Data
movie_reviews = [
    "This movie is amazing! Loved every scene",
    "Worst movie of the year",
    "The acting was fantastic and story was great",
    "Too boring and slow",
    "Fantastic visuals and direction!",
    "Not worth the money",
    "Average movie, nothing special",
    "Mind-blowing performance by the hero",
    "Terrible storyline",
    "Good movie but could be better"
]

# Enable live graph
plt.ion()

print("🎬 Real-Time Movie Sentiment Analyzer Started")
print("Analyzing NEW MOVIE RELEASE reviews...\n")

index = 0

while True:
    # 🎥 Simulate live reviews
    if index < len(movie_reviews):
        text = movie_reviews[index]
        print(f"\n🍿 Review: {text}")
        index += 1
    else:
        text = input("\nEnter your review (or type 'exit'): ")
        if text.lower() == "exit":
            break

    # Save history
    history.append(text)

    # 🔍 Sentiment Analysis
    analysis = TextBlob(text)
    polarity = analysis.sentiment.polarity
    subjectivity = analysis.sentiment.subjectivity

    # 🧠 Print scores
    print(f"Polarity Score: {polarity:.2f}")
    print(f"Subjectivity: {subjectivity:.2f}")

    # 🎯 Classification
    if polarity > 0:
        sentiment = "Positive 😊"
        positive += 1
    elif polarity < 0:
        sentiment = "Negative 😡"
        negative += 1
    else:
        sentiment = "Neutral 😐"
        neutral += 1

    print("➡ Sentiment:", sentiment)

    # 🚨 Alert system
    if negative > positive:
        print("⚠️ ALERT: Movie is receiving negative reviews!")

    # 📊 Update graph
    plt.clf()
    labels = ['Positive', 'Negative', 'Neutral']
    values = [positive, negative, neutral]

    plt.bar(labels, values)
    plt.title("🎬 Live Movie Review Sentiment")
    plt.xlabel("Sentiment Type")
    plt.ylabel("Number of Reviews")
    plt.pause(0.1)

    # 🧾 Show recent reviews
    print("\n📝 Recent Reviews:")
    for msg in history[-5:]:
        print("-", msg)

    # ⏳ Delay for realism
    time.sleep(2)

# 🎯 Final results
print("\n🎯 Final Sentiment Summary:")
print("Positive:", positive)
print("Negative:", negative)
print("Neutral:", neutral)