# model_utils.py
import tensorflow as tf
import numpy as np
from PIL import Image
import pandas as pd
from datetime import datetime
import os
import uuid

# Charger le modèle MobileNetV2 pré-entraîné
model = tf.keras.applications.MobileNetV2(weights='imagenet')

# Charger les labels ImageNet
def load_labels(path="labels.txt"):
    with open(path, "r") as f:
        labels = [line.strip() for line in f.readlines()]
    return labels

labels = load_labels()

def predict_image(img: Image.Image):
    """Prédit la classe de l'image et enregistre la prédiction dans les logs."""
    if img.mode != "RGB":
        img = img.convert("RGB")

    img = img.resize((224, 224))
    img_array = tf.keras.preprocessing.image.img_to_array(img)
    img_array = np.expand_dims(img_array, axis=0)
    img_array = tf.keras.applications.mobilenet_v2.preprocess_input(img_array)

    preds = model.predict(img_array)
    decoded = tf.keras.applications.mobilenet_v2.decode_predictions(preds, top=3)[0]

    log_id = log_prediction(decoded)
    return decoded, log_id

def log_prediction(decoded):
    """Enregistre la prédiction top-3 dans le fichier logs.csv"""
    os.makedirs("data", exist_ok=True)
    log_file = "data/logs.csv"
    log_id = str(uuid.uuid4())

    log_data = {
        "id": log_id,
        "timestamp": datetime.now().isoformat(),
        "top1_class": decoded[0][1],
        "top1_score": decoded[0][2],
        "top2_class": decoded[1][1],
        "top2_score": decoded[1][2],
        "top3_class": decoded[2][1],
        "top3_score": decoded[2][2],
        "user_feedback": "",
        "correct_class": ""  # 🆕 colonne pour la bonne classe si erreur
    }

    df = pd.DataFrame([log_data])
    if os.path.exists(log_file):
        df.to_csv(log_file, mode='a', header=False, index=False)
    else:
        df.to_csv(log_file, index=False)

    return log_id

def update_feedback(log_id, feedback, correct_class=""):
    """Met à jour la ligne correspondant au log_id avec le feedback admin"""
    log_file = "data/logs.csv"
    if not os.path.exists(log_file):
        return

    df = pd.read_csv(log_file)
    if log_id in df["id"].values:
        df.loc[df["id"] == log_id, "user_feedback"] = feedback
        if feedback == "incorrect" and correct_class:
            df.loc[df["id"] == log_id, "correct_class"] = correct_class
        df.to_csv(log_file, index=False)
