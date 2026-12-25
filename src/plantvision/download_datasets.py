"""Download extra leaf images from Hugging Face into datasets/raw/extra/."""

import json
import time
import urllib.parse
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

API = "https://datasets-server.huggingface.co/rows?"
OUT = Path("datasets/raw/extra")
PAGE = 100

# "classes" maps their label to ours; labels not listed are skipped.
# "ranges" lists the (first row, last row, step) to read.
SOURCES = {
    "ethiopia": {
        "dataset": "Project-AgML/banana_leaf_disease_classification",
        "config": "default",
        "classes": {"healthy": "banana_healthy", "segatoka": "banana_sigatoka"},
        "ranges": [(0, 1288, PAGE)],
    },
    "cold": {
        "dataset": "Project-AgML/COLD_chili_leaf_disease_classification",
        "config": "raw",
        "classes": {"healthy": "chili_healthy", "cercospora": "chili_leaf_spot"},
        "ranges": [(0, 532, PAGE)],
    },
    # 16,092 large images: read only 4 rows at 25 places in each range.
    # The first range is mostly another disease, so it gives few images.
    "tanzania": {
        "dataset": "Project-AgML/banana_disease_classification_tanzania",
        "config": "default",
        "classes": {"healthy": "banana_healthy", "black_sigatoka": "banana_sigatoka"},
        "ranges": [(0, 5750, 230), (10470, 16070, 224)],
        "length": 4,
    },
}


def fetch(url, tries=6):
    """Return the bytes at url, waiting longer after each failure."""
    for attempt in range(tries):
        try:
            with urllib.request.urlopen(url, timeout=60) as response:
                return response.read()
        except OSError as error:
            if attempt == tries - 1:
                raise
            # 429 = too many requests: the server wants a real pause.
            too_many = getattr(error, "code", None) == 429
            time.sleep(60 if too_many else 2**attempt)


def save_row(row, names, classes, folder):
    """Save one image; return its class, or None if the class is not used."""
    our_class = classes.get(names[row["row"]["label"]])
    if our_class is None:
        return None
    path = folder / our_class / f"{folder.name}_{row['row_idx']:05d}.jpg"
    if not path.exists():
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(fetch(row["row"]["image"]["src"]))
    return our_class


def download(source, spec):
    counts = {}
    with ThreadPoolExecutor(4) as pool:
        for start, stop, step in spec["ranges"]:
            for offset in range(start, stop, step):
                query = {
                    "dataset": spec["dataset"],
                    "config": spec["config"],
                    "split": "train",
                    "offset": offset,
                    "length": spec.get("length", PAGE),
                }
                page = json.loads(fetch(API + urllib.parse.urlencode(query)))
                names = next(
                    f["type"]["names"] for f in page["features"] if f["name"] == "label"
                )
                jobs = [
                    pool.submit(save_row, row, names, spec["classes"], OUT / source)
                    for row in page["rows"]
                ]
                for job in jobs:
                    if job.result():
                        counts[job.result()] = counts.get(job.result(), 0) + 1
    print(source, counts, flush=True)


if __name__ == "__main__":
    for source, spec in SOURCES.items():
        download(source, spec)
