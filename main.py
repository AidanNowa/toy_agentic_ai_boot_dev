import os
import sys
from dotenv import load_dotenv
from google import genai
from google.genai import types

from functions.get_files_info import schema_get_files_info
from functions.get_file_content import schema_get_file_content
from functions.write_file import schema_write_file
from functions.run_python_file import schema_run_python_file
from functions.call_function import call_function


def generate_content(client, messages: list[types.Content], verbose: bool) -> None|str:
    #call api with user prompt/history
    response = client.models.generate_content(
        model='gemini-2.0-flash-001',
        contents=messages,
        config = types.GenerateContentConfig(
            tools = [available_functions],
            system_instruction=system_prompt
        ),
    )

    if response.candidates:
        for candidate in response.candidates:
            function_call_content = candidate.content
            if function_call_content:
                messages.append(function_call_content)
    
    #if not function calls, model is done, print response
    if not response.function_calls:
        return response.text
    
    function_responses: list[types.Part] = []

    for func in response.function_calls:
        #print(func)
        #print(f"Calling functions: {func.name}({func.args})")
        function_call = call_function(func)
        if not function_call:
            raise Exception(f"no result from calling \"{func.name}\" with args \"({func.args}\"")
        
        if not function_call.parts or not function_call.parts[0].function_response:
            raise Exception("empty function call result")
        
        if "--verbose" in sys.argv:
            print(f"->{function_call.parts[0].function_response.response}")

        function_responses.append(function_call.parts[0])
    
    if not function_responses:
        raise Exception("no function responses generated, exiting.")
    
    messages.append(types.Content(role="tool", parts=function_responses))



system_prompt = """
You are a helpful AI coding agent.

When a user asks a question or makes a request, make a function call plan. You can perform the following operations:

- List files and directories
- Read file contents
- Execute Python files with optional arguments
- Write or overwrite files

All paths you provide should be relative to the working directory. You do not need to specify the working directory in your function calls as it is automatically injected for security reasons.
"""

load_dotenv()

api_key = os.environ.get("GEMINI_API_KEY")
client = genai.Client(api_key=api_key)

#list of available functions
available_functions = types.Tool(
    function_declarations=[
        schema_get_files_info,
        schema_get_file_content,
        schema_write_file,
        schema_run_python_file,
    ]
)

verbose = "--verbose" in sys.argv

#check for no prompt
if len(sys.argv) < 2:
    print("Error: Please input a prompt")
    sys.exit(1)

#store user prompt to history of prompts
user_prompt = sys.argv[1]
messages = [
        types.Content(role="user", parts=[types.Part(text=user_prompt)]),
        ]

i=0
while i < 20:
    i += 1
    print(f"Current cycle: {i}")
    try:
        final_response = generate_content(client, messages, verbose)
        if final_response:
            print("Final response:")
            print(final_response)
            break
        
        #------------Debug--------------
        #print(f"Messages: {messages}")
        #print(f"Response: {response.text}")
        #print(f"Candidates: {response.candidates}")

        #----------End Debug------------
        #list of response variation ("I want to call get_files_info..."), add to our conversation
        '''
        for candidate in response.candidates:
            messages.append(candidate.content)

        #convert the function_responses inot a message with role = "user" and add to our conversation
        user_message = types.Content(role="user", parts=[types.Part(text=response.text)])
        messages.append(user_message)
        '''
 
    except Exception as e:
        print(f"Error: An error occurred: {e}")
        break





#check for additional flags
if "--verbose" in sys.argv:
    print(f"User prompt: {user_prompt}")
    print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
    print(f"Response tokens: {response.usage_metadata.candidates_token_count}")


'''

def main():
    print("Hello from ai-agent-tut!")


if __name__ == "__main__":
    main()
'''


