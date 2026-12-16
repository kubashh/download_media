import json


class Entry():
    url: str
    outdir: str
    audio: bool
    audio_quality: str | None

    title: str | None
    duraction: int | None

    def __init__(self: Entry, url: str, outdir: str, audio: bool) -> Entry:
        self.url = url
        self.outdir = outdir
        self.audio = audio
        self.audio_quality = None
        self.duraction = None
        self.title = None


# Util

def saveJson(path: str, data) -> None:
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

def readJson(path: str) -> any:
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)
