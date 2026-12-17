import argparse
import os
from lib import Config
from linksFromYTChanel import linksFromYTChanel


def parseArguments() -> Config:
    parser: argparse.ArgumentParser = argparse.ArgumentParser()

    parser.add_argument(
        "url",
        help="Video/audio url or path to file with links or link to TY channel"
    );

    parser.add_argument(
        "-o", "--outdir",
        default="./dist",
        help="Output directory",
    )
    parser.add_argument(
        "-q", "--quality",
        choices=["good", "better", "best"],
        default="best",
        help="Output quality",
    )
    parser.add_argument(
        "--audio",
        action="store_true",
        help="Download audio mp3 file only",
    )
    parser.add_argument(
        "--clear",
        action="store_true",
        help="Clear outdir before downloading",
    )
    parser.add_argument(
        "-t", "--threads",
        default=4,
        help="Count of media downloading in same time",
    )
    # parser.add_argument(
    #     "--continue",
    #     help="Continue downloading from where it left off",
    #     action="store_true",
    # )

    args = parser.parse_args()

    # if getattr(args, "continue"):
    #     # configArgs: any = readJson(os.path.join(args.outdir, "cached_info.json"))
    #     # print(configArgs)
    #     # config: Config = Config(configArgs)
    #     print("Continue flag is not implemented yet. Exiting.")
    #     exit()

    links: list[str] = getLinks(args.url)

    return Config(
        links,
        outdir=args.outdir,
        audio=args.audio,
        audio_quality= args.quality,
        threads=args.threads,
        clear=args.clear,
    )


def getLinks(url: str) -> list[str]:
    if str.endswith(url, ".txt"):
        return linksFromFile(url)
    elif "www.youtube.com/channel/" in url or "www.youtube.com/@" in url:
        return linksFromYTChanel(url)
    return [url]


def linksFromFile(path: str) -> list[str]:
    links: list[str] = []

    # Check file existence
    if not os.path.exists(path):
        print(f"error: file '{path}' doesn't exists!")
        return

    with open(path, "r", encoding="utf-8") as f:
        links = f.read().splitlines()

    return links
