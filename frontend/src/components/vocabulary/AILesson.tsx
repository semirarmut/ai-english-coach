"use client";

import { useRef } from "react";

import AIExplanation from "./AIExplanation";
import { Word } from "../../types/word";
import Card from "../common/Card";
import SentencePractice from "./SentencePractice";
import SentenceFeedback from "./SentenceFeedback";
import { useAILesson } from "../../hooks/useAILesson";


interface Props {
    word: Word;
}

export default function AILesson({ word }: Props) {
    const {
        lesson,
        loading,
        checking,
        error,
        sentence,
        setSentence,
        feedback,
        generateLesson,
        evaluateSentence,
    } = useAILesson();

    const lessonRef = useRef<HTMLDivElement>(null);

    return (
        <>
            {!lesson && !loading && (
                <Card className="p-8">

                    <h2 className="text-2xl font-bold text-slate-900">
                        🤖 AI Vocabulary Lesson
                    </h2>

                    <p className="mt-3 text-slate-600">
                        Generate a personalized lesson created by Gemini AI.
                    </p>

                    <div className="mt-8 space-y-3 text-slate-700">
                        <div>📖 Definition</div>
                        <div>💡 Simple explanation</div>
                        <div>🎤 Pronunciation tip</div>
                        <div>🧠 Memory trick</div>
                        <div>🎯 Synonyms & antonyms</div>
                        <div>📝 Example sentences</div>
                        <div>🧩 Mini quiz</div>
                        <div>✍️ Writing challenge</div>
                    </div>

                    <button
                        onClick={async () => {
                            await generateLesson(word.word);
                        
                            setTimeout(() => {
                                lessonRef.current?.scrollIntoView({
                                    behavior: "smooth",
                                    block: "start",
                                });
                            }, 100);
                        }}
                        className="mt-8 w-full rounded-xl bg-blue-600 py-3 font-semibold text-white transition hover:bg-blue-700"
                    >
                        ✨ Generate AI Lesson
                    </button>

                </Card>
            )}

            <div ref={lessonRef}>
                <AIExplanation
                    explanation={lesson}
                    loading={loading}
                    error={error}
                />

                {lesson && (
                    <>
                        <SentencePractice
                            sentence={sentence}
                            loading={checking}
                            onSentenceChange={setSentence}
                            onCheck={() => evaluateSentence(word.word)}
                        />

                        {feedback && (
                            <SentenceFeedback feedback={feedback} />
                        )}
                    </>
                )}
            </div>
        </>
    );
}