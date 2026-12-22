import { ProgressSummary as ProgressSummaryType } from "../../types/progress";
import Card from "../common/Card";

interface Props {
    summary: ProgressSummaryType;
}

const stats = [
    {
        key: "total_words",
        label: "Total Words",
        color: "text-slate-900",
    },
    {
        key: "learned_words",
        label: "Learned",
        color: "text-green-600",
    },
    {
        key: "review_words",
        label: "Review",
        color: "text-blue-600",
    },
    {
        key: "not_started_words",
        label: "Not Started",
        color: "text-gray-500",
    },
] as const;

export default function ProgressSummary({ summary }: Props) {
    const learnedPercentage =
        summary.total_words > 0
            ? Math.round(
                  (summary.learned_words / summary.total_words) * 100
              )
            : 0;

    return (
        <Card className="mt-8 p-6">
            <div className="flex items-center justify-between">
                <div>
                    <h2 className="text-xl font-bold text-slate-900">
                        Learning Progress
                    </h2>
                    <p className="mt-1 text-sm text-gray-500">
                        Track your vocabulary learning journey.
                    </p>
                </div>

                <span className="text-2xl font-bold text-green-600">
                    {learnedPercentage}%
                </span>
            </div>

            <div className="mt-5 h-3 overflow-hidden rounded-full bg-gray-100">
                <div
                    className="h-full rounded-full bg-green-500 transition-all"
                    style={{ width: `${learnedPercentage}%` }}
                />
            </div>

            <div className="mt-6 grid grid-cols-2 gap-4 lg:grid-cols-4">
                {stats.map((stat) => (
                    <div key={stat.key}>
                        <p className="text-sm text-gray-500">
                            {stat.label}
                        </p>
                        <p className={`mt-1 text-2xl font-bold ${stat.color}`}>
                            {summary[stat.key]}
                        </p>
                    </div>
                ))}
            </div>
        </Card>
    );
}