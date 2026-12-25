
"use client";

import { Word } from "../../types/word";
import { WordProgressStatus } from "../../types/progress";
import Card from "../common/Card";

interface Props {
    word: Word;
    loading: boolean;
    onProgressUpdate: (status: WordProgressStatus) => void;
    error: string | null;
}

export default function WordCard({
    word,
    loading,
    onProgressUpdate,
    error,
}: Props) {
    return (
        <Card className="p-8">
            <p className="text-sm text-gray-500">📖 Vocabulary Practice</p>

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
                    onClick={() => onProgressUpdate("learned")}
                    disabled={loading}
                    className="rounded-lg bg-green-600 px-4 py-2 text-white hover:bg-green-700 disabled:opacity-50"
                >
                    ✓ I Know It
                </button>

                <button
                    onClick={() => onProgressUpdate("review")}
                    disabled={loading}
                    className="rounded-lg bg-gray-700 px-4 py-2 text-white hover:bg-gray-800 disabled:opacity-50"
                >
                    Review Later
                </button>
            </div>

            {loading && (
                <p className="mt-4 text-center text-sm text-slate-500">
                    Loading next word...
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
