from config import Const, ResolvedPath, Expect, Status
from functions.helpers import get_validate_target

schema_get_file_content = {
    "type": "function",
    "function": {
        "name": "get_file_content",
        "description": "Reads the contents of a file truncated to a max of {Const.MAX_READ}",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "File path to read from, relative to the working directory",
                },
            },
        },
    },
}

def get_file_content(working_directory: str, file_path: str) -> str:

    archive: ResolvedPath = get_validate_target(
        working_directory, file_path, Expect.FILE)

    match archive.status:
        case Status.OUTSIDE:
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
        case Status.NOT_FILE:
            return f'Error: File not found or is not a regular file: "{file_path}"'

    try:
        with open(archive.target, "r") as file:
            content = file.read(Const.MAX_READ)
            if file.read(1):
                content += f'\n[... File "{file_path}" truncated at {Const.MAX_READ} characters]'
    except Exception as e:
        return (f"Error: {e}")

    return content
