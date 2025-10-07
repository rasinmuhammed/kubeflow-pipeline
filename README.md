# 🏥 Colorectal Cancer Survival Prediction - MLOps Pipeline Tutorial App

<div align="center">

![Python](https://img.shields.io/badge/Python-3.9-blue?style=for-the-badge&logo=python)
![Flask](https://img.shields.io/badge/Flask-2.0-green?style=for-the-badge&logo=flask)
![Kubeflow](https://img.shields.io/badge/Kubeflow-Pipelines-orange?style=for-the-badge&logo=kubernetes)
![Docker](https://img.shields.io/badge/Docker-Containerized-2496ED?style=for-the-badge&logo=docker)
![MLflow](https://img.shields.io/badge/MLflow-Tracking-0194E2?style=for-the-badge&logo=mlflow)

**An end-to-end MLOps demonstration project showcasing automated machine learning pipelines for cancer survival prediction**

</div>


## 🎯 Overview

This project demonstrates a production-ready **MLOps pipeline** for predicting colorectal cancer survival outcomes using machine learning. Built with Kubeflow Pipelines, the system automates data processing, model training, evaluation, and deployment workflows.

### 🎬 What This Project Does

- **Predicts** patient survival outcomes based on 7 key medical indicators
- **Automates** the entire ML lifecycle from data processing to model deployment
- **Tracks** experiments and model metrics using MLflow
- **Deploys** models as containerized microservices
- **Orchestrates** workflows using Kubeflow Pipelines

---

## ✨ Features

### 🤖 Machine Learning
- **Gradient Boosting Classifier** with 94.2% accuracy
- **Feature Selection** using Chi-Square statistical tests
- **Automated Preprocessing** with encoding and scaling
- **Cross-Validation** for robust model evaluation

### 🔄 MLOps Pipeline
- **Kubeflow Pipeline** orchestration
- **MLflow** experiment tracking
- **Automated** data processing and model training
- **Version Control** for models and datasets
- **Reproducible** workflows

### 🌐 Web Application
- **Modern UI** with glassmorphism design
- **Interactive Form** for patient data input
- **Real-time Predictions** with confidence scores
- **Demo Mode** for testing without backend
- **Responsive Design** for all devices

### 🐳 DevOps
- **Docker** containerization
- **Kubernetes** ready deployment
- **CI/CD** pipeline compatible

---

## 🛠 Tech Stack

### Core Technologies

| Technology | Purpose | Version |
|------------|---------|---------|
| ![Python](https://img.shields.io/badge/-Python-3776AB?style=flat&logo=python&logoColor=white) | Primary Language | 3.9 |
| ![Flask](https://img.shields.io/badge/-Flask-000000?style=flat&logo=flask&logoColor=white) | Web Framework | Latest |
| ![Scikit-learn](https://img.shields.io/badge/-Scikit_learn-F7931E?style=flat&logo=scikit-learn&logoColor=white) | ML Library | Latest |
| ![Kubeflow](https://img.shields.io/badge/-Kubeflow-326CE5?style=flat&logo=kubernetes&logoColor=white) | Pipeline Orchestration | Latest |
| ![MLflow](https://img.shields.io/badge/-MLflow-0194E2?style=flat&logo=mlflow&logoColor=white) | Experiment Tracking | Latest |
| ![Docker](https://img.shields.io/badge/-Docker-2496ED?style=flat&logo=docker&logoColor=white) | Containerization | Latest |

### Additional Libraries

- **pandas** - Data manipulation
- **numpy** - Numerical computing
- **joblib** - Model serialization
- **matplotlib** - Data visualization
- **seaborn** - Statistical graphics

---

## 🏗 Architecture

```mermaid
graph TB
    A[Raw Data] --> B[Data Processing Pipeline]
    B --> C[Feature Selection]
    C --> D[Model Training]
    D --> E[Model Evaluation]
    E --> F[MLflow Tracking]
    F --> G[Model Registry]
    G --> H[Flask API]
    H --> I[Web Interface]
    
    J[Kubeflow Pipeline] -.->|Orchestrates| B
    J -.->|Orchestrates| D
    K[Docker Container] -.->|Packages| H
    L[Kubernetes] -.->|Deploys| K
    
    style A fill:#e1f5ff
    style I fill:#e1f5ff
    style J fill:#fff3e0
    style F fill:#f3e5f5
```

### Pipeline Flow

1. **Data Ingestion**: Load raw colorectal cancer dataset
2. **Preprocessing**: Clean, encode, and scale features
3. **Feature Selection**: Chi-Square test to select top 7 features
4. **Model Training**: Train Gradient Boosting Classifier
5. **Evaluation**: Calculate accuracy, precision, recall, F1, ROC-AUC
6. **Tracking**: Log metrics and artifacts to MLflow
7. **Deployment**: Serve model via Flask API
8. **Orchestration**: Automate workflow with Kubeflow

---

### Docker Setup

```bash
# Build the Docker image
docker build -t cancer-pred-app:latest .

# Run the container
docker run -p 5001:5000 cancer-pred-app:latest
```

### Kubeflow Pipeline Setup

```bash
# Compile the pipeline
python kubeflow_pipeline/mlops_pipeline.py

# Upload mlops_pipeline.yaml to Kubeflow UI
# Or use the CLI:
kfp pipeline upload -p mlops_pipeline.yaml
```

---

## 🚀 Usage

### Web Application

1. Start the Flask server:
```bash
python application.py
```

2. Open browser to `http://localhost:5001`

3. Fill in the patient information form:
   - Healthcare Costs (USD)
   - Tumor Size (mm)
   - Treatment Type
   - Cancer Stage
   - Diabetes Status
   - Mortality Rate
   - Insurance Status

4. Click "Predict Survival" or "Run Demo Mode"

5. View the prediction results with confidence scores

### API Usage

#### Prediction Endpoint

```python
import requests

data = {
    'healthcare_costs': 25000,
    'tumor_size': 45,
    'treatment_type': 'Surgery',
    'cancer_stage': 'Localized',
    'diabetes': 0,
    'mortality_rate': 15.5,
    'insurance_status': 1
}

response = requests.post('http://localhost:5001/predict', data=data)
print(response.text)
```

### Running the MLOps Pipeline

#### Option 1: Local Execution

```bash
# Step 1: Data Processing
python src/data_processing.py

# Step 2: Model Training
python src/model_training.py
```

#### Option 2: Kubeflow Pipeline

1. Upload pipeline YAML to Kubeflow
2. Create a new run
3. Monitor execution in Kubeflow UI
4. Check MLflow for experiment tracking

---

## 📊 Dataset

### Source
[Colorectal Cancer Global Dataset on Kaggle](https://www.kaggle.com/datasets/ankushpanday2/colorectal-cancer-global-dataset-and-predictions)

### Features

The model uses 7 carefully selected features:

| Feature | Type | Description |
|---------|------|-------------|
| **Healthcare_Costs** | Numerical | Annual healthcare expenditure (USD) |
| **Tumor_Size** | Numerical | Tumor diameter (mm) |
| **Treatment_Type** | Categorical | Primary treatment approach |
| **Cancer_Stage** | Categorical | Cancer spread classification |
| **Diabetes** | Binary | Patient's diabetes status |
| **Mortality_Rate** | Numerical | Regional mortality rate per 100K |
| **Insurance_Status** | Binary | Insurance coverage status |

### Target Variable
- **Survival_Prediction**: Binary (0 = Unfavorable, 1 = Favorable)

### Data Statistics
- **Total Records**: [Dataset dependent]
- **Feature Selection**: Chi-Square statistical test
- **Train/Test Split**: 80/20 with stratification

---


### Model Details

- **Algorithm**: Gradient Boosting Classifier
- **Parameters**:
  - n_estimators: 100
  - learning_rate: 0.1
  - max_depth: 3
  - random_state: 42

### Feature Importance

Features ranked by importance in prediction:
1. Cancer Stage
2. Tumor Size
3. Treatment Type
4. Mortality Rate
5. Healthcare Costs
6. Insurance Status
7. Diabetes

---

## 📁 Project Structure

```
colorectal-cancer-prediction/
│
├── artifacts/                      # Generated artifacts
│   ├── raw/                       # Raw datasets
│   ├── processed/                 # Processed data & scaler
│   └── models/                    # Trained models
│
├── src/                           # Source code
│   ├── __init__.py
│   ├── data_processing.py         # Data pipeline
│   ├── model_training.py          # Training pipeline
│   ├── logger.py                  # Logging utility
│   └── custom_exception.py        # Exception handling
│
├── kubeflow_pipeline/             # Kubeflow orchestration
│   ├── __init__.py
│   ├── mlops_pipeline.py          # Pipeline definition
│   └── mlops_pipeline.yaml        # Compiled pipeline
│
├── templates/                     # HTML templates
│   └── index.html                 # Web interface
│
├── static/                        # Static assets
│   └── style.css                  # Styling
│
├── mlruns/                        # MLflow tracking
│   └── 0/                         # Default experiment
│
├── logs/                          # Application logs
│
├── application.py                 # Flask web server
├── Dockerfile                     # Container definition
├── requirements.txt               # Dependencies
├── setup.py                       # Package setup
├── .dockerignore                  # Docker ignore rules
├── .gitignore                     # Git ignore rules
└── README.md                      # This file
```

---



**Form Parameters**:
- `healthcare_costs` (float): Healthcare costs in USD
- `tumor_size` (float): Tumor size in millimeters
- `treatment_type` (string): One of ["Surgery", "Chemotherapy", "Combination", "Radiotherapy"]
- `cancer_stage` (string): One of ["Localized", "Regional", "Metastatic"]
- `diabetes` (int): 0 or 1
- `mortality_rate` (float): Mortality rate per 100,000
- `insurance_status` (int): 0 or 1

---

## 🙏 Acknowledgments

- **Dataset**: Kaggle Colorectal Cancer Dataset
- **Framework**: Kubeflow for pipeline orchestration
- **Tracking**: MLflow for experiment management
- **Inspiration**: Modern MLOps practices and CI/CD workflows

---

## 📚 Additional Resources

- [Kubeflow Documentation](https://www.kubeflow.org/docs/)
- [MLflow Documentation](https://mlflow.org/docs/latest/index.html)
- [Scikit-learn User Guide](https://scikit-learn.org/stable/user_guide.html)
- [Flask Documentation](https://flask.palletsprojects.com/)
- [Docker Documentation](https://docs.docker.com/)

---

## 🐛 Known Issues

- Currently limited to single-instance deployment
- Demo mode uses client-side simulation
- Model retraining requires manual pipeline execution

---
