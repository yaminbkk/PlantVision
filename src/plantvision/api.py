from io import BytesIO
from fastapi import FastAPI,UploadFile
from PIL import Image
from ultralytics import YOLO

MODEL_PATH = "runs/classify/runs/train-2/weights/best.pt"

app = FastAPI()
model = YOLO(MODEL_PATH)

@app.get("/health")

def health():
    return {"status": "ok"}

@app.post("/predict")
async def predict(file:UploadFile):
    data = await file.read()
    img = Image.open(BytesIO(data)).convert("RGB")
    results = model.predict(img,imgsz=224,verbose=False)
    probs = results[0].probs
    return{
        "class":results[0].names[probs.top1],
        "confidence":float(probs.top1conf),
    }