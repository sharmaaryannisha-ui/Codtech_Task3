import pandas as pd
from textblob import TextBlob

# Load dataset
df = pd.read_csv("reviews.csv")

# Function to classify sentiment
def get_sentiment(review):
    polarity = TextBlob(review).sentiment.polarity

    if polarity > 0:
        return "Positive"
    elif polarity < 0:
        return "Negative"
    else:
        return "Neutral"

# Apply sentiment analysis
df["Sentiment"] = df["Review"].apply(get_sentiment)

# Display results
print("\nSentiment Analysis Result\n")
print(df)

# Count sentiments
print("\nSummary")
print(df["Sentiment"].value_counts())

# Save results
df.to_csv("sentiment_result.csv", index=False)

print("\nResults saved as sentiment_result.csv")