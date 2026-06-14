from __future__ import annotations

from typing import List


class GameEngine:
    def __init__(self, grid_size: int) -> None:
        self.grid_size = grid_size
        self.current_player = "X"

        self.board: List[List[str]] = [
            [""] * grid_size for _ in range(grid_size)
        ]

    def place_symbol(
        self,
        row: int,
        column: int,
    ) -> bool:

        if self.board[row][column]:
            return False

        self.board[row][column] = self.current_player
        return True

    def switch_turn(self) -> None:
        self.current_player = (
            "O" if self.current_player == "X" else "X"
        )

    def reset_game(self) -> None:
        self.current_player = "X"

        self.board = [
            [""] * self.grid_size
            for _ in range(self.grid_size)
        ]

    def is_board_full(self) -> bool:
        return all(
            cell
            for row in self.board
            for cell in row
        )