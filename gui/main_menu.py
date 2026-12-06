"""Main launcher window: one button per registered tool."""

import customtkinter as ctk

from gui.column_extractor_window import ColumnExtractorWindow

# Registry of available tools: (button label, window class).
# Adding a tool = adding one line here.
TOOLS = [
    ("Column extractor", ColumnExtractorWindow),
]


class MainMenu(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("Multi-tools")
        self.geometry("400x300")

        ctk.CTkLabel(self, text="Select a tool:", font=ctk.CTkFont(size=16)).pack(pady=(20, 10))
        for name, window_class in TOOLS:
            ctk.CTkButton(
                self,
                text=name,
                command=lambda cls=window_class: cls(self),
            ).pack(pady=5, padx=40, fill="x")
