from __future__ import annotations

from PySide6.QtCore import QObject, Signal


class GameSignals(QObject):
    board_updated = Signal(int, int, str)
    turn_changed = Signal(str)

    validation_requested = Signal(list, int)

    result_ready = Signal(bool, bool)

    game_finished = Signal(str)