import torch
from ultralytics import YOLO

model = YOLO("yolo11n-cls.pt")

model.train(
    data="datasets/plantvision_v2",
    epochs = 20,
    imgsz=224,
    device="cpu" if not torch.cuda.is_available() else 0,
    project="runs",
)
