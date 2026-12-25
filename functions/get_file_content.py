from config import Const, ArchType, Archive
from functions.helpers import get_validate_target


def get_file_content(working_directory: str, file_path: str) -> str:

    archive: Archive = get_validate_target(
        working_directory, file_path, ArchType.FILE)

    if not archive.valid:
        return f'Error: Cannot list "{file_path}" as it is outside the permitted working directory'

    if archive.id != ArchType.FILE:
        return f'Error: File not found or is not a regular file: "{file_path}"'
    try:
        with open(archive.target, "r") as file:
            content = file.read(Const.MAX_READ)
            if file.read(1):
                content += f'\n[... File "{file_path}" truncated at {Const.MAX_READ} characters]'
    except Exception as e:
        return (f"Error: {e}")

    return content
