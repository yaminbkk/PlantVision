from ultralytics import YOLO

model = YOLO("models/best.pt")

results = model.val(
    data="datasets/plantvision",
    split="test",
    imgsz=224,
    device="cpu",
)

print("test top1:", results.top1)
print("test top5:", results.top5)
