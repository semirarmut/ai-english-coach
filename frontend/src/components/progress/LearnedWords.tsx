
import { ProgressWord } from "../../types/progress";
import Card from "../common/Card";

interface Props {
    words: ProgressWord[];
}

export default function LearnedWords({ words }: Props) {
    return (
        <Card className="p-6">
            <div className="mb-6">
                <h2 className="text-xl font-bold text-slate-900">
                    Learned Words
                </h2>
                <p className="mt-1 text-sm text-gray-500">
                    Words you have already learned.
                </p>
            </div>

            {words.length === 0 ? (
                <p className="text-sm text-gray-500">
                    You haven&apos;t learned any words yet.
                </p>
            ) : (
                <div className="space-y-3">
                    {words.map((word) => (
                        <div
                            key={word.id}
                            className="rounded-lg border border-gray-100 p-4"
                        >
                            <div className="flex items-center justify-between">
                                <h3 className="font-semibold text-slate-900">
                                    {word.word}
                                </h3>
                                <span className="rounded-full bg-green-100 px-3 py-1 text-xs font-medium text-green-700">
                                    Learned
                                </span>
                            </div>

                            <p className="mt-1 text-sm text-gray-500">
                                {word.meaning}
                            </p>
                        </div>
                    ))}
                </div>
            )}
        </Card>
    );
}
