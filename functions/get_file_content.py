import os
from google.genai import types

max_char_limit = 10000 # add to config


#declaration of function to tell LLM how to "use" the function
schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Prints content of the specified file, truncated to a max character limit set within the function and constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="A file name or path, relative to the working directory, ending in the file.",
            ),
        },
    ),
)



def get_file_content(working_directory, file_path):
    full_path = os.path.join(working_directory, file_path)

    #check if file path is outside the working_directory
    absolute_working_directory = os.path.abspath(working_directory)
    absolute_path = os.path.abspath(full_path)
    if absolute_path.startswith(absolute_working_directory):
        pass
    else:
        #print(f'Error: Cannot read \"{file_path}\" as it is outside the permitted working directory')
        return f'Error: Cannot read \"{file_path}\" as it is outside the permitted working directory'
    
    #check if file is a file (ie not a directory)

    if os.path.isfile(full_path):
        pass
    else:
        #print(f'Error: File not found or is not a regular file: \"{file_path}\"')
        return f'Error: File not found or is not a regular file: \"{file_path}\"'
    
    #read file
    try:
        with open(full_path, "r") as file:
            content = file.read()
            #print(content)
    except FileNotFoundError:
        print(f"Error: The file {full_path} was not found.")
    except Exception as e:
        print(f"Error: An error occurred: {e}")    
    
    if len(content) > max_char_limit:
        content = content[0:max_char_limit] + f"[...File \"{full_path}\" truncated at 10000 characters]"

    #print(content)
    return content



        