"""Multi-tools entry point: builds the main menu and runs the GUI loop."""

import customtkinter as ctk

from gui.main_menu import MainMenu

if __name__ == "__main__":
    ctk.set_appearance_mode("system")
    MainMenu().mainloop()
