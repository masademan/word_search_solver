import os
import json
from WordSearch import WordSearch
from utils import clear_console, make_choice, get_filenames, get_letters_dimensions


def read_file(filename: str, folder: str = "") -> dict[str, tuple[int, int] | list[str] | list[list[str]]]:
    filepath = os.path.join(folder, filename)

    if not os.path.exists(filepath):
        raise FileNotFoundError(f"File {filepath} does not exist")

    with open(filepath, "r", encoding="utf-8") as f:
        data = json.load(f)

    data["dimensions"] = tuple(data["dimensions"])

    return data


def get_word_search_obj(data: dict[str, tuple[int, int] | list[str] | list[list[str]]]) -> WordSearch:
    return WordSearch(
        tuple(data["dimensions"]),
        data["letters"],
        data["words"],
    )


def print_dimensions(grid_dimensions: tuple[int, int], letters: list[list[str]]) -> None:
    clear_console()

    print(f"Grid width (file): {grid_dimensions[1]}")
    print(f"Grid height (file): {grid_dimensions[0]}")

    print()

    letters_dimensions = get_letters_dimensions(letters)
    print(f"Grid width (letters): {letters_dimensions[1]}")
    print(f"Grid height (letters): {letters_dimensions[0]}")

    input("Press enter to continue... ")


def print_letters(letters: list[list[str]]) -> None:
    clear_console()

    rows = ["   ".join(row) for row in letters]

    print("\n\n".join(rows))
    input("\nPress enter to continue... ")


def print_words(words: list[str]) -> None:
    clear_console()

    print("\n".join(words))
    input("\nPress enter to continue... ")


if __name__ == "__main__":
    word_search_folder = "word_searches"
    word_searches = get_filenames(word_search_folder)
    word_search_choice = make_choice("Which word search to read", word_searches)

    data = read_file(word_searches[word_search_choice], word_search_folder)

    while True:
        read_choice = make_choice(
            "Read options", ["Dimensions", "Letters in grid", "Words", "Quit"], "What action to take? "
        )

        if read_choice == 0:
            print_dimensions(data["dimensions"], data["letters"])
        elif read_choice == 1:
            print_letters(data["letters"])
        elif read_choice == 2:
            print_words(data["words"])
        elif read_choice == 3:
            break
