import os
import subprocess


def run_python_file(
    working_directory: str, file_path: str, args: list[str] | None = None
) -> str:
    try:
        working_dir_path = os.path.abspath(working_directory)
        target_file_path = os.path.normpath(os.path.join(working_dir_path, file_path))
        is_valid_target_file_path = (
            os.path.commonpath([working_dir_path, target_file_path]) == working_dir_path
        )

        if not is_valid_target_file_path:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'

        if not os.path.isfile(target_file_path):
            return f'Error: "{file_path}" does not exist or is not a regular file.'

        if not target_file_path.endswith(".py"):
            return f'Error: "{file_path}" is not a Python file'

        command = ["python", target_file_path]
        if args is not None:
            command.extend(args)

        completedProcess = subprocess.run(
            command,
            cwd=str(working_dir_path),
            capture_output=True,
            text=True,
            timeout=30,
            check=False,
        )

        output_string = ""

        if completedProcess.returncode != 0:
            output_string += f"Process exited with code {completedProcess.returncode}"

        if (completedProcess.stdout is None) and (completedProcess.stderr is None):
            output_string += "No output produced"
        else:
            if completedProcess.stdout is not None:
                output_string += f"STDOUT:\n{completedProcess.stdout}"
            if completedProcess.stderr is not None and len(completedProcess.stderr) > 0:
                output_string += f"STDERR:\n{completedProcess.stderr}"
        return output_string

    except Exception as e:
        return f"Error: executing Python file: {e}"
