from fastapi import FastAPI,UploadFile,File,Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles
from tensorflow.keras.models import load_model
from PIL import Image
import numpy as np
import os
import io
from uuid import uuid
app = FastAPI()
app.mount("/static", StaticFiles(directory="static"), name="static")
app.mount("/uploads", StaticFiles(directory="uploads"), name="uploads")

templates = Jinja2Templates(directory="templates")

model = load_model('model.h5')
labels={
    0:'cardboard',
    1:'glass',
    2:'metal',
    3:'plastic',
    4:'paper',
    5:'trash'
}
os.makedirs('uploads', exist_ok=True)

def predict_image(image: Image.Image) -> str:
    image = image.resize((224, 224))
    image_array = np.array(image) / 255.0
    image_array = np.expand_dims(image_array, axis=0)
    predictions = model.predict(image_array)
    predicted_class = np.argmax(predictions, axis=1)[0]
    return labels[predicted_class]

@app.get("/", response_class=HTMLResponse)
async def read_root(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})

@app.post("/predict", response_class=HTMLResponse)
async def predict(request: Request, file: UploadFile = File(...)):
   contents= await file.read()
   image = Image.open(io.BytesIO(contents))
   preprocessed_image = image.convert("RGB")
   prediction = model.predict(preprocessed_image)
   pred_index = np.argmax(prediction, axis=1)[0]
   prediction = labels[pred_index]
   probability = round(np.max(prediction) * 100, 2)

   filename = f"{uuid.uuid4().hex}_{file.filename}"
   filepath = os.path.join("uploads", filename)
   with open(filepath, "wb") as f:
       f.write(contents)
   return templates.TemplateResponse("result.html", {
       "request": request,
       "prediction": prediction,
       "probability": probability,
       "file_location": filepath
   })