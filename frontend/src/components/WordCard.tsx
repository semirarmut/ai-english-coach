"use client";
import { useState } from "react";
import { explainWord } from "../api/ai";
import { ExplainWordResponse } from "../types/ai";
import { Word } from "../types/word";
import AIExplanation from "./AIExplanation";

interface Props {
    word: Word;
}

export default function WordCard({ word }: Props) {
    const [loading, setLoading] = useState(false);

    const [explanation, setExplanation] =
        useState<ExplainWordResponse | null>(null);

    const [error, setError] = useState("");

    const handleExplain = async () => {
        try {
            setLoading(true);
            setError("");

            const result = await explainWord({
                word: word.word,
                level: "B1",
            });

            setExplanation(result);
        } catch {
            setError("Unable to get AI explanation.");
        } finally {
            setLoading(false);
        }
    };

    return (
        <div className="max-w-xl rounded-2xl border bg-white p-8 shadow-lg text-gray-500">
            <p className="text-sm text-gray-500">📖 Today's Word</p>

            <h1 className="mt-3 text-4xl font-bold">{word.word}</h1>

            <p className="mt-2 text-gray-500">{word.phonetic}</p>

            <p className="mt-6 text-lg">{word.meaning}</p>

            <blockquote className="mt-6 border-l-4 border-blue-500 pl-4 italic text-gray-600">
                {word.example}
            </blockquote>

            <div className="mt-8 flex gap-4">
                <button className="rounded-lg bg-green-600 px-4 py-2 text-white hover:bg-green-700">
                    ✓ I Know It
                </button>

                <button className="rounded-lg bg-gray-700 px-4 py-2 text-white hover:bg-gray-800">
                    Review Later
                </button>

                <button
                    onClick={handleExplain}
                    disabled={loading}
                    className="rounded-lg bg-blue-600 px-4 py-2 text-white hover:bg-blue-700 disabled:opacity-50"
                >
                    {loading ? "Explaining..." : "✨ Explain with AI"}
                </button>

            </div>
            {error && (
                <p className="mt-6 text-red-500">
                    {error}
                </p>
            )}

            <AIExplanation
                explanation={explanation}
                loading={loading}
                error={error}
            />
        </div>
    );
}