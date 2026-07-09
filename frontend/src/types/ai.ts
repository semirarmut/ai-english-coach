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