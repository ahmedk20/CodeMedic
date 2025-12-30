import os
from config import MAX_FILE_CHARS
from google.genai import types


def get_file_content(working_directory, file_path):
    try:
        # Resolve absolute paths
        working_dir_abs = os.path.abspath(working_directory)
        target_file = os.path.abspath(
            os.path.join(working_dir_abs, file_path)
        )

        # Guardrail: ensure target_file is inside working_directory
        if os.path.commonpath([working_dir_abs, target_file]) != working_dir_abs:
            return (
                f'Error: Cannot read "{file_path}" '
                f'as it is outside the permitted working directory'
            )

        # Must be a regular file
        if not os.path.isfile(target_file):
            return (
                f'Error: File not found or is not a regular file: "{file_path}"'
            )

        # Read file safely with truncation
        with open(target_file, "r", encoding="utf-8", errors="replace") as f:
            content = f.read(MAX_FILE_CHARS)

            # Check if file was truncated
            if f.read(1):
                content += (
                    f'\n[...File "{file_path}" truncated at '
                    f'{MAX_FILE_CHARS} characters]'
                )

        return content

    except Exception as e:
        return f"Error: {str(e)}"


schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Reads the contents of a file relative to the working directory",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="File path to read from, relative to the working directory",
            ),
        },
        required=["file_path"],
    ),
)
