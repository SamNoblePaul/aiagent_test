import os
from google.genai import types

def run_python_file(working_directory, file_path, args=None):
    try:
        #get absolute path of the working directory
        abs_directory = os.path.abspath(working_directory)
        #get path to file
        target_file = os.path.normpath(os.path.join(abs_directory, file_path))
        #check if target file is a subdirectory of the working directory
        if os.path.commonpath([abs_directory, target_file]) == abs_directory:
            #handle if file name does not end with .py
            if not target_file.endswith(".py"):
                return f'Error: "{file_path}" is not a Python file'
            #handle the case where the file does not exist
            if not os.path.exists(target_file):
                return f'Error: "{file_path}" does not exist or is not a regular file'
            #handle the case where the path is not a file
            if not os.path.isfile(target_file):
                return f'Error: "{file_path}" does not exist or is not a regular file'
            #run the target python file with optional arguments
            try:
                import subprocess
                command = ["python", target_file]
                if args:
                    command.extend(args)
                result = subprocess.run(command, capture_output=True, text=True, cwd=abs_directory, timeout=30)
                if result.returncode != 0:
                    return f'Error: Process exited with code {result.returncode}'
                if result.stdout.strip() == "" and result.stderr.strip() == "":
                    return f'File "{file_path}" No output produced'
                return f'STDOUT:\n{result.stdout}\nSTDERR:\n{result.stderr}'
            except Exception as e:
                return f'Error: Could not run file "{file_path}". {str(e)}'
        else:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
    except Exception as e:
        return f'Error: executing Python file {str(e)}'


schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Runs a specified Python file relative to the working directory with optional arguments.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Path to the Python file to run, relative to the working directory"
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                items=types.Schema(type=types.Type.STRING),
                description="Optional list of arguments to pass to the Python file"
            ),
        },
    ),
)