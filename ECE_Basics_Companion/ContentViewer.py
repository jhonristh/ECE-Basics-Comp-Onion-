# content_viewer.py
import tkinter as tk
from tkhtmlview import HTMLLabel



"""
==========================================()()()()()()()()()===========================================================
"""

class ContentViewer:
    def __init__(self, parent):
        self.container = tk.Frame(parent,
                                  bg="white")
        self.container.pack(fill=tk.BOTH,
                            expand=True)

        self.html = HTMLLabel(
            self.container,
            html="<h2>Welcome to ECE Basics Companion</h2><p>Select a topic.</p>",
            background="white"
        )
        self.html.pack(fill=tk.BOTH,
                       expand=True,
                       padx=15,
                       pady=15)

    def show_html(self, html_content):
        self.html.set_html(html_content)