from textblob import TextBlob


def analyze_sentiment(text):
    """
    Analyzes sentiment of customer review.
    """

    blob = TextBlob(text)

    polarity = blob.sentiment.polarity

    if polarity > 0:
        sentiment = "Positive"
    elif polarity < 0:
        sentiment = "Negative"
    else:
        sentiment = "Neutral"

    confidence = round(abs(polarity), 2)

    return sentiment, confidence


def main():
    print("\n===== SENTIMENT ANALYZER =====\n")

    review = input("Enter customer review: ")

    sentiment, confidence = analyze_sentiment(review)

    print("\n===== RESULT =====")
    print(f"Sentiment : {sentiment}")
    print(f"Confidence: {confidence}")


if __name__ == "__main__":
    main()