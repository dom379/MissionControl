import customtkinter as ctk


class Sidebar(ctk.CTkFrame):
    def __init__(self, master, on_nav):
        super().__init__(master, width=240, corner_radius=0)

        self.on_nav = on_nav

        title = ctk.CTkLabel(
            self,
            text="MISSION\nCONTROL",
            font=("Arial", 26, "bold"),
            justify="left"
        )
        title.pack(padx=24, pady=(30, 25), anchor="w")

        pages = ["Dashboard", "Projects", "Calendar", "Inbox", "Receipts", "Reports"]

        for page in pages:
            button = ctk.CTkButton(
                self,
                text=page,
                anchor="w",
                height=42,
                command=lambda p=page: self.on_nav(p)
            )
            button.pack(fill="x", padx=20, pady=6)

        spacer = ctk.CTkFrame(self, fg_color="transparent")
        spacer.pack(expand=True, fill="both")

        settings = ctk.CTkButton(
            self,
            text="Settings",
            anchor="w",
            height=42,
            command=lambda: self.on_nav("Settings")
        )
        settings.pack(fill="x", padx=20, pady=20)