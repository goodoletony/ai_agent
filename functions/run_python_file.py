import os
import subprocess
from google.genai import types

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Runs Python file in the specified directory at specified file_path, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The path of the file to run, relative to the working directory. If not provided, lists files in the working directory itself.",
            ),
            # "args": types.Schema(
            #    type=types.Type.ARRAY,
            #    description="Optional arguments to run_python_file, as a Python list."
            #)
        },
    ),
)


def run_python_file(working_directory, file_path, args=[]):
    abs_working_directory = os.path.abspath(working_directory)
    abs_file_path = os.path.abspath(os.path.join(working_directory, file_path))
    try:
        if not abs_file_path.startswith(abs_working_directory):
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        elif not os.path.exists(abs_file_path):
            return f'Error: File "{file_path}" not found.'
        elif not file_path.endswith(".py"):
            return f'Error: "{file_path}" is not a Python file.'
        else:
            out = subprocess.run(['python', abs_file_path, *args], cwd=working_directory, timeout=30, capture_output=True, text=True )
            result = f"STDOUT: {out.stdout}\nSTDERR: {out.stderr}"
            if out.returncode != 0:
                result += f"\nProcess exited with code {out.returncode}"
            if out.stdout == "" and out.stderr == "":
                result += f"No output produced."
            return result
    except Exception as e:
        return f"Error: executing Python file: {e}"