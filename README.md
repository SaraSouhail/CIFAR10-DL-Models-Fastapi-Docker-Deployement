# MobileNet CIFAR-10 Deployment with FastAPI

## 📌 Project Overview
This project demonstrates the full lifecycle of an AI model:
1. Training two deep learning architectures (MobileNetV2 & ResNet18) on the CIFAR-10 dataset.
2. Evaluating and comparing the performance metrics.
3. Deploying the best-performing model (MobileNetV2) as a web API using **FastAPI**.

The deployment allows sending an image to the API and receiving the predicted CIFAR-10 class.

---

## 🧠 Dataset
**CIFAR-10**:
- 60,000 32x32 color images in 10 classes (`airplane, automobile, bird, cat, deer, dog, frog, horse, ship, truck`).
- 50,000 training images and 10,000 test images.
- Chosen because it is lightweight, widely used for benchmarking, and sufficient for demonstrating model training and deployment.

---

## ⚙️ Model Training
1. **MobileNetV2**
   - Lightweight CNN architecture suitable for CPU/GPU inference.
   - Achieved the following metrics on the test set:
     - Accuracy: 90.56%
     - Precision: 90.72%
     - Recall: 90.56%
     - F1-score: 90.56%
   - Saved model weights: `mobilenet_cifar10.pth`.

2. **ResNet18**
   - Classic residual network architecture.
   - Achieved the following metrics on the test set:
     - Accuracy: 89.81%
     - Precision: 90.10%
     - Recall: 89.81%
     - F1-score: 89.79%
   - Saved model weights: `resnet18_cifar10.pth`.

**Conclusion**: MobileNetV2 performs slightly better overall and is chosen for deployment.

---

## 🖥️ Deployment with FastAPI
### 1. Install dependencies
```bash
pip install fastapi uvicorn torch torchvision pillow
pip install python-multipart

```


## Project structure
```bash 
mobile_deploy/
├── app.py                 # FastAPI application
├── model
    └── mobilenet_cifar10.pth # best model 
├── test
    ├── airplane.jpeg
    ├── response_1762699630834.json
    └── image_test.png

├── mobilenet_cifar10.pth  # Trained MobileNet model
└── README.md              # This file

```
## app.py Overview

Imports required libraries (FastAPI, PyTorch, PIL, torchvision).

Loads the trained MobileNet model and sets it to evaluation mode.

Defines CIFAR-10 class labels and transforms for input images.

Creates FastAPI app with two endpoints:

    - GET / → Home route with instructions.

    - POST /predict → Accepts image uploads and returns predicted class.


## Run the FastAPI server :
```bash
uvicorn app:app --reload
```    
Open browser at http://127.0.0.1:8000.

Home page shows: {"message":"Send a POST request to /predict with an image."}.

Interactive API documentation available at: http://127.0.0.1:8000/docs

## How to Predict:
Open the API docs at http://127.0.0.1:8000/docs.

Expand the POST /predict endpoint.

Click “Try it out” and upload an image (32x32 or larger).

Click “Execute”.

Response will contain the predicted CIFAR-10 class , for example :

```bash
{
  "predicted_class": "airplane"
}
```


## 📌 Notes

MobileNetV2 is used with CPU inference (device = torch.device("cpu")) for compatibility with Windows 10 machines without GPU.

Uploaded images are resized to 224x224 and normalized before prediction.

This setup simulates a “black-box” scenario where users can query the model without seeing the internal architecture.


## deployemnet : 

open Docker Desktop 

Make sure the whale icon 🐳 in your taskbar is running (not “Stopped”).

Wait until it says “Docker Engine running”

### Build the Docker image

```bash
docker build -t mobilenet-api .
```
Docker downloads the Python 3.10 base image (the first time only)

Installs dependencies

Packages your Flask app


### Run a container:
```bash
docker run -d -p 5000:5000 mobilenet-api
```
### Test it :
Open your browser or Postman and go to:
```bash
http://localhost:5000/predict

```
If you want to see what’s happening inside:
docker ps     # shows running containers
docker logs <container_id>