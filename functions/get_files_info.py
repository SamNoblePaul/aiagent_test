import os
from google.genai import types


def get_files_info(working_directory, directory="."):
    #get absolute path of the working directory
    abs_directory = os.path.abspath(working_directory)
    #get path to directory
    target_directory = os.path.normpath(os.path.join(abs_directory, directory))
    #check if target directory is a subdirectory of the working directory
    if os.path.commonpath([abs_directory, target_directory]) == abs_directory:
        #handle the case where the directory does not exist
        if not os.path.exists(target_directory):
            return f'Error: Directory "{directory}" does not exist.'
        #handle the case where the path is not a directory
        if not os.path.isdir(target_directory):
            return f'Error: "{directory}" is not a directory.'
        #list files in the target directory
        try:
            files = []
            for entry in os.listdir(target_directory):
                entry_size = os.path.getsize(os.path.join(target_directory, entry))
                entry_isdir = os.path.isdir(os.path.join(target_directory, entry))
                files.append({"name": entry, "size": entry_size, "is_directory": entry_isdir})
            files_string = "\n".join(
                [
                    f"{file['name']}: file_size={file['size']} bytes, is_dir={file['is_directory']}"
                    for file in files
                ]
            )
            return files_string
        except Exception as e:
            return f'Error: Could not list files in "{directory}". {str(e)}'
    else:
        return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'

schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in a specified directory relative to the working directory, providing file size and directory status",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="Directory path to list files from, relative to the working directory (default is the working directory itself)"
            ),
        },
    ),
)