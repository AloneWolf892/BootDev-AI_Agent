from enum import Enum, IntEnum
from dataclasses import dataclass

# Constants
class Const(IntEnum):
    MAX_READ = 10_000

# Types
class ArchType(Enum):
    FILE = 1
    DIR = 2
    NEW = 3
    FAIL = 4

@dataclass
class Archive:
    target: str
    valid: bool
    id: ArchType
