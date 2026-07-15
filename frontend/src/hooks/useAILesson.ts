"use client";

import { useState } from "react";

import { explainWord, checkSentence } from "../api/ai";

import {
    ExplainWordResponse,
    CheckSentenceResponse,
} from "../types/ai";

export function useAILesson() {

    const [lesson, setLesson] = useState<ExplainWordResponse | null>(null);

    const [feedback, setFeedback] = useState<CheckSentenceResponse | null>(null);

    const [sentence, setSentence] = useState("");

    const [loading, setLoading] = useState(false);

    const [checking, setChecking] = useState(false);

    const [error, setError] = useState("");

    async function generateLesson(
        word: string,
        level = "B1",
    ) {

        setLoading(true);
        setError("");

        try {

            const result = await explainWord({
                word,
                level,
            });

            setLesson(result);

            // Clear previous practice
            setFeedback(null);
            setSentence("");

        } catch {

            setError("Failed to generate lesson.");

        } finally {

            setLoading(false);

        }
    }

    async function evaluateSentence(
        word: string,
        level = "B1",
    ) {

        if (!sentence.trim()) {
            return;
        }

        setChecking(true);

        try {

            const result = await checkSentence({
                word,
                sentence,
                level,
            });

            setFeedback(result);

        } catch {

            setError("Failed to evaluate sentence.");

        } finally {

            setChecking(false);

        }
    }

    return {
        lesson,
        loading,
        checking,
        error,
        sentence,
        setSentence,
        feedback,
        generateLesson,
        evaluateSentence,
    };
}