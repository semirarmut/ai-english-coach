
import AppHeader from "../../components/layout/AppHeader";
import Navbar from "../../components/layout/Navbar";
import Footer from "../../components/layout/Footer";

import ProgressSummary from "../../components/progress/ProgressSummary";
import LearnedWords from "../../components/progress/LearnedWords";
import ReviewWords from "../../components/progress/ReviewWords";

import {
    getProgressSummary,
    getWordsByStatus,
} from "../../api/progress";

export default async function ProgressPage() {
    const [summary, learnedWords, reviewWords] = await Promise.all([
        getProgressSummary(),
        getWordsByStatus("learned"),
        getWordsByStatus("review"),
    ]);

    return (
        <main className="min-h-screen bg-gradient-to-br from-slate-50 via-blue-50 to-indigo-100">
            <div className="mx-auto max-w-7xl px-6 py-10">
                <AppHeader />
                <Navbar />

                <div className="mt-10 space-y-8">
                    <ProgressSummary summary={summary} />

                    <div className="grid gap-8 lg:grid-cols-2">
                        <LearnedWords words={learnedWords} />
                        <ReviewWords words={reviewWords} />
                    </div>
                </div>

                <Footer />
            </div>
        </main>
    );
}
