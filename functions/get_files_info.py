import os

schema_get_files_info = {
    "type": "function",
    "function": {
        "name": "get_files_info",
        "description": "Lists files in a specified directory relative to the working directory, providing file size and directory status",
        "parameters": {
            "type": "object",
            "properties": {
                "directory": {
                    "type": "string",
                    "description": "Directory path to list files from, relative to the working directory (default is the working directory itself)",
                }
            },
        },
    },
}


def get_files_info(working_directory: str, directory: str = ".") -> str:
    try:
        working_dir_path = os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(working_dir_path, directory))
        is_valid_target_dir = (
            os.path.commonpath([working_dir_path, target_dir]) == working_dir_path
        )

        if not is_valid_target_dir:
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'

        if not os.path.isdir(target_dir):
            return f'Error: "{directory}" is not a directory'

        contents = os.listdir(target_dir)
        for content in contents:
            full_path = os.path.join(target_dir, content)
            is_dir = os.path.isdir(full_path)
            file_size = os.path.getsize(full_path)
            print(f"- {content}: {file_size=} bytes, {is_dir=}")

    except Exception as e:
        return f"Error: Exception {e}"

    return f'Success: "{directory}" is within the working directory'


def main() -> None:
    get_files_info("calculator")


if __name__ == "__main__":
    main()
