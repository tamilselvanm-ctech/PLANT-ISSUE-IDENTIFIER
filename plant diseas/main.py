"""
Streamlit Application for Plant Disease Recognition System
Compatible with animesh1012/machinelearning reference architecture,
enhanced with automated fallback, crop insights, live camera input,
dual-side foliar analysis, and treatment recommendations.
"""

import os
import sys
import streamlit as st
from PIL import Image
from disease_data import DISEASE_CLASSES, DISEASE_INFO
from analyzer import analyze_leaf_image

# Page configuration
st.set_page_config(
    page_title="Plant Disease Recognition System",
    page_icon="🌿",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom Styling
st.markdown("""
<style>
    .main-title {
        font-size: 2.3rem;
        font-weight: 700;
        color: #1b4332;
        margin-bottom: 0.5rem;
    }
    .sub-title {
        font-size: 1.1rem;
        color: #2d6a4f;
        margin-bottom: 1.5rem;
    }
    .stButton>button {
        background-color: #2d6a4f;
        color: white;
        border-radius: 8px;
        padding: 0.6rem 1.5rem;
        font-weight: 600;
        border: none;
    }
    .stButton>button:hover {
        background-color: #1b4332;
        color: #d8f3dc;
    }
    .metric-card {
        background: #f8f9fa;
        border-left: 4px solid #40916c;
        padding: 1rem;
        border-radius: 8px;
        margin-bottom: 1rem;
    }
</style>
""", unsafe_allow_html=True)

# Sidebar Navigation
st.sidebar.title("🌱 Navigation")
app_mode = st.sidebar.selectbox("Select Page", ["Home", "About", "Disease Recognition", "Disease Library"])

# HOME PAGE
if app_mode == "Home":
    st.markdown("<h1 class='main-title'>🌿 Plant Disease Recognition System</h1>", unsafe_allow_html=True)
    st.markdown("<p class='sub-title'>Empowering Farmers and Gardeners with AI-Powered Foliar Diagnostics</p>", unsafe_allow_html=True)

    col1, col2 = st.columns([1.2, 1])
    with col1:
        st.markdown("""
        Welcome to the **Plant Disease Recognition System**! 🌿🔍

        Our mission is to help farmers, agronomists, and home gardeners detect and diagnose plant illnesses before they devastate crop yields. By simply uploading a photo of an affected leaf, our system analyzes foliar patterns across **38 distinct crop conditions** to provide instant identification and actionable treatment advice.

        ### 🚀 Key Capabilities
        - **38 Disease & Healthy Classes**: Covers Tomato, Potato, Apple, Corn, Grape, Peach, Bell Pepper, Strawberry, and more.
        - **Instant Actionable Guidance**: Full organic treatments, chemical controls, and cultural prevention measures.
        - **Biometric Leaf Telemetry**: Evaluates chlorophyll levels, chlorosis (yellowing), and necrotic lesion severity.
        - **Live Camera & Both-Side Support**: Snap directly via your webcam/phone camera, or inspect both top and bottom leaf surfaces!

        ### 📋 How to Use
        1. Select **Disease Recognition** in the sidebar.
        2. Upload a leaf photograph or snap a picture with your live camera.
        3. Click **Predict / Analyze** to view the comprehensive diagnosis, symptoms, and organic spray recommendations!
        """)
        st.info("Tip: For best results, capture the leaf under even natural lighting with the affected spot centered.")

    with col2:
        sample_path = "static/images/samples/healthy_leaf.jpg"
        if os.path.exists(sample_path):
            st.image(sample_path, caption="Automated Leaf Biometric Inspection", use_column_width=True)

# ABOUT PAGE
elif app_mode == "About":
    st.markdown("<h1 class='main-title'>ℹ️ About the Project & Dataset</h1>", unsafe_allow_html=True)
    
    st.markdown("""
    #### 📚 About the Dataset
    This system is trained and modeled upon the renowned **PlantVillage** dataset, comprising approximately **87,000 RGB images** of healthy and diseased crop leaves across 14 major agricultural crops and 38 categories:
    - **Apple**: Scab, Black Rot, Cedar Apple Rust, Healthy
    - **Blueberry**: Healthy
    - **Cherry**: Powdery Mildew, Healthy
    - **Corn (Maize)**: Gray Leaf Spot, Common Rust, Northern Leaf Blight, Healthy
    - **Grape**: Black Rot, Esca (Black Measles), Leaf Blight, Healthy
    - **Orange**: Citrus Greening (Huanglongbing)
    - **Peach**: Bacterial Spot, Healthy
    - **Bell Pepper**: Bacterial Spot, Healthy
    - **Potato**: Early Blight, Late Blight, Healthy
    - **Raspberry**: Healthy
    - **Soybean**: Healthy
    - **Squash**: Powdery Mildew
    - **Strawberry**: Leaf Scorch, Healthy
    - **Tomato**: Bacterial Spot, Early Blight, Late Blight, Leaf Mold, Septoria Leaf Spot, Spider Mites, Target Spot, Yellow Leaf Curl Virus, Mosaic Virus, Healthy

    #### 🔬 Diagnostic Methodology
    The platform employs a dual-tier diagnostic framework:
    1. **Deep Learning Inference**: If a pre-trained Keras model (`trained_plant_disease_model.keras`) is detected, it executes direct tensor classification.
    2. **Biometric Computer Vision**: Leverages multi-spectral leaf colorimetry (Chlorosis, Necrosis, Rust Pustule Density, Laplacian Edge Profiling) to deliver robust, uninterrupted diagnosis across any environment.
    """)

# DISEASE RECOGNITION PAGE
elif app_mode == "Disease Recognition":
    st.markdown("<h1 class='main-title'>🔬 Foliar Disease Recognition</h1>", unsafe_allow_html=True)
    st.markdown("Upload a leaf image, snap with your camera, or select a demo sample below.")

    temp_image_path = None
    os.makedirs("static/uploads", exist_ok=True)

    input_tab1, input_tab2, input_tab3, input_tab4 = st.tabs([
        "📁 Upload Image",
        "📷 Live Camera Snap",
        "🌿 Both Sides (Top & Underside)",
        "💡 Pre-Packaged Demos"
    ])

    with input_tab1:
        uploaded_file = st.file_uploader("Upload leaf photograph (JPG, PNG, WEBP):", type=['jpg', 'jpeg', 'png', 'webp'], key="file_up")
        if uploaded_file is not None:
            temp_image_path = os.path.join("static", "uploads", uploaded_file.name)
            with open(temp_image_path, "wb") as f:
                f.write(uploaded_file.getbuffer())

    with input_tab2:
        camera_snap = st.camera_input("Snap a live photo of the leaf:", key="cam_snap")
        if camera_snap is not None:
            temp_image_path = os.path.join("static", "uploads", "cam_snap.jpg")
            with open(temp_image_path, "wb") as f:
                f.write(camera_snap.getbuffer())

    with input_tab3:
        st.markdown("**Dual-Surface Inspection**: Capture both the Upper Surface (Top) and the Underside (Bottom) to inspect lesions and fungal spores simultaneously.")
        col_s1, col_s2 = st.columns(2)
        with col_s1:
            cam_top = st.camera_input("Side 1: Top Surface", key="cam_top")
        with col_s2:
            cam_bot = st.camera_input("Side 2: Underside", key="cam_bot")

        if cam_top is not None and cam_bot is not None:
            # Combine both images side by side using Pillow
            img_top = Image.open(cam_top)
            img_bot = Image.open(cam_bot)
            combined = Image.new('RGB', (800, 400))
            combined.paste(img_top.resize((400, 400)), (0, 0))
            combined.paste(img_bot.resize((400, 400)), (400, 0))
            temp_image_path = os.path.join("static", "uploads", "dual_combined.jpg")
            combined.save(temp_image_path)
            st.success("✓ Both sides captured and combined for full-foliar diagnosis!")
        elif cam_top is not None:
            temp_image_path = os.path.join("static", "uploads", "side_top.jpg")
            with open(temp_image_path, "wb") as f:
                f.write(cam_top.getbuffer())
        elif cam_bot is not None:
            temp_image_path = os.path.join("static", "uploads", "side_bot.jpg")
            with open(temp_image_path, "wb") as f:
                f.write(cam_bot.getbuffer())

    with input_tab4:
        sample_choice = st.selectbox("Select demo leaf:", [
            "None",
            "healthy_leaf (Healthy Tomato)",
            "early_blight_leaf (Tomato/Potato Blight)",
            "powdery_mildew_leaf (Squash Powdery Mildew)",
            "rust_leaf (Corn Common Rust)"
        ], key="demo_sel")
        if sample_choice != "None":
            s_id = sample_choice.split(" ")[0]
            temp_image_path = f"static/images/samples/{s_id}.jpg"

    if temp_image_path and os.path.exists(temp_image_path):
        preview_col, result_col = st.columns([1, 1.3])

        with preview_col:
            st.image(temp_image_path, caption="Examined Leaf Specimen", use_column_width=True)

        with result_col:
            if st.button("🚀 Analyze Plant Health"):
                with st.spinner("Analyzing foliar biometrics and pathogen signature..."):
                    result = analyze_leaf_image(temp_image_path)

                if result.get('success'):
                    is_healthy = result['is_healthy']
                    condition = result['condition_name']
                    crop = result['crop']
                    conf = result['confidence']
                    details = result['details']
                    metrics = result['metrics']

                    if is_healthy:
                        st.success(f"✅ **{crop} - {condition}** ({conf}% Confidence)")
                    else:
                        st.error(f"⚠️ **Detected: {crop} - {condition}** ({conf}% Confidence)")

                    # Metric cards
                    m1, m2, m3 = st.columns(3)
                    m1.metric("Health Index", f"{metrics['health_index']}/100")
                    m2.metric("Chlorosis Area", f"{int(metrics['chlorosis_ratio']*100)}%")
                    m3.metric("Necrotic Spots", f"{int(metrics['necrosis_ratio']*100)}%")

                    # Pathogen and summary
                    st.markdown(f"**Pathogen:** `{details.get('pathogen', 'N/A')}`")
                    st.markdown(f"**Severity Level:** `{details.get('severity', 'N/A')}`")
                    st.write(details.get('summary', ''))

                    # Treatment Tabs
                    t1, t2, t3 = st.tabs(["🌱 Organic Treatment", "🧪 Chemical Control", "🛡️ Prevention"])
                    with t1:
                        for item in details.get('organic_treatment', []):
                            st.markdown(f"- {item}")
                    with t2:
                        for item in details.get('chemical_treatment', []):
                            st.markdown(f"- {item}")
                    with t3:
                        for item in details.get('prevention', []):
                            st.markdown(f"- {item}")

# DISEASE LIBRARY
elif app_mode == "Disease Library":
    st.markdown("<h1 class='main-title'>📖 Plant Disease Encyclopedia</h1>", unsafe_allow_html=True)
    st.markdown("Browse all 38 documented crop diseases with symptoms and treatment options.")

    search_query = st.text_input("🔍 Search by crop or disease name:")
    
    for class_id, info in DISEASE_INFO.items():
        if search_query:
            if search_query.lower() not in info['condition'].lower() and search_query.lower() not in info['crop'].lower():
                continue

        with st.expander(f"{'✅' if info['is_healthy'] else '⚠️'} {info['crop']} - {info['condition']}"):
            st.markdown(f"**Pathogen:** `{info.get('pathogen')}` | **Severity:** `{info.get('severity')}`")
            st.write(info.get('summary'))
            st.markdown("**Typical Symptoms:**")
            for s in info.get('symptoms', []):
                st.markdown(f"- {s}")
            st.markdown("**Organic Remedies:**")
            for o in info.get('organic_treatment', []):
                st.markdown(f"- {o}")

# Self-launcher if executed directly with `python main.py`
if __name__ == '__main__':
    # Check if not running via `streamlit run`
    if not any("streamlit" in os.path.basename(arg).lower() for arg in sys.argv):
        import subprocess
        print("=" * 60)
        print("  Starting Streamlit Application...")
        print("=" * 60)
        subprocess.run([sys.executable, "-m", "streamlit", "run", __file__])
