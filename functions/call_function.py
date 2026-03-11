from google.genai import types
from functions.get_files_info import get_files_info, schema_get_files_info
from functions.get_file_contents import get_file_contents, schema_get_file_contents 
from functions.run_python_file import run_python_file, schema_run_python_file
from functions.write_file import write_file, schema_write_file

FUNCTION_REGISTRY = {
    "get_files_info": get_files_info,
    "get_file_contents": get_file_contents,
    "run_python_file": run_python_file,
    "write_file": write_file,
}

available_functions = types.Tool(
    function_declarations=[schema_get_files_info, schema_get_file_contents, schema_run_python_file, schema_write_file]
)

"""
def call_function(name, arguments, working_directory):
    if name not in FUNCTION_REGISTRY:
        raise ValueError(f"Unknown function: {name}")
    function = FUNCTION_REGISTRY[name]
    arguments = arguments or {}
    return function(working_directory=working_directory, **arguments)
"""

def call_function(name, arguments, verbose=False):
    name = name or ""
    arguments = dict(arguments) if arguments else {}
    #set working directory
    arguments["working_directory"]="./calculator"
    
    if verbose:
        print(f"Calling function: {name}({arguments})")
    else:
        print(f"Calling function: {name}")

    if name not in FUNCTION_REGISTRY:
        return types.Content(
            role="tool",
            parts=[
                types.Part.from_function_response(
                    name=name,
                    response={"error": f"Unknown function: {name}"}
                )
            ]
        )

    function = FUNCTION_REGISTRY[name]
    function_result = function(**arguments)

    return types.Content(
        role="tool",
        parts=[
            types.Part.from_function_response(
                name=name,
                response={"result": function_result}
            )
        ]
    )