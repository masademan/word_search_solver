from read import read_file, get_word_search_obj
from utils import get_filenames, make_choice, clear_console, positional_num
from solve import solve


def print_answer(word: str, answer: tuple[tuple[int, int], tuple[int, int]]) -> None:
    start = answer[0]
    dir = answer[1]

    direction_str = []
    if dir[0] == 1:
        direction_str.append("down")
    elif dir[0] == -1:
        direction_str.append("up")

    if dir[1] == 1:
        direction_str.append("right")
    elif dir[1] == -1:
        direction_str.append("left")

    print(f"\"{word}\" starts in the {positional_num(start[0] + 1)} row at the {positional_num(start[1] + 1)} letter, moving {" and to the ".join(direction_str)}")


if __name__ == "__main__":
    word_search_folder = "word_searches"
    word_searches = get_filenames(word_search_folder)
    word_search_choice = make_choice("Which word search to solve", word_searches)

    data = read_file(word_searches[word_search_choice], word_search_folder)
    word_search_obj = get_word_search_obj(data)

    clear_console()

    answers = solve(word_search_obj)

    for word, answer in answers.items():
        print_answer(word, answer)
