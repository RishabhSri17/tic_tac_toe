from __future__ import annotations

from PySide6.QtCore import QThread

from backend.game_engine import GameEngine
from backend.worker import ValidationWorker
from frontend.main_window import MainWindow
from interfaces.game_signals import GameSignals

from frontend.main_window import MainWindow

class GameController(MainWindow):

    def __init__(
        self,
        grid_size: int,
    ) -> None:

        self.engine = GameEngine(grid_size)

        super().__init__(
            grid_size,
            self.handle_cell_click,
            self.handle_reset_request,
        )

        self.signals = GameSignals()

        self.validation_thread = QThread()

        self.validation_worker = ValidationWorker()

        self.validation_worker.moveToThread(
            self.validation_thread
        )

        self.signals.validation_requested.connect(
            self.validation_worker.validate_board
        )

        self.validation_worker.result_ready.connect(
            self.handle_validation_result
        )

        self.validation_thread.start()

        self.update_turn_status(
            self.engine.current_player
        )

    def handle_cell_click(
        self,
        row: int,
        column: int,
    ) -> None:

        if not self.engine.place_symbol(
            row,
            column,
        ):
            return

        symbol = self.engine.current_player

        self.board_widget.update_cell_visual(
            row,
            column,
            symbol,
        )

        self.signals.validation_requested.emit(
            [r[:] for r in self.engine.board],
            self.engine.grid_size,
        )

    def handle_validation_result(
        self,
        winner_found: bool,
        draw_found: bool,
    ) -> None:

        if winner_found:

            self.show_game_result(
                f"Player {self.engine.current_player} Wins!"
            )

            return

        if draw_found:

            self.show_game_result(
                "Draw Game!"
            )

            return

        self.engine.switch_turn()

        self.update_turn_status(
            self.engine.current_player
        )

    def handle_reset_request(self) -> None:

        self.engine.reset_game()

        self.board_widget.clear_board_visual()

        self.update_turn_status(
            self.engine.current_player
        )

    def closeEvent(self, event) -> None:

        self.validation_thread.quit()

        self.validation_thread.wait()

        super().closeEvent(event)