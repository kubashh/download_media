import argparse
import os
import shutil
from lib import Entry
from entriesFromYTChanel import entriesFromYTChanel


def parseArguments() -> list[Entry]:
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
        "--clear",
        help="Clear outdir before downloading",
        action="store_true",
    )
    # parser.add_argument(
    #     "-t", "--threads",
    #     default=8,
    #     help="Count of media downloading in same time",
    # )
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

    if str.endswith(args.url, ".txt"):
        return entriesFromFile(args.url, args.outdir, args.audio)
    elif "www.youtube.com/channel/" in args.url or "www.youtube.com/@" in args.url:
        return entriesFromYTChanel(args.url, args.outdir, args.audio)
    return [Entry(args.url, args.outdir, args.audio)]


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
