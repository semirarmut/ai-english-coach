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

def check_sentence_prompt(
    word: str,
    sentence: str,
    level: str,
):
    return f"""
    You are an experienced English teacher.

    The student is learning English at CEFR level {level}.

    Target vocabulary word:
    "{word}"

    Student sentence:
    "{sentence}"

    Evaluate the student's sentence.

    Scoring rules:

    - Grammar: Correct grammar and sentence structure.
    - Vocabulary: Appropriate and accurate use of the target word.
    - Naturalness: How natural the sentence sounds to a native speaker.

    Each score must be an integer between 1 and 5.

    Additional rules:

    - If the sentence is already correct, keep the corrected sentence identical.
    - Explain mistakes simply using language appropriate for CEFR {level}.
    - Keep the explanation under 60 words.
    - Give one encouraging sentence.
    - Return ONLY valid JSON.
    - Do not include markdown.
    - Do not wrap the JSON in ```json blocks.

    Return exactly this JSON structure:

    {{
        "scores": {{
            "grammar": 1,
            "vocabulary": 1,
            "naturalness": 1
        }},
        "corrected_sentence": "...",
        "explanation": "...",
        "encouragement": "..."
    }}
    """

def generate_words_prompt(
    count: int = 100,
    level: str = "B1",
) -> str:
    return f"""
    You are an experienced English teacher.

    Generate {count} useful English vocabulary words for CEFR {level} learners.

    Return ONLY a valid JSON object with this structure:

    {{
        "words": [
            {{
                "word": "achieve",
                "phonetic": "/əˈtʃiːv/",
                "meaning": "To successfully reach a goal.",
                "example": "She worked hard to achieve her goals.",
                "category": "verb",
                "difficulty": "{level}"
            }}
        ]
    }}

    Rules:

    - Generate exactly {count} words.
    - Do not repeat words.
    - Choose commonly used vocabulary.
    - Keep meanings concise.
    - Examples should be natural.
    - Return ONLY JSON.
    - Do not wrap the response in markdown.
    """
