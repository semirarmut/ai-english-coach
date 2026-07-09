import { ExplainWordRequest, ExplainWordResponse } from "../types/ai";

export async function explainWord(
    body: ExplainWordRequest
): Promise<ExplainWordResponse> {
    const response = await fetch("http://localhost:8000/api/v1/ai/explain", {
        method: "POST",
        headers: {
            "Content-Type": "application/json",
        },
        body: JSON.stringify(body),
    });

    if (!response.ok) {
        throw new Error("Failed to explain word");
    }

    return response.json();
}