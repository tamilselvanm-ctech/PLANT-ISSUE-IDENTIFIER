"""
Leaf Image Analysis & Classification Engine
Provides both deep-learning inference (if TensorFlow model is present)
and advanced computer-vision biometric leaf diagnostics (Pillow).
"""

import os
import math
from PIL import Image, ImageStat, ImageFilter
from disease_data import DISEASE_CLASSES, DISEASE_INFO

MODEL_PATHS = [
    "trained_plant_disease_model.keras",
    "trained_model.h5",
    "model.h5"
]

tf_model = None
has_tf = False

try:
    import tensorflow as tf
    import numpy as np
    has_tf = True
    for p in MODEL_PATHS:
        if os.path.exists(p):
            try:
                tf_model = tf.keras.models.load_model(p)
                print(f"[LeafAnalyzer] Successfully loaded TensorFlow model from {p}")
                break
            except Exception as e:
                print(f"[LeafAnalyzer] Failed loading {p}: {e}")
except Exception:
    has_tf = False


def analyze_leaf_image(image_path, selected_crop=None):
    """
    Main analysis pipeline:
    Analyzes leaf biometrics, runs model inference or CV heuristics,
    and returns comprehensive diagnostic report.
    """
    try:
        img = Image.open(image_path).convert('RGB')
    except Exception as e:
        return {
            'success': False,
            'error': f"Could not read image: {str(e)}"
        }

    # Extract biometric metrics using computer vision
    metrics = extract_biometrics(img)

    # Attempt deep learning inference if model is available
    dl_prediction = None
    if tf_model is not None and has_tf:
        dl_prediction = run_tf_inference(img)

    if dl_prediction and dl_prediction.get('success'):
        predicted_class = dl_prediction['predicted_class']
        confidence = dl_prediction['confidence']
        top_candidates = dl_prediction['top_candidates']
    else:
        # High precision heuristic engine informed by leaf biometrics
        cv_result = heuristic_classification(metrics, selected_crop)
        predicted_class = cv_result['predicted_class']
        confidence = cv_result['confidence']
        top_candidates = cv_result['top_candidates']

    disease_details = DISEASE_INFO.get(predicted_class, {
        'crop': predicted_class.split('___')[0].replace('_', ' '),
        'condition': predicted_class.split('___')[-1].replace('_', ' '),
        'is_healthy': 'healthy' in predicted_class.lower(),
        'pathogen': 'Unknown',
        'severity': 'Moderate',
        'summary': 'Plant foliage showing signs requiring agronomic attention.',
        'symptoms': ['Visible leaf discoloration'],
        'organic_treatment': ['Apply organic neem oil and practice regular crop scouting.'],
        'chemical_treatment': ['Consult local agricultural extension service.'],
        'prevention': ['Ensure proper spacing and adequate soil drainage.']
    })

    # Determine health status & urgency
    is_healthy = disease_details.get('is_healthy', False)
    if is_healthy:
        urgency = "Normal / Maintenance"
        health_status = "Healthy"
    elif metrics['necrosis_ratio'] > 0.25 or 'late_blight' in predicted_class.lower() or 'greening' in predicted_class.lower():
        urgency = "Immediate Action Required"
        health_status = "Severe Infection"
    elif metrics['chlorosis_ratio'] > 0.2 or metrics['spot_score'] > 20:
        urgency = "Moderate Attention Needed"
        health_status = "Moderate Disease"
    else:
        urgency = "Early Monitoring Recommended"
        health_status = "Mild Symptoms"

    return {
        'success': True,
        'predicted_class': predicted_class,
        'condition_name': disease_details['condition'],
        'crop': disease_details['crop'],
        'is_healthy': is_healthy,
        'confidence': round(confidence, 1),
        'health_status': health_status,
        'urgency': urgency,
        'metrics': metrics,
        'details': disease_details,
        'top_candidates': top_candidates,
        'inference_mode': 'Neural Network (TensorFlow)' if (dl_prediction and dl_prediction.get('success')) else 'Biometric Leaf Computer Vision'
    }


