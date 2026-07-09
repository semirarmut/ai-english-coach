import WordCard from "../components/WordCard";
import { getTodayWord } from "../api/words";

export default async function Home() {
  const word = await getTodayWord();

  return (
    <main className="flex min-h-screen items-center justify-center bg-gray-100 p-8">
      <WordCard word={word} />
    </main>
  );
}