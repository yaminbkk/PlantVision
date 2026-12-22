import random
import shutil
from pathlib import Path

def spilt_files(files, train_ratio=0.8,val_ratio=0.1,seed=42):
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

if __name__ == "__main__":
    files = list(Path("datasets/raw/banana/healthy").iterdir())
    copy_files(files[:3],"datasets/test_copy")
    numbers = list(range(20))
    train,val,test = spilt_files(numbers)
    print(f"train ({len(train)}): {train}")
    print(f"val ({len(val)}): {val}")
    print(f"test ({len(test)}): {test}")
