from functions.get_file_content import get_file_content
from config import Const

list_of_files: list[str] = [
    "lorem.txt",
    "main.py",
    "pkg/calculator.py",
    "/bin/cat",
    "pkg/does_not_exist.py"
]

for entry in list_of_files:
    if entry == list_of_files[0]:
        result = get_file_content(Const.CWD, entry)
        print(f"lorem.txt length: {len(result)}")
        print(f"lorem.txt truncated: {'truncated' in result}")
        continue
    print(get_file_content(Const.CWD, entry))
