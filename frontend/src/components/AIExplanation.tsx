"use client";

import {
    BookOpen,
    Brain,
    CircleAlert,
    CircleHelp,
    Lightbulb,
    Mic,
    Pencil,
    Repeat,
} from "lucide-react";

import { ExplainWordResponse } from "../types/ai";
import SectionCard from "./SectionCard";

interface Props {
    explanation: ExplainWordResponse | null;
    loading: boolean;
    error: string;
}

export default function AIExplanation({
    explanation,
    loading,
    error,
}: Props) {
    if (loading) {
        return (
            <div className="mt-8 rounded-xl border bg-blue-50 p-6 text-center">
                <p className="font-medium text-blue-700">
                    🤖 Gemini is preparing your lesson...
                </p>
            </div>
        );
    }

    if (error) {
        return (
            <div className="mt-8 rounded-xl border border-red-200 bg-red-50 p-6">
                <p className="text-red-600">{error}</p>
            </div>
        );
    }

    if (!explanation) {
        return null;
    }

    return (
        <div className="mt-8 space-y-6">

            <div className="rounded-xl bg-gradient-to-r from-blue-600 to-indigo-600 p-6 text-white">
                <h2 className="text-2xl font-bold">
                    🤖 AI Vocabulary Lesson
                </h2>

                <p className="mt-2 text-blue-100">
                    Learn this word like a native speaker.
                </p>
            </div>

            <SectionCard
                title="Definition"
                icon={<BookOpen size={20} />}
            >
                <p>{explanation.definition}</p>
            </SectionCard>

            <SectionCard
                title="Simple Explanation"
                icon={<Lightbulb size={20} />}
            >
                <p>{explanation.simple_explanation}</p>
            </SectionCard>

            <SectionCard
                title="Pronunciation Tip"
                icon={<Mic size={20} />}
            >
                <p>{explanation.pronunciation_tip}</p>
            </SectionCard>

            <SectionCard
                title="Memory Trick"
                icon={<Brain size={20} />}
            >
                <p>{explanation.memory_trick}</p>
            </SectionCard>

            <SectionCard
                title="Synonyms"
                icon={<Repeat size={20} />}
            >
                <div className="flex flex-wrap gap-2">
                    {explanation.synonyms.map((word) => (
                        <span
                            key={word}
                            className="rounded-full bg-green-100 px-3 py-1 text-sm font-medium text-green-800"
                        >
                            {word}
                        </span>
                    ))}
                </div>
            </SectionCard>

            <SectionCard
                title="Antonyms"
                icon={<Repeat size={20} />}
            >
                <div className="flex flex-wrap gap-2">
                    {explanation.antonyms.map((word) => (
                        <span
                            key={word}
                            className="rounded-full bg-red-100 px-3 py-1 text-sm font-medium text-red-800"
                        >
                            {word}
                        </span>
                    ))}
                </div>
            </SectionCard>

            <SectionCard
                title="Example Sentences"
                icon={<BookOpen size={20} />}
            >
                <ul className="space-y-3">
                    {explanation.examples.map((example) => (
                        <li key={example} className="rounded-lg bg-gray-50 p-3">
                            {example}
                        </li>
                    ))}
                </ul>
            </SectionCard>

            <SectionCard
                title="Common Mistakes"
                icon={<CircleAlert size={20} />}
            >
                <ul className="space-y-3">
                    {explanation.common_mistakes.map((mistake) => (
                        <li
                            key={mistake}
                            className="rounded-lg bg-yellow-50 p-3"
                        >
                            {mistake}
                        </li>
                    ))}
                </ul>
            </SectionCard>

            <SectionCard
                title="Mini Quiz"
                icon={<CircleHelp size={20} />}
            >
                <p>{explanation.mini_quiz}</p>
            </SectionCard>

            <SectionCard
                title="Your Challenge"
                icon={<Pencil size={20} />}
            >
                <p className="mb-4">{explanation.challenge}</p>

                <textarea
                    rows={4}
                    placeholder="Write your sentence here..."
                    className="w-full rounded-lg border p-3"
                />

                <button className="mt-4 rounded-lg bg-blue-600 px-5 py-2 text-white transition hover:bg-blue-700">
                    Check with AI
                </button>
            </SectionCard>

        </div>
    );
}