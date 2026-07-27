from pandas import DataFrame
import pickle
import pandas as pd

# import the ml model
with open('model/model.pkl', 'rb') as f:
    model = pickle.load(f)

def predict_output(user_input: dict) -> dict:
    input_df = pd.DataFrame([user_input])

    # Predict the category
    output = model.predict(input_df)
    predicted_category = str(output[0])

    # Predict class probabilities
    probabilities = model.predict_proba(input_df)[0]
    classes = model.classes_

    # Create the class_probabilities mapping
    class_probabilities = {str(c): float(p) for c, p in zip(classes, probabilities)}

    # Confidence is the probability of the predicted category
    confidence = float(class_probabilities.get(predicted_category, 0.0))

    return {
        "predicted_category": predicted_category,
        "confidence": confidence,
        "class_probabilities": class_probabilities
    }
    
    