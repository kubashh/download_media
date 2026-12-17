import os
import shutil
from lib import Config
from parseArguments import parseArguments
from yt2mp3list import yt2mp3list


# Cli
def cli() -> None:
    config: Config = parseArguments();

    # Clear outdir if --clear flag is set and is no current directory
    if config.clear and config.outdir != "." and config.outdir != "./":
        shutil.rmtree(config.outdir, ignore_errors=True)

    # Setup
    # Make distdir if not exists
    os.makedirs(config.outdir, exist_ok=True)

    # # Cache options
    # saveJson(config.chached_info_path, configArgs)

    # TODO Download mp3 from links
    # First check how many mp3 files are already downloaded (create data.js file)
    # if config.audio_quality:

    yt2mp3list(config.links, config.outdir, config.audio, config.threads)


if __name__ == "__main__":
    cli()
