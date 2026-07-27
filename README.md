# 🏥 Insurance Premium Category Predictor

An end-to-end Machine Learning web application that predicts a user's **insurance premium category** (e.g., risk/cost level) based on their personal demographics, health markers, and occupation details. 

This project demonstrates a standard modern AI/ML deployment architecture featuring a decoupled **FastAPI** backend API and an interactive **Streamlit** frontend interface.

---

## 🚀 Architecture & Tech Stack

The application is structured into two main components:
1. **Backend Service (FastAPI)**: Serves prediction requests, validates input/output using Pydantic schemas, and executes the ML inference.
2. **Frontend Interface (Streamlit)**: Collects user details, calculates key metrics (such as BMI), sends REST API requests to the backend, and displays the prediction along with class confidence.

### Technology Stack:
- **Programming Language**: Python 3.x
- **Backend Framework**: [FastAPI](https://fastapi.tiangolo.com/) (Asynchronous, High Performance)
- **Frontend Framework**: [Streamlit](https://streamlit.io/) (Data Applications UI)
- **Machine Learning & Data**: Scikit-Learn, Pandas, Pickle
- **Data Validation**: [Pydantic](https://docs.pydantic.dev/)

---

## 📁 Repository Structure

```text
├── app.py                      # FastAPI application & entry point
├── frontend.py                 # Streamlit UI dashboard
├── requirement.txt             # Python dependencies
├── .gitignore                  # Git exclusions (venv, __pycache__, etc.)
├── schema/                     # Pydantic data schemas
│   ├── user_input.py           # Request body schema validation
│   └── prediction_response.py  # Response body schema validation
├── model/                      # ML Model and Inference
│   ├── model.pkl               # Pre-trained Scikit-Learn Classification model
│   └── predict.py              # Inference logic and confidence calculation
└── config/
    └── city_tier.py            # Utility configs (e.g., City tier mapping)
```

---

## 🛠️ Setup and Installation

### 1. Prerequisites
Ensure you have Python installed. It is highly recommended to run this project in a virtual environment.

### 2. Clone the repository
```bash
git clone https://github.com/Vishvadip11/insurance_premium-pridiction-.git
cd insurance_premium-pridiction-
```

### 3. Set up a Virtual Environment & Install Dependencies
```bash
# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate

# Install required packages
pip install -r requirement.txt
```

---

## ⚡ How to Run the Project

To experience the full application, both the FastAPI server and the Streamlit frontend must be running simultaneously.

### Step 1: Start the Backend API (FastAPI)
Run the following command to start the FastAPI server locally:
```bash
uvicorn app:app --reload
```
Once started, the API will be available at `http://10.65.87.170:8501` (or local port `8000`), and you can explore the interactive API docs at `http://10.65.87.170:8501/docs`.

### Step 2: Start the Frontend UI (Streamlit)
Open a new terminal session, activate your virtual environment, and run:
```bash
streamlit run frontend.py
```
This will launch the web client in your default web browser at `http://localhost:8501`.

---

## 🧠 ML Inference & API Schemas

### API Endpoints
- `GET /health`: Health status check of the API.
- `POST /predict`: Predicts the insurance premium category.

### Request Body Schema (`UserInput`)
The endpoint expects a JSON payload containing:
- `age`: integer (years)
- `weight`: float (kg)
- `height`: float (meters)
- `income_lpa`: float (Lakhs per Annum)
- `smoker`: boolean (True/False)
- `city`: string (e.g., "Mumbai")
- `occupation`: string (e.g., "private_job", "student", "freelancer")

### Response Body Schema (`PredictionResponse`)
The server returns a structured prediction containing:
- `predicted_category`: The predicted category of the insurance premium risk.
- `confidence`: Prediction probability score.
- `class_probabilities`: Dictionary showing confidence probabilities across all premium classes.
