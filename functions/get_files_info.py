import os
from functions.helpers import get_validate_target
from config import ArchType, Archive


def get_files_info(working_directory: str, directory: str = ".") -> str:
    archive: Archive = get_validate_target(
        working_directory, directory, ArchType.DIR)

    if not archive.valid:
        return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'

    if archive.id != ArchType.DIR:
        return f'Error: "{directory}" is not a directory'

    ls: list[str] = os.listdir(archive.target)
    len_ls = len(ls)
    pre_output: list[str] = [""] * (len_ls + 1)
    if directory == ".":
        pre_output[0] = "Result for current directory:"
    else:
        pre_output[0] = f"Result for '{directory}' directory:"
    for index in range(len_ls):
        filepath: str = os.path.join(archive.target, ls[index])
        isdir: bool = os.path.isdir(filepath)
        size: int = os.path.getsize(filepath)

        pre_output[index + 1] = f"- {ls[index]}: file_size={size} bytes, is_dir={isdir}"

    pre_output.append("\n")
    output: str = "\n".join(pre_output)
    return output
