import argparse
import os
import shutil
from lib import Entry, Config
from entriesFromYTChanel import entriesFromYTChanel


def parseArguments() -> Config:
    parser: argparse.ArgumentParser = argparse.ArgumentParser()

    parser.add_argument(
        "url",
        help="Video/audio url or path to file with links or link to TY channel"
    );

    parser.add_argument(
        "-o", "--outdir",
        help="Output directory",
        default="./dist",
    )
    parser.add_argument(
        "-q", "--quality",
        choices=["good", "better", "best"],
        default="good",
        help="Output quality",
    )
    parser.add_argument(
        "--audio",
        help="Download audio mp3 file only",
        action="store_true",
    )
    parser.add_argument(
        "--continue",
        help="Continue downloading from where it left off",
        action="store_true",
    )
    parser.add_argument(
        "--clear",
        help="Clear outdir before downloading",
        action="store_true",
    )

    args = parser.parse_args()

    if getattr(args, "continue"):
        # configArgs: any = readJson(os.path.join(args.outdir, "cached_info.json"))
        # print(configArgs)
        # config: Config = Config(configArgs)
        print("Continue flag is not implemented yet. Exiting.")
        exit()

    config: Config = Config()
    config.outdir = args.outdir
    config.audio = args.audio
    config.audio_quality = args.quality

    config.entries = []

    if str.endswith(args.url, ".txt"):
        config.entries = entriesFromFile(args.url, config.outdir, config.audio)
    elif "www.youtube.com/channel/" in args.url or "www.youtube.com/@" in args.url:
        config.entries = entriesFromYTChanel(args.url, config.outdir, config.audio)
    else:
        config.entries = [Entry(args.url, config.outdir, config.audio)]

    # Clear outdir if --clear flag is set
    if args.clear and args.outdir != "." and args.outdir != "./":
        shutil.rmtree(config.outdir, ignore_errors=True)

    return config


def entriesFromFile(path: str, outdir: str, audio: bool) -> list[Entry]:
    entries: list[Entry] = []

    # Check file existence
    if not os.path.exists(path):
        print(f"error: file '{path}' doesn't exists!")
        return

    with open(path, "r", encoding="utf-8") as f:
        links: list[str] = f.read().splitlines()
        for link in links:
            entries.append(Entry(link, outdir, audio))

    return entries
