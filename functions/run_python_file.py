import subprocess
import os
import sys
from config import ResolvedPath, Expect, Status
from functions.helpers import get_validate_target


def run_python_file(working_directory: str, file_path: str, args: list[str] | None = None) -> str:
    archive: ResolvedPath = get_validate_target(
        working_directory, file_path, Expect.PYTHON)

    match archive.status:
        case Status.OUTSIDE:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        case Status.NOT_FILE:
            return f'Error: "{file_path}" does not exist or is not a regular file'
        case Status.NOT_PYTHON:
            return f'Error: "{file_path}" is not a Python file'

    command = [sys.executable, archive.target]

    if args:
        command.extend(args)

    try:
        result: subprocess.CompletedProcess = subprocess.run(
            command,
            text=True,
            timeout=30,
            cwd=os.path.abspath(working_directory),
            capture_output=True
        )
    except Exception as e:
        return f"Error: executing Python file: {e}"

    output: str = ""

    if result.returncode != 0:
        output += f"Process exited with code {result.returncode}\n"

    if (not result.stdout) and (not result.stderr):
        output += "No output produced\n"
    else:
        output += f"STDOUT:\n{result.stdout}\nSTDERR:\n{result.stderr}"

    return output
