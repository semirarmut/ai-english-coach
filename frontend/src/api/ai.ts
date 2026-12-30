import { ExplainWordRequest, ExplainWordResponse, CheckSentenceRequest, CheckSentenceResponse } from "../types/ai";
import { API_URL } from "./config";

export async function explainWord(
    body: ExplainWordRequest
): Promise<ExplainWordResponse> {
    const response = await fetch(`${API_URL}/api/v1/ai/explain`, {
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

export async function checkSentence(
    request: CheckSentenceRequest
): Promise<CheckSentenceResponse> {

    const response = await fetch(
        `${API_URL}/api/v1/ai/check-sentence`,
        {
            method: "POST",
            headers: {
                "Content-Type": "application/json",
            },
            body: JSON.stringify(request),
        }
    );

    if (!response.ok) {
        throw new Error("Failed to check sentence.");
    }

    return response.json();
}
