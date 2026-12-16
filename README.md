# mp3_yt_txt

## Dev

Dev command

```sh
sh run.sh -c='https://www.youtube.com/@stlucarz' -q=best
```

## Dependencies

You need have installed yt-dlp latest version

### Setup

```sh
python3 -m venv .venv
source .venv/bin/activate

pip install yt-dlp
```

### For linux debian based

```sh
sudo apt install pipx
pipx ensurepath
pipx install yt-dlp

export PATH="$HOME/.local/bin:$PATH"
```
