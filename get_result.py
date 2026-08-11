import os
os.environ["KERAS_BACKEND"] = "numpy"
import keras
import numpy as np
from PIL import Image

class_names = [
    "Acne", "Actinic Keratosis", "Basal Cell Carcinoma", "Squamous Cell Carcinoma",
    "Eczema", "Psoriasis", "Rosacea", "Vitiligo", "Melanoma", "Seborrheic Keratosis",
    "Warts", "Herpes", "Impetigo", "Cellulitis", "Folliculitis", "Hives",
    "Dermatitis", "Lichen Planus", "Pityriasis Rosea", "Tinea", "Scabies", "Chickenpox"
]

def preprocess_image(image_path):
    img = Image.open(image_path).convert("RGB")
    img = img.resize((224, 224))
    img = np.array(img) / 255.0
    img = np.expand_dims(img, axis=0)
    return img

import sys
try:
    model = keras.models.load_model("skin_disease_model.keras")
    
    if len(sys.argv) > 1:
        image_path = sys.argv[1]
    else:
        print("Please provide an image path as an argument.")
        sys.exit(1)
        
    img = preprocess_image(image_path)
    pred = model.predict(img, verbose=0)
    predicted_class = class_names[np.argmax(pred)]
    confidence = float(np.max(pred) * 100)
    print(f"PREDICTION: {predicted_class}")
    print(f"CONFIDENCE: {confidence:.2f}%")
except Exception as e:
    print(f"ERROR: {e}")
