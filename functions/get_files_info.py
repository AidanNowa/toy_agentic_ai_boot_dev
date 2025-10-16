import os
from google.genai import types

#declaration of function to tell LLM how to "use" the function
schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in the specified directory along with their sizes, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="The directory to list files from, relative to the working directory. If not provided, lists files in the working directory itself.",
            ),
        },
    ),
)


def get_files_info(working_directory, directory="."):
    full_path = os.path.join(working_directory, directory)

    #check if absolute path to the directory is outside the working_directory
    absolute_working_directory = os.path.abspath(working_directory)
    absolute_path = os.path.abspath(full_path)

    if absolute_path.startswith(absolute_working_directory):
        pass 
    else:
        return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'

    #check if directory is not a directory
    if os.path.isdir(full_path):
        pass
    else:
        return f'Error: "{directory}" is not a directory'

    #grab directory information
    try:
        files = os.listdir(full_path)
        list_file_info = []
        for file in files:
            file_path = os.path.join(full_path, file)
            info_string = f"- {file}: file_size={os.path.getsize(file_path)} bytes, is_dir={os.path.isdir(file_path)}\n"      
            list_file_info.append(info_string)
    except Exception as e:
        return f"Error encountered: {e}"
    return "".join(list_file_info)

