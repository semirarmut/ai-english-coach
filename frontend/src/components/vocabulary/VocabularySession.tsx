
"use client";

import { useEffect, useState } from "react";
import { Word } from "../../types/word";
import { getNextWord } from "../../api/words";
import { updateWordProgress } from "../../api/progress";
import { WordProgressStatus } from "../../types/progress";

import WordCard from "./WordCard";
import AILesson from "./AILesson";

export default function VocabularySession() {
    const [word, setWord] = useState<Word | null>(null);
    const [loading, setLoading] = useState(true);
    const [saving, setSaving] = useState(false);
    const [error, setError] = useState<string | null>(null);

    async function loadNextWord() {
        try {
            setLoading(true);
            setError(null);

            const nextWord = await getNextWord();
            setWord(nextWord);
        } catch {
            setError("Could not load the next word. Please try again.");
        } finally {
            setLoading(false);
        }
    }

    useEffect(() => {
        let isActive = true;

        async function loadInitialWord() {
            try {
                const nextWord = await getNextWord();
                if (isActive) {
                    setWord(nextWord);
                }
            } catch {
                if (isActive) {
                    setError("Could not load the next word. Please try again.");
                }
            } finally {
                if (isActive) {
                    setLoading(false);
                }
            }
        }

        void loadInitialWord();

        return () => {
            isActive = false;
        };
    }, []);

    async function handleProgressUpdate(status: WordProgressStatus) {
        if (!word) return;

        try {
            setSaving(true);
            setError(null);

            await updateWordProgress(word.id, status);

            setWord(null);
            await loadNextWord();
        } catch {
            setError("Could not save your progress. Please try again.");
        } finally {
            setSaving(false);
        }
    }

    if (loading && !word) {
        return <p className="mt-10 text-center">Loading next word...</p>;
    }

    if (error && !word) {
        return (
            <div className="mt-10 text-center">
                <p>{error}</p>
                <button onClick={() => void loadNextWord()}>
                    Try again
                </button>
            </div>
        );
    }

    if (!word) {
        return (
            <div className="mt-10 text-center">
                <h2 className="text-2xl font-bold">
                    You&apos;ve completed all words!
                </h2>
                <p className="mt-2 text-slate-600">
                    Great job! You&apos;ve gone through all available words.
                </p>
            </div>
        );
    }

    return (
        <div className="mt-10 grid gap-8 lg:grid-cols-3">
            <div className="lg:col-span-1">
                <WordCard
                    word={word}
                    loading={saving || loading}
                    onProgressUpdate={handleProgressUpdate}
                    error={error}
                />
            </div>

            <div className="lg:col-span-2">
                <AILesson key={word.id} word={word} />
            </div>
        </div>
    );
}
