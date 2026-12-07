import os


def get_files_info(working_directory: str, directory: str = ".") -> str:
    try:
        working_dir_path = os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(working_dir_path, directory))
        is_valid_target_dir = (
            os.path.commonpath([working_dir_path, target_dir]) == working_dir_path
        )
        if not is_valid_target_dir:
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'

        if not os.path.isdir(directory):
            return f'Error: "{directory}" is not a directory'
    except Exception as e:
        return f"Error: Exception {e}"

    return f'Success: "{directory}" is within the working directory'


def main() -> None:
    get_files_info("calculator")


if __name__ == "__main__":
    main()
