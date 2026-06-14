from __future__ import annotations

from typing import Callable

from PySide6.QtWidgets import (
    QWidget,
    QPushButton,
    QGridLayout,
    QSizePolicy,
)


class BoardWidget(QWidget):
    def __init__(
        self,
        grid_size: int,
        click_handler: Callable[[int, int], None],
    ) -> None:
        super().__init__()

        self.buttons: list[list[QPushButton]] = []

        self.grid_layout = QGridLayout()
        self.grid_layout.setSpacing(2)
        self.grid_layout.setContentsMargins(0, 0, 0, 0)

        self.setLayout(self.grid_layout)

        for row in range(grid_size):
            self.grid_layout.setRowStretch(row, 1)

        for column in range(grid_size):
            self.grid_layout.setColumnStretch(column, 1)

        for row in range(grid_size):
            button_row: list[QPushButton] = []

            for column in range(grid_size):
                button = QPushButton()

                button.clicked.connect(
                    lambda checked=False, r=row, c=column:
                    click_handler(r, c)
                )

                button.setSizePolicy(
                    QSizePolicy.Policy.Expanding,
                    QSizePolicy.Policy.Expanding,
                )

                button.setMinimumSize(40, 40)

                button.setStyleSheet(
                    """
                    QPushButton {
                        background-color: #2d2d2d;
                        border: 1px solid #444444;
                        border-radius: 6px;
                        font-size: 24px;
                        font-weight: bold;
                        color: white;
                    }

                    QPushButton:hover {
                        background-color: #3a3a3a;
                    }
                    """
                )

                self.grid_layout.addWidget(
                    button,
                    row,
                    column,
                )

                button_row.append(button)

            self.buttons.append(button_row)

    def update_cell_visual(
        self,
        row: int,
        column: int,
        value: str,
    ) -> None:
        button = self.buttons[row][column]

        button.setText(value)
        button.setEnabled(False)

        if value == "X":
            button.setStyleSheet(
                """
                QPushButton {
                    background-color: #2d2d2d;
                    border: 1px solid #444444;
                    border-radius: 6px;
                    font-size: 28px;
                    font-weight: bold;
                    color: #4FC3F7;
                }
                """
            )
        else:
            button.setStyleSheet(
                """
                QPushButton {
                    background-color: #2d2d2d;
                    border: 1px solid #444444;
                    border-radius: 6px;
                    font-size: 28px;
                    font-weight: bold;
                    color: #FF8A65;
                }
                """
            )

    def clear_board_visual(self) -> None:
        for row_buttons in self.buttons:
            for button in row_buttons:
                button.setText("")
                button.setEnabled(True)

                button.setStyleSheet(
                    """
                    QPushButton {
                        background-color: #2d2d2d;
                        border: 1px solid #444444;
                        border-radius: 6px;
                        font-size: 24px;
                        font-weight: bold;
                        color: white;
                    }

                    QPushButton:hover {
                        background-color: #3a3a3a;
                    }
                    """
                )