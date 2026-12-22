from PIL import Image

def load_image(filepath):
    img = Image.open(filepath)
    print(f"Size: {img.size}")
    print(f"Mode: {img.mode}")
    return img



if __name__ == "__main__":
    load_image("test.jpg")
