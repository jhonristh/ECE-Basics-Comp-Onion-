#Main Runner for ECE Basics Companion
#built in libs
import random #randomchoicenumber
import tkinter as tk #my gui
from tkinter import messagebox #for pop-up messages
from PIL import Image #library for image display, manipulation and loading
# Add ANTIALIAS alias for backward compatibility
if not hasattr(Image, "ANTIALIAS"): #smooth resize even old files
    Image.ANTIALIAS = Image.Resampling.LANCZOS

#imported from other py files
from Tabs import TabsManager
from Utils import open_gwa_calculator
from Database import (TAB_TOPICS, DATABASE_HTML)
from ContentViewer import ContentViewer # HTML viewer

"""
==========================================()()()()()()()()()===========================================================
"""
### THE BEHIND THE SCENES

# ================== GUI SET-UP ==================
root = tk.Tk() #my main window named root
root.geometry("900x600") #size by pixels
root.title("ECE Basics Companion")
root.resizable(False, False) #no resize, can't do adaptive widgets
print("Program Started")

# ================== EXIT QUOTES ==================
exit_quotes = [
    "If you want to lead the orchestra, you must turn your back to the crowd. – Max Lucado",
    "To get something you never had, you have to do something you never did. – José N. Harris",
    "Get busy living, or get busy dying. – Andy Dufresne",
    "The only way to do great work is to love what you do. – Steve Jobs",
    "Whether you think you can or you think you can’t, you’re right. – Henry Ford",
    "Do or do not; there is no try. – Yoda",
    "You either run the day or the day runs you. – Jim Rohn",
    "The future belongs to those who believe in the beauty of their dreams. – Eleanor Roosevelt",
    "Success is not final, failure is not fatal: It is the courage to continue that counts. – Winston Churchill",
    "Believe you can and you're halfway there. – Theodore Roosevelt"
] #List of my personal favorite quotes

def on_quit(): #App's function when closing
    quote = random.choice(exit_quotes)
    if messagebox.askyesno("Quit",
                           f"Done Learning?\n\n💡 Motivation:\n{quote}"):
        root.destroy() #exit
    print("Program Terminated")

root.protocol("WM_DELETE_WINDOW", on_quit)



"""
==========================================()()()()()()()()()===========================================================
"""

# ================== MENUBAR ==================
menubar = tk.Menu(root)
#Home Buttoon
menubar.add_command(
    label="🏠 Home",
    command=lambda: tabs.go_to_tab("Home")
)
#Space
menubar.add_cascade(label=" " * 236)  # spacing
#Help Button
help_menu = tk.Menu(menubar, tearoff=0)
help_menu.add_command(
    label="ℹ️ About",
    command=lambda: (
        tabs.go_to_tab("Help"),
        listbox.selection_clear(0, tk.END),
        listbox.selection_set(0)
    )
)
help_menu.add_command(
    label="📚 References",
    command=lambda: (
        tabs.go_to_tab("Help"),
        listbox.selection_clear(0, tk.END),
        listbox.selection_set(1)
    )
)
menubar.add_cascade(label="🛠️Help", menu=help_menu)
menubar.add_command(label="❌ Close", command=on_quit)

root.config(menu=menubar)


"""
==========================================()()()()()()()()()===========================================================
"""
## Main Frame
# ================== 1 HEADER ==================
header_frame = tk.Frame(root,
                        height=60,
                        bg="black",
                        relief=tk.GROOVE)
header_frame.pack(fill="x")
header_frame.columnconfigure(0, weight=1)
header_frame.columnconfigure(1, weight=2)

# Search bar (left)
search_frame = tk.Frame(header_frame,
                        bd=1,
                        relief=tk.SUNKEN)
search_frame.grid(row=0,
                  column=0,
                  sticky="nsew",
                  padx=5,
                  pady=5)
tk.Label(search_frame,
         text="Finding Something...").pack(anchor="w")
search_entry = tk.Entry(search_frame)
search_entry.pack(fill=tk.X, padx=5)
tk.Button(search_frame, text="Search").pack(fill=tk.X, padx=5, pady=3)

