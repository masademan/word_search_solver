import os
from typing import Callable
from utils import (
    clear_console,
    make_choice,
    input_get_int,
    positional_num,
    json_str_list,
    combine_string,
    get_letters_dimensions,
)


def get_dimensions(_word_search_data: dict[str, tuple[int, int] | list[str] | list[list[str]]]) -> tuple[int, int]:
    clear_console()

    grid_width = input_get_int("Input the width of the word search grid: ", "That is not an integer, try again")
    grid_height = input_get_int("Input the height of the word search grid: ", "That is not an integer, try again")

    return (grid_height, grid_width)


def print_dimensions(word_search_data: dict[str, tuple[int, int] | list[str] | list[list[str]]]) -> None:
    clear_console()

    grid_dimensions = word_search_data["dimensions"]
    print(f"Grid width: {grid_dimensions[1]}")
    print(f"Grid height: {grid_dimensions[0]}")

    input("Press enter to continue... ")


def get_letters(word_search_data: dict[str, tuple[int, int] | list[str] | list[list[str]]]) -> list[list[str]]:
    clear_console()

    grid_dimensions = word_search_data["dimensions"]
    if grid_dimensions[0] * grid_dimensions[1] == 0:
        print("First input the dimensions of the grid (neither dimension can be 0)")
        input("Press enter to continue... ")

        return word_search_data["letters"]

    old_letters = word_search_data["letters"]
    old_letters_dimensions = get_letters_dimensions(old_letters)

    letters = []

    for row_i in range(grid_dimensions[0]):
        letter_row = ["-"] * grid_dimensions[1]

        column_i = 0
        while column_i < grid_dimensions[1]:
            clear_console()
            print("Row so far:")
            print(f"  {" ".join(letter_row)}")
            print()

            print(f"Enter the letter in row {row_i + 1} in the {positional_num(column_i + 1)} position")
            if old_letters_dimensions == grid_dimensions:
                print(f'  (Enter "-" to use the old value, "{old_letters[row_i][column_i]}")')
            print("  (Enter an empty letter to quit early)")
            letter = input("  ").strip()

            if len(letter) == 0:
                return old_letters
            elif len(letter) != 1:
                print(f"\nInvalid letter length, has to be 1 not {len(letter)}")
                input("Press enter to continue... ")
                continue

            if letter == "-":
                letter_row[column_i] = old_letters[row_i][column_i]
            else:
                letter_row[column_i] = letter.upper()

            column_i += 1

        letters.append(letter_row)

    return letters


def print_letters(word_search_data: dict[str, tuple[int, int] | list[str] | list[list[str]]]) -> None:
    clear_console()

    grid_dimensions = word_search_data["dimensions"]
    if grid_dimensions[0] * grid_dimensions[1] == 0:
        print("First input the dimensions of the grid (neither dimension can be 0)")
        input("Press enter to continue... ")

        return

    letters = word_search_data["letters"]
    if grid_dimensions != get_letters_dimensions(letters):
        print("First input the letters in the grid")
        input("Press enter to continue... ")

        return

    rows = ["   ".join(row) for row in letters]

    print("\n\n".join(rows))
    input("\nPress enter to continue... ")


def get_words(_word_search_data: dict[str, tuple[int, int] | list[str] | list[list[str]]]) -> list[str]:
    words = []
    words_added = set()

    while True:
        clear_console()

        print("Enter a word to search for")
        print("  (Quit by inputting an empty string)")
        word = input("  ").strip().upper()

        if len(word) == 0:
            break

        if word in words_added:
            print("\nThis word has already been added")
            input("Press enter to continue... ")
            continue

        words.append(word)
        words_added.add(word)

    return words


def print_words(word_search_data: dict[str, tuple[int, int] | list[str] | list[list[str]]]) -> None:
    clear_console()

    words = word_search_data["words"]
    if len(words) == 0:
        print("First input words since there aren't any currently", end="")
    else:
        print("\n".join(words))

    input("\nPress enter to continue... ")


