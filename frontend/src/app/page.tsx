import AppHeader from "../components/layout/AppHeader";
import Navbar from "../components/layout/Navbar"
import WordCard from "../components/vocabulary/WordCard";
import AILesson from "../components/vocabulary/AILesson";
import { getTodayWord } from "../api/words";
import Footer from "../components/layout/Footer";
import { getProgressSummary } from "../api/progress";
import ProgressSummary from "../components/progress/ProgressSummary";


export default async function Home() {
    const [word, summary] = await Promise.all([
        getTodayWord(),
        getProgressSummary(),
    ]);

    return (
        <main className="min-h-screen bg-gradient-to-br from-slate-50 via-blue-50 to-indigo-100">
            <div className="mx-auto max-w-7xl px-6 py-10">
                <AppHeader />
                <Navbar />

                <ProgressSummary summary={summary} />

                <div className="mt-10 grid gap-8 lg:grid-cols-3">
                    <div className="lg:col-span-1">
                        <WordCard word={word} />
                    </div>

                    <div className="lg:col-span-2">
                        <AILesson word={word} />
                    </div>
                </div>

                <Footer />
            </div>
        </main>
    );
}