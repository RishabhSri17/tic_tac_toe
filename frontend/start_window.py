from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QWidget,
    QLabel,
    QPushButton,
    QVBoxLayout,
    QSpinBox,
)

from controller.game_controller import GameController


class StartWindow(QWidget):

    def __init__(self):
        super().__init__()

        self.setWindowTitle("Tic Tac Toe")
        self.resize(400, 250)

        layout = QVBoxLayout(self)

        title = QLabel("TIC TAC TOE")
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)

        title.setStyleSheet(
            """
            font-size:30px;
            font-weight:bold;
            """
        )

        self.size_input = QSpinBox()

        self.size_input.setMinimum(3)
        self.size_input.setMaximum(51)
        self.size_input.setSingleStep(2)
        self.size_input.setValue(5)

        start_button = QPushButton("Start Game")

        start_button.clicked.connect(
            self.start_game
        )

        layout.addStretch()

        layout.addWidget(title)
        layout.addWidget(self.size_input)
        layout.addWidget(start_button)

        layout.addStretch()

    def start_game(self):

        board_size = self.size_input.value()

        self.game_window = GameController(
            board_size
        )

        self.game_window.show()

        self.close()