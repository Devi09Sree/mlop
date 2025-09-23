from flask import Flask, request, jsonify
import joblib
import numpy as np

app = Flask(__name__)

# load model once at startup
model = joblib.load('iris_model.pkl')
target_names = ['setosa', 'versicolor', 'virginica']

@app.route('/ping', methods=['GET'])
def ping():
    return "pong", 200

@app.route('/predict', methods=['POST'])
def predict():
    # Accept JSON: {"instances": [[...],[...]]}
    data = request.get_json(force=True)
    instances = data.get("instances") or data.get("data") or []
    if not isinstance(instances, list) or len(instances) == 0:
        return jsonify({"error": "Send JSON like {'instances': [[5.1,3.5,1.4,0.2]]}"}), 400
    arr = np.array(instances)
    preds = model.predict(arr).tolist()
    names = [target_names[int(p)] for p in preds]
    return jsonify({"predictions": preds, "names": names})
