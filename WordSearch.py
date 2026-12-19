import numpy as np


class WordSearch:
    def __init__(self, dimensions: tuple[int, int], letters: list[str], words: list[str]):
        self.dimensions = dimensions
        self.grid = np.array(letters).reshape(dimensions)
        self.words = words

    @classmethod
    def from_json_format(cls, data: dict[str, list[str] | tuple[int, int]]) -> WordSearch:
        letters = []

        for row in data["letters"]:
            letters.extend(row.split(" "))

        return cls(data["dimensions"], letters, data["words"])

    def to_json_format(self) -> dict[str, list[str] | tuple[int, int]]:
        data = {}

        # Dimensions
        data["dimensions"] = self.dimensions

        # Letters in each row
        data["letters"] = self.grid.tolist()

        # Words
        data["words"] = self.words

        return data

    def get(self, position: np.ndarray) -> str:
        if position.shape != (2,):
            raise IndexError(f"Indexing dimension has to be (2, ), not {position.shape}")

        return self.grid[position[0], position[1]]

    def get_range_with_dir(self, dir: np.ndarray, word_len: str) -> tuple[tuple[int, int], tuple[int, int]]:
        m_range = (0, self.grid.shape[0])
        n_range = (0, self.grid.shape[1])

        if dir[0] == -1:
            m_range = (word_len - 1, self.grid.shape[0])
        elif dir[0] == 1:
            m_range = (0, self.grid.shape[0] - word_len + 1)

        if dir[1] == -1:
            n_range = (word_len - 1, self.grid.shape[1])
        elif dir[1] == 1:
            n_range = (0, self.grid.shape[1] - word_len + 1)

        return m_range, n_range
