import yt_dlp
import os
import time
import random
from lib import Entry


def yt2mp3list(entries: list[Entry]) -> None:
    doned: int = 0

    # print(f"Start downloading with audio quality: {config.audio_quality}")

    # If no links read it from links
    for entry in entries:
        download_mp3_or_video(entry)
        doned += 1
        print_progress(doned, len(entries))
        time.sleep(randDelay())

    print("Done.")


def print_progress(current: int, total: int) -> None:
    maxLen: int = len(str(total))
    progress: float = current / total
    print(f"\rprogress: {int(progress * 100):>3}% ({current:>{maxLen}}/{total:>{maxLen}})")


def randDelay() -> float:
    return random.uniform(10, 25)


# TODO use quality specified in config
def download_mp3_or_video(entry: Entry) -> Entry | None:
    ydl_opts = {
        "outtmpl": os.path.join(entry.outdir, "%(title)s.%(ext)s"),
        "noplaylist": True,
        "quiet": True,
    }

    if entry.audio:
        ydl_opts["format"] = "bestaudio/best"
        ydl_opts["postprocessors"] = [{
            "key": "FFmpegExtractAudio",
            "preferredcodec": "mp3",
            "preferredquality": "192",
        }]
    else:
        # Prefer the best video at up to 1920×1080, plus the best audio.
        # Fall back to the best combined format if needed.
        ydl_opts["format"] = (
            "bestvideo[height<=1080][width<=1920]+bestaudio/"
            "best[height<=1080][width<=1920]/best"
        )
        ydl_opts["merge_output_format"] = "mp4"

    try:
        os.makedirs(entry.outdir, exist_ok=True)

        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(entry.url, download=True)
            entry.title = info.get("title", "")
            entry.duration = info.get("duration")

        return entry

    except Exception as e:
        print(f"Error in {entry.url}: {e}")
        return None
