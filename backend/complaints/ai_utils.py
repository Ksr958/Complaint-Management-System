import pickle

# Load vectorizer and model
with open("complaints/ai_text_model.py/text_vectorizer.pkl", "rb") as f:
    text_vectorizer = pickle.load(f)
with open("complaints/ai_text_model.py/text_model.pkl", "rb") as f:
    text_model = pickle.load(f)

def predict_text_category(description):
    if not description:
        return "Unknown", 0.0
    X = text_vectorizer.transform([description])
    predicted = text_model.predict(X)[0]
    confidence = max(text_model.predict_proba(X)[0])
    return predicted, round(confidence, 2)
