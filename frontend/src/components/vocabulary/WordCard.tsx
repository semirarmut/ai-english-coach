import { Word } from "../../types/word";
import Card from "../common/Card";

interface Props {
    word: Word;
}

export default function WordCard({ word }: Props) {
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
                <button className="rounded-lg bg-green-600 px-4 py-2 text-white hover:bg-green-700">
                    ✓ I Know It
                </button>

                <button className="rounded-lg bg-gray-700 px-4 py-2 text-white hover:bg-gray-800">
                    Review Later
                </button>

            </div>
        </Card>
    );
}