# Title (Right)
title_frame = tk.Frame(header_frame, bd=1, relief=tk.SUNKEN, bg="white")
title_frame.grid(row=0, column=1, sticky="nsew", padx=5, pady=5)
tk.Label(
    title_frame,
    text="ECE BASICS COMPANION",
    font=("Arial", 25, "bold"),
    bg="white",
    fg="black"
).pack(expand=True)

# ================== BODY FRAME ==================
body_frame = tk.Frame(root)
body_frame.pack(fill=tk.BOTH,
                expand=True)

# LEFT PANEL (Topics list)
left_frame = tk.Frame(body_frame, width=230)
left_frame.pack(side=tk.LEFT,
                fill=tk.Y,
                padx=5,
                pady=5)
left_frame.pack_propagate(False)
tk.Label(left_frame,
         text="Topics",
         font=("Arial", 10, "bold")).pack(anchor="n", pady=5)

listbox_frame = tk.Frame(left_frame)
listbox_frame.pack(fill=tk.BOTH,
                   expand=True,
                   pady=5)

scrollbar = tk.Scrollbar(listbox_frame)
scrollbar.pack(side=tk.RIGHT,
               fill=tk.Y)

listbox = tk.Listbox(listbox_frame, yscrollcommand=scrollbar.set)
listbox.pack(side=tk.LEFT,
             fill=tk.BOTH,
             expand=True)
scrollbar.config(command=listbox.yview)

# RIGHT PANEL (Content display)
right_frame = tk.Frame(body_frame,
                       bd=1,
                       relief=tk.GROOVE)
right_frame.pack(side=tk.RIGHT,
                 fill=tk.BOTH,
                 expand=True,
                 padx=5,
                 pady=5)

content_viewer = ContentViewer(right_frame)

"""
==============================()()()()()()()()()=======================================================================
"""

# ================== TABS MANAGER ==================
tabs = TabsManager(
    parent=right_frame,
    listbox=listbox,
    content_viewer=content_viewer,
    root=root
)


# ================== GLOBAL SEARCH ==================
def bind_global_search(entry, listbox, tabs_manager):
    def on_key_release(event):
        query = entry.get().lower().strip()
        listbox.delete(0, tk.END)

        if not query:
            current_tab = tabs_manager.notebook.tab(
                tabs_manager.notebook.select(), "text"
            )
            tabs_manager.load_tab(current_tab)
            return

        for tab, topics in TAB_TOPICS.items():
            for topic in topics:
                if query in topic.lower():
                    listbox.insert(tk.END, f"[{tab}] {topic}")

    entry.bind("<KeyRelease>", on_key_release)

bind_global_search(search_entry, listbox, tabs)

# ================== LISTBOX SELECTION ==================
def unified_listbox_select(event):
    if not listbox.curselection():
        return

    item = listbox.get(listbox.curselection()[0])

    # GWA Calculator special case
    if item == "GWA Calculator":
        open_gwa_calculator(root)
        return

    # Global search jump
    if item.startswith("[") and "] " in item:
        tab_name, topic_name = item[1:].split("] ", 1)
        tabs.notebook.select(tabs.tabs[tab_name])
        tabs.load_tab(tab_name)
        try:
            idx = tabs.listbox.get(0, tk.END).index(topic_name)
            tabs.listbox.selection_set(idx)
        except ValueError:
            pass
        item = topic_name

    # Display content using ContentViewer
    tab_name = tabs.notebook.tab(tabs.notebook.select(), "text")
    topic_html = DATABASE_HTML.get(tab_name, {}).get(item, "<h2>No content available</h2>")
    content_viewer.show_html(topic_html)

listbox.bind("<<ListboxSelect>>", unified_listbox_select)

# ================== QUOTE BAR - FOOTER FRAMME ==================
quote_frame = tk.Frame(root, height=25)
quote_frame.pack(fill=tk.X)
tk.Label(
    quote_frame,
    text="“Engineering mastery begins with fundamentals.” ECE Basics Companion v1.0.0 - Jargon(2026)",
    font=("Arial", 10, "italic")
).pack(pady=2)


root.mainloop()
