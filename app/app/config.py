from pathlib import Path

# -------------------------------------------------
# Application
# -------------------------------------------------

APP_NAME = "Mission Control"
APP_VERSION = "0.1.0-alpha"

# -------------------------------------------------
# Window
# -------------------------------------------------

WINDOW_WIDTH = 1200
WINDOW_HEIGHT = 750

# -------------------------------------------------
# Database
# -------------------------------------------------

DATA_DIRECTORY = Path("data")
DATABASE_FILE = DATA_DIRECTORY / "mission_control.db"

# -------------------------------------------------
# Projects
# -------------------------------------------------

DEFAULT_PROJECTS = [
    "Maury Regional",
    "Silver Creek",
    "Cherry Grove",
    "Elevate Productions",
    "Personal",
]

# -------------------------------------------------
# Receipt Printer
# -------------------------------------------------

DEFAULT_PRINTER = None
RECEIPT_WIDTH = 32