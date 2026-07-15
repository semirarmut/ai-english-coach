export default function Navbar() {
    return (
        <nav className="mt-8 flex justify-center gap-8 border-b border-slate-200 pb-4">
            <button className="font-semibold text-blue-600">
                Vocabulary
            </button>

            <button className="text-slate-500">
                Grammar
            </button>

            <button className="text-slate-500">
                Practice
            </button>

            <button className="text-slate-500">
                Progress
            </button>
        </nav>
    );
}