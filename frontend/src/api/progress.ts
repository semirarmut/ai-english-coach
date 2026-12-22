import {
    ProgressResponse,
    ProgressSummary,
    ProgressWord,
    WordProgressStatus,
} from "../types/progress";

const API_URL = process.env.NEXT_PUBLIC_API_URL!;

export async function updateWordProgress(
    wordId: string,
    status: WordProgressStatus
): Promise<ProgressResponse> {
    const response = await fetch(
        `${API_URL}/api/v1/progress/${wordId}`,
        {
            method: "POST",
            headers: {
                "Content-Type": "application/json",
            },
            body: JSON.stringify({ status }),
        }
    );

    if (!response.ok) {
        throw new Error("Failed to update word progress");
    }

    return response.json();
}

export async function getWordsByStatus(
    status: WordProgressStatus
): Promise<ProgressWord[]> {
    const response = await fetch(
        `${API_URL}/api/v1/progress/${status}`,
        {
            cache: "no-store",
        }
    );

    if (!response.ok) {
        throw new Error(`Failed to fetch ${status} words`);
    }

    return response.json();
}

export async function getProgressSummary(): Promise<ProgressSummary> {
    const response = await fetch(
        `${API_URL}/api/v1/progress/summary`,
        {
            cache: "no-store",
        }
    );

    if (!response.ok) {
        throw new Error("Failed to fetch progress summary");
    }

    return response.json();
}