# 🧬 Lung Cancer Prediction Web Application

A simple and user-friendly web application that uses Machine Learning to predict lung cancer from gene expression data.

## 📊 About

- **Model**: Gradient Boosting Classifier
- **Accuracy**: 87.50% on test data
- **Features**: Uses only 3 key gene expression values:
  - Gene_11972 (87.93% importance)
  - Gene_27366 (7.99% importance)
  - Gene_40245 (4.08% importance)

## 🚀 Quick Start

### 1. Start the Web Application

```bash
# Navigate to the Models directory
cd Models

# Run the application
../. venv/bin/python app.py
```

### 2. Open in Browser

Visit: **http://127.0.0.1:8000**

## 📝 How to Use

### Option 1: Manual Input (Recommended for testing)
1. Open the web application in your browser
2. Enter values for each of the 3 gene expressions in the form
3. Or click "Load Cancer Sample" or "Load Control Sample" to auto-fill test values
4. Click "Predict Cancer Risk"

### Option 2: Upload CSV File
1. Prepare a CSV file with 3 gene expression values
2. Click "Upload CSV file" and select your file
3. Click "Predict Cancer Risk"

## 📋 Sample Values

**Cancer Sample:**
- Gene_11972: 8.5
- Gene_27366: 7.2
- Gene_40245: 9.1

**Control (Healthy) Sample:**
- Gene_11972: 5.3
- Gene_27366: 4.8
- Gene_40245: 5.1

## 📂 CSV File Format

Your CSV file should contain exactly 3 values, either:
- In one row: `8.5,7.2,9.1`
- In one column:
  ```
  8.5
  7.2
  9.1
  ```
- With headers:
  ```
  Gene_11972,Gene_27366,Gene_40245
  8.5,7.2,9.1
  ```

## 📁 Test Files

Sample CSV files are provided in `test_samples/`:
- `sample_cancer_3gene.csv` - Example of cancer prediction
- `sample_control_3gene.csv` - Example of healthy (control) prediction
- `template_3gene.csv` - Template with zero values

## 🔧 Technical Details

### Model Information
- **Algorithm**: Gradient Boosting Classifier
- **Training Data**: GDS3837 lung cancer gene expression dataset
  - 60 cancer samples
  - 60 control (healthy) samples
- **Feature Selection**: Top 3 genes based on feature importance from 54,676 total genes
- **Training/Test Split**: 80/20
- **Cross-validation**: 5-fold stratified

### Files Included
```
Models/
├── app.py                          # Flask web application
├── templates/
│   └── index.html                  # Web interface
├── test_samples/
│   ├── sample_cancer_3gene.csv     # Cancer test sample
│   ├── sample_control_3gene.csv    # Control test sample
│   └── template_3gene.csv          # Empty template
└── README.md                       # This file

saved_models/
├── gradient_boosting_3features.pkl # Trained model (3 features)
└── gene_info_3features.json        # Gene information and indices
```

## 🎯 Prediction Output

The application provides:
- **Diagnosis**: "Cancer" or "Control (Healthy)"
- **Confidence Score**: Percentage confidence in the prediction
- **Probabilities**: Breakdown of probabilities for both classes

## ⚠️ Important Notes

- This is a **demonstration tool** trained on research data
- **NOT for clinical use** - predictions are for educational purposes only
- The model uses only 3 genes for simplicity and fast predictions
- Accuracy is 87.50%, which is good but not perfect

## 🛠️ Troubleshooting

### Port Already in Use
If port 8000 is already in use:
```bash
# Kill the process on port 8000
lsof -ti:8000 | xargs kill -9

# Then restart the application
../. venv/bin/python app.py
```

### Model Loading Error
Make sure you're in the `Models` directory when running the app, or the model files are in the correct location (`../saved_models/`).

### Python Version Issues
This application requires Python 3.10+. Make sure you're using the virtual environment:
```bash
../. venv/bin/python --version
```

## 📚 More Information

For the complete model development process, see `Final_Model.ipynb` in the Models directory.

---

Made with ❤️ using Flask, scikit-learn, and Python
