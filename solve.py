import numpy as np
from WordSearch import WordSearch


def process_word(word: str) -> str:
    return "".join(word.split(" "))


def solve(word_search: WordSearch) -> dict[str, tuple[tuple[int, int], tuple[int, int]] | None]:
    answers = {}

    for word in word_search.words:
        answers[word] = solve_one_word(word_search, word)

    return answers


def solve_one_word(word_search: WordSearch, word: str) -> tuple[tuple[int, int], tuple[int, int]] | None:
    word = process_word(word)

    if len(word) == 0:
        return None

    if word_search.dimensions[0] < len(word) or word_search.dimensions[1] < len(word):
        return None

    dirs = [
        np.array([1, 0]),  # Down
        np.array([1, 1]),
        np.array([0, 1]),  # Right
        np.array([-1, 1]),
        np.array([-1, 0]),  # Up
        np.array([-1, -1]),
        np.array([0, -1]),  # Left
        np.array([1, -1]),
    ]

    for dir in dirs:
        answer = solve_one_word_with_direction(word_search, word, dir)

        if answer is not None:
            return answer

    return None


def solve_one_word_with_direction(
    word_search: WordSearch, word: str, dir: np.ndarray
) -> tuple[tuple[int, int], tuple[int, int]] | None:
    m_range, n_range = word_search.get_range_with_dir(dir, len(word))

    for m in range(*m_range):
        for n in range(*n_range):
            if is_word_with_direction(word_search, word, dir, np.array([m, n])):
                return (m, n), tuple(dir.tolist())

    return None


def is_word_with_direction(word_search: WordSearch, word: str, dir: np.ndarray, start: np.ndarray) -> bool:
    for i in range(len(word)):
        if word_search.get(start + dir * i) != word[i]:
            return False

    return True
