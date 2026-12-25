import { Word } from "../types/word";

const API_URL = process.env.NEXT_PUBLIC_API_URL!;

export async function getTodayWord(): Promise<Word> {
  const response = await fetch(`${API_URL}/api/v1/words/today`, {
    cache: "no-store",
  });

  if (!response.ok) {
    throw new Error("Failed to fetch today's word");
  }

  return response.json();
}

export async function getNextWord(): Promise<Word | null> {
  const response = await fetch(`${API_URL}/api/v1/words/next`, {
      cache: "no-store",
  });

  if (!response.ok) {
      throw new Error("Failed to fetch next word");
  }

  return response.json();
}