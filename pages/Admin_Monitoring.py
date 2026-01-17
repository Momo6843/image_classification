# pages/2_Admin_Monitoring.py
import streamlit as st
import pandas as pd
import os
from PIL import Image
from auth_config import check_credentials
from model_utils import predict_image, update_feedback, labels

st.title("🔐 Interface d'administration")

if "admin_logged_in" not in st.session_state:
    st.session_state.admin_logged_in = False

if not st.session_state.admin_logged_in:
    st.subheader("Connexion admin")
    username = st.text_input("Nom d'utilisateur")
    password = st.text_input("Mot de passe", type="password")
    if st.button("Se connecter"):
        if check_credentials(username, password):
            st.session_state.admin_logged_in = True
            st.rerun()
        else:
            st.error("Identifiants incorrects ❌")

else:
    st.sidebar.success("Connecté ✅")
    if st.sidebar.button("Se déconnecter"):
        st.session_state["reload"] = not st.session_state.get("reload", False)
        st.experimental_rerun()

    tab1, tab2 = st.tabs(["📊 Monitoring", "🧪 Tester le modèle"])

    # ========================
    # 📊 Monitoring
    # ========================
    with tab1:
        log_file = "data/logs.csv"
        if os.path.exists(log_file):
            df = pd.read_csv(log_file)
            st.metric("Nombre total de prédictions", len(df))

            df_feedback = df[df["user_feedback"] != ""]
            if len(df_feedback) > 0:
                accuracy = (df_feedback["user_feedback"] == "correct").mean() * 100
                st.metric("Taux de précision validé", f"{accuracy:.1f}%")
            else:
                st.info("Aucun feedback enregistré pour le moment.")

            st.subheader("📊 Top classes prédites")
            st.bar_chart(df["top1_class"].value_counts().head(10))

            incorrect_df = df[df["user_feedback"] == "incorrect"]
            if len(incorrect_df) > 0:
                st.subheader("❌ Classes avec le plus d'erreurs")
                st.bar_chart(incorrect_df["top1_class"].value_counts().head(10))

                st.subheader("🔄 Confusions fréquentes")
                confusion = incorrect_df.groupby(["top1_class", "correct_class"]).size().reset_index(name="count")
                st.dataframe(confusion.sort_values("count", ascending=False).head(10))

            st.subheader("📄 Derniers logs")
            st.dataframe(df.tail(20))
        else:
            st.info("Aucune donnée enregistrée.")

    # ========================
    # 🧪 Test modèle (Admin)
    # ========================
    with tab2:
        st.subheader("🧪 Tester le modèle")
        mode = st.radio("Méthode :", ["📁 Upload", "📷 Webcam"], key="admin_mode")

        img = None
        if mode == "📁 Upload":
            file = st.file_uploader("Choisis une image", type=["jpg", "jpeg", "png"])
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

            for i, (class_id, class_name, score) in enumerate(predictions):
                st.write(f"**{i+1}. {class_name}** — {score*100:.2f}%")

            st.markdown("### 📝 Feedback")
            col1, col2 = st.columns(2)
            with col1:
                if st.button("✅ Correct"):
                    update_feedback(log_id, "correct")
                    st.success("Feedback enregistré ✅")
            with col2:
                incorrect_btn = st.button("❌ Incorrect")
            
            if incorrect_btn:
                correct_class_input = st.selectbox(
                    "👉 Sélectionne la classe correcte",
                    labels[1:],  # [0] est vide
                    key=f"correct_class_{log_id}"
                )
                if st.button("Enregistrer la classe correcte", key=f"save_correct_{log_id}"):
                    update_feedback(log_id, "incorrect", correct_class=correct_class_input)
                    st.success(f"Classe correcte enregistrée : {correct_class_input}")
