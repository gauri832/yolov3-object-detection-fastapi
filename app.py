from fastapi import FastAPI, UploadFile, File
import cv2
import numpy as np
import cvlib as cv
from cvlib.object_detection import draw_bbox

app = FastAPI(title="YOLOv3 Object Detection API")

@app.post("/detect")
async def detect(file: UploadFile = File(...)):
    contents = await file.read()

    # Decode image correctly
    nparr = np.frombuffer(contents, np.uint8)
    image = cv2.imdecode(nparr, cv2.IMREAD_COLOR)

    if image is None:
        return {"error": "Invalid image"}

    # Run YOLO detection
    bbox, labels, confidences = cv.detect_common_objects(
        image, confidence=0.3, model="yolov3-tiny"
    )
    
    # 🔍 DEBUG OUTPUT (ADD THESE LINES)
    print("Boxes:", len(bbox))
    print("Labels:", labels)
    print("Confidences:", confidences)
    
    # Draw boxes
    output_image = draw_bbox(image, bbox, labels, confidences)

    # Save output
    output_path = f"images_with_boxes/{file.filename}"
    cv2.imwrite(output_path, output_image)

    # Return detections
    results = [
        {"label": l, "confidence": float(c)}
        for l, c in zip(labels, confidences)
    ]

    return {
        "detections": results,
        "saved_to": output_path
    }
