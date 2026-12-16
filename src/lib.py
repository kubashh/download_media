import json


class Entry():
    url: str
    outdir: str
    audio: bool
    audio_quality: str

class Config():
    entries: list[Entry]
    outdir: str
    audio: bool
    audio_quality: str

    links: list[str]


# Util

def saveJson(path: str, data) -> None:
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

def readJson(path: str) -> any:
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)
