import { Word } from "./word";

export type WordProgressStatus = "learned" | "review";

export interface ProgressResponse {
    word_id: string;
    status: WordProgressStatus;
    updated_at: string;
}

export interface ProgressSummary {
    total_words: number;
    learned_words: number;
    review_words: number;
    not_started_words: number;
}

export type ProgressWord = Word;