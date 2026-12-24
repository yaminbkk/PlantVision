from ultralytics import YOLO

model = YOLO("yolo11n-cls.pt")

model.train(
    data ="datasets/plantvision",
    epochs = 5,
    imgsz=224,
    device="cpu",
    project="runs",
)
