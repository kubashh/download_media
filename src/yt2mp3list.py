import yt_dlp
import os
import time
from random import randint
from concurrent.futures import ThreadPoolExecutor, as_completed
from threading import Lock


def yt2mp3list(links: list[str], outdir: str, audio: bool, threads: int) -> None:
    print(f"Start downloading {len(links)} {"audio" if audio else ("video" if len(links) == 1 else "videos")}. outdir: {outdir} threads: {threads}")

    done: int = 0
    progress_lock = Lock()

    def download_one(link: str) -> None:
        nonlocal done

        downloadMediaFromUrl(link, outdir, audio)

        with progress_lock:
            done += 1
            printProgress(done, len(links))

        time.sleep(randDelay())

    with ThreadPoolExecutor(max_workers=threads) as pool:
        futures = [pool.submit(download_one, link) for link in links]

        # Surface exceptions from failed downloads.
        for future in as_completed(futures):
            future.result()

    print("Done.")


def printProgress(current: int, total: int) -> None:
    maxLen: int = len(str(total))
    progress: float = current / total
    print(f"\rprogress: {int(progress * 100):>3}% ({current:>{maxLen}}/{total:>{maxLen}})")


# TODO use quality specified in config
def downloadMediaFromUrl(url: str, outdir: str, audio: bool) -> None:
    ydl_opts = {
        "outtmpl": os.path.join(outdir, "%(title)s.%(ext)s"),
        "noplaylist": True,
        "quiet": True,
    }

    if audio:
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
            "bestvideo[height<=1080][vcodec^=avc1]+bestaudio[ext=m4a]/"
            "best[height<=1080][vcodec^=avc1]/best"
        )
        ydl_opts["merge_output_format"] = "mp4"

    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            ydl.extract_info(url, download=True)

    # Force to try download one more time
    except Exception:
        print(f"Exception: try download {url} one more time")
        time.sleep(randDelay())
        return downloadMediaFromUrl(url, outdir, audio)


def randDelay() -> float:
    return randint(5, 100)
