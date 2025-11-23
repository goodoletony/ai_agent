import os
# from logging import raiseExceptions


def write_file(working_directory, file_path, content):
    working_directory = os.path.abspath(working_directory)
    full_path = os.path.join(working_directory, file_path)
    try:
        if os.path.commonpath([working_directory, full_path]) != working_directory:
            return f'Error: Cannot list "{file_path}" as it is outside the permitted working directory'
        elif not os.path.exists(full_path):
            os.makedirs(file_path)
            with open(full_path, 'w') as f:
                f.write(content)
                return f'Successfully wrote to "{file_path}" ({len(content)} characters written'
        else:
            with open(full_path, 'w') as f:
                f.write(content)
                return f'Successfully wrote to "{file_path}" ({len(content)} characters written'
    except Exception as e:
        f"Error: Other error occurred - {e}"