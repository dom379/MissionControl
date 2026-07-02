import customtkinter as ctk


class Dashboard(ctk.CTkFrame):
    def __init__(self, master):
        super().__init__(master)

        self.grid_columnconfigure((0, 1), weight=1)

        #
        # Welcome Section
        #
        title = ctk.CTkLabel(
            self,
            text="Good Morning, Dom",
            font=("Arial", 34, "bold")
        )
        title.grid(row=0, column=0, columnspan=2,
                   sticky="w", padx=30, pady=(30, 5))

        subtitle = ctk.CTkLabel(
            self,
            text="Here's your mission for today.",
            font=("Arial", 18)
        )
        subtitle.grid(row=1, column=0, columnspan=2,
                      sticky="w", padx=30, pady=(0, 25))

        #
        # Dashboard Cards
        #
        self.create_card(2, 0, "Today's Tasks", "8")
        self.create_card(2, 1, "Overdue", "2")
        self.create_card(3, 0, "Projects", "5")
        self.create_card(3, 1, "Print My Day", "Ready")

    def create_card(self, row, column, title, value):
        card = ctk.CTkFrame(self, height=140)

        card.grid(
            row=row,
            column=column,
            padx=20,
            pady=15,
            sticky="nsew"
        )

        label = ctk.CTkLabel(
            card,
            text=title,
            font=("Arial", 18)
        )
        label.pack(anchor="w", padx=20, pady=(20, 5))

        value_label = ctk.CTkLabel(
            card,
            text=value,
            font=("Arial", 40, "bold")
        )
        value_label.pack(anchor="w", padx=20)