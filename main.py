import argparse
import os

from dotenv import load_dotenv
from openai import OpenAI

from prompts import system_prompt


def main():
    load_dotenv()
    openrouter_api_key = os.environ.get("OPENROUTER_API_KEY")
    if openrouter_api_key is None:
        raise RuntimeError("OPENROUTER_API_KEY is not found.")

    parser = argparse.ArgumentParser(description="BootDev Agent")
    parser.add_argument("user_prompt", type=str, help="User prompt")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()

    if args.verbose:
        print(f"User prompt:\n{args.user_prompt}")

    client = OpenAI(base_url="https://openrouter.ai/api/v1", api_key=openrouter_api_key)

    messages = [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": args.user_prompt},
    ]

    response = client.chat.completions.create(
        model="openrouter/free", messages=messages, temperature=0
    )

    if args.verbose:
        if response.usage is not None:
            print(f"Prompt tokens: {response.usage.prompt_tokens}")
            print(f"Response tokens: {response.usage.completion_tokens}")
        else:
            raise RuntimeError("no response usage")

    print(f"Response:\n{response.choices[0].message.content}")


if __name__ == "__main__":
    main()
