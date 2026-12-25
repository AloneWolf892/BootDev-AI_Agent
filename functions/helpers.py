import os
from config import ArchType, Archive


def get_validate_target(path1: str, path2: str, data_type: ArchType) -> Archive:
    path1_abs: str = os.path.abspath(path1)
    target: str = os.path.normpath(os.path.join(path1_abs, path2))
    valid_target: bool = os.path.commonpath([path1_abs, target]) == path1_abs

    # Early return so nothing can be modified if outside of scope
    if not valid_target:
        return Archive(target=target,
                       valid=valid_target,
                       id=ArchType.FAIL)

    valid_type: ArchType

    match data_type:
        case ArchType.FILE:
            valid_type = ArchType.FILE if os.path.isfile(target) else ArchType.FAIL

        case ArchType.DIR:
            valid_type = ArchType.DIR if os.path.isdir(target) else ArchType.FAIL

        case ArchType.NEW:
            if os.path.isdir(target):
                return Archive(target=target,
                               valid=valid_target,
                               id=ArchType.FAIL)
            valid_type = ArchType.FILE

        case _:
            valid_type = ArchType.FAIL

    return Archive(target=target,
                   valid=valid_target,
                   id=valid_type)
