import os
import subprocess


def clear_console():
    subprocess.run("cls" if os.name == "nt" else "clear", shell=True)


def make_choice(question_or_statement: str, choices: list[str], question: str = "", do_clear_console: bool = True) -> int:
    while True:
        if do_clear_console:
            clear_console()
        print(question_or_statement)

        for i in range(len(choices)):
            print(f"  {i + 1}: {choices[i]}")

        print()
        answer = input(question).strip()

        if answer.isdecimal() and 1 <= int(answer) <= len(choices):
            break

    return int(answer) - 1


def input_get_int(output: str = "", error_msg: str = "", do_clear_console: bool = True) -> int:
    answer = ""

    while True:
        answer = input(output).strip()

        if answer.isdecimal():
            break

        if do_clear_console:
            clear_console()
        if error_msg != "":
            print(error_msg)

    return int(answer)


def positional_num(num: int) -> str:
    suffix = "th"
    str_num = str(num)

    if len(str_num) < 2 or str_num[-2] != "1":
        if str_num[-1] == "1":
            suffix = "st"
        if str_num[-1] == "2":
            suffix = "nd"
        if str_num[-1] == "3":
            suffix = "rd"

    return str_num + suffix


def json_str_list(l: list[str]) -> str:
    s = ["["]

    for i in range(len(l)):
        s.append(f'"{l[i]}"')

        if i != len(l) - 1:
            s.append(", ")

    s.append("]")

    return "".join(s)


def combine_string(*string_pieces: tuple[str, ...], separator: str = "") -> str:
    return separator.join(string_pieces)


def get_letters_dimensions(letters: list[list[str]]) -> tuple[int, int]:
    return (len(letters), 0 if len(letters) == 0 else len(letters[0]))


def get_filenames(folder: str = "") -> list[str]:
    filenames = []

    for filename in os.listdir(folder):
        if os.path.isfile(os.path.join(folder, filename)):
            filenames.append(filename)

    return filenames
