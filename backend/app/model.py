from transformers import pipeline

# -------------------------------
# Sentiment analysis
# -------------------------------
# Hugging Face pre-trained sentiment model
sentiment_analyzer = pipeline("sentiment-analysis")

# -------------------------------
# Response generator (ML-based)
# -------------------------------
# Use a stronger model for better recommendations
response_generator = pipeline(
    "text2text-generation",
    model="google/flan-t5-base"
)

# -------------------------------
# Keywords for urgency
# -------------------------------
HIGH_URGENCY_KEYWORDS = [
    "crash", "broken", "refund", "terrible", "unusable", "fraud", "disappointed", "angry"
]

MEDIUM_URGENCY_KEYWORDS = [
    "slow", "bug", "issue", "confusing", "problem", "delayed"
]

# -------------------------------
# Analyze text function
# -------------------------------
def analyze_text(text: str):
    # Sentiment prediction
    result = sentiment_analyzer(text)[0]
    label = result["label"]
    score = float(result["score"])

    # -------------------------------
    # Determine urgency
    # -------------------------------
    urgency = "LOW"  # default

    if label == "NEGATIVE":
        if score > 0.95:
            urgency = "HIGH"
        elif score > 0.90:
            urgency = "MEDIUM"

        text_lower = text.lower()
        if any(word in text_lower for word in HIGH_URGENCY_KEYWORDS):
            urgency = "HIGH"
        elif any(word in text_lower for word in MEDIUM_URGENCY_KEYWORDS) and urgency != "HIGH":
            urgency = "MEDIUM"
    elif label == "POSITIVE":
        urgency = "LOW"

    # -------------------------------
    # Generate recommended response (ML)
    # -------------------------------
    prompt = f"""
    You are a helpful customer support assistant.
    A customer wrote: "{text}"
    The sentiment is {label} and the urgency level is {urgency}.
    Write a professional, polite, and helpful response addressing their concern.
    """

    recommendation_result = response_generator(
        prompt,
        max_length=100,
        do_sample=True,
        top_p=0.9,
        temperature=0.7
    )
    recommendation = recommendation_result[0]["generated_text"].strip()

    return {
        "label": label,
        "score": score,
        "urgency": urgency,
        "recommendation": recommendation
    }

# -------------------------------
# Optional test block
# -------------------------------
if __name__ == "__main__":
    test_review = "The app keeps crashing and it is very frustrating!"
    result = analyze_text(test_review)
    print(result)
