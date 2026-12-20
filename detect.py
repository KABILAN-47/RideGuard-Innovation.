from ultralytics import YOLO
import cv2

# Load trained model
model = YOLO(r"D:\Helmet Detection\runs\classify\train-4\weights\best.pt")

# Open webcam
cap = cv2.VideoCapture(0)

while True:
    ret, frame = cap.read()

    # Predict
    results = model(frame)

    probs = results[0].probs

    class_id = probs.top1
    confidence = probs.top1conf.item()

    # Class names
    classes = [
        "Helmet",
        "No Helmet",
        "No Person"
    ]

    label = classes[class_id]

    # Confidence text
    text = f"{label}: {confidence:.2f}"

    # Color logic
    color = (0, 255, 0)

    if label == "No Helmet":
        color = (0, 0, 255)

    # Show text
    cv2.putText(
        frame,
        text,
        (20, 50),
        cv2.FONT_HERSHEY_SIMPLEX,
        1,
        color,
        2
    )

    # Show webcam
    cv2.imshow("AI Helmet Detection", frame)

    # Exit using q
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()