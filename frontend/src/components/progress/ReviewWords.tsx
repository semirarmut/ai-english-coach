
"use client";

import { useState } from "react";
import { ProgressWord } from "../../types/progress";
import { updateWordProgress } from "../../api/progress";
import Card from "../common/Card";
import { useRouter } from "next/navigation";

interface Props {
    words: ProgressWord[];
}

export default function ReviewWords({ words }: Props) {
    const [loadingId, setLoadingId] = useState<string | null>(null);
    const router = useRouter();

    async function handleMarkAsLearned(wordId: string) {
        try {
            setLoadingId(wordId);
    
            await updateWordProgress(wordId, "learned");
    
            router.refresh();
        } catch (error) {
            console.error("Failed to update word progress:", error);
        } finally {
            setLoadingId(null);
        }
    }

    return (
        <Card className="p-6">
            <div className="mb-6">
                <h2 className="text-xl font-bold text-slate-900">
                    Review List
                </h2>
                <p className="mt-1 text-sm text-gray-500">
                    Words you want to practice again.
                </p>
            </div>

            {words.length === 0 ? (
                <p className="text-sm text-gray-500">
                    Your review list is empty.
                </p>
            ) : (
                <div className="space-y-3">
                    {words.map((word) => {
                        const isLoading = loadingId === word.id;

                        return (
                            <div
                                key={word.id}
                                className="rounded-lg border border-gray-100 p-4"
                            >
                                <div className="flex items-center justify-between">
                                    <h3 className="font-semibold text-slate-900">
                                        {word.word}
                                    </h3>

                                    <span className="rounded-full bg-blue-100 px-3 py-1 text-xs font-medium text-blue-700">
                                        Review
                                    </span>
                                </div>

                                <p className="mt-1 text-sm text-gray-500">
                                    {word.meaning}
                                </p>

                                <button
                                    onClick={() => handleMarkAsLearned(word.id)}
                                    disabled={isLoading}
                                    className="mt-3 rounded-lg bg-green-600 px-3 py-2 text-sm font-medium text-white hover:bg-green-700 disabled:opacity-50"
                                >
                                    {isLoading ? "Saving..." : "Mark as Learned"}
                                </button>
                            </div>
                        );
                    })}
                </div>
            )}
        </Card>
    );
}
