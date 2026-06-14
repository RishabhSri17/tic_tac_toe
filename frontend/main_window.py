from __future__ import annotations

from PySide6.QtWidgets import (
    QMainWindow,
    QWidget,
    QPushButton,
    QMessageBox,
    QVBoxLayout,
    QHBoxLayout,
    QLabel,
    QStatusBar,
)

from PySide6.QtCore import Qt

from frontend.board_widget import BoardWidget
from frontend.styles import (
    DARK_THEME,
    LIGHT_THEME,
)


class MainWindow(QMainWindow):

    def __init__(
        self,
        grid_size,
        click_handler,
        reset_handler,
    ):
        super().__init__()

        self.is_dark_mode = True

        self.setWindowTitle(
            f"Tic Tac Toe ({grid_size}x{grid_size})"
        )

        self.resize(900, 900)

        self.setStyleSheet(
            DARK_THEME
        )

        central_widget = QWidget()

        self.setCentralWidget(
            central_widget
        )

        main_layout = QVBoxLayout(
            central_widget
        )

        title = QLabel(
            "TIC TAC TOE"
        )

        title.setAlignment(
            Qt.AlignmentFlag.AlignCenter
        )

        title.setStyleSheet(
            """
            font-size:32px;
            font-weight:bold;
            """
        )

        self.theme_button = QPushButton(
            "🌙 Dark Mode"
        )

        self.theme_button.clicked.connect(
            self.toggle_theme
        )

        self.board_widget = BoardWidget(
            grid_size,
            click_handler,
        )

        self.reset_button = QPushButton(
            "Reset Game"
        )

        self.reset_button.clicked.connect(
            reset_handler
        )

        top_layout = QHBoxLayout()

        top_layout.addStretch()
        top_layout.addWidget(
            self.theme_button
        )

        main_layout.addLayout(
            top_layout
        )

        main_layout.addWidget(
            title
        )

        main_layout.addWidget(
            self.board_widget
        )

        main_layout.addWidget(
            self.reset_button
        )

        self.status_bar = QStatusBar()

        self.setStatusBar(
            self.status_bar
        )

    def toggle_theme(self):

        self.is_dark_mode = (
            not self.is_dark_mode
        )

        if self.is_dark_mode:

            self.setStyleSheet(
                DARK_THEME
            )

            self.theme_button.setText(
                "🌙 Dark Mode"
            )

        else:

            self.setStyleSheet(
                LIGHT_THEME
            )

            self.theme_button.setText(
                "☀ Light Mode"
            )

    def update_turn_status(
        self,
        player,
    ):

        self.status_bar.showMessage(
            f"Current Turn : {player}"
        )

    def show_game_result(
        self,
        message,
    ):

        QMessageBox.information(
            self,
            "Game Finished",
            message,
        )