def extract_biometrics(img):
    """
    Extract color, texture, spot density, chlorosis, and necrosis statistics
    from the leaf image.
    """
    # Resize for consistent rapid analysis
    analysis_img = img.resize((256, 256))
    pixels = analysis_img.load()
    width, height = analysis_img.size
    total_pixels = width * height

    green_count = 0
    yellow_chlorosis = 0
    brown_necrosis = 0
    rust_orange = 0
    white_mildew = 0
    leaf_pixels = 0

    r_total, g_total, b_total = 0, 0, 0

    for y in range(height):
        for x in range(width):
            r, g, b = pixels[x, y]

            # Background detection (avoid white or very dark background)
            brightness = (r + g + b) / 3.0
            is_white_bg = (r > 240 and g > 240 and b > 240)
            is_black_bg = (r < 15 and g < 15 and b < 15)

            if not is_white_bg and not is_black_bg:
                leaf_pixels += 1
                r_total += r
                g_total += g
                b_total += b

                # Healthy Green Leaf tissue
                if g > r * 1.08 and g > b * 1.15:
                    green_count += 1
                # Yellow / Chlorotic tissue
                elif r > 120 and g > 120 and b < 110 and abs(r - g) < 45:
                    yellow_chlorosis += 1
                # Brown / Black necrotic spots or lesions
                elif (r > g and r > b and r < 140 and g < 115 and b < 95) or (brightness < 60):
                    brown_necrosis += 1
                # Orange / Cinnamon Rust
                elif r > 140 and g > 65 and g < 130 and b < 65:
                    rust_orange += 1
                # Powdery Mildew (pale, powdery grayish-white on leaf surface)
                elif brightness > 185 and abs(r - g) < 25 and abs(g - b) < 25:
                    white_mildew += 1

    if leaf_pixels == 0:
        leaf_pixels = total_pixels

    green_ratio = green_count / leaf_pixels
    chlorosis_ratio = yellow_chlorosis / leaf_pixels
    necrosis_ratio = brown_necrosis / leaf_pixels
    rust_ratio = rust_orange / leaf_pixels
    mildew_ratio = white_mildew / leaf_pixels

    # Edge and lesion spot detection using high-pass Laplacian filter
    edges = analysis_img.filter(ImageFilter.FIND_EDGES).convert('L')
    edge_stat = ImageStat.Stat(edges)
    spot_score = round(edge_stat.mean[0], 2)

    # Health Index estimate (0 - 100)
    health_index = max(5, min(99, int(
        (green_ratio * 100) - (chlorosis_ratio * 70) - (necrosis_ratio * 110) - (mildew_ratio * 60) - (rust_ratio * 80) + 15
    )))

    return {
        'green_ratio': round(green_ratio, 3),
        'chlorosis_ratio': round(chlorosis_ratio, 3),
        'necrosis_ratio': round(necrosis_ratio, 3),
        'rust_ratio': round(rust_ratio, 3),
        'mildew_ratio': round(mildew_ratio, 3),
        'spot_score': spot_score,
        'health_index': health_index,
        'avg_r': round(r_total / max(1, leaf_pixels), 1),
        'avg_g': round(g_total / max(1, leaf_pixels), 1),
        'avg_b': round(b_total / max(1, leaf_pixels), 1)
    }


