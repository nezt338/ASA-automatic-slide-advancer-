# 🎵 ASA — Automatic Slide Advancer

**ASA (Automatic Slide Advancer)** is a Python desktop application that displays song lyrics in a clean presentation window, advancing slides automatically from `.lrc` lyric files.

## 🚀 Features (v1.2)
- **`.lrc` File Support:** Load any standard `.lrc` lyric file via the file picker (`📂 Open .lrc`) or auto-load `happybithday.lrc`.
- **Sync Maker Tool (`sync_maker.py`):** Easily generate `.lrc` files by tapping `Enter` along with the music.
- **Full Playback Controls:** Play, Pause, Resume, Restart, and manually skip slides (`Space` and `Right Arrow` shortcuts).
- **Presentation Window:** Dark-mode `tkinter` UI with next-line preview and `F11` fullscreen mode.

## 📂 Project Structure
- `ASA.py` — Main graphical slide advancer player.
- `sync_maker.py` — Terminal tool to record and generate `.lrc` files in real time.
- `parabens.lrc` — Sample synchronized lyric file for quick testing.

## 🗺️ Roadmap
- [ ] **v2.0:** Real-time playback synchronization with VLC Media Player.
- [ ] **v3.0:** Automatic lyric timestamp alignment from `.txt` + `.mp3`/`.mp4` using AI speech recognition.

## 🛠️ Built With
- Python 3 (`tkinter`, `re`, `time`, `os`)

## ▶️ How to Run
1. Make sure you have Python 3 installed.
2. Start the slide presentation window:
```bash
python ASA.py
```
3. *(Optional)* Create a new `.lrc` file by tapping along to a song:
```bash
python sync_maker.py
```
