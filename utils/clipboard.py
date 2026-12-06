"""Clipboard helpers shared by tool windows."""


def copy_to_clipboard(widget, text):
    """Replace the system clipboard content with `text`.

    `widget` is any Tk widget used as clipboard owner.
    """
    widget.clipboard_clear()
    widget.clipboard_append(text)
