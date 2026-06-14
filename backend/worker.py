from __future__ import annotations

from typing import List

from PySide6.QtCore import QObject, Signal, Slot

from backend.win_checker import WinChecker


class ValidationWorker(QObject):

    result_ready = Signal(bool, bool)

    @Slot(list, int)
    def validate_board(
        self,
        board: List[List[str]],
        size: int,
    ) -> None:

        winner_found = WinChecker.check_win_condition(
            board,
            size,
        )

        draw_found = (
            not winner_found
            and all(
                cell
                for row in board
                for cell in row
            )
        )

        self.result_ready.emit(
            winner_found,
            draw_found,
        )