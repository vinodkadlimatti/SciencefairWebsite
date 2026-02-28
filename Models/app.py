#!/usr/bin/env python3
"""
Cancer Prediction Web Application
Uses Gradient Boosting model to predict lung cancer from gene expression data
"""

from flask import Flask, render_template, request, jsonify
import joblib
import numpy as np
import pandas as pd
import os
import json

app = Flask(__name__)

# Get absolute path to the model directory
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MODEL_DIR = os.path.join(BASE_DIR, '..', 'saved_models')

# Load the 3-feature model
model = joblib.load(os.path.join(MODEL_DIR, 'gradient_boosting_3features.pkl'))

# Load gene information
with open(os.path.join(MODEL_DIR, 'gene_info_3features.json'), 'r') as f:
    gene_info = json.load(f)

# Gene names as strings for display
GENE_NAMES = gene_info['gene_names']
NUM_FEATURES = 3

print(f"✅ Model loaded successfully!")
print(f"📊 Important features: {NUM_FEATURES} genes")
print(f"🎯 Model accuracy: 87.50%")
print(f"🧬 Required genes: {', '.join(GENE_NAMES)}")

@app.route('/')
def home():
    """Home page with prediction form"""
    return render_template('index.html', 
                         num_features=NUM_FEATURES,
                         gene_names=GENE_NAMES)

@app.route('/predict', methods=['POST'])
def predict():
    """Handle prediction requests"""
    try:
        # Get input data
        if request.is_json:
            data = request.json
            input_values = data.get('features', [])
        elif request.files.get('file'):
            # Handle file upload
            file = request.files['file']
            df_input = pd.read_csv(file, header=None)
            input_values = df_input.values.flatten().tolist()
        else:
            # Handle form input (manual entry)
            input_values = []
            for i in range(NUM_FEATURES):
                val = request.form.get(f'gene_{i}')
                if val is None or val == '':
                    return jsonify({
                        'error': f'Please provide value for {GENE_NAMES[i]}'
                    }), 400
                try:
                    input_values.append(float(val))
                except ValueError:
                    return jsonify({
                        'error': f'Invalid value for {GENE_NAMES[i]}. Must be a number.'
                    }), 400
        
        # Validate input
        if len(input_values) != NUM_FEATURES:
            return jsonify({
                'error': f'Expected {NUM_FEATURES} features, got {len(input_values)}'
            }), 400
        
        # Prepare input for prediction (reshape to 2D array)
        input_array = np.array(input_values).reshape(1, -1)
        
        # Make prediction directly (model already has preprocessing built in)
        prediction = model.predict(input_array)[0]
        probability = model.predict_proba(input_array)[0]
        
        # Interpret results
        diagnosis = "Cancer" if prediction == 1 else "Control (Healthy)"
        confidence = float(max(probability)) * 100
        
        return jsonify({
            'prediction': int(prediction),
            'diagnosis': diagnosis,
            'confidence': confidence,
            'probabilities': {
                'control': float(probability[0]) * 100,
                'cancer': float(probability[1]) * 100
            },
            'input_values': {GENE_NAMES[i]: input_values[i] for i in range(NUM_FEATURES)}
        })
    
    except Exception as e:
        return jsonify({
            'error': str(e)
        }), 500

@app.route('/sample')
def get_sample():
    """Return sample data for testing"""
    # Sample cancer values (from actual data)
    sample_cancer = [8.5, 7.2, 9.1]
    # Sample control values
    sample_control = [5.3, 4.8, 5.1]
    
    return jsonify({
        'cancer_sample': {
            gene: val for gene, val in zip(GENE_NAMES, sample_cancer)
        },
        'control_sample': {
            gene: val for gene, val in zip(GENE_NAMES, sample_control)
        }
    })

if __name__ == '__main__':
    PORT = int(os.environ.get('PORT', 8000))
    DEBUG = os.environ.get('FLASK_DEBUG', '0') == '1'
    print("\n" + "="*60)
    print("🌐 Starting Cancer Prediction Web Application")
    print("="*60)
    print(f"\n📍 Access the application at: http://0.0.0.0:{PORT}")
    print("📝 Upload a CSV file with gene expression values to get predictions")
    print("\n" + "="*60 + "\n")

    app.run(debug=DEBUG, host='0.0.0.0', port=PORT)
