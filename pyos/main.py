
import tkinter as tk
from tkinter import scrolledtext, filedialog, messagebox
import os, time

# ----------------- Window Manager -----------------
class WindowManager:
    def __init__(self, root, taskbar_frame):
        self.root = root
        self.taskbar_frame = taskbar_frame
        self.windows = {}

    def open_app(self, app_id, title, icon, create_fn):
        if app_id in self.windows:
            win = self.windows[app_id]["win"]
            win.deiconify()
            win.lift()
            return

        # نافذة التطبيق
        win = tk.Toplevel(self.root)
        win.title(title)
        win.geometry("700x500+250+120")
        win.protocol("WM_DELETE_WINDOW", lambda aid=app_id: self.close_app(aid))
        create_fn(win)

        # زر في شريط المهام
        btn = tk.Button(self.taskbar_frame, text=icon, width=4, height=2,
                        bg="#2d2d2d", fg="white", relief="flat",
                        command=lambda aid=app_id: self.toggle_app(aid))
        btn.pack(side="left", padx=2, pady=2)

        self.windows[app_id] = {"win": win, "btn": btn}

    def toggle_app(self, app_id):
        win = self.windows[app_id]["win"]
        if win.state() == "normal":
            win.withdraw()
        else:
            win.deiconify()
            win.lift()

    def close_app(self, app_id):
        win = self.windows[app_id]["win"]
        btn = self.windows[app_id]["btn"]
        win.destroy()
        btn.destroy()
        del self.windows[app_id]

# ----------------- Fake Apps -----------------
def terminal(win):
    txt = scrolledtext.ScrolledText(win, bg="black", fg="lime",
                                    insertbackground="lime", font=("Consolas", 11))
    txt.pack(fill="both", expand=True)
    txt.insert("end", "Welcome to PyOS Terminal\npyos> ")

def explorer(win):
    tk.Label(win, text="File Explorer (simulated)", font=("Segoe UI", 12)).pack(pady=20)

def browser(win):
    tk.Label(win, text="Fake Browser", font=("Segoe UI", 12)).pack(pady=20)

def settings(win):
    tk.Label(win, text="Settings (fake)", font=("Segoe UI", 12)).pack(pady=20)

# -------- Word App (Fake) --------
def word_app(win):
    text_area = tk.Text(win, wrap="word", font=("Segoe UI", 12))
    text_area.pack(fill="both", expand=True)

    def new_file():
        text_area.delete("1.0", tk.END)

    def open_file():
        file = filedialog.askopenfilename(defaultextension=".txt",
                                          filetypes=[("Text Files", "*.txt")])
        if file:
            with open(file, "r", encoding="utf-8") as f:
                text_area.delete("1.0", tk.END)
                text_area.insert(tk.END, f.read())

    def save_file():
        file = filedialog.asksaveasfilename(defaultextension=".txt",
                                            filetypes=[("Text Files", "*.txt")])
        if file:
            with open(file, "w", encoding="utf-8") as f:
                f.write(text_area.get("1.0", tk.END))
            messagebox.showinfo("Saved", "File saved successfully!")

    toolbar = tk.Frame(win, bg="#e0e0e0", height=30)
    toolbar.pack(fill="x")

    tk.Button(toolbar, text="New", command=new_file).pack(side="left", padx=5, pady=2)
    tk.Button(toolbar, text="Open", command=open_file).pack(side="left", padx=5, pady=2)
    tk.Button(toolbar, text="Save", command=save_file).pack(side="left", padx=5, pady=2)

# ----------------- Desktop -----------------
class PyOS_Win10:
    def __init__(self, root):
        self.root = root
        self.root.title("Mohammed-os")
        self.root.geometry("1000x600")
        self.root.configure(bg="#1e1e1e")

        # سطح المكتب
        self.desktop = tk.Canvas(root, bg="#1e1e1e", highlightthickness=0)
        self.desktop.pack(fill="both", expand=True)

        # شريط المهام
        self.taskbar = tk.Frame(root, bg="#202020", height=40)
        self.taskbar.pack(side="bottom", fill="x")

        # زر Start
        self.start_btn = tk.Button(self.taskbar, text="⊞", font=("Segoe UI", 14),
                                   bg="#202020", fg="white", relief="flat",
                                   command=self.open_start)
        self.start_btn.pack(side="left", padx=6)

        # مكان أيقونات البرامج المفتوحة
        self.task_icons = tk.Frame(self.taskbar, bg="#202020")
        self.task_icons.pack(side="left", padx=5)

        # الساعة
        self.clock_lbl = tk.Label(self.taskbar, bg="#202020", fg="white", font=("Segoe UI", 11))
        self.clock_lbl.pack(side="right", padx=8)
        self.update_clock()

        # مدير النوافذ
        self.wm = WindowManager(root, self.task_icons)

        # أيقونات سطح المكتب
        self.add_icon("Terminal", "🖥", lambda: self.wm.open_app("term", "Terminal", "🖥", terminal), 50, 50)
        self.add_icon("Explorer", "📁", lambda: self.wm.open_app("explorer", "Explorer", "📁", explorer), 50, 140)
        self.add_icon("Browser", "🌐", lambda: self.wm.open_app("browser", "Browser", "🌐", browser), 50, 230)
        self.add_icon("Settings", "⚙️", lambda: self.wm.open_app("settings", "Settings", "⚙️", settings), 50, 320)
        self.add_icon("Word", "📄", lambda: self.wm.open_app("word", "Word (Fake)", "📄", word_app), 150, 50)

    def add_icon(self, text, emoji, cmd, x, y):
        btn = tk.Button(self.root, text=f"{emoji}\n{text}", width=8, height=4,
                        bg="#2d2d2d", fg="white", relief="flat", command=cmd)
        self.desktop.create_window(x, y, anchor="nw", window=btn)

    def open_start(self):
        menu = tk.Toplevel(self.root)
        menu.title("Start")
        menu.geometry("200x250+10+350")
        menu.configure(bg="#2d2d2d")
        tk.Label(menu, text="Start Menu", bg="#2d2d2d", fg="white",
                 font=("Segoe UI", 12, "bold")).pack(pady=10)
        tk.Button(menu, text="Shutdown", width=15, command=self.root.quit).pack(pady=10)

    def update_clock(self):
        self.clock_lbl.config(text=time.strftime("%H:%M:%S"))
        self.root.after(1000, self.update_clock)

# ----------------- Run -----------------
if __name__ == "__main__":
    root = tk.Tk()
    app = PyOS_Win10(root)
    root.mainloop()

