# 🌿 Plant Disease Recognition & Crop Health System

An advanced AI-powered agricultural foliar diagnostic web application. Analyzes plant leaves to identify **38 distinct diseases and healthy conditions** across 14 major agricultural crops from the **PlantVillage** dataset, delivering instant disease classification, biometric telemetry, and actionable organic/chemical treatment advice.

---

## 🚀 Key Features

- **Full 38 PlantVillage Classes**: Accurate diagnosis across Apple, Corn, Grape, Tomato, Potato, Pepper, Peach, Cherry, Squash, Strawberry, Blueberry, Soybean, Raspberry, and Orange.
- **Dual-Engine Architecture**:
  - **Neural Network Inference**: Automatically detects and loads pre-trained Keras/TensorFlow models (`trained_plant_disease_model.keras` or `model.h5`).
  - **Biometric Computer Vision**: Multi-spectral colorimetric analysis evaluating chlorosis (yellowing), necrotic lesions, rust pustules, and fungal powder.
- **Actionable Agronomic Guidance**: Full breakdown of:
  - Clinical foliar symptoms
  - Certified organic & biological remedies
  - Recommended chemical fungicides/bactericides
  - Preventative cultural practices
- **Interactive Multi-Input UI**:
  - Drag-and-drop image uploader
  - Real-time webcam leaf snapshot modal
  - 4 one-click pre-packaged demo leaf samples
- **Diagnostic Certificate Export**: Formatted printable Plant Health Diagnostic Certificate (`@media print` ready).
- **Comprehensive Disease Encyclopedia**: Searchable and filterable catalog of all 38 conditions.
- **Both Flask & Streamlit Compatible**: Includes both a full-featured Flask web portal (`app.py`) and a classic Streamlit app (`main.py`).

---

## 📋 Supported Crops & Conditions (38 Classes)

| Crop | Conditions Detected |
|---|---|
| **Apple** | Apple Scab, Black Rot, Cedar Apple Rust, Healthy |
| **Blueberry** | Healthy Foliage |
| **Cherry** | Powdery Mildew, Healthy Foliage |
| **Corn (Maize)** | Gray Leaf Spot, Common Rust, Northern Leaf Blight, Healthy |
| **Grape** | Black Rot, Esca (Black Measles), Leaf Blight, Healthy |
| **Orange** | Huanglongbing (Citrus Greening) |
| **Peach** | Bacterial Spot, Healthy Foliage |
| **Bell Pepper** | Bacterial Spot, Healthy Foliage |
| **Potato** | Early Blight, Late Blight, Healthy Foliage |
| **Raspberry** | Healthy Foliage |
| **Soybean** | Healthy Foliage |
| **Squash** | Powdery Mildew |
| **Strawberry** | Leaf Scorch, Healthy Foliage |
| **Tomato** | Bacterial Spot, Early Blight, Late Blight, Leaf Mold, Septoria Leaf Spot, Two-Spotted Spider Mites, Target Spot, Yellow Leaf Curl Virus (TYLCV), Mosaic Virus (ToMV), Healthy |

---

## 🛠️ Installation & Setup

1. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

2. **Launch the Flask Web Application** (Recommended):
   ```bash
   python app.py
   ```
   Open your browser and navigate to: **`http://127.0.0.1:5000`**

3. **Or Launch the Streamlit Version**:
   ```bash
   streamlit run main.py
   ```

---

## 🔌 REST API Endpoints

- **`GET /`** - Interactive Diagnostic Web Interface.
- **`POST /predict`** - Upload leaf photo or base64 image; returns JSON diagnosis, metrics, and treatments.
- **`GET /catalog`** - Searchable 38-class plant disease encyclopedia.
- **`GET /disease/<class_id>`** - Full agronomic treatment guide for a single disease.
- **`GET /report/<report_id>`** - Printable diagnostic certificate.
- **`GET /api/diseases`** - Complete JSON metadata for all 38 classes.

---

## 📂 Project Directory Structure

```
plant diseas/
├── app.py                     # Flask web server & REST API
├── main.py                    # Streamlit application
├── analyzer.py                # Biometric leaf CV & neural inference engine
├── disease_data.py            # 38-class agronomic database & treatments
├── generate_samples.py        # Demo sample leaf image generator
├── requirements.txt           # Python dependencies
├── static/
│   ├── css/
│   │   └── style.css          # Dark emerald glassmorphism theme
│   ├── js/
│   │   └── app.js             # Drag-and-drop, camera, and diagnosis logic
│   └── images/
│       └── samples/           # Pre-packaged demo leaf images
└── templates/
    ├── index.html             # Main scanner & diagnosis dashboard
    ├── catalog.html           # 38-disease library with live search
    ├── disease_detail.html    # Detailed disease treatment guide
    └── report.html            # Printable plant health certificate
```
