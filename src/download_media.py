import os
from lib import Entry
from parseArguments import parseArguments
from yt2mp3list import yt2mp3list


# Cli
def cli() -> None:
    entries: list[Entry] = parseArguments();

    # Setup
    # Make distdir if not exists
    os.makedirs(entries[0].outdir, exist_ok=True)

    # # Cache options
    # saveJson(config.chached_info_path, configArgs)

    # TODO Download mp3 from links
    # First check how many mp3 files are already downloaded (create data.js file)
    # if config.audio_quality:

    yt2mp3list(entries)


if __name__ == "__main__":
    cli()
