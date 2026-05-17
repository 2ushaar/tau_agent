import os
from config import MAX_CHARS
from google.genai import types

def get_file_content(working_directory, file_path):
    try:
        wkg_dir_abs = os.path.abspath(working_directory)
        target_path = os.path.normpath(os.path.join(wkg_dir_abs, file_path))

        valid_target_dir = os.path.commonpath([wkg_dir_abs, target_path]) == wkg_dir_abs
        if not valid_target_dir:
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'

        if not os.path.isfile(target_path):
            return f'Error: File not found or is not a regular file: "{file_path}"'

        with open(target_path, "r", encoding="utf-8") as f:
            content = f.read(MAX_CHARS)
            if f.read(1):
                content += f'[...File "{file_path}" truncated at {MAX_CHARS} characters]'
        return content
    except Exception as e:
        return f"Error: {e}"


schema_get_file_content = types.FunctionDeclaration(
    name = "get_file_content",
    description = f"Retrieves the content (at most {MAX_CHARS} characters) of a specified file within the working directory, call this directly if file name is provided",
    parameters = types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path" : types.Schema(
                type=types.Type.STRING,
                description="Path to the file to read, relative to the working directory",
            ),
        },
    ),
)