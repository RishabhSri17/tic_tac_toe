from __future__ import annotations

from typing import List


class WinChecker:
    @staticmethod
    def check_win_condition(
        board: List[List[str]],
        size: int,
    ) -> bool:

        for row in range(size):
            first = board[row][0]

            if first and all(
                board[row][col] == first
                for col in range(size)
            ):
                return True

        for col in range(size):
            first = board[0][col]

            if first and all(
                board[row][col] == first
                for row in range(size)
            ):
                return True

        first = board[0][0]

        if first and all(
            board[i][i] == first
            for i in range(size)
        ):
            return True

        first = board[0][size - 1]

        if first and all(
            board[i][size - i - 1] == first
            for i in range(size)
        ):
            return True

        return False