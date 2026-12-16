import argparse
import os
import shutil
from lib import Config, readJson
from linksFromYT import linksFromYTChanel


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

    config.links = []

    if str.endswith(args.url, ".txt"):
        config.links = getLinksFromFile(args.url)
    elif "www.youtube.com/channel/" in args.url or "www.youtube.com/@" in args.url:
        # Fetch all video links from channel and save to file
        config.links = linksFromYTChanel(args.url)
    else:
        config.links.append(args.url)

    # Clear outdir if --clear flag is set
    if args.clear and args.outdir != "." and args.outdir != "./":
        shutil.rmtree(config.outdir, ignore_errors=True)

    return config


def getLinksFromFile(path: str) -> list[str]:
    links: list[str] = []

    # Check file existence
    if not os.path.exists(path):
        print(f"error: file '{path}' doesn't exists!")
        return

    with open(path, "r", encoding="utf-8") as f:
        links = f.read().splitlines()

    return links
