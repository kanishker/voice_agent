import json
import os

import requests
from dotenv import load_dotenv
from google import genai

load_dotenv()

MODEL = "gemini-3.8-flash"
SYSTEM_INSTRUCTION = (
    "For questions about the signed-in user, call get_logged_in_user and base "
    "your answer only on the returned data. Do not infer privileges or API "
    "endpoints that were not returned by the API."
)
GET_LOGGED_IN_USER_TOOL = {
    "type": "function",
    "name": "get_logged_in_user",
    "description": "Gets the currently authenticated user from the backend.",
    "parameters": {
        "type": "object",
        "properties": {},
    },
}


def get_logged_in_user():
    baseurl = os.getenv("LARAVEL_URL")
    token = os.getenv("LARAVEL_TOKEN")
    if not baseurl:
        raise RuntimeError("LARAVEL_URL is not set")
    if not token:
        raise RuntimeError("LARAVEL_TOKEN is not set")
    response = requests.get(
        baseurl.rstrip("/") + "/user/me",
        headers={
            "Authorization": f"Bearer {token}",
            "Accept": "application/json",
        },
        timeout=30,
    )
    response.raise_for_status()
    return response.json()


def run_interaction(client):
    interaction = client.interactions.create(
        model=MODEL,
        input="Call get_logged_in_user and summarize the user information it returns.",
        system_instruction=SYSTEM_INSTRUCTION,
        tools=[GET_LOGGED_IN_USER_TOOL],
    )

    function_calls = [
        step for step in interaction.steps if step.type == "function_call"
    ]
    if not function_calls:
        return interaction.output_text

    function_results = []
    for step in function_calls:
        if step.name != "get_logged_in_user":
            raise RuntimeError(f"Unsupported function call: {step.name}")
        if step.arguments:
            raise ValueError("get_logged_in_user does not accept arguments")

        result = get_logged_in_user()
        function_results.append(
            {
                "type": "function_result",
                "name": step.name,
                "call_id": step.id,
                "result": [{"type": "text", "text": json.dumps(result)}],
            }
        )

    final_interaction = client.interactions.create(
        model=MODEL,
        input=function_results,
        previous_interaction_id=interaction.id,
        system_instruction=SYSTEM_INSTRUCTION,
        tools=[GET_LOGGED_IN_USER_TOOL],
    )
    return final_interaction.output_text


def main():
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        raise RuntimeError("GEMINI_API_KEY is not set")
    client = genai.Client(
        api_key=api_key,
        http_options={"api_version": "v1beta"},
    )
    print(run_interaction(client))


if __name__ == "__main__":
    main()