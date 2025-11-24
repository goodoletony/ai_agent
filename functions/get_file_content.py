import os
from config import char_limit
from google.genai import types

schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Reads contents of the specified file, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The file to read the contents of, relative to the working directory. If not provided, return error message as instructed in function get_file_content.",
            ),
        },
    ),
)

def get_file_content(working_directory, file_path):
    working_directory = os.path.abspath(working_directory)
    full_path = os.path.join(working_directory, file_path)
    try:
        if os.path.commonpath([working_directory, full_path]) != working_directory:
            return f'Error: Cannot list "{file_path}" as it is outside the permitted working directory'
        elif not os.path.isfile(full_path):
            return f'Error: File not found or is not a regular file: "{file_path}"'
        else:
            with open(full_path, 'r') as f:
                file_content_string = f.read(char_limit)
                return file_content_string
    except Exception as e:
        return e
