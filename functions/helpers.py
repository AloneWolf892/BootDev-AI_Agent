import os
from config import ResolvedPath, Expect, Status


def get_validate_target(working_dir: str, relative_path: str, data_type: Expect) -> ResolvedPath:
    base_path: str = os.path.abspath(working_dir)
    target: str = os.path.normpath(os.path.join(base_path, relative_path))

    # Early return so nothing can be modified if outside of scope
    if not os.path.commonpath([base_path, target]) == base_path:
        return ResolvedPath(target=target, status=Status.OUTSIDE)

    match data_type:
        case Expect.FILE:
            status = Status.OK if os.path.isfile(target) else Status.NOT_FILE

        case Expect.DIR:
            status = Status.OK if os.path.isdir(target) else Status.NOT_DIR

        case Expect.NEW_FILE:
            status = Status.IS_DIR if os.path.isdir(target) else Status.OK

    return ResolvedPath(target=target, status=status)
