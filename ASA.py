import tkinter as tk

# Format: (seconds_to_wait, lyric_line)
slides = [
    (2.0, "🎵 (Get ready...)"),
    (3.5, "Happy Birthday to you"),
    (3.5, "Happy Birthday to you"),
    (3.5, "Happy Birthday dear friend"),
    (4.0, "Happy Birthday to you! 🎉"),
    (0.0, "👏 End of song!"),
]

class ASAWindow:
    def __init__(self, root):
        self.root = root
        self.root.title("ASA - Automatic Slide Advancer (v1.1)")
        self.root.geometry("900x500")
        self.root.configure(bg="#0f172a")

        # Main slide text
        self.lyric_label = tk.Label(
            root,
            text="Click Start to begin",
            font=("Segoe UI", 36, "bold"),
            fg="#f8fafc",
            bg="#0f172a",
            wraplength=820,
            justify="center",
        )
        self.lyric_label.pack(expand=True, pady=(40, 10))

        # Next line preview
        self.next_label = tk.Label(
            root,
            text="",
            font=("Segoe UI", 18),
            fg="#94a3b8",
            bg="#0f172a",
            wraplength=820,
            justify="center",
        )
        self.next_label.pack(pady=(0, 30))

        # Start button
        self.start_btn = tk.Button(
            root,
            text="▶ Start Slides",
            font=("Segoe UI", 14, "bold"),
            bg="#3b82f6",
            fg="white",
            padx=20,
            pady=8,
            borderwidth=0,
            cursor="hand2",
            command=self.start_slides,
        )
        self.start_btn.pack(pady=(0, 30))

        # Fullscreen shortcuts (F11 / Esc)
        self.fullscreen = False
        self.root.bind("<F11>", self.toggle_fullscreen)
        self.root.bind("<Escape>", self.exit_fullscreen)

    def toggle_fullscreen(self, event=None):
        self.fullscreen = not self.fullscreen
        self.root.attributes("-fullscreen", self.fullscreen)

    def exit_fullscreen(self, event=None):
        self.fullscreen = False
        self.root.attributes("-fullscreen", False)

    def start_slides(self):
        self.start_btn.config(state="disabled", text="Playing...")
        self.show_slide(0)

    def show_slide(self, index):
        if index >= len(slides):
            return

        duration, lyric = slides[index]
        self.lyric_label.config(text=lyric)

        if index + 1 < len(slides):
            self.next_label.config(text=f"Next: {slides[index + 1][1]}")
        else:
            self.next_label.config(text="")

        if duration > 0:
            self.root.after(int(duration * 1000), lambda: self.show_slide(index + 1))
        else:
            self.start_btn.config(state="normal", text="↺ Restart Slides")

if __name__ == "__main__":
    root = tk.Tk()
    app = ASAWindow(root)
    root.mainloop()
