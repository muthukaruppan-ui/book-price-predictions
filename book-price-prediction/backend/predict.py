import pickle
import os

# Get correct path
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
model_path = os.path.join(BASE_DIR, "model.pkl")

# Load model
model = pickle.load(open(model_path, "rb"))

def predict_price(pages, popularity):
    result = model.predict([[pages, popularity]])
    return result[0]
