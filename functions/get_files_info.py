import os
from google.genai import types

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
    working_directory = os.path.abspath(working_directory)
    full_path = os.path.abspath(os.path.join(working_directory, directory))
    dir_contents = os.listdir(full_path)
    default_name = "current"

    if os.path.commonpath([working_directory, full_path]) != working_directory:
        return f"Result for '{directory}'"f'directory:\n    Error: Cannot list "{directory}" as it is outside the permitted working directory'
    elif not os.path.isdir(full_path):
        return f"Error: {directory} is not a directory"
    else:
        print(f"Result for {default_name if directory == '.' else f"'{directory}'"} directory:")
        for content in dir_contents:
            file_path = os.path.join(full_path, content)
            print(f" - {content}: file_size={os.path.getsize(file_path)} bytes, is_dir={os.path.isdir(file_path)}")
        return None


# get_files_info('calculator', directory='.')


