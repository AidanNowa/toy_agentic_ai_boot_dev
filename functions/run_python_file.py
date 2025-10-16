import os
import subprocess
import sys
from google.genai import types

#declaration of function to tell LLM how to "use" the function
schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="given a python file and path to file path, constrained to the working directory, execute the python file with the supplied arguments.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="A file name or path, relative to the working directory, ending in the file.",
            ),
            "args": types.Schema(
                type=types.Type.STRING,
                description="A list of optional arguments to be passed to the function through the command line. Converted to the correct format within the program. If left blank no arguments are passed.",
            ),
        },
    ),
)



def run_python_file(working_directory, file_path, args=[]):
    #print(f"Trying to run {file_path}")
    full_path = os.path.join(working_directory, file_path)

    #check if file path is outside the working_directory
    absolute_working_directory = os.path.abspath(working_directory)
    absolute_path = os.path.abspath(full_path)
    if absolute_path.startswith(absolute_working_directory):
        pass
    else:
        #print(f'Error: Cannot read \"{file_path}\" as it is outside the permitted working directory')
        #print("type 1 error")
        return f'Error: Cannot execute \"{file_path}\" as it is outside the permitted working directory'

    # check if file_path exists    
    if not os.path.exists(full_path):
        #print("type 2 error")
        return f"Error: File \"{file_path}\" not found."

    if not full_path.endswith(".py"):
        #print("type 3 error")
        return f"Error: \"{file_path}\" is not a Python file."
    try:
        #print("Trying...")
        #print(f"full path: {full_path}")
        cmd = [sys.executable, file_path]
        if args:
            cmd.extend(args)
        #print(f"Command is: {cmd}")
        result = subprocess.run(cmd, capture_output=True, text=True, timeout=30, cwd=working_directory)
        #print(result)
        #print()
        #final results of running python code
        output = f"STDOUT: {result.stdout}\nSTDERR: {result.stderr}\n"
        
        #check for non-zero exit code and add to output
        if result.returncode != 0:
            output += f"Process exited with code {result.returncode}\n"
        
        #check if no output was produced
        if not result.stdout and not result.stderr:
            output += "No output produced.\n"
        #print(output)
        return output
    except Exception as e:
        print(f"Error: executing Python file: {e}")
