import subprocess
import shutil
import json
from lib import Entry

# Example channel json
# {
#   "entries": [
#     // Videos
#     {
#       "entries": [{
#         "title": "", // String
#         "durastion": 0, // Number
#         "id": "abcdefGhIJk", // String
#         "url": "", // String
#       }, /* Another videos */]
#     },
#     // Shorts
#     { /* content */ }
#   ]
# }

def entriesFromYTChanel(channel: str, outdir: str, audio: bool) -> list[Entry]:
    if shutil.which("yt-dlp") is None:
        print("yt-dlp not found. You need to install yt-dlp cli!")
        exit(1)

    print(f"Fetching links from {channel} YT channel...")

    entries: list[Entry] = []

    # Run yt-dlp and download JSON
    result = subprocess.run(
        ["yt-dlp", "--flat-playlist", "-J", channel],
        capture_output=True,
        text=True
    )

    # Parse JSON output
    data: any = json.loads(result.stdout)
    data_entries: any = data.get("entries", [])
    videos: any = data_entries[0]
    videos_entries: any = videos.get("entries")
    # shorts: any = entries[1]

    # Get ID and make full liinks
    for vid_entry in videos_entries:
        if vid_entry:
            video_id: str | None = vid_entry.get("id")
            video_title: str | None = vid_entry.get("title")
            if not video_id or not video_title:
                print(f"Warning: Missing video ID or title for entry: {vid_entry}" \
                      f"Skipping {video_id} entry.")
                continue
            entries.append(f"https://www.youtube.com/watch?v={video_id}", outdir, audio)

    return entries
