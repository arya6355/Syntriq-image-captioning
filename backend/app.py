from flask import Flask, request, jsonify
from flask_cors import CORS

from caption import generate_caption
from detect import detect_objects
from scene import classify_scene

import os

app = Flask(__name__)
CORS(app)

UPLOAD_FOLDER = "uploads"

@app.route("/analyze", methods=["POST"])
def analyze_image():

    if "image" not in request.files:
        return jsonify({"error": "No image uploaded"}), 400

    image = request.files["image"]

    image_path = os.path.join(
        UPLOAD_FOLDER,
        image.filename
    )

    image.save(image_path)

    caption = generate_caption(image_path)

    objects = detect_objects(image_path)

    scene = classify_scene(objects)

    return jsonify({
        "caption": caption,
        "objects": objects,
        "scene": scene
    })


if __name__ == "__main__":
    app.run(debug=True)        