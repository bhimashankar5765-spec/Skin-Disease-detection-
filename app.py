import os
os.environ["KERAS_BACKEND"] = "jax"  # Use JAX backend (no TensorFlow needed)

from flask import Flask, render_template, request
import keras
import numpy as np
from PIL import Image
from werkzeug.utils import secure_filename

app = Flask(__name__, static_folder="static", static_url_path="/static")

# Load model
model = keras.models.load_model("skin_disease_model.keras")

# Class names (22 common skin diseases)
class_names = [
    "Acne", "Actinic Keratosis", "Basal Cell Carcinoma", "Squamous Cell Carcinoma",
    "Eczema", "Psoriasis", "Rosacea", "Vitiligo", "Melanoma", "Seborrheic Keratosis",
    "Warts", "Herpes", "Impetigo", "Cellulitis", "Folliculitis", "Hives",
    "Dermatitis", "Lichen Planus", "Pityriasis Rosea", "Tinea", "Scabies", "Chickenpox"
]

precautions = {
    "Acne": "Keep skin clean, avoid popping pimples, and use non-comedogenic products.",
    "Actinic Keratosis": "Limit sun exposure, use sunscreen daily, and consult a dermatologist.",
    "Basal Cell Carcinoma": "Seek medical attention for evaluation and strict sun protection.",
    "Squamous Cell Carcinoma": "Consult a doctor immediately and avoid UV exposure.",
    "Eczema": "Moisturize regularly, avoid harsh soaps, and use prescribed creams.",
    "Psoriasis": "Keep skin moisturized, manage stress, and follow prescribed treatments.",
    "Rosacea": "Avoid triggers like spicy food and alcohol, and use gentle skincare.",
    "Vitiligo": "Protect skin from the sun and consult a doctor for treatment options.",
    "Melanoma": "Urgent medical evaluation required. Practice strict sun avoidance.",
    "Seborrheic Keratosis": "Usually benign. Consult a doctor if irritated or for removal.",
    "Warts": "Avoid picking at them. Use OTC treatments or consult a doctor.",
    "Herpes": "Use prescribed antiviral medication and avoid direct contact during outbreaks.",
    "Impetigo": "Highly contagious. Keep the area clean and use prescribed antibiotics.",
    "Cellulitis": "Requires immediate medical evaluation and antibiotic treatment.",
    "Folliculitis": "Avoid tight clothing, use antibacterial soap, and avoid shaving the area.",
    "Hives": "Avoid known allergens and take antihistamines. Seek help if breathing issues occur.",
    "Dermatitis": "Identify and avoid irritants, moisturize, and use anti-itch creams.",
    "Lichen Planus": "Consult a dermatologist for prescribed topical treatments.",
    "Pityriasis Rosea": "Usually resolves on its own. Use anti-itch lotions if needed.",
    "Tinea": "Keep the affected area dry and clean, and use antifungal creams.",
    "Scabies": "Highly contagious. Requires prescription lotion and washing all bedding in hot water.",
    "Chickenpox": "Rest, stay hydrated, use calamine lotion, and avoid scratching."
}

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
UPLOAD_FOLDER = os.path.join(BASE_DIR, "static", "uploads")
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

# Create upload folder if it doesn't exist
os.makedirs(UPLOAD_FOLDER, exist_ok=True)


# Preprocess image
def preprocess_image(image_path):
    img = Image.open(image_path).convert("RGB")
    img = img.resize((224, 224))
    img = np.array(img) / 255.0
    img = np.expand_dims(img, axis=0)
    return img


@app.route("/", methods=["GET", "POST"])
def index():
    prediction = None
    image_url = None
    confidence = None
    precaution_text = None

    if request.method == "POST":
        if "image" not in request.files:
            return render_template("index.html", error="No image file provided")
        
        file = request.files["image"]
        if file and file.filename != "":
            try:
                # Save the file
                filename = secure_filename(file.filename)
                if not filename:
                    import uuid
                    filename = f"image_{uuid.uuid4().hex}.jpg"
                
                path = os.path.join(app.config["UPLOAD_FOLDER"], filename)
                file.save(path)

                # Preprocess and predict
                img = preprocess_image(path)
                pred = model.predict(img, verbose=0)

                # Get prediction and confidence
                predicted_class = class_names[np.argmax(pred)]
                confidence = float(np.max(pred) * 100)

                prediction = predicted_class
                precaution_text = precautions.get(predicted_class, "Consult a dermatologist for proper advice.")
                # Use URL path instead of file system path
                image_url = f"/static/uploads/{filename}"
                
            except Exception as e:
                return render_template("index.html", error=f"Error analyzing image: {str(e)}")

    return render_template("index.html", prediction=prediction, image=image_url, confidence=confidence, precaution=precaution_text)


if __name__ == "__main__":
    app.run(debug=True)