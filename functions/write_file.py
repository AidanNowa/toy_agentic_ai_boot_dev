import os
from google.genai import types

#declaration of function to tell LLM how to "use" the function
schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Overwrite the given file at file_path with content. If no file exists, create one",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="A file name or path, relative to the working directory, ending in the file.",
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="Content that is to be written to the file"
            ),
        },
    ),
)


def write_file(working_directory, file_path, content):
    full_path = os.path.join(working_directory, file_path)

    #check if file path is outside the working_directory
    absolute_working_directory = os.path.abspath(working_directory)
    absolute_path = os.path.abspath(full_path)
    if absolute_path.startswith(absolute_working_directory):
        pass
    else:
        #print(f'Error: Cannot read \"{file_path}\" as it is outside the permitted working directory')
        return f'Error: Cannot write to \"{file_path}\" as it is outside the permitted working directory'
    '''    
    if not os.path.exists(full_path):
        try:
            os.makedirs(full_path, exist_ok = False)
        except FileExistsError:
            print(f"Error: The file {full_path} already exists.")
        except Exception as e:
            print(f"Error: An error occurred: {e}")  
    '''
    #write file
    try:
        with open(full_path, "w+") as file:
            file.write(content)
            #print(content)
    except FileNotFoundError:
        print(f"Error: The file {full_path} was not found.")
    except Exception as e:
        print(f"Error: An error occurred: {e}")    
    
    print(f"Successfully wrote to \"{file_path}\" ({len(content)} characters written)")