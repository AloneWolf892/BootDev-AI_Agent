import os
from functions.helpers import get_validate_target
from config import ResolvedPath, Expect, Status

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
                },
            },
        },
    },
}

def get_files_info(working_directory: str, directory: str = ".") -> str:
    archive: ResolvedPath = get_validate_target(
        working_directory, directory, Expect.DIR)

    match archive.status:
        case Status.OUTSIDE:
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
        case Status.NOT_DIR:
            return f'Error: "{directory}" is not a directory'

    try:
        ls: list[str] = os.listdir(archive.target)
    except Exception as e:
        return f"Error: {e}"
    len_ls = len(ls)
    pre_output: list[str] = [""] * (len_ls + 1)
    if directory == ".":
        pre_output[0] = "Result for current directory:"
    else:
        pre_output[0] = f"Result for '{directory}' directory:"
    for index in range(len_ls):
        filepath: str = os.path.join(archive.target, ls[index])
        isdir: bool = os.path.isdir(filepath)
        try:
            size: int = os.path.getsize(filepath)
        except Exception as e:
            return f'Error: {e}'
        pre_output[index + 1] = f"- {ls[index]}: file_size={size} bytes, is_dir={isdir}"

    pre_output.append("\n")
    output: str = "\n".join(pre_output)
    return output
