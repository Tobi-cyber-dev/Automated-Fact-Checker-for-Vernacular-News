def check_fact_pipeline(text):
    # Simple logic (you can improve later)
    text_lower = text.lower()

    if "5g" in text_lower:
        return {
            "verdict": "false",
            "confidence": 0.92,
            "matched_claim": "5G does not spread coronavirus",
            "explanation": "Scientific research confirms no link between 5G and viruses."
        }

    elif "earth revolves" in text_lower:
        return {
            "verdict": "true",
            "confidence": 0.95,
            "matched_claim": "Earth revolves around the Sun",
            "explanation": "This is a well-established astronomical fact."
        }

    else:
        return {
            "verdict": "unknown",
            "confidence": 0.50,
            "matched_claim": "No strong match found",
            "explanation": "The system could not verify this claim confidently."
        }