from fastapi import FastAPI, File, UploadFile
from PIL import Image
import torch
import torchvision.transforms as transforms
from torchvision import models
import io

# --- Load MobileNet ---
device = torch.device("cpu")
mobilenet = models.mobilenet_v2(weights=None)
mobilenet.classifier[1] = torch.nn.Linear(mobilenet.last_channel, 10)
mobilenet.load_state_dict(torch.load("model/mobilenet_cifar10.pth", map_location=device))
mobilenet.to(device)
mobilenet.eval()

# --- CIFAR-10 classes ---
classes = ['airplane','automobile','bird','cat','deer','dog','frog','horse','ship','truck']

# --- Transforms ---
transform = transforms.Compose([
    transforms.Resize((224, 224)),
    transforms.ToTensor(),
    transforms.Normalize((0.5, 0.5, 0.5), (0.5, 0.5, 0.5))
])

# --- FastAPI app --- 
app = FastAPI(title="MobileNet CIFAR-10 API")

@app.get("/")
def home():
    return {"message": "Send a POST request to /predict with an image."}

@app.post("/predict")
async def predict(file: UploadFile = File(...)):
    img_bytes = await file.read()
    img = Image.open(io.BytesIO(img_bytes)).convert("RGB")
    input_tensor = transform(img).unsqueeze(0).to(device)
    with torch.no_grad():
        outputs = mobilenet(input_tensor)
        _, predicted = torch.max(outputs, 1)
        predicted_class = classes[predicted.item()]
    return {"predicted_class": predicted_class}
