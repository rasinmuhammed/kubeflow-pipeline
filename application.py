from flask import Flask, render_template, request
import joblib
import numpy

app = Flask(__name__)

model_path = "artifacts/models/model.pkl"
scalar_path = "artifacts/processed/scaler.pkl"

model = joblib.load(model_path)
scaler = joblib.load(scalar_path)

# --- Mappings for categorical features ---
TREATMENT_MAP = {
    'Chemotherapy': 0,
    'Combination': 1,
    'Radiotherapy': 2,
    'Surgery': 3
}

CANCER_STAGE_MAP = {
    'Localized': 0,
    'Metastatic': 1,
    'Regional': 2
}
# -----------------------------------------
@app.route('/')
def home():
    return render_template("index.html", predictions = None)

@app.route('/predict', methods=['POST'])
def predict():
    try:
        healthcare_cost = float(request.form.get('healthcare_costs'))
        tumor_size = float(request.form.get('tumor_size'))
        treatment_type = request.form.get('treatment_type')
        diabetes = int(request.form.get('diabetes'))
        mortality_rate = float(request.form.get('mortality_rate'))
        insurance_status = int(request.form.get('insurance_status'))
        cancer_stage = request.form.get('cancer_stage')

        treatment_type_encoded = TREATMENT_MAP.get(treatment_type)
        cancer_stage_encoded = CANCER_STAGE_MAP.get(cancer_stage)

        input_data = numpy.array([[healthcare_cost, tumor_size, treatment_type_encoded, diabetes, mortality_rate, insurance_status, cancer_stage_encoded]])
        
        scaled_input = scaler.transform(input_data)

        prediction = model.predict(scaled_input)[0]

        return render_template('index.html', predictions=prediction)
    
    except Exception as e:
        return render_template('index.html', predictions=f"Error: {str(e)}")
    
if __name__ == '__main__':
    app.run(debug=True, host="0.0.0.0", port=5001)
