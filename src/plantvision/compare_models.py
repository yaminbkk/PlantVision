"""Compare models on one split of plantvision_v2, separately for each source.

Usage: python src/plantvision/compare_models.py SPLIT MODEL.pt [MODEL.pt ...]
Choose a model with SPLIT = val. Use test once, to report the final result.
"""

import sys
from pathlib import Path

from ultralytics import YOLO

DATA = Path("datasets/plantvision_v2")
EXTRA_SOURCES = ("ethiopia", "cold", "tanzania")


def source_of(path):
    prefix = path.name.split("_")[0]
    return prefix if prefix in EXTRA_SOURCES else "original"


def score(model_path, split):
    """Return {source: [images, right class, right crop]}."""
    model = YOLO(model_path)
    totals = {}
    for path in sorted((DATA / split).glob("*/*")):
        if path.suffix == ".cache":
            continue
        result = model.predict(path, imgsz=224, device="cpu", verbose=False)[0]
        guess, truth = result.names[result.probs.top1], path.parent.name
        row = totals.setdefault(source_of(path), [0, 0, 0])
        row[0] += 1
        row[1] += guess == truth
        row[2] += guess.split("_")[0] == truth.split("_")[0]
    return totals


if __name__ == "__main__":
    split, *models = sys.argv[1:]
    for model_path in models:
        print(f"\n{model_path} on {split}")
        for source, (n, right, crop) in score(model_path, split).items():
            print(f"  {source:9} class {right}/{n} = {right / n:.3f}   crop {crop}/{n}")
