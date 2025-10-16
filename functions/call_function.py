import sys
from google.genai import types

from functions.get_files_info import get_files_info
from functions.get_file_content import get_file_content
from functions.write_file import write_file
from functions.run_python_file import run_python_file


def call_function(function_call_part, verbose=False):
    #function_call_part is a types.Function call that has a .name property (name of function as a string ) and a .args property (dict of named arguments to the function)
    function_name = function_call_part.name
    function_args = function_call_part.args
    #print(function_name)
    #print(function_args)

    if "--verbose" in sys.argv:
        print(f"Calling function: {function_name}({function_args})")
    else:
        print(f" - Calling function: {function_name}")
    
    if function_name == "get_files_info":
        if len(function_args) > 1:
            result = get_files_info("./calculator", directory=function_args["directory"])
        else:
            result = get_files_info("./calculator")

    elif function_name == "write_file":
        result = write_file("./calculator", file_path=function_args["file_path"], content=function_args["content"])

    elif function_name == "run_python_file":
        if len(function_args) > 1:
            result = run_python_file("./calculator", file_path=function_args["file_path"], args = function_args["args"])
        else:
            result = run_python_file("./calculator", file_path=function_args["file_path"])
    
    elif function_name == "get_file_content":
        result = get_file_content("./calculator", file_path=function_args["file_path"])
    
    else:
        #if function name is invalid return a types.Content with an error explanation
        return types.Content(
            role="tool",
            parts=[
                types.Part.from_function_response(
                    name=function_name,
                    response={"error": f"Unknown function: {function_name}"},
                )
            ],
        )

    return types.Content(
        role="tool",
        parts=[
            types.Part.from_function_response(
                name=function_name,
                response={"result": result},
            )
        ],
    )
