def detect_intent(question: str):
    summary_keywords = ["summarize", "summary", "overview", "explain article"]

    if any(word in question.lower() for word in summary_keywords):
        return "summary"

    return "qa"