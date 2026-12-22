import random
import shutil
from pathlib import Path


RAW = Path("datasets/raw")
OUT = Path("datasets/plantvision")
SKIP_CLASSES = {"whitefly"}
MAX_PER_CLASS = 175

def split_files(files, train_ratio=0.8,val_ratio=0.1,seed=42):
    files = list(files)
    random.seed(seed)
    random.shuffle(files)

    n_train = int(len(files) * train_ratio)
    n_val = int(len(files) * val_ratio)

    train = files[:n_train]
    val = files[n_train:n_train + n_val]
    test = files[n_train + n_val:]
    return train , val , test

def copy_files(files, dest):
    dest = Path(dest)
    dest.mkdir(parents=True,exist_ok=True)
    for f in files:
        shutil.copy2(f,dest / f.name)
    print(f"Copied {len(files)} files => {dest}")

def build_banana():
    for class_dir in (RAW / "banana").iterdir():
        if not class_dir.is_dir():
            continue
        files = sorted(class_dir.iterdir())
        random.seed(42)
        random.shuffle(files)
        files = files[:MAX_PER_CLASS]

        train , val , test = split_files(files)
        splits = {"train":train, "val":val , "test":test}
        for split_name, split_list in splits.items():
            copy_files(split_list,OUT /split_name/f"banana_{class_dir.name}")

def build_chili():
    for split_name in ["train", "val", "test"]:
        for class_dir in (RAW / "chili" / split_name).iterdir():
            if not class_dir.is_dir() or class_dir.name in SKIP_CLASSES:
                continue
            files = list(class_dir.iterdir())
            copy_files(files , OUT / split_name / f"chili_{class_dir.name}")

if __name__ == "__main__":
    build_banana()
    build_chili()
