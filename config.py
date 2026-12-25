from enum import Enum, IntEnum
from dataclasses import dataclass

# Constants


class const(IntEnum):
    MAX_READ = 10_000

# Types


class ArchType(Enum):
    FILE = 1,
    DIR = 2,
    FAIL = 3


@dataclass
class Archive:
    target: str
    valid: bool
    id: ArchType | None
