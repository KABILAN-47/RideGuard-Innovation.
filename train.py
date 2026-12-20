from ultralytics import YOLO

# Load YOLO classification model
model = YOLO("yolov8n-cls.pt")

# Train model
model.train(
    data=r"C:\Users\mdyun\Documents\vs code programs\Helmet_AI_Project\Helmet_Dataset",
    epochs=10,
    imgsz=224
)