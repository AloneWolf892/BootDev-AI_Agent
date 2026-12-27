import os
from config import ResolvedPath, Expect, Status
from functions.helpers import get_validate_target

schema_write_file = {
    "type": "function",
    "function": {
        "name": "write_file",
        "description": "Writes contents to a specified file, whose path is relative to the working directory",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "File path to write to, relative to the working directory",
                },
                "content": {
                    "type": "string",
                    "description": "Content that is intended to be written into the file, replacing all previous contents it had"
                }
            },
            "required": ["file_path", "content"]
        },
    },
}

def write_file(working_directory: str, file_path: str, content: str) -> str:
    archive: ResolvedPath = get_validate_target(
        working_directory, file_path, Expect.NEW_FILE)

    match archive.status:
        case Status.OUTSIDE:
            return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'

        case Status.IS_DIR:
            return f'Error: Cannot write to "{file_path}" as it is a directory'

    try:
        os.makedirs(os.path.dirname(archive.target), exist_ok=True)
        with open(archive.target, "w") as file:
            file.write(content)
    except Exception as e:
        return f"Error: {e}"

    return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
