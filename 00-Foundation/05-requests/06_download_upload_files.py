"""
Topic: Downloading and Uploading Files
--------------------------------------
Download:
- small file:  r = requests.get(url); path.write_bytes(r.content)
- BIG file:    stream=True + r.iter_content(chunk_size) so the whole file never sits in memory
               (datasets, model weights, videos)

Upload:
- files={"field_name": (filename, file_object, content_type)}  -> multipart/form-data
- you can send normal form fields together with data={...}

Downloaded files go to a downloads/ folder next to this script (ignored by git).
"""

from pathlib import Path

import requests

HTTPBIN = "https://httpbin.org"
DOWNLOADS = Path(__file__).parent / "downloads"


def main():
    DOWNLOADS.mkdir(exist_ok=True)

    # 1. Small download: the whole body at once
    r = requests.get(f"{HTTPBIN}/image/png", timeout=15)
    r.raise_for_status()
    img_path = DOWNLOADS / "pig.png"
    img_path.write_bytes(r.content)
    print(r.headers["Content-Type"], len(r.content), "bytes ->", img_path.name)
    # image/png 8090 bytes -> pig.png

    # 2. Streaming download: chunk by chunk (constant memory, works for GB files)
    url = f"{HTTPBIN}/bytes/102400"             # 100 KB of random bytes
    out = DOWNLOADS / "data.bin"
    with requests.get(url, stream=True, timeout=15) as r:
        r.raise_for_status()
        total = 0
        with open(out, "wb") as f:
            for chunk in r.iter_content(chunk_size=8192):
                f.write(chunk)
                total += len(chunk)
    print(f"Streamed {total} bytes in chunks -> {out.name}")   # Streamed 102400 bytes in chunks -> data.bin

    # 3. Download a text/JSON file and save it
    r = requests.get("https://jsonplaceholder.typicode.com/users", timeout=10)
    (DOWNLOADS / "users.json").write_text(r.text, encoding="utf-8")
    print("Saved", len(r.json()), "users to users.json")         # Saved 10 users to users.json

    # 4. Upload a file (multipart/form-data); httpbin echoes what it received
    report = DOWNLOADS / "report.txt"
    report.write_text("Model accuracy: 92%\n", encoding="utf-8", newline="\n")   # keep \n on Windows too
    with open(report, "rb") as f:
        r = requests.post(
            f"{HTTPBIN}/post",
            files={"file": ("report.txt", f, "text/plain")},
            data={"uploaded_by": "Yogesh"},
            timeout=15,
        )
    echo = r.json()
    print(echo["files"])                        # {'file': 'Model accuracy: 92%\n'}
    print(echo["form"])                         # {'uploaded_by': 'Yogesh'}
    print(echo["headers"]["Content-Type"].split(";")[0])   # multipart/form-data

    # 5. Check a file's size before downloading (HEAD request: headers only, no body)
    r = requests.head(f"{HTTPBIN}/bytes/2048", timeout=15)
    print("Server reports size:", r.headers.get("Content-Length"), "bytes")   # Server reports size: 2048 bytes


if __name__ == "__main__":
    try:
        main()
    except (requests.ConnectionError, requests.Timeout):
        print("Network problem: check your internet connection and try again.")
