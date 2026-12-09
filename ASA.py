import os
import re
import time
import tkinter as tk
from tkinter import filedialog

def parse_lrc(filepath):
    """Reads an .lrc file and returns a sorted list of (seconds, lyric_line)."""
    slides = []
    if not os.path.exists(filepath):
        return slides

    pattern = re.compile(r"\[(\d+):(\d+(?:\.\d+)?)\]\s*(.*)")
    with open(filepath, "r", encoding="utf-8") as file:
        for line in file:
            match = pattern.match(line.strip())
            if match:
                minutes = int(match.group(1))
                seconds = float(match.group(2))
                lyric = match.group(3)
                total_seconds = minutes * 60 + seconds
                slides.append((total_seconds, lyric))

    slides.sort(key=lambda x: x[0])
    return slides

class ASAWindow:
    def __init__(self, root):
        self.root = root
        self.root.title("ASA v1.2 - Automatic Slide Advancer")
        self.root.geometry("950x550")
        self.root.configure(bg="#0f172a")

        self.slides = []
        self.running = False
        self.elapsed_time = 0.0
        self.last_tick = None
        self.current_index = -1

        # Main slide display
        self.lyric_label = tk.Label(
            root,
            text="Load an .lrc file or press Start",
            font=("Segoe UI", 36, "bold"),
            fg="#f8fafc",
            bg="#0f172a",
            wraplength=860,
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
            wraplength=860,
            justify="center",
        )
        self.next_label.pack(pady=(0, 25))

        # Control bar
        controls = tk.Frame(root, bg="#1e293b", padx=15, pady=10)
        controls.pack(pady=(0, 20))

        btn_style = {
            "font": ("Segoe UI", 11, "bold"),
            "fg": "white",
            "borderwidth": 0,
            "padx": 14,
            "pady": 6,
            "cursor": "hand2",
        }

        tk.Button(controls, text="📂 Open .lrc", bg="#475569", command=self.load_file, **btn_style).pack(side="left", padx=5)
        self.play_btn = tk.Button(controls, text="▶ Play", bg="#3b82f6", command=self.toggle_play, **btn_style)
        self.play_btn.pack(side="left", padx=5)
        tk.Button(controls, text="⏭ Next Slide", bg="#0284c7", command=self.skip_slide, **btn_style).pack(side="left", padx=5)
        tk.Button(controls, text="↺ Restart", bg="#64748b", command=self.restart, **btn_style).pack(side="left", padx=5)

        self.timer_label = tk.Label(
            controls,
            text="00:00.0",
            font=("Consolas", 13, "bold"),
            fg="#e2e8f0",
            bg="#1e293b",
            padx=12,
        )
        self.timer_label.pack(side="left")

        # Bottom tip bar
        tk.Label(
            root,
            text="Shortcuts: Space = Play/Pause | Right Arrow = Next Slide | F11 = Fullscreen",
            font=("Consolas", 10),
            fg="#64748b",
            bg="#020617",
            pady=5,
        ).pack(fill="x", side="bottom")

        # Keyboard shortcuts
        self.fullscreen = False
        self.root.bind("<F11>", self.toggle_fullscreen)
        self.root.bind("<Escape>", self.exit_fullscreen)
        self.root.bind("<space>", lambda e: self.toggle_play())
        self.root.bind("<Right>", lambda e: self.skip_slide())

        # Auto-load happybirthday.lrc if present in the same folder
        if os.path.exists("happybirthday.lrc"):
            self.slides = parse_lrc("happybirthday.lrc")
            self.lyric_label.config(text="Loaded: happybirthday.lrc\nPress Play to start!")

        self.update_loop()

    def toggle_fullscreen(self, event=None):
        self.fullscreen = not self.fullscreen
        self.root.attributes("-fullscreen", self.fullscreen)

    def exit_fullscreen(self, event=None):
        self.fullscreen = False
        self.root.attributes("-fullscreen", False)

    def load_file(self):
        filepath = filedialog.askopenfilename(
            title="Select a Lyric File",
            filetypes=[("LRC Lyric Files", "*.lrc"), ("All Files", "*.*")],
        )
        if filepath:
            self.slides = parse_lrc(filepath)
            self.restart()
            filename = os.path.basename(filepath)
            self.lyric_label.config(text=f"Loaded: {filename}\nPress Play to start!")

    def toggle_play(self):
        if not self.slides:
            self.lyric_label.config(text="Please load an .lrc file first!")
            return

        if self.running:
            self.running = False
            self.play_btn.config(text="▶ Resume")
        else:
            self.running = True
            self.last_tick = time.time()
            self.play_btn.config(text="⏸ Pause")

    def skip_slide(self):
        if not self.slides:
            return
        next_idx = self.current_index + 1
        if next_idx < len(self.slides):
            self.elapsed_time = self.slides[next_idx][0]
            self.last_tick = time.time()
            self.render_slide()

    def restart(self):
        self.running = False
        self.elapsed_time = 0.0
        self.last_tick = None
        self.current_index = -1
        self.play_btn.config(text="▶ Play")
        self.timer_label.config(text="00:00.0")
        if self.slides:
            self.lyric_label.config(text="Ready! Press Play to start.")
            self.next_label.config(text=f"First slide: {self.slides[0][1]}")

    def render_slide(self):
        active_idx = 0
        for i, (timestamp, _) in enumerate(self.slides):
            if self.elapsed_time >= timestamp:
                active_idx = i

        self.current_index = active_idx
        self.lyric_label.config(text=self.slides[active_idx][1])

        if active_idx + 1 < len(self.slides):
            self.next_label.config(text=f"Next: {self.slides[active_idx + 1][1]}")
        else:
            self.next_label.config(text="👏 End of song!")

    def update_loop(self):
        if self.running and self.slides:
            now = time.time()
            self.elapsed_time += now - self.last_tick
            self.last_tick = now

            mins = int(self.elapsed_time // 60)
            secs = self.elapsed_time % 60
            self.timer_label.config(text=f"{mins:02d}:{secs:04.1f}")
            self.render_slide()

        self.root.after(100, self.update_loop)

if __name__ == "__main__":
    root = tk.Tk()
    app = ASAWindow(root)
    root.mainloop()
