# Intelligent-Grievance-System-for-Smart-Governance-
# Intelligent Grievance System — Clean Setup

## 1) Setup (Windows, VS Code Terminal)
```cmd
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

## 2) Preprocess + Train (run the notebook)
Open `preprocess_grievances.ipynb` in VS Code and run all cells.
This will generate:
- `model/model.pkl`
- `model/vectorizer.pkl`
- `model/label_encoder.pkl`

## scikit-learn compatibility
The pre-built model artifacts in `model/` were created with scikit-learn 1.7.1.
If you run the Flask app with a different scikit-learn version you may see
InconsistentVersionWarning on startup when the pickled estimators are loaded.
To reproduce the same environment, install the pinned version from
`requirements.txt` (recommended):

```cmd
pip install -r requirements.txt
```

Alternatively, retrain and re-save the models using the sklearn version in
your environment by running the notebook `preprocess_grievances.ipynb`.

## 3) Run the Flask app
```cmd
set FLASK_APP=app.py
flask run --debug
```

Open http://127.0.0.1:5000
