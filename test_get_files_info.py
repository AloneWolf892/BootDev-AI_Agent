from functions.get_files_info import get_files_info
from config import Const

list_of_dirs: list[str] = [
    ".",
    "pkg",
    "/bin",
    "../"
]
len_ls = len(list_of_dirs)

# result_list: list[str] = [""] * len_ls

for index in range(len_ls):
    print(get_files_info(Const.CWD, list_of_dirs[index]))
