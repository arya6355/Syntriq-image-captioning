from ultralytics import YOLO

model = YOLO("yolov8n.pt")

def detect_objects(image_path):

    results = model(image_path)

    detected = []

    for result in results:

        for box in result.boxes:

            class_id = int(box.cls[0])

            object_name = model.names[class_id]

            if object_name not in detected:
                detected.append(object_name)

    return detected


if __name__ == "__main__":

    objects = detect_objects(
        "uploads/test.png"
    )

    print(objects)          