"""Combine datasets/plantvision with the extra images into plantvision_v2."""

import shutil
from pathlib import Path

import numpy as np
from PIL import Image

from build_dataset import copy_files

BASE = Path("datasets/plantvision")
EXTRA = Path("datasets/raw/extra")
OUT = Path("datasets/plantvision_v2")


def split_in_order(files, train_ratio=0.7, val_ratio=0.15):
    """Split without shuffling.

    Neighbouring files are often photos of the same leaf. Keeping them
    together stops the same leaf from being in both train and test.
    """
    n_train = int(len(files) * train_ratio)
    n_val = int(len(files) * val_ratio)
    return {
        "train": files[:n_train],
        "val": files[n_train : n_train + n_val],
        "test": files[n_train + n_val :],
    }


def fingerprint(path):
    """Describe an image by 256 bits: is each pixel brighter than its left one?"""
    small = np.asarray(Image.open(path).convert("L").resize((17, 16)), dtype=int)
    return (small[:, 1:] > small[:, :-1]).ravel()


def drop_duplicates(max_different_bits=20):
    """Delete train/val images that also appear in a later split."""
    prints = {
        split: {p: fingerprint(p) for p in sorted((OUT / split).glob("*/*"))}
        for split in ("train", "val", "test")
    }
    for split, later in (("train", ("val", "test")), ("val", ("test",))):
        others = np.array([bits for name in later for bits in prints[name].values()])
        dropped = 0
        for path, bits in prints[split].items():
            if (others != bits).sum(axis=1).min() <= max_different_bits:
                path.unlink()
                dropped += 1
        print(f"Dropped {dropped} duplicates from {split}")


if __name__ == "__main__":
    if OUT.exists():
        shutil.rmtree(OUT)  # start clean, so no stale files remain
    shutil.copytree(BASE, OUT, ignore=shutil.ignore_patterns("*.cache"))

    for class_dir in sorted(EXTRA.glob("*/*")):
        splits = split_in_order(sorted(class_dir.iterdir()))
        for split_name, files in splits.items():
            copy_files(files, OUT / split_name / class_dir.name)

    drop_duplicates()
