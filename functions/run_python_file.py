import os
import subprocess

from google.genai import types


def run_python_file(working_directory, file_path , args = []):
    abs_working_directory = os.path.abspath(working_directory)

    if file_path == '.':
        abs_file_path = abs_working_directory
    else:
        abs_file_path = os.path.join(abs_working_directory, file_path)
    if not abs_file_path.startswith(abs_working_directory):
        return (f"Error : {file_path} is not a file inside {working_directory}")
    if not os.path.isfile(abs_file_path):
        return (f"Error : {file_path} is not a valid file inside {working_directory}")

    if not abs_file_path.endswith('.py'):
        return (f"Error : {file_path} is not a Python file")

    try:
        final_args = ["python3", file_path]
        final_args.extend(args)
        output = subprocess.run(final_args, cwd=abs_working_directory, timeout=30, capture_output=True)
        final_string = f"""
        STDOUT : {output.stdout}
        STDERR : {output.stderr}
        """

        if output.stdout == "" and output.stderr == "":
            final_string += "no output produced\n"

        if output.returncode != 0:
            final_string += f"Process failed with return code {output.returncode}"    
        return final_string
    except Exception as e:
        return (f"Error running file {file_path}: {str(e)}")    


schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Executes a Python file within the working directory and returns the output from the interpreter.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Path to the Python file to execute, relative to the working directory.",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                items=types.Schema(
                    type=types.Type.STRING,
                    description="Optional arguments to pass to the Python file.",
                ),
                description="Optional arguments to pass to the Python file.",
            ),
        },
        required=["file_path"],
    ),
)    