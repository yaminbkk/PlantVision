import random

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

if __name__ == "__main__":
    numbers = list(range(20))
    train,val,test = spilt_files(numbers)
    print(f"train ({len(train)}): {train}")
    print(f"val ({len(val)}): {val}")
    print(f"test ({len(test)}): {test}")
