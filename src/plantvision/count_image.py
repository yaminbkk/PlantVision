from pathlib import Path


def count_images(folder):
    folder = Path(folder)
    for class_dir in folder.iterdir():
        if class_dir.is_dir():
            count = len(list(class_dir.iterdir()))
            print(f"{class_dir.name}:{count}")

if __name__ == "__main__":
    count_images("datasets/raw/banana")
    print("---")
    count_images("datasets/raw/chili/train")
