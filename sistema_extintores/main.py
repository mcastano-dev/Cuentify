import sys

from PySide6.QtWidgets import QApplication

from config.logging_config import logger

from dal.database import Database

# Placeholder for main application logic

def main():
    logger.info("Starting Sistema Extintores HyM")
    app = QApplication(sys.argv)

    # TODO: Implement login and main window
    print("Application template created. Implement UI components.")

    # sys.exit(app.exec())

if __name__ == "__main__":
    main()