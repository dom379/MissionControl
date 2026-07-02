import customtkinter as ctk
from app.ui.sidebar import Sidebar
from app.ui.dashboard import Dashboard


class MainWindow(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("Mission Control")
        self.geometry("1200x750")
        self.minsize(1000, 650)

        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)

        self.sidebar = Sidebar(self, self.change_page)
        self.sidebar.grid(row=0, column=0, sticky="nsw")

        self.content = ctk.CTkFrame(self, corner_radius=0)
        self.content.grid(row=0, column=1, sticky="nsew")

        self.change_page("Dashboard")

    def change_page(self, page_name):

        # Clear existing content
        for widget in self.content.winfo_children():
            widget.destroy()

        # Show dashboard
        if page_name == "Dashboard":
            dashboard = Dashboard(self.content)
            dashboard.pack(fill="both", expand=True)
            return

        # Placeholder for future pages
        label = ctk.CTkLabel(
            self.content,
            text=page_name,
            font=("Arial", 38, "bold")
        )
        label.pack(pady=(80, 10))

        sublabel = ctk.CTkLabel(
            self.content,
            text=f"{page_name} screen coming soon.",
            font=("Arial", 18)
        )
        sublabel.pack()