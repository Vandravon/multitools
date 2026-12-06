"""Base class for tool windows: opens above the main menu and focused."""

import customtkinter as ctk


class ToolWindow(ctk.CTkToplevel):
    def __init__(self, master):
        super().__init__(master)
        # Make sure the tool window shows on top of the main menu.
        self.lift()
        self.focus_set()
