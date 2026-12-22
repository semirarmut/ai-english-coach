"use client";

import { useState } from "react";
import { Word } from "../../types/word";
import { WordProgressStatus } from "../../types/progress";
import { updateWordProgress } from "../../api/progress";
import Card from "../common/Card";
import { useRouter } from "next/navigation";

interface Props {
    word: Word;
}

export default function WordCard({ word }: Props) {
    const [status, setStatus] = useState<WordProgressStatus | null>(null);
    const [loading, setLoading] = useState(false);
    const [error, setError] = useState<string | null>(null);
    const router = useRouter();

    async function handleProgressUpdate(
        newStatus: WordProgressStatus
    ) {
        try {
            setLoading(true);
            setError(null);

            await updateWordProgress(word.id, newStatus);

            setStatus(newStatus);
            router.refresh();
        } catch {
            setError("Could not save your progress. Please try again.");
        } finally {
            setLoading(false);
        }
    }

    return (
        <Card className="p-8">
            <p className="text-sm text-gray-500">📖 Today's Word</p>

            <h1 className="mt-3 text-5xl font-extrabold tracking-tight text-slate-900">
                {word.word}
            </h1>

            <p className="mt-2 text-lg italic text-slate-500">
                {word.phonetic}
            </p>

            <div className="mt-8">
                <h2 className="text-sm font-semibold uppercase tracking-wide text-slate-500">
                    Meaning
                </h2>

                <p className="mt-2 text-lg text-slate-700">
                    {word.meaning}
                </p>
            </div>

            <div className="mt-8">
                <h2 className="text-sm font-semibold uppercase tracking-wide text-slate-500">
                    Example
                </h2>

                <blockquote className="mt-2 border-l-4 border-blue-500 pl-4 italic text-slate-600">
                    {word.example}
                </blockquote>
            </div>

            <div className="mt-10 grid grid-cols-2 gap-3">
                <button
                    onClick={() => handleProgressUpdate("learned")}
                    disabled={loading}
                    className={`rounded-lg px-4 py-2 text-white disabled:opacity-50 ${
                        status === "learned"
                            ? "bg-green-800"
                            : "bg-green-600 hover:bg-green-700"
                    }`}
                >
                    ✓ I Know It
                </button>

                <button
                    onClick={() => handleProgressUpdate("review")}
                    disabled={loading}
                    className={`rounded-lg px-4 py-2 text-white disabled:opacity-50 ${
                        status === "review"
                            ? "bg-gray-900"
                            : "bg-gray-700 hover:bg-gray-800"
                    }`}
                >
                    Review Later
                </button>
            </div>

            {status && (
                <p className="mt-4 text-center text-sm text-green-700">
                    Progress saved: {status === "learned" ? "Learned" : "Review"}
                </p>
            )}

            {error && (
                <p className="mt-4 text-center text-sm text-red-600">
                    {error}
                </p>
            )}
        </Card>
    );
}