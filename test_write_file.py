from functions.write_file import write_file

current_dir: str = "calculator"

list_of_files: dict[str, str] = {
    "lorem.txt": "wait, this isn't lorem ipsum",
    "pkg/morelorem.txt": "lorem ipsum dolor sit amet",
    "/tmp/temp.txt": "this should not be allowed"
}

for k, v in list_of_files.items():
    print(f"{write_file(current_dir, k, v)}")
