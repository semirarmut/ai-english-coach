interface ScoreBadgeProps {
    title: string;
    score: number;
}

export default function ScoreBadge({
    title,
    score,
}: ScoreBadgeProps) {

    const stars = "★".repeat(score) + "☆".repeat(5 - score);

    return (
        <div className="flex items-center justify-between rounded-lg border border-slate-200 bg-slate-50 p-3">
            <span className="font-medium text-slate-700">
                {title}
            </span>

            <div className="flex items-center gap-3">
                <span className="text-yellow-500 text-lg">
                    {stars}
                </span>

                <span className="font-semibold">
                    {score}/5
                </span>
            </div>
        </div>
    );
}