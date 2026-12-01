def detect_hype(text):

    hype_words = [
        "get rich quick",
        "guaranteed job",
        "guaranteed placement",
        "10 ai tools that will get you a job",
        "become a millionaire",
        "earn money fast",
        "secret trick",
        "100% guaranteed",
        "instant success",
        "no skills required"
    ]

    text = text.lower()

    detected = []

    for phrase in hype_words:
        if phrase in text:
            detected.append(phrase)

    if detected:
        return {
            "is_hype": True,
            "hype_score": min(10, len(detected) * 3),
            "detected_phrases": detected
        }

    return {
        "is_hype": False,
        "hype_score": 0,
        "detected_phrases": []
    }