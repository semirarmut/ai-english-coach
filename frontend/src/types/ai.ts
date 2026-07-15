export interface ExplainWordRequest {
    word: string;
    level: string;
}

export interface ExplainWordResponse {
    definition: string;
    simple_explanation: string;
    pronunciation_tip: string;
    memory_trick: string;
    synonyms: string[];
    antonyms: string[];
    examples: string[];
    common_mistakes: string[];
    mini_quiz: string;
    challenge: string;
}

export interface FeedbackScores {
    grammar: number;
    vocabulary: number;
    naturalness: number;
}

export interface CheckSentenceRequest {
    word: string;
    sentence: string;
    level: string;
}

export interface CheckSentenceResponse {
    scores: FeedbackScores;
    corrected_sentence: string;
    explanation: string;
    encouragement: string;
}
