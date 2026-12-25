from enum import Enum, auto
from dataclasses import dataclass
from typing import Final

# Constants
class Const:
    MAX_READ: Final = 10_000

# Types
class Expect(Enum):
    FILE = auto()
    DIR = auto()
    NEW_FILE = auto()

class Status(Enum):
    OK = auto()
    OUTSIDE = auto()
    NOT_FILE = auto()
    NOT_DIR = auto()
    IS_DIR = auto()

@dataclass(frozen=True)
class ResolvedPath:
    target: str
    status: Status
