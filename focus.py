import tkinter as tk
from tkinter import font

class ProductivitySuite:
    def __init__(self, root):
        self.root = root
        self.root.title("Focus Session Manager")
        self.root.geometry("320x280")
        self.root.resizable(False, False) 
        
        self.title_font = font.Font(family="Segoe UI", size=28, weight="bold")
        self.label_font = font.Font(family="Segoe UI", size=12)
        self.btn_font = font.Font(family="Segoe UI", size=11, weight="bold")

        self.initial_time = 25 * 60  # 25 minutes
        self.time_left = self.initial_time
        self.running = False

        main_frame = tk.Frame(root, padx=20, pady=20)
        main_frame.pack(expand=True)

        self.label = tk.Label(main_frame, text="25:00", font=self.title_font, fg="#333333")
        self.label.pack(pady=(0, 20))

        self.btn = tk.Button(main_frame, text="Start Focus Session", command=self.toggle_focus, 
                             font=self.btn_font, bg="#0078D7", fg="white", padx=15, pady=8, relief="flat")
        self.btn.pack(pady=(0, 15))

        self.status = tk.Label(main_frame, text="Ready to focus", font=self.label_font, fg="gray")
        self.status.pack()

    def toggle_focus(self):
        if not self.running:
            self.running = True
            self.status.config(text="Session active - Focus Mode ON", fg="#107C10") # Vert plus moderne
            self.btn.config(text="Stop Session", bg="#D9534F") # Rouge pour le stop
            self.update_timer()
        else:
            self.running = False
            self.status.config(text="Session interrupted", fg="#D9534F")
            self.btn.config(text="Start Focus Session", bg="#0078D7") # Bleu Microsoft standard

    def update_timer(self):
        if self.running and self.time_left > 0:
            minutes, seconds = divmod(self.time_left, 60)
            self.label.config(text=f"{minutes:02d}:{seconds:02d}")
            self.time_left -= 1
            self.root.after(1000, self.update_timer)
        elif self.running:
            self.label.config(text="00:00")
            self.status.config(text="Session finished! Great job.", fg="#0078D7")
            self.running = False
            self.btn.config(text="Start Focus Session", bg="#0078D7")
            self.time_left = self.initial_time # Réinitialisation du timer

if __name__ == "__main__":
    root = tk.Tk()
    root.attributes('-topmost', True)
    app = ProductivitySuite(root)
    root.mainloop()