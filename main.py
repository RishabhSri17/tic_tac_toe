import sys

from PySide6.QtWidgets import QApplication

from frontend.start_window import StartWindow


def main():

    app = QApplication(sys.argv)

    window = StartWindow()

    window.show()

    sys.exit(app.exec())


if __name__ == "__main__":
    main()