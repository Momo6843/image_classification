# 🧠 Image Classifier - ImageNet

A Streamlit-based web application for real-time image classification using MobileNetV2 and ImageNet labels. Includes an admin dashboard for monitoring predictions and validating model accuracy.

## ✨ Features

- **🖼️ Image Classification**: Upload images or capture from webcam for real-time classification
- **📊 Admin Dashboard**: Monitor predictions and model performance
- **✅ Feedback System**: Admin validation of predictions with error tracking
- **📈 Analytics**: View top predicted classes, common confusion patterns, and accuracy metrics
- **🔐 Secure Access**: Admin authentication with credentials

## 🏗️ Project Structure

```
reconnaissance/
├── app.py                      # Main user-facing application
├── pages/
│   └── Admin_Monitoring.py     # Admin dashboard
├── model_utils.py              # Model loading, prediction, and logging
├── auth_config.py              # Authentication configuration
├── labels.txt                  # ImageNet class labels
├── data/
│   └── logs.csv                # Prediction logs
└── requirements.txt            # Python dependencies
```

## 🚀 Installation

### Prerequisites
- Python 3.8+
- pip

### Setup

1. **Clone or navigate to the project directory**
   ```bash
   cd reconnaissance
   ```

2. **Create a virtual environment (optional but recommended)**
   ```bash
   python -m venv venv
   source venv/Scripts/activate  # On Windows
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

   Or manually install:
   ```bash
   pip install streamlit tensorflow pillow pandas
   ```

## 📖 Usage

### Run the Main Application
```bash
streamlit run app.py
```
This launches the user-facing image classifier interface. Users can:
- Upload images in JPG, JPEG, or PNG format
- Capture photos using their webcam
- View top-3 classification predictions with confidence scores

### Access Admin Dashboard
Navigate to the **Admin_Monitoring** page in the Streamlit sidebar.

**Default Admin Credentials:**
- Username: `admin`
- Password: `admin123`

**Admin Functions:**
- 📊 **Monitoring Tab**: View total predictions, accuracy rate, and prediction statistics
- 🧪 **Model Testing Tab**: Test the model with custom images
- ✅ **Feedback System**: Validate predictions and track errors

## 🔧 Configuration

### Admin Credentials
Edit [auth_config.py](auth_config.py) to change admin username and password:
```python
ADMIN_USERNAME = "admin"
ADMIN_PASSWORD = "admin123"
```

### Model
The application uses:
- **Model**: MobileNetV2 (pre-trained on ImageNet)
- **Input Size**: 224x224 pixels
- **Labels**: 1000 ImageNet classes from [labels.txt](labels.txt)

## 📋 API Reference

### `predict_image(img: Image.Image)`
Predicts the class of an image and logs the prediction.
- **Input**: PIL Image object
- **Output**: Tuple of (predictions, log_id)
- **Predictions**: List of tuples (class_id, class_name, confidence_score)

### `update_feedback(log_id, feedback, correct_class="")`
Updates the feedback for a prediction in logs.
- **feedback**: "correct" or "incorrect"
- **correct_class**: Correct class name if feedback is "incorrect"

### `check_credentials(username, password)`
Validates admin credentials.
- **Returns**: Boolean (True if credentials match)

## 📊 Logging

All predictions are automatically logged in [data/logs.csv](data/logs.csv) with the following columns:
- `id`: Unique prediction ID
- `timestamp`: Prediction timestamp
- `top1_class`, `top2_class`, `top3_class`: Predicted classes
- `top1_score`, `top2_score`, `top3_score`: Confidence scores
- `user_feedback`: Admin validation ("correct" or "incorrect")
- `correct_class`: Ground truth class if feedback was "incorrect"

## 🛠️ Technologies

- **Streamlit**: Web framework
- **TensorFlow/Keras**: Deep learning framework
- **MobileNetV2**: Pre-trained neural network
- **Pandas**: Data manipulation
- **Pillow**: Image processing

## 📝 Notes

- Images are automatically resized to 224x224 pixels
- RGB color conversion is applied if needed
- MobileNetV2 preprocessing is applied to all images
- Logs are stored locally in CSV format

## 🐛 Troubleshooting

**Issue**: "No module named 'tensorflow'"
- **Solution**: Run `pip install tensorflow`

**Issue**: "No module named 'streamlit'"
- **Solution**: Run `pip install streamlit`

**Issue**: Image not loading
- **Solution**: Ensure the image format is JPG, JPEG, or PNG

## 📄 License

This project uses pre-trained models from Keras/TensorFlow.

---

**Author**: Built with Streamlit  
**Last Updated**: January 2026