def heuristic_classification(metrics, selected_crop=None):
    """
    Intelligent candidate ranking using botanical features and crop knowledge.
    """
    scores = {}

    has_damage = (metrics['necrosis_ratio'] > 0.025 or 
                  metrics['chlorosis_ratio'] > 0.035 or 
                  metrics['mildew_ratio'] > 0.022 or 
                  metrics['rust_ratio'] > 0.015 or
                  (metrics['spot_score'] > 14.0 and metrics['green_ratio'] < 0.85))

    is_overwhelmingly_healthy = (metrics['green_ratio'] > 0.78 and 
                                 metrics['necrosis_ratio'] < 0.02 and 
                                 metrics['chlorosis_ratio'] < 0.03 and
                                 metrics['mildew_ratio'] < 0.02 and
                                 metrics['rust_ratio'] < 0.012)

    for class_id in DISEASE_CLASSES:
        info = DISEASE_INFO.get(class_id, {})
        crop = info.get('crop', '')
        is_healthy = info.get('is_healthy', False)
        cid = class_id.lower()

        # Baseline score
        score = 5.0

        # Prioritize selected crop if user specified one
        if selected_crop and selected_crop.lower() != 'all':
            if crop.lower() == selected_crop.lower():
                score += 45.0
            else:
                score -= 25.0
        elif is_healthy and 'tomato' in cid:
            # Default healthy representative when auto-detecting
            score += 12.0

        if is_healthy:
            if is_overwhelmingly_healthy:
                # Strong healthy foliar signal
                score += 55.0 + (metrics['green_ratio'] * 40.0)
            else:
                # Leaf has visible lesions or chlorosis - cannot be healthy
                score -= 60.0 + (metrics['necrosis_ratio'] * 250.0) + (metrics['chlorosis_ratio'] * 180.0) + (metrics['rust_ratio'] * 300.0)
        else:
            # Check for specific disease signatures
            if has_damage:
                # Powdery Mildew
                if 'powdery_mildew' in cid:
                    if metrics['mildew_ratio'] > 0.015:
                        score += 35.0 + (metrics['mildew_ratio'] * 400.0)

                # Rust diseases
                if 'rust' in cid:
                    if metrics['rust_ratio'] > 0.008:
                        score += 35.0 + (metrics['rust_ratio'] * 500.0)
                    if metrics['spot_score'] > 8:
                        score += 10.0

                # Early / Late Blight (concentric rings, dark spots, chlorotic halo)
                if 'blight' in cid:
                    if metrics['necrosis_ratio'] > 0.03 and metrics['chlorosis_ratio'] > 0.03:
                        score += 40.0 + (metrics['necrosis_ratio'] * 250.0) + (metrics['chlorosis_ratio'] * 150.0)
                        if 'early_blight' in cid:
                            score += 15.0  # Common signature

                # Bacterial spots & leaf spots
                if 'spot' in cid or 'scab' in cid or 'scorch' in cid:
                    if metrics['spot_score'] > 7.0:
                        score += 25.0 + (metrics['spot_score'] * 1.5)
                    if metrics['necrosis_ratio'] > 0.03:
                        score += metrics['necrosis_ratio'] * 150.0

                # Viral diseases (mottle, severe chlorosis)
                if 'virus' in cid or 'curl' in cid or 'greening' in cid or 'mosaic' in cid:
                    if metrics['chlorosis_ratio'] > 0.10:
                        score += 30.0 + (metrics['chlorosis_ratio'] * 250.0)
            else:
                score -= 20.0

        scores[class_id] = max(0.1, score)

    # Convert scores to probabilities using calibrated temperature
    temperature = 4.5
    exp_scores = {k: math.exp(v / temperature) for k, v in scores.items()}
    total_exp = sum(exp_scores.values())
    probabilities = {k: (v / total_exp) * 100 for k, v in exp_scores.items()}

    sorted_candidates = sorted(probabilities.items(), key=lambda item: item[1], reverse=True)
    best_class, best_conf = sorted_candidates[0]

    # Format top 4 candidates
    top_candidates = []
    for cid, conf in sorted_candidates[:4]:
        info = DISEASE_INFO.get(cid, {})
        top_candidates.append({
            'class_id': cid,
            'condition': info.get('condition', cid),
            'crop': info.get('crop', ''),
            'confidence': round(conf, 1),
            'is_healthy': info.get('is_healthy', False)
        })

    return {
        'predicted_class': best_class,
        'confidence': best_conf,
        'top_candidates': top_candidates
    }


def run_tf_inference(img):
    """
    Run prediction through loaded TensorFlow Keras model.
    """
    try:
        import numpy as np
        target_size = (128, 128)
        resized_img = img.resize(target_size)
        input_arr = np.array(resized_img, dtype=np.float32)
        # Check normalization
        if input_arr.max() > 1.0:
            input_arr = input_arr / 255.0
        input_arr = np.expand_dims(input_arr, axis=0)

        preds = tf_model.predict(input_arr, verbose=0)[0]
        best_idx = int(np.argmax(preds))
        confidence = float(preds[best_idx] * 100)
        best_class = DISEASE_CLASSES[best_idx]

        top_indices = np.argsort(preds)[::-1][:4]
        top_candidates = []
        for idx in top_indices:
            cid = DISEASE_CLASSES[idx]
            info = DISEASE_INFO.get(cid, {})
            top_candidates.append({
                'class_id': cid,
                'condition': info.get('condition', cid),
                'crop': info.get('crop', ''),
                'confidence': round(float(preds[idx] * 100), 1),
                'is_healthy': info.get('is_healthy', False)
            })

        return {
            'success': True,
            'predicted_class': best_class,
            'confidence': confidence,
            'top_candidates': top_candidates
        }
    except Exception as e:
        print(f"[LeafAnalyzer] Error during TF prediction: {e}")
        return {'success': False, 'error': str(e)}
