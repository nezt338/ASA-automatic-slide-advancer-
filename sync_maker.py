import os
import time

def create_lrc():
    print("=== ASA Sync Maker (.lrc Generator) ===")
    song_name = input("Enter output filename (without .lrc, e.g., my_song): ").strip()
    if not song_name:
        song_name = "my_song"

    print("\nPaste or type your lyrics line by line.")
    print("Type 'DONE' on a new line when finished:\n")

    lines = []
    while True:
        line = input()
        if line.strip().upper() == "DONE":
            break
        if line.strip():
            lines.append(line.strip())

    if not lines:
        print("No lyrics entered. Exiting.")
        return

    input("\nPress ENTER right when the song starts to sync the first line...")
    start_time = time.time()
    lrc_content = []

    for i, lyric in enumerate(lines):
        elapsed = time.time() - start_time
        mins = int(elapsed // 60)
        secs = elapsed % 60
        timestamp = f"[{mins:02d}:{secs:05.2f}]"
        lrc_content.append(f"{timestamp} {lyric}")

        print(f"Recorded: {timestamp} {lyric}")
        if i + 1 < len(lines):
            input(f"Press ENTER when the next line starts -> '{lines[i + 1]}'")

    script_dir = os.path.dirname(os.path.abspath(__file__))
    output_path = os.path.join(script_dir, f"{song_name}.lrc")

    with open(output_path, "w", encoding="utf-8") as f:
        f.write("\n".join(lrc_content) + "\n")

    print(f"\n✅ Saved successfully to '{song_name}.lrc'!")

if __name__ == "__main__":
    create_lrc()
