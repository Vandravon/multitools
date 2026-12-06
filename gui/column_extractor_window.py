"""GUI window of the column extractor tool."""

import customtkinter as ctk

from core.column_extractor import extract_column
from gui.tool_window import ToolWindow
from utils.clipboard import copy_to_clipboard
from utils.validation import parse_positive_int

DELIMITERS = {
    "Tab": "\t",
    "Semicolon": ";",
    "Comma": ",",
    "Space": " ",
    "Pipe": "|",
}


class ColumnExtractorWindow(ToolWindow):
    """Paste delimited text, pick a 1-based column and a delimiter,
    then read the extracted values one per line."""

    def __init__(self, master):
        super().__init__(master)
        self.title("Column extractor")
        self.geometry("600x550")

        ctk.CTkLabel(self, text="Paste delimited text:").pack(padx=10, pady=(10, 0), anchor="w")
        self.input_text = ctk.CTkTextbox(self, height=150)
        self.input_text.pack(padx=10, pady=5, fill="x")

        controls = ctk.CTkFrame(self)
        controls.pack(padx=10, pady=5, fill="x")

        ctk.CTkLabel(controls, text="Column (1-based):").grid(row=0, column=0, padx=5, pady=5)
        self.column_entry = ctk.CTkEntry(controls, width=60)
        self.column_entry.insert(0, "2")
        self.column_entry.grid(row=0, column=1, padx=5, pady=5)

        ctk.CTkLabel(controls, text="Delimiter:").grid(row=0, column=2, padx=5, pady=5)
        self.delimiter_menu = ctk.CTkOptionMenu(controls, values=list(DELIMITERS))
        self.delimiter_menu.set("Tab")
        self.delimiter_menu.grid(row=0, column=3, padx=5, pady=5)

        ctk.CTkButton(controls, text="Extract", command=self.extract).grid(row=0, column=4, padx=5, pady=5)

        self.ignore_empty_var = ctk.CTkCheckBox(controls, text="Ignore empty lines")
        self.ignore_empty_var.grid(row=1, column=0, columnspan=2, padx=5, pady=5, sticky="w")
        self.ignore_empty_var.select()

        self.ignore_missing_var = ctk.CTkCheckBox(controls, text="Ignore lines with no value in the column")
        self.ignore_missing_var.grid(row=1, column=2, columnspan=3, padx=5, pady=5, sticky="w")
        self.ignore_missing_var.select()

        self.error_label = ctk.CTkLabel(self, text="", text_color="red")
        self.error_label.pack(padx=10, anchor="w")

        ctk.CTkLabel(self, text="Result (one value per line):").pack(padx=10, pady=(5, 0), anchor="w")
        self.output_text = ctk.CTkTextbox(self, height=150)
        self.output_text.pack(padx=10, pady=5, fill="x")

        ctk.CTkButton(self, text="Copy to clipboard", command=self.copy_result).pack(padx=10, pady=(0, 10))

    def extract(self):
        try:
            column = parse_positive_int(self.column_entry.get())
        except ValueError:
            self.error_label.configure(text="Column must be a positive integer.")
            return
        self.error_label.configure(text="")

        delimiter = DELIMITERS[self.delimiter_menu.get()]
        values = extract_column(
            self.input_text.get("1.0", "end"),
            column,
            delimiter,
            ignore_empty_lines=self.ignore_empty_var.get() == 1,
            ignore_missing_values=self.ignore_missing_var.get() == 1,
        )

        self.output_text.delete("1.0", "end")
        self.output_text.insert("1.0", "\n".join(values))

    def copy_result(self):
        copy_to_clipboard(self, self.output_text.get("1.0", "end").rstrip("\n"))
