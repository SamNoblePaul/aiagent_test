import os
import sys
from dotenv import load_dotenv
from google import genai
from google.genai import types
import argparse
from prompt import system_prompt
from functions.call_function import available_functions, call_function


def format_tool_result(result):
    if isinstance(result, str):
        return result
    if isinstance(result, types.Content):
        parts = result.parts or []
        output_parts = []
        for part in parts:
            if getattr(part, "function_response", None):
                output_parts.append(str(part.function_response.response))
            elif getattr(part, "text", None):
                output_parts.append(part.text)
        if output_parts:
            return "\n".join(output_parts)
    return str(result)


def main():
    parser = argparse.ArgumentParser(description='Run a simple test of the Gemini API.')
    parser.add_argument("user_prompt", type=str, help="Chat with Gemini API.")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()

    messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]

    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")

    if not api_key:
        raise RuntimeError("GEMINI_API_KEY is not set")
    else:
        print("GEMINI_API_KEY is set, proceeding with API call...")

    for _ in range(20):

        client = genai.Client(api_key=api_key)
        response = client.models.generate_content(
            model='gemini-2.5-flash',
            contents= messages,
            config=types.GenerateContentConfig(tools=[available_functions], system_instruction=system_prompt,temperature=0)
        )

        if response.candidates != None and len(response.candidates) > 0:
            for candidate in response.candidates:
                messages.append(candidate.content)


        if response.usage_metadata == None:
            raise RuntimeError("Response metadata is None")
        elif response.function_calls:
            if args.verbose:
                print(f"User prompt: {args.user_prompt}")
                print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
                print(f"Response tokens: {response.usage_metadata.candidates_token_count}")

            results = []
            for call in response.function_calls:
                result = call_function(
                    name=call.name,
                    arguments=call.args
                #    working_directory=os.getcwd()
                )
                results.append(format_tool_result(result))

            #if results.parts[0].function_response is None:
            #    raise Exception("Function response is None")

            #if results.parts[0].function_response.response is None:
            #    raise Exception("Function response content is None")

            #if verbose then print results
            #if args.verbose:
            #    print(f"-> {results.parts[0].function_response.response}")
            
            print("\n".join(results))
            messages.append(types.Content(role="user", parts=[types.Part(text="\n".join(results))]))
            """
            #test
            for call in response.function_calls:
                print(f"Function called: {call.name}")
                print(f"Arguments: {call.args}")
            """
        else:
            print(response.text)
            break

    print("Process reached end of main loop without finishing execution.")
    sys.exit(0)



if __name__ == "__main__":
    main()