def string_all_data(
    word_search_data: dict[str, tuple[int, int] | list[str] | list[list[str]]], for_file: bool = False
) -> str:
    indent = 4
    indentation = " "
    lines = ["{"]

    dimensions = word_search_data["dimensions"]
    if for_file:
        dimensions = list(dimensions)

    letters = word_search_data["letters"]

    words = word_search_data["words"]

    # Dimensions
    lines.append(
        combine_string(
            indentation * indent,
            '"dimensions": ',
            str(dimensions),
            ",",
        )
    )

    # Letters
    letter_rows = []
    for i in range(len(letters)):
        string_pieces = [indentation * indent * 2, json_str_list(letters[i])]

        if i != len(letters) - 1:
            string_pieces.append(",")

        letter_rows.append(combine_string(*string_pieces))

    lines.append(
        combine_string(
            f'{indentation * indent}"letters": [',
            *letter_rows,
            f"{indentation * indent}],",
            separator="\n",
        )
    )

    # Words
    word_rows = []
    for i in range(len(words)):
        string_pieces = [indentation * indent * 2, '"', words[i], '"']

        if i != len(words) - 1:
            string_pieces.append(",")

        word_rows.append(combine_string(*string_pieces))

    lines.append(
        combine_string(
            f'{indentation * indent}"words": [',
            *word_rows,
            f"{indentation * indent}]",
            separator="\n",
        )
    )

    # Ending of json
    lines.append("}")

    if not for_file and word_search_data["dimensions"] != get_letters_dimensions(word_search_data["letters"]):
        print("WARNING: THE DIMENSIONS OF THE LETTERS AND THE INPUTTED DIMENSIONS DON'T MATCH")
        print("         THIS DATA CAN'T BE SAVED PROPERLY UNTIL THIS IS FIXED\n")

    return "\n".join(lines)


def get_filename(folder: str = "") -> str:
    clear_console()

    print("Enter the filename to save the data to")
    print("You don't have to add .json to the end, that's done automatically")
    filename = input("Filename: ")

    if not filename.endswith(".json"):
        filename += ".json"

    return os.path.join(folder, filename)


def action_func(
    word_search_data: dict[str, tuple[int, int] | list[str]],
    sub_menu_name: str,
    data_dict_name: str,
    get_func: Callable[
        [dict[str, tuple[int, int] | list[str] | list[list[str]]]], tuple[int, int] | list[str] | list[list[str]]
    ],
    print_func: Callable[[dict[str, tuple[int, int] | list[str] | list[list[str]]]], None],
) -> None:
    while True:
        action_choice = make_choice(
            f"{sub_menu_name} actions:", ["View data", "Set data", "Return to main menu"], "Which action to take? "
        )

        if action_choice == 0:
            print_func(word_search_data)
        elif action_choice == 1:
            word_search_data[data_dict_name] = get_func(word_search_data)
        elif action_choice == 2:
            return


if __name__ == "__main__":
    word_search_data = {
        "dimensions": (0, 0),
        "letters": [],
        "words": [],
    }

    while True:
        menu_choice = make_choice(
            "Main menu",
            ["Dimensions", "Letters in grid", "Words", "View data", "Save data", "Quit"],
            "Which action to take? ",
        )
        if menu_choice == 0:  # Dimensions
            action_func(word_search_data, "Dimension", "dimensions", get_dimensions, print_dimensions)
        elif menu_choice == 1:  # Letters in grid
            action_func(word_search_data, "Letters in grid", "letters", get_letters, print_letters)
        elif menu_choice == 2:  # Words
            action_func(word_search_data, "Word", "words", get_words, print_words)
        elif menu_choice == 3:  # View data
            clear_console()
            print(string_all_data(word_search_data))
            # print(json.dumps(word_search_data, indent=4))
            input("\nPress enter to continue... ")
        elif menu_choice == 4:  # Save data
            clear_console()

            if word_search_data["dimensions"] != get_letters_dimensions(word_search_data["letters"]):
                save_choice = make_choice(
                    "Are you sure you want to continue?\nThe dimensions of the letters don't match the dimensions inputted",
                    ["Yes", "No"],
                    "Continue? ",
                )
                if save_choice == 1:
                    continue

            filename = get_filename("word_searches")

            with open(filename, "w", encoding="utf-8") as f:
                f.write(string_all_data(word_search_data, for_file=True))
                # json.dump(word_search_data, f, indent=4)
        elif menu_choice == 5:  # Quit
            break
