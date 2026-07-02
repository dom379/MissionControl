import customtkinter as ctk

from app.database.database import Database
from app.ui.main_window import MainWindow

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

if __name__ == "__main__":

    db = Database()
    db.initialize()

    app = MainWindow()
    app.mainloop()

    db.close()