import { ExplainWordResponse } from "../api/ai";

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
            <div className="mt-8 rounded-lg bg-blue-50 p-6">
                <p className="text-blue-700 font-medium">
                    🤖 Gemini is explaining the word...
                </p>
            </div>
        );
    }

    if (error) {
        return (
            <div className="mt-8 rounded-lg bg-red-50 p-6">
                <p className="text-red-600">{error}</p>
            </div>
        );
    }

    if (!explanation) {
        return null;
    }

    return (
        <div className="mt-8 rounded-lg border bg-gray-50 p-6">

            <h2 className="text-xl font-bold">
                🤖 AI Explanation
            </h2>

            <div className="mt-6">

                <h3 className="font-semibold">
                    📖 Definition
                </h3>

                <p>{explanation.definition}</p>

            </div>

            <div className="mt-6">

                <h3 className="font-semibold">
                    💡 Simple Explanation
                </h3>

                <p>{explanation.simple_explanation}</p>

            </div>

            <div className="mt-6">

                <h3 className="font-semibold">
                    ✅ Examples
                </h3>

                <ul className="list-disc pl-6">
                    {explanation.examples.map((example) => (
                        <li key={example}>{example}</li>
                    ))}
                </ul>

            </div>

            <div className="mt-6">

                <h3 className="font-semibold">
                    ⚠️ Common Mistakes
                </h3>

                <ul className="list-disc pl-6">
                    {explanation.common_mistakes.map((mistake) => (
                        <li key={mistake}>{mistake}</li>
                    ))}
                </ul>

            </div>

        </div>
    );
}