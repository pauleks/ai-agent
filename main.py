import os
import argparse
import json
from dotenv import load_dotenv
from openai import OpenAI

from config import SYSTEM_PROMPT
from functions.call_function import available_functions, call_function

load_dotenv()
api_key = os.environ.get("OPENROUTER_API_KEY")

if api_key is None:
    raise RuntimeError("OPENROUTER_API_KEY not defined")

client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=api_key,
)

parser = argparse.ArgumentParser(description="Chatbot")
parser.add_argument("user_prompt", type=str, help="User prompt")
parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
args = parser.parse_args()
# Now we can access `args.user_prompt`

messages = [
    {"role": "system", "content": SYSTEM_PROMPT},
    {"role": "user", "content": args.user_prompt}
]

def main():
    for _ in range(20):
        response = client.chat.completions.create(model="openrouter/free", messages=messages, tools=available_functions)

        if response.usage is None:
            raise RuntimeError("AI Agent failed to return a response")

        if args.verbose == True:
            print(f"User prompt: {messages[0].get("content")}")
            print(f"Prompt tokens: {response.usage.prompt_tokens}")
            print(f"Response tokens: {response.usage.completion_tokens}")
        if response.choices[0].message.content:
            print(f"{response.choices[0].message.content}")
        
        message = response.choices[0].message
        messages.append(message)

        if message.content and not response.choices[0].message.tool_calls:
            break;

        for tool_call in response.choices[0].message.tool_calls:
            function_args = json.loads(tool_call.function.arguments or "{}")
            result_message = call_function(tool_call, args.verbose)
            if len(result_message['content']) == 0:
                raise Exception("empty result message after tools")
            if args.verbose:
                print(f"-> {result_message['content']}")
            messages.append(result_message)

        if _ == 19:
            print("Agent failed to produce the final response in the max loop limit")
            exit(1)


if __name__ == "__main__":
    main()
