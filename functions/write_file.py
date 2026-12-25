import os
from config import Archive, ArchType
from functions.helpers import get_validate_target


def write_file(working_directory: str, file_path: str, content: str) -> str:
    archive: Archive = get_validate_target(
        working_directory, file_path, ArchType.NEW)

    if not archive.valid:
        return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'

    if archive.id == ArchType.FAIL:
        return f'Error: Cannot write to "{file_path}" as it is a directory'

    try:
        os.makedirs(os.path.dirname(archive.target), exist_ok=True)
        with open(archive.target, "w") as file:
            file.write(content)
    except Exception as e:
        return f"Error: {e}"

    return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
