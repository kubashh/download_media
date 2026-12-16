import yt_dlp
import os
import time
import random
from lib import Entry, Config


def yt2mp3list(config: Config) -> None:
    doned: int = 0

    print(f"Start downloading with audio quality: {config.audio_quality}")

    # Make dir for output
    os.makedirs(config.outdir, exist_ok=True)

    # If no links read it from links
    for entry in config.entries:
        download_mp3(entry, config)
        doned += 1
        print_progress(doned, len(config.links))
        time.sleep(randDelay())

    print("Done.")


def print_progress(current: int, total: int) -> None:
    progress = current / total
    print(f"\rprogress: {progress * 100}% ({current}/{total})")


def randDelay() -> float:
    return random.uniform(10, 25)


def download_mp3(entry: Entry, config: Config) -> None:
    ydl_opts = {
        "format": "bestaudio/best", # TODO use quality specified in config
        "outtmpl": os.path.join(config.outdir, "%(title)s.%(ext)s"),
        "noplaylist": True,
        "quiet": True
    }

    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(entry.url, download=True)

            title: str | None = info.get("title", "")
            duration: str = format_duration(info.get("duration"))
            upload_date = info.get("upload_date", "")

            file_path: str = ydl.prepare_filename(info)
            mp3_path: str = os.path.splitext(file_path)[0] + ".mp3"

            if config.audio:
                ydl_opts_post = {
                    "postprocessors": [{
                        "key": "FFmpegExtractAudio",
                        "preferredcodec": "mp3",
                        "preferredquality": "192",
                    }],
                    "quiet": True
                }

                with yt_dlp.YoutubeDL(ydl_opts_post) as ydl_post:
                    ydl_post.process_info(info)

            return {
                "title": title,
                "url": entry.url,
                "date": upload_date,
                "duration": duration,
                "format": "mp3",
                "path": mp3_path
            }

    except Exception as e:
        print(f"Error in {entry.url}: {e}")
        return


def format_duration(seconds: int) -> str:
    if seconds is None:
        return ""
    mins, secs = divmod(seconds, 60)
    hours, mins = divmod(mins, 60)
    return f"{hours:02}:{mins:02}:{secs:02}"
