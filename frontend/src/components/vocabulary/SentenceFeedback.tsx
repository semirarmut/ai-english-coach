import ScoreBadge from "../../components/common/ScoreBadge";
import { CheckSentenceResponse } from "../../types/ai";

interface Props {
    feedback: CheckSentenceResponse;
}

export default function SentenceFeedback({ feedback }: Props) {
    return (
        <div className="mt-8 rounded-2xl border border-slate-200 bg-white p-8 shadow-lg">

            <h2 className="text-2xl font-bold text-slate-900">
                ✅ AI Feedback
            </h2>

            <div className="mt-6 space-y-3">
                <ScoreBadge
                    title="Grammar"
                    score={feedback.scores.grammar}
                />

                <ScoreBadge
                    title="Vocabulary"
                    score={feedback.scores.vocabulary}
                />

                <ScoreBadge
                    title="Naturalness"
                    score={feedback.scores.naturalness}
                />
            </div>

            <div className="mt-8">
                <h3 className="font-semibold text-slate-900">
                    Corrected Sentence
                </h3>

                <p className="mt-2 rounded-lg bg-blue-50 p-4 text-slate-700">
                    {feedback.corrected_sentence}
                </p>
            </div>

            <div className="mt-8">
                <h3 className="font-semibold text-slate-900">
                    Explanation
                </h3>

                <p className="mt-2 text-slate-700">
                    {feedback.explanation}
                </p>
            </div>

            <div className="mt-8 rounded-xl bg-green-100 p-4">
                <h3 className="font-semibold text-green-800">
                    🎉 Encouragement
                </h3>

                <p className="mt-2 text-green-700">
                    {feedback.encouragement}
                </p>
            </div>

        </div>
    );
}