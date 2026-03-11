import os
from google.genai import types

def write_file(working_directory, file_path, content):
    #get absolute path of the working directory
    abs_directory = os.path.abspath(working_directory)
    #get path to file
    target_file = os.path.normpath(os.path.join(abs_directory, file_path))
    #check if target file is a subdirectory of the working directory
    if os.path.commonpath([abs_directory, target_file]) == abs_directory:
        #handle the case where the path is not a file
        if os.path.exists(target_file) and not os.path.isfile(target_file):
            return f'Error: Cannot write to "{file_path}" as it is a directory'
        #Create parent directories if they do not exist
        parent_dir = os.path.dirname(target_file)
        if not os.path.exists(parent_dir):
            try:
                os.makedirs(parent_dir, exist_ok=True)
            except Exception as e:
                return f'Error: Could not create parent directories for "{file_path}". {str(e)}'
        #write contents to the target file
        try:
            with open(target_file, "w") as f:
                f.write(content)
            return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
        except Exception as e:
            return f'Error: Could not write to file "{file_path}". {str(e)}'
    else:
        return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'

schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Writes content to a specified file relative to the working directory, creating parent directories if necessary.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Path to the file to write to, relative to the working directory"
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="Content to write to the file"
            ),
        },
    ),
)