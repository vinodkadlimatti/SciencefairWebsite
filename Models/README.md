# Lung Cancer Prediction Web Application

A web-based tool for predicting lung cancer risk using gene expression analysis and machine learning.

## 🎯 Features

- **High Accuracy**: 95.83% accuracy using Gradient Boosting model
- **Easy to Use**: Simple web interface for uploading gene expression data
- **Real-time Predictions**: Get instant diagnosis with confidence scores
- **Sample Data**: Test the application with pre-loaded sample data

## 📊 Model Details

- **Algorithm**: Gradient Boosting Classifier
- **Features**: 100 selected genes from 54,676 total gene expressions
- **Training Data**: GDS3837 lung cancer dataset
- **Performance**: 95.83% accuracy on test data

## 🚀 Installation

### Prerequisites

- Python 3.7 or higher
- pip (Python package installer)

### Install Required Packages

```bash
pip install flask joblib scikit-learn pandas numpy
```

## 💻 Running the Application

1. Navigate to the Models directory:

```bash
cd Models
```

2. Run the Flask application:

```bash
python app.py
```

3. Open your web browser and go to:

```
http://127.0.0.1:5000
```

## 📝 How to Use

### Option 1: Upload Your Own Data

1. Prepare a CSV file with gene expression values (54,676 features)
2. The CSV should have one value per line
3. Click "Click to upload gene expression CSV file"
4. Select your CSV file
5. Click "🔬 Predict Cancer Risk"
6. View the results with confidence scores

### Option 2: Use Sample Data

1. Click "📥 Load Sample Data" button
2. Click "🔬 Predict Cancer Risk"
3. View the results

## 📋 CSV Format

Your CSV file should contain 54,676 gene expression values, formatted as follows:

```
value_1
value_2
value_3
...
value_54676
```

Example:

```
10.5
8.3
15.2
...
```

## 🔍 Understanding Results

The application provides:

- **Diagnosis**: "Cancer" or "Control (Healthy)"
- **Confidence**: Overall confidence percentage of the prediction
- **Probabilities**:
  - Control (Healthy) probability
  - Cancer probability

### Result Interpretation

- **Green Background**: Prediction is "Control (Healthy)"
- **Red Background**: Prediction is "Cancer"
- **Confidence Score**: Higher is better (typically 90%+ indicates high confidence)

## 🧬 About the Data

The model was trained on the GDS3837 dataset which contains:

- 60 cancer samples
- 60 control (healthy) samples
- 54,676 gene expression measurements per sample

## ⚠️ Disclaimer

**This tool is for educational and research purposes only.**

- This application is NOT a substitute for professional medical diagnosis
- Always consult with qualified healthcare providers for medical advice
- The predictions are based on training data and may not generalize to all cases

## 🛠️ Technical Details

### Project Structure

```
Models/
├── app.py                          # Flask web application
├── templates/
│   └── index.html                  # Web interface
├── saved_models/
│   ├── gradient_boosting_model.pkl # Trained model
│   ├── imputer.pkl                 # Data imputer
│   └── feature_selector.pkl        # Feature selector
└── README.md                       # This file
```

### API Endpoints

- `GET /` - Main web interface
- `POST /predict` - Prediction endpoint (accepts CSV file)
- `GET /sample` - Returns sample data for testing

### Preprocessing Pipeline

1. **Imputation**: Handle missing values using mean imputation
2. **Feature Selection**: Select top 100 most informative genes
3. **Prediction**: Apply Gradient Boosting classifier

## 🤝 Contributing

This is an educational project. Feel free to:

- Report issues
- Suggest improvements
- Fork and modify for your own use

## 📄 License

This project is for educational purposes. Please cite the GDS3837 dataset if using this code for research.

## 📧 Contact

For questions or support, please refer to the course materials or contact your instructor.

---

**Built with ❤️ using Flask, scikit-learn, and machine learning**
