import os
# from logging import raiseExceptions


def get_file_content(working_directory, file_path, content):
    working_directory = os.path.abspath(working_directory)
    full_path = os.path.join(working_directory, file_path)
    try:
        if os.path.commonpath([working_directory, full_path]) != working_directory:
            return print(f'Error: Cannot list "{file_path}" as it is outside the permitted working directory')
        elif not os.path.isfile(full_path):
            return print(f'Error: File not found or is not a regular file: "{file_path}"')
        else:
            with open(full_path, 'w') as f:
                f.write(content)
                return print(f'Successfully wrote to "{file_path}" ({len(content)} characters written')
    except Exception as e:
        print(f"Error: Other error occurred - {e}")