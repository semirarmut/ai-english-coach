
import AppHeader from "../components/layout/AppHeader";
import Navbar from "../components/layout/Navbar";
import VocabularySession from "../components/vocabulary/VocabularySession";
import Footer from "../components/layout/Footer";

export default function Home() {
    return (
        <main className="min-h-screen bg-gradient-to-br from-slate-50 via-blue-50 to-indigo-100">
            <div className="mx-auto max-w-7xl px-6 py-10">
                <AppHeader />
                <Navbar />
                <VocabularySession />
                <Footer />
            </div>
        </main>
    );
}
