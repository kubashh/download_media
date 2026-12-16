import json
import os
from typing import TypedDict


class ConfigProps(TypedDict):
    channel: str
    outdir: str
    quality: str


class VideoObj(TypedDict):
    url: str
    title: str
    upload_date: str

class Entry():
    url: str
    outdir: str
    audio: bool
    audio_quality: str

class Config():
    entries: list[Entry]
    channel: str
    channel_name: str
    outdir: str
    links_path: str
    fetched_info_path: str
    fetched_data_path: str
    chached_info_path: str
    videos_dir: str
    videos_links: list[VideoObj]
    audio_quality: str
    
    links: list[str]

    def __init__(self, config: ConfigProps):
        self.channel = config["channel"]
        self.channel_name = ""
        self.outdir = config["outdir"]
        self.links_path = os.path.join(self.outdir, "links")
        self.fetched_info_path = os.path.join(self.outdir, "fetched_info.json")
        self.fetched_data_path = os.path.join(self.outdir, "fetched_data.json")
        self.chached_info_path = os.path.join(self.outdir, "cached_info.json")
        self.videos_dir = os.path.join(self.outdir, "videos")
        self.videos_links = []
        self.audio_quality = config["quality"]
        self.links = []
    
    def setupLinks(self):
        if len(self.links) == 0:
            pass
            # Load links from file if not user need to specify YT channel


# Util
def saveFileForce(path: str, data: str):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(data)

def saveJson(path: str, data):
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

def readJson(path: str):
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)
