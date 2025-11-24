import os
import sys
from dotenv import load_dotenv
from google import genai
from google.genai import types
from functions.get_files_info import schema_get_files_info, get_files_info
from functions.get_file_content import schema_get_file_content, get_file_content
from functions.run_python_file import schema_run_python_file, run_python_file
from functions.write_file import schema_write_file, write_file


def call_function(function_call_part, verbose=False):
    function_name = function_call_part.name
    args = function_call_part.args

    if verbose:
        print(f"Calling function: {function_call_part.name}({function_call_part.args})")
    else:
        print(f" - Calling function: {function_call_part.name}")

    function_map = {
        "get_files_info": get_files_info,
        "get_file_content": get_file_content,
        "run_python_file": run_python_file,
        "write_file": write_file
    }

    function = function_map.get(function_call_part.name)

    if function is None:
        return types.Content(
            role="tool",
            parts=[
                types.Part.from_function_response(
                    name=function_name,
                    response={"error:" f"Unknown function: {function_name}"},
                )
            ],
        )

    args["working_directory"] = "./calculator"

    try:
        result = function(**args)
    except Exception as e:
        result = f"Function error: {str(e)}"

    return  types.Content(
        role="tool",
        parts=[
            types.Part.from_function_response(
                name=function_name,
                response={"result": result}
            )
        ],
    )




def main():
    print("Hello from ai-agent!")
    # function_results = []

    if len(sys.argv) < 2:
        print("Error. No argument provided.")
        sys.exit(1)

    system_prompt = """
    You are a helpful AI coding agent, and calculator expert.

    When a user asks a question or makes a request, make a function call plan. You can perform the following operations:

    - List files and directories
    - Read file contents
    - Execute Python files with optional arguments
    - Write or overwrite files

    All paths you provide should be relative to the working directory. You do not need to specify the working directory in your function calls as it is automatically injected for security reasons.
    To answer questions about the calculator, look specifically at .py files located in the ./calculator/ and ./calculator/pkg/ directories. Read ./calculator/pkg/calculator.py to learn the mathematical logic for the calculator.
    Read ./calculator/pkg/render.py to learn how the calculator data is rendered. Read ./calculator/main.py to learn how the main() function runs the calculator.
    Read .calculator/tests.py to learn how the calculator is tested and validated. If asked about the calculator, explain it to me.
    """

    user_prompt = " ".join(sys.argv[1:])
    verbose = "--verbose" in user_prompt

    messages = [
        types.Content(role="user", parts=[types.Part(text=user_prompt)]),
    ]

    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")
    if not api_key:
        print("Error: No GEMINI_API_KEY found in current environment.")

    client = genai.Client(api_key=api_key)

    available_functions = types.Tool(
        function_declarations=[
            schema_get_files_info,
            schema_get_file_content,
            schema_run_python_file,
            schema_write_file,
        ]
    )

    while True:
        response = client.models.generate_content(
            model='gemini-2.0-flash-001',
            contents=messages,
            config=types.GenerateContentConfig(
                tools=[available_functions],
                system_instruction=system_prompt),
        )

        for candidate in response.candidates:
            messages.append(candidate.content)

        if isinstance(response.function_calls, list) and len(response.function_calls) > 0:
            tool_parts = []
            for call in response.function_calls:
                function_call_result = call_function(call, verbose=verbose)

                if not function_call_result.parts:
                    raise Exception("Function call returned malformed response")

                tool_parts.extend(function_call_result.parts)

                # function_results.append(function_call_result.parts[0])
                # messages.append(function_call_result)

                if verbose:
                    print(f"-> {function_call_result.parts[0].function_response.response}")

            messages.append(
                types.Content(
                    role="tool",
                    parts=tool_parts
                )
            )
            continue
        print(response.text)
        return


if __name__ == "__main__":
    main()
