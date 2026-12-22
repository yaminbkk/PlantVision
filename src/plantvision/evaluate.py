from ultralytics import YOLO

model = YOLO("runs/classify/runs/train-2/weights/best.pt")

results = model.val(
    data = "datasets/plantvision",
    split = "test",
    imgsz=224,
    device=0,
)

print("test top1:",results.top1)
print("test top5:",results.top5)