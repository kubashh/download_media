import json


class Config():
    links: list[str]
    outdir: str
    audio: bool
    audio_quality: str
    threads: int
    clear: bool

    def __init__(self: Config, links: list[str], outdir: str, audio: bool, audio_quality: str, threads: int, clear: bool):
        self.links = links
        self.outdir = outdir
        self.audio = audio
        self.audio_quality = audio_quality
        self.threads = threads
        self.clear = clear


# Util

def saveJson(path: str, data) -> None:
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

def readJson(path: str) -> any:
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)
