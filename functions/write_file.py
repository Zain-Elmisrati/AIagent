import os

from google.genai import types

def write_file(working_directory, file_path , content):
    abs_working_directory = os.path.abspath(working_directory)

    if file_path == '.':
        abs_file_path = abs_working_directory
    else:
        abs_file_path = os.path.join(abs_working_directory, file_path)
    if not abs_file_path.startswith(abs_working_directory):
        return (f"Error : {file_path} is not a file inside {working_directory}")
    if not os.path.isfile(abs_file_path):
        return (f"Error : {file_path} is not a valid file inside {working_directory}")

    parent_dir = os.path.dirname(abs_file_path)
    if not os.path.isdir(parent_dir):
        try:
            os.makedirs(parent_dir)
        except Exception as e:
            return (f"Error creating directory {parent_dir}: {e}")

    try:
        with open(abs_file_path, 'w') as f:
            f.write(content)
    except Exception as e :
        return (f"Error writing to file {abs_file_path}: {e}")        



schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Writes content to a file within the working directory. Creates the file if it doesn't exist.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Path to the file to write, relative to the working directory.",
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="Content to write to the file",
            ),
        },
        required=["file_path", "content"],
    ),
)