from enum import Enum, auto
from dataclasses import dataclass
from typing import Final

# Types
class Expect(Enum):
    FILE = auto()
    DIR = auto()
    NEW_FILE = auto()
    PYTHON = auto()

class Status(Enum):
    OK = auto()
    OUTSIDE = auto()
    NOT_FILE = auto()
    NOT_PYTHON = auto()
    NOT_DIR = auto()
    IS_DIR = auto()

@dataclass(frozen=True)
class ResolvedPath:
    target: str
    status: Status
 
# Constants
class Const:
    CWD: Final = "./calculator"
    MAX_AGENT_ITERATIONS: Final = 20
    MAX_READ: Final = 10_000
    EXT_DICT: Final = {
        Expect.PYTHON: ".py"
    }
