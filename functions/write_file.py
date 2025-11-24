import os
# from logging import raiseExceptions
from google.genai import types

schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Write provided content to file located at specified file_path, constrained to the working directory. You may overwrite existing content with the content provided.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The location of the file to be written to, relative to the working directory.",
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="Content provided as function argument, which will be written to file located at file specified in file_path argument."
            ),
        },
    ),
)


def write_file(file_path, content, working_directory):
    working_directory = os.path.abspath(working_directory)
    full_path = os.path.join(working_directory, file_path)
    try:
        if os.path.commonpath([working_directory, full_path]) != working_directory:
            return f'Error: Cannot list "{file_path}" as it is outside the permitted working directory'

        os.makedirs(os.path.dirname(full_path), exist_ok=True)
        with open(full_path, 'w') as f:
            f.write(content)
        return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
    except Exception as e:
        return f"Error: Other error occurred - {e}"