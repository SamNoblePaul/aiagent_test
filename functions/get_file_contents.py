import os
from config import MAX_CHARS
from google.genai import types

def get_file_contents(working_directory, file_path):
    #get absolute path of the working directory
    abs_directory = os.path.abspath(working_directory)
    #get path to file
    target_file = os.path.normpath(os.path.join(abs_directory, file_path))
    #check if target file is a subdirectory of the working directory
    if os.path.commonpath([abs_directory, target_file]) == abs_directory:
        #handle the case where the file does not exist
        if not os.path.exists(target_file):
            return f'Error: File "{file_path}" does not exist.'
        #handle the case where the path is not a file
        if not os.path.isfile(target_file):
            return f'Error: File not found or is not a regular file: "{file_path}"'
        #read contents of the target file
        try:
            with open(target_file, "r") as f:
                contents = f.read(MAX_CHARS)
                if f.read(1):
                    contents += f'[...File "{file_path}" truncated after {MAX_CHARS} characters]'
            return contents
        except Exception as e:
            return f'Error: Could not read file "{file_path}". {str(e)}'
    else:
        return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'

schema_get_file_contents = types.FunctionDeclaration(
    name="get_file_contents",
    description="Returns up to the MAX_CHARS characters of the contents of a specified file relative to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Path to the file to read, relative to the working directory"
            ),
        },
    ),
)