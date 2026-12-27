import subprocess
import os
import sys
from config import ResolvedPath, Expect, Status
from functions.helpers import get_validate_target

schema_run_python_file = {
    "type": "function",
    "function": {
        "name": "run_python_file",
        "description": "Runs a given python file with given arguments, relative to the working directory",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "Path to the python file intended to be executed, relative to the working directory",
                },
                "args": {
                    "type": "array",
                    "items": {
                        "type": "string",
                        "description": "Arguments to pass onto the given file"
                    }
                }
            },
            "required": ["file_path"]
        },
    },
}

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

    parts: list[str] = []

    if result.returncode != 0:
        parts.append(f"Process exited with code {result.returncode}")

    if (not result.stdout) and (not result.stderr):
        parts.append("No output produced")
    if result.stdout:
        parts.append(f"STDOUT:\n{result.stdout}")
    if result.stderr:
        parts.append(f"STDERR:\n{result.stderr}")

    output: str = "\n".join(parts)
    return output
