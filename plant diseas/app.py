"""
Plant Disease Recognition Web Application
Flask Backend Server with Real-Time Leaf Diagnosis, Visual Biometrics,
and Comprehensive Crop Treatment Encyclopedia.
"""

import os
import uuid
import base64
from datetime import datetime
from flask import Flask, render_template, request, jsonify, redirect, url_for, send_from_directory
from werkzeug.utils import secure_filename
from disease_data import DISEASE_CLASSES, DISEASE_INFO, get_crop_list, get_diseases_by_crop
from analyzer import analyze_leaf_image

app = Flask(__name__)
app.config['SECRET_KEY'] = 'plant-guard-ai-secret-key-2026'
app.config['UPLOAD_FOLDER'] = os.path.join(app.root_path, 'static', 'uploads')
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16 MB max
ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'webp', 'bmp', 'avif'}

os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)

# In-memory diagnostic cache for generated reports
DIAGNOSTIC_HISTORY = {}


def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS


@app.route('/')
def index():
    crops = get_crop_list()
    samples = [
        {'id': 'healthy_leaf', 'name': 'Healthy Foliage', 'file': 'healthy_leaf.jpg', 'crop': 'Tomato', 'status': 'Healthy'},
        {'id': 'early_blight_leaf', 'name': 'Early Blight', 'file': 'early_blight_leaf.jpg', 'crop': 'Tomato/Potato', 'status': 'Disease'},
        {'id': 'powdery_mildew_leaf', 'name': 'Powdery Mildew', 'file': 'powdery_mildew_leaf.jpg', 'crop': 'Squash/Cherry', 'status': 'Disease'},
        {'id': 'rust_leaf', 'name': 'Common Rust', 'file': 'rust_leaf.jpg', 'crop': 'Corn', 'status': 'Disease'}
    ]
    return render_template('index.html', crops=crops, samples=samples, total_classes=len(DISEASE_CLASSES))


@app.route('/predict', methods=['POST'])
def predict():
    try:
        selected_crop = request.form.get('crop', 'all')
        file_path = None
        web_path = None

        # Check if file uploaded via multipart form
        if 'image' in request.files and request.files['image'].filename != '':
            file = request.files['image']
            if not allowed_file(file.filename):
                return jsonify({'success': False, 'error': 'Invalid file format. Please upload JPG, PNG, or WEBP.'}), 400

            ext = file.filename.rsplit('.', 1)[1].lower()
            unique_name = f"{uuid.uuid4().hex[:10]}_{secure_filename(file.filename)}"
            file_path = os.path.join(app.config['UPLOAD_FOLDER'], unique_name)
            file.save(file_path)
            web_path = f"/static/uploads/{unique_name}"

        # Check if base64 camera image was submitted
        elif request.form.get('camera_image'):
            data_url = request.form.get('camera_image')
            header, encoded = data_url.split(',', 1)
            img_data = base64.b64decode(encoded)
            unique_name = f"cam_{uuid.uuid4().hex[:10]}.jpg"
            file_path = os.path.join(app.config['UPLOAD_FOLDER'], unique_name)
            with open(file_path, 'wb') as f:
                f.write(img_data)
            web_path = f"/static/uploads/{unique_name}"

        # Check if pre-packaged sample was chosen
        elif request.form.get('sample_name'):
            sample_name = request.form.get('sample_name')
            sample_path = os.path.join(app.root_path, 'static', 'images', 'samples', f"{sample_name}.jpg")
            if os.path.exists(sample_path):
                file_path = sample_path
                web_path = f"/static/images/samples/{sample_name}.jpg"
            else:
                return jsonify({'success': False, 'error': 'Sample file not found.'}), 404

        else:
            return jsonify({'success': False, 'error': 'No image provided.'}), 400

        # Execute analysis
        result = analyze_leaf_image(file_path, selected_crop=selected_crop)

        if not result.get('success'):
            return jsonify(result), 500

        # Create unique report ID and cache
        report_id = str(uuid.uuid4())[:8]
        result['report_id'] = report_id
        result['image_url'] = web_path
        result['timestamp'] = datetime.now().strftime("%B %d, %Y - %I:%M %p")

        DIAGNOSTIC_HISTORY[report_id] = result

        return jsonify(result)

    except Exception as e:
        return jsonify({'success': False, 'error': f"Internal server error: {str(e)}"}), 500


@app.route('/catalog')
def catalog():
    selected_crop = request.args.get('crop', 'all')
    crops = get_crop_list()

    if selected_crop != 'all':
        diseases = get_diseases_by_crop(selected_crop)
    else:
        diseases = DISEASE_INFO

    return render_template('catalog.html',
                           crops=crops,
                           selected_crop=selected_crop,
                           diseases=diseases,
                           total_count=len(diseases))


@app.route('/disease/<class_id>')
def disease_detail(class_id):
    if class_id not in DISEASE_INFO:
        return redirect(url_for('catalog'))
    info = DISEASE_INFO[class_id]
    return render_template('disease_detail.html', class_id=class_id, info=info)


@app.route('/report/<report_id>')
def view_report(report_id):
    if report_id not in DIAGNOSTIC_HISTORY:
        return redirect(url_for('index'))
    data = DIAGNOSTIC_HISTORY[report_id]
    return render_template('report.html', data=data)


@app.route('/api/diseases')
def api_diseases():
    return jsonify({
        'total': len(DISEASE_INFO),
        'crops': get_crop_list(),
        'diseases': DISEASE_INFO
    })


if __name__ == '__main__':
    print("=" * 60)
    print("  PLANT DISEASE RECOGNITION & CROP HEALTH PLATFORM")
    print("  Server running on http://127.0.0.1:5000")
    print("=" * 60)
    app.run(host='0.0.0.0', port=5000, debug=True)
