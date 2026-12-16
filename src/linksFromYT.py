import subprocess
import shutil
import json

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

def linksFromYTChanel(channel: str) -> list[str]:
    if shutil.which("yt-dlp") is None:
        print("yt-dlp not found. You need to install yt-dlp cli!")
        exit(1)

    print(f"Fetching links from {channel} YT channel...")

    links: list[str] = []

    # Run yt-dlp and download JSON
    result = subprocess.run(
        ["yt-dlp", "--flat-playlist", "-J", channel],
        capture_output=True,
        text=True
    )

    # Parse JSON output
    data: any = json.loads(result.stdout)
    entries: any = data.get("entries", [])
    videos: any = entries[0]
    videos_entries: any = videos.get("entries")
    # shorts: any = entries[1]

    # Get ID and make full liinks
    for entry in videos_entries:
        if entry:
            video_id: str | None = entry.get("id")
            video_title: str | None = entry.get("title")
            if not video_id or not video_title:
                print(f"Warning: Missing video ID or title for entry: {entry}" \
                      f"Skipping {video_id} entry.")
                continue
            links.append(f"https://www.youtube.com/watch?v={video_id}")

    return links
