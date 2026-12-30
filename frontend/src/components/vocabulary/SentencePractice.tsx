"use client";

interface Props {
    sentence: string;
    loading: boolean;
    onSentenceChange: (value: string) => void;
    onCheck: () => void;
}

export default function SentencePractice({
    sentence,
    loading,
    onSentenceChange,
    onCheck,
}: Props) {
    return (
        <div className="mt-10">

            <h2 className="text-2xl font-bold text-slate-900">
                ✍️ Practice
            </h2>

            <p className="mt-2 text-slate-600">
                Write your own sentence using today&apos;s word.
            </p>

            <textarea
                value={sentence}
                onChange={(e) => onSentenceChange(e.target.value)}
                placeholder="Example: I am persistent in learning English."
                rows={5}
                className="mt-4 w-full rounded-xl text-slate-700 border border-slate-300 p-4 focus:border-blue-500 focus:outline-none"
            />

            <button
                onClick={onCheck}
                disabled={loading || sentence.trim() === ""}
                className="mt-4 rounded-xl bg-green-600 px-6 py-3 font-semibold text-white transition hover:bg-green-700 disabled:opacity-50"
            >
                {loading ? "Checking..." : "✨ Check with AI"}
            </button>

        </div>
    );
}
