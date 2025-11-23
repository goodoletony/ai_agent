import os
from config import char_limit

def get_file_content(working_directory, file_path):
    working_directory = os.path.abspath(working_directory)
    full_path = os.path.join(working_directory, file_path)
    try:
        if os.path.commonpath([working_directory, full_path]) != working_directory:
            return print(f'Error: Cannot list "{file_path}" as it is outside the permitted working directory')
        elif not os.path.isfile(full_path):
            return print(f'Error: File not found or is not a regular file: "{file_path}"')
        else:
            with open(full_path, 'r') as f:
                file_content_string = f.read(char_limit)
                return print(file_content_string)
    except Exception as e:
        print(e)
