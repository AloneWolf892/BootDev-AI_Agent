from functions.run_python_file import run_python_file

current_dir: str = "calculator"

list_of_files: list[tuple[str, list[str] | None]] = [
    ("main.py", None),
    ("main.py", ["3 + 5"]),
    ("tests.py", None),
    ("../main.py", None),
    ("nonexistent.py", None),
    ("lorem.txt", None)
]

for entry in list_of_files:
    print(f"Trying to run {entry[0]} test with {entry[1]} arguments")
    print("====================================")
    print(run_python_file(current_dir, entry[0], entry[1]))
    print()
