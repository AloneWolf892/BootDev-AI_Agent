from functions.run_python_file import run_python_file

current_dir: str = "calculator"

list_of_files: list[dict[str, list[str] | None]] = [
    {"main.py": None},
    {"main.py": ["3 + 5"]},
    {"tests.py": None},
    {"../main.py": None},
    {"nonexistent.py": None},
    {"lorem.txt": None}
]

for entry in list_of_files:
    for k, v in entry.items():
        print(f"Trying to run {k} test with {v} arguments")
        print("====================================")
        print(run_python_file(current_dir, k, v))
        print()
