import os

from dotenv import load_dotenv
from openai import OpenAI


def main():
    load_dotenv()
    openrouter_api_key = os.environ.get("OPENROUTER_API_KEY")
    if openrouter_api_key is None:
        raise RuntimeError("OPENROUTER_API_KEY is not found.")

    client = OpenAI(base_url="https://openrouter.ai/api/v1", api_key=openrouter_api_key)

    user_prompt = "Why is Boot.dev such a great place to learn backend development? Use one paragraph maximum."
    print(f"User prompt:\n{user_prompt}")

    response = client.chat.completions.create(
        model="openrouter/free",
        messages=[{"role": "user", "content": user_prompt}],
    )

    if response.usage is not None:
        print(f"Prompt tokens: {response.usage.prompt_tokens}")
        print(f"Response tokens: {response.usage.completion_tokens}")
    else:
        raise RuntimeError("no response usage")

    print(f"Response:\n{response.choices[0].message.content}")


if __name__ == "__main__":
    main()
