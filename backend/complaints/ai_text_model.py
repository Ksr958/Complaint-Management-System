import pickle
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression

# Training data (dummy example, replace with real dataset later)
texts = [
    "keyboard not working",
    "monitor flickering",
    "software crashes on login",
    "cannot open document",
    "WiFi not connecting",
    "VPN not working"
]
labels = ["Hardware", "Hardware", "Software", "Software", "Network", "Network"]

# Create TF-IDF vectorizer and classifier
vectorizer = TfidfVectorizer()
X = vectorizer.fit_transform(texts)

clf = LogisticRegression()
clf.fit(X, labels)

# Save model and vectorizer
with open("text_vectorizer.pkl", "wb") as f:
    pickle.dump(vectorizer, f)
with open("text_model.pkl", "wb") as f:
    pickle.dump(clf, f)

print("Text model trained and saved.")
