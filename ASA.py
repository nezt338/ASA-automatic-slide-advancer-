import os
import time

# Slides format: (seconds_to_wait, lyric_line)
slides = [
    (2.0, "🎵 (Get ready...)"),
    (3.5, "Happy Birthday to you"),
    (3.5, "Happy Birthday to you"),
    (3.5, "Happy Birthday dear friend"),
    (4.0, "Happy Birthday to you! 🎉"),
]


def clear_screen():
    # Clears the terminal screen on Windows (cls) or Linux/Mac (clear)
    os.system("cls" if os.name == "nt" else "clear")


def run_asa():
    clear_screen()
    print("=== ASA: Automatic Slide Advancer ===")
    input("Press ENTER to start the song...")

    for index, (duration, lyric) in enumerate(slides):
        clear_screen()
        print("\n" * 3)
        print(f"   🎤 {lyric}")
        print("\n" * 2)

        # Shows a preview of the next line
        if index + 1 < len(slides):
            next_lyric = slides[index + 1][1]
            print(f"   Next: {next_lyric}")

        time.sleep(duration)

    clear_screen()
    print("\n" * 3)
    print("   👏 End of song!")
    print("\n" * 2)


if __name__ == "__main__":
    run_asa()
