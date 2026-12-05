"""Hover help for list rows; selection details also work without a mouse."""
import tkinter as tk
from tkinter import ttk


class ListboxTooltip:
    def __init__(self, listbox, text_for_index):
        self.listbox = listbox
        self.text_for_index = text_for_index
        self.pending = None
        self.window = None
        self.index = None
        listbox.bind('<Motion>', self._motion, add='+')
        for event in ('<Leave>', '<ButtonPress>', '<MouseWheel>', '<Destroy>'):
            listbox.bind(event, self.hide, add='+')

    def _motion(self, event):
        index = self.listbox.nearest(event.y)
        box = self.listbox.bbox(index)
        if not box or not box[1] <= event.y < box[1] + box[3]:
            self.hide()
            return
        if index == self.index:
            return
        self.hide()
        self.index = index
        self.pending = self.listbox.after(
            450, lambda: self.show(index, event.x_root + 14, event.y_root + 18))

    def show(self, index, x, y):
        self.pending = None
        try:
            text = self.text_for_index(index)
        except (IndexError, tk.TclError):
            return
        if not text:
            return
        self.window = tk.Toplevel(self.listbox)
        self.window.withdraw()
        self.window.overrideredirect(True)
        self.window.transient(self.listbox.winfo_toplevel())
        ttk.Label(self.window, text=text, wraplength=460, justify='left',
                  padding=10, relief='solid').pack()
        self.window.update_idletasks()
        x = max(0, min(x, self.window.winfo_screenwidth() - self.window.winfo_reqwidth()))
        y = max(0, min(y, self.window.winfo_screenheight() - self.window.winfo_reqheight()))
        self.window.geometry(f'+{x}+{y}')
        self.window.deiconify()

    def hide(self, _event=None):
        if self.pending is not None:
            self.listbox.after_cancel(self.pending)
            self.pending = None
        if self.window is not None:
            self.window.destroy()
            self.window = None
        self.index = None
