import os
import argparse
from dotenv import load_dotenv
from openai import OpenAI
from prompts import system_prompt
from call_function import available_functions, call_function
from config import Const

# Constants
SERVER_URL = "https://openrouter.ai/api/v1"
MODEL = "openrouter/free"


def main():

    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("user_prompt", type=str, help="User prompt")
    parser.add_argument("--verbose", action="store_true",
                        help="Enable verbose output")
    args = parser.parse_args()

    load_dotenv()
    api_key = os.environ.get("OPENROUTER_API_KEY")

    client = OpenAI(
        base_url=SERVER_URL,
        api_key=api_key
    )

    messages = [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": args.user_prompt},
    ]

    final_prompt = [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": f"It took more than {Const.MAX_AGENT_ITERATIONS} to complete the task, do not call any more tools, just explain what went wrong"},
    ]


    for i in range(Const.MAX_AGENT_ITERATIONS):
        response = client.chat.completions.create(
            model=MODEL,
            messages=messages,
            temperature=0,
            tools=available_functions
        )

        message = response.choices[0].message
        messages.append(message)

        if not message.tool_calls:
            break

        for tool_call in message.tool_calls:
            result = call_function(tool_call, args.verbose)
            messages.append(result)
            if args.verbose:
                print(f"-> {result['content']}")

        if response.usage is None:
            raise RuntimeError("FAILED API REQUEST")

        if i == Const.MAX_AGENT_ITERATIONS - 1:
            messages.append(final_prompt)
            response = client.chat.completions.create(
                model=MODEL,
                messages=messages,
                temperature=0,
            )
            message = response.choices[0].message
            break

    if args.verbose:
        print(f"User prompt: {args.user_prompt}")
        print(f"Prompt tokens: {response.usage.prompt_tokens}")
        print(f"Response tokens: {response.usage.completion_tokens}")

    print(f"Response:\n{message.content}")


if __name__ == "__main__":
    main()
