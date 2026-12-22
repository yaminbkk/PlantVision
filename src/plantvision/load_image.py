from PIL import Image
import numpy as np

def load_image(filepath):
    img = Image.open(filepath)
    print(f"Size: {img.size}")
    print(f"Mode: {img.mode}")
    return img

def to_array(img):
    arr = np.array(img)
    print(f"Shape: {arr.shape}")
    print(f"Dtype: {arr.dtype}")
    print(f"First pixel: {arr[0,0]}")
    return arr

def prepare_image(img, size=(224,224)):
    img = img.convert("RGB")
    img = img.resize(size)
    print(f"Prepared => Size: {img.size}, Mode: {img.mode}")
    return img

def normalize(arr):
    arr = arr.astype(np.float32) / 255.0
    print(f"Normalized => Dtype: {arr.dtype}, Min: {arr.min()}, Max: {arr.max()}")
    return arr

if __name__ == "__main__":
    img = load_image("test.jpg")
    img = prepare_image(img)
    arr = to_array(img)
    arr = normalize(arr)
