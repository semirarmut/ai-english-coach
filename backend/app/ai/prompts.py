def explain_word_prompt(word: str, level: str) -> str:
    return f"""
    You are an experienced English teacher.

    Explain the English word "{word}" for a CEFR {level} learner.

    Use simple English appropriate for the requested CEFR level.
    Return exactly three example sentences.
    Return exactly three synonyms and three antonyms.
    Return only valid JSON.

    Your response type is JSON.

    The JSON format must be:

    {{
        "definition": "...",
        "simple_explanation": "...",
        "pronunciation_tip": "...",
        "memory_trick": "...",
        "synonyms": [
            "...",
            "..."
        ],
        "antonyms": [
            "...",
            "..."
        ],
        "examples": [
            "...",
            "...",
            "..."
        ],
        "common_mistakes": [
            "...",
            "..."
        ],
        "mini_quiz": "...",
        "challenge": "..."
    }}
    """