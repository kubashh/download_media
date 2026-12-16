clear
python3 -m venv .venv
source .venv/bin/activate

pip install yt-dlp
python3 ./src/download_media.py $1 $2 $3 $4 $5 $6 $7
