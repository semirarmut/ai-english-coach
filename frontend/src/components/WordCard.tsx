import { Word } from "../types/word";

type Props = {
    word: Word;
};

export default function WordCard({ word }: Props) {
    return (
        <div className="max-w-lg rounded-xl border p-8 shadow">
            <h1 className="text-3xl font-bold">{word.word}</h1>

            <p className="mt-2 text-gray-500">{word.phonetic}</p>

            <p className="mt-6">{word.meaning}</p>

            <div className="mt-6 rounded bg-gray-100 p-4 italic">
                {word.example}
            </div>

            <div className="mt-6 flex gap-3">
                <button className="rounded bg-green-600 px-4 py-2 text-white">
                    I Know It
                </button>

                <button className="rounded bg-gray-700 px-4 py-2 text-white">
                    Review Later
                </button>
            </div>
        </div>
    );
}