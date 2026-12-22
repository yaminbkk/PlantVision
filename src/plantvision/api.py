from io import BytesIO
from fastapi import FastAPI,UploadFile,HTTPException
from fastapi.middleware.cors import CORSMiddleware
from PIL import Image,UnidentifiedImageError
from ultralytics import YOLO

MODEL_PATH = "runs/classify/runs/train-2/weights/best.pt"

app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_methods=["GET", "POST"],
    allow_headers=["*"],
)
model = YOLO(MODEL_PATH)

@app.get("/health")

def health():
    return {"status": "ok"}

@app.post("/predict")
async def predict(file:UploadFile):
    data = await file.read()
    try:
        img = Image.open(BytesIO(data)).convert("RGB")
    except UnidentifiedImageError:
        raise HTTPException(
            status_code=400,
            detail="File is not a valid image",
        )
    results = model.predict(img,imgsz=224,verbose=False)
    probs = results[0].probs
    names =results[0].names
    scores = {names[i]:float(p)
        for i,p in enumerate(probs.data)
    }
    return {
        "class":names[probs.top1],
        "confidence":float(probs.top1conf),
        "probabilities":scores,
    }