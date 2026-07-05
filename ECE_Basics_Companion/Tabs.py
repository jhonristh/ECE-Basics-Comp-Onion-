# tabs_manager.py
import tkinter as tk
from tkinter import ttk
from Database import (TAB_TOPICS, DATABASE_HTML)
from Utils import open_gwa_calculator



class TabsManager:
    def __init__(self, parent, listbox, content_viewer, root):
        self.listbox = listbox
        self.viewer = content_viewer
        self.root = root


        self.notebook = ttk.Notebook(parent)
        self.notebook.pack(fill="x")

        self.tabs = {}
        for tab in TAB_TOPICS:
            frame = tk.Frame(self.notebook)
            self.notebook.add(frame, text=tab)
            self.tabs[tab] = frame

        self.notebook.bind("<<NotebookTabChanged>>", self.on_tab_change)
        self.load_tab("Home")

    def load_tab(self, tab):
        self.listbox.delete(0, tk.END)
        for topic in TAB_TOPICS[tab]:
            self.listbox.insert(tk.END, topic)

    def on_tab_change(self, _):
        tab = self.notebook.tab(self.notebook.select(), "text")
        self.load_tab(tab)

    def handle_selection(self):
        if not self.listbox.curselection():
            return

        topic = self.listbox.get(self.listbox.curselection())
        tab = self.notebook.tab(self.notebook.select(), "text")

        if topic == "GWA Calculator":
            open_gwa_calculator(self.root)
            return

        html = DATABASE_HTML.get(tab, {}).get(topic)
        if html:
            self.viewer.show_html(html)

    def go_to_tab(self, tab_name):
        if tab_name in self.tabs:
            self.notebook.select(self.tabs[tab_name])
            self.load_tab(tab_name)
