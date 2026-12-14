import os

schema_write_file = {
    "type": "function",
    "function": {
        "name": "write_file",
        "description": "Write contents to a specified file.",
        "parameters": {
            "type": "object",
            "properties": {
                "type": "object",
                "properties": {
                    "file_path": {
                        "type": "string",
                        "description": "Path to file name, related to the working directory.",
                    },
                    "content": {
                        "type": "string",
                        "description": "Content to be written into the specified file.",
                    },
                },
            },
            "required": ["file_path", "content"],
        },
    },
}


def write_file(working_directory: str, file_path: str, content: str) -> str:
    try:
        working_dir_path = os.path.abspath(working_directory)
        target_file_path = os.path.normpath(os.path.join(working_dir_path, file_path))
        is_valid_target_file = (
            os.path.commonpath([working_dir_path, target_file_path]) == working_dir_path
        )

        if not is_valid_target_file:
            return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'

        if os.path.isdir(target_file_path):
            return f'Error: Cannot write to "{file_path}" as  it is a directory'

        os.makedirs(os.path.dirname(target_file_path), exist_ok=True)

        with open(target_file_path, "w") as f:
            f.write(content)
            return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'

    except Exception as e:
        return f"Error: Exception {e}"
