# app.py
import streamlit as st
from PIL import Image
from model_utils import predict_image

st.set_page_config(page_title="Image Classifier", page_icon="🧠")

st.title("🧠 Classificateur d'images (ImageNet)")

mode = st.radio("Choisis une méthode :", ["📁 Upload", "📷 Webcam"])

img = None
if mode == "📁 Upload":
    file = st.file_uploader("Upload une image", type=["jpg", "jpeg", "png"])
    if file:
        img = Image.open(file)

elif mode == "📷 Webcam":
    img_file = st.camera_input("Prends une photo")
    if img_file:
        img = Image.open(img_file)

if img:
    st.image(img, caption="Image sélectionnée", use_column_width=True)
    st.write("⏳ Prédiction en cours...")
    predictions, log_id = predict_image(img)
    st.success("✅ Prédiction terminée !")

    st.markdown("### Résultats")
    for i, (class_id, class_name, score) in enumerate(predictions):
        st.write(f"**{i+1}. {class_name}** — {score*100:.2f}%")
