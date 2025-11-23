import os
import subprocess


def run_python_file(working_directory, file_path, args=[]):
    working_directory = os.path.abspath(working_directory)
    full_path = os.path.join(working_directory, file_path)
    try:
        if os.path.commonpath([working_directory, full_path]) != working_directory:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        elif not os.path.exists(full_path):
            return f'Error: File "{file_path}" not found.'
        elif not file_path.endswith(".py"):
            return f'Error: "{file_path}" is not a Python file.'
        else:
            out = subprocess.run(['python', full_path, *args], cwd=working_directory, timeout=30, capture_output=True, text=True )
            non_zero = f"Process exited with code {out.returncode} " if out.returncode != 0 else ''
            no_output = "No output produced." if out.stdout == "" and out.stderr == "" else ""
            return f"{out.stdout} {out.stderr} {non_zero} {no_output}"
    except Exception as e:
        return f"Error: executing Python file: {e}"