import argparse
import os
import shutil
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

    # Clear outdir if --clear flag is set and is no current directory
    if args.clear and args.outdir != "." and args.outdir != "./":
        shutil.rmtree(args.outdir, ignore_errors=True)

    url: str = args.url
    outdir: str = args.outdir
    audio: bool = args.audio
    audio_quality: str | None = None
    threads: int = args.threads

    if str.endswith(url, ".txt"):
        return Config(linksFromFile(url), outdir, audio, audio_quality, threads)
    elif "www.youtube.com/channel/" in url or "www.youtube.com/@" in url:
        return Config(linksFromYTChanel(url), outdir, audio, audio_quality, threads)
    return Config([url], outdir, audio, audio_quality, threads)


def linksFromFile(path: str) -> list[str]:
    links: list[str] = []

    # Check file existence
    if not os.path.exists(path):
        print(f"error: file '{path}' doesn't exists!")
        return

    with open(path, "r", encoding="utf-8") as f:
        links: list[str] = f.read().splitlines()
        for link in links:
            links.append(link)

    return links
