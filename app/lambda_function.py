import json
import os
import joblib
import numpy as np

MODEL_PATH = os.path.join(os.path.dirname(__file__), "..", "model", "model.pkl")
model = joblib.load(MODEL_PATH)


def lambda_handler(event, context):
    try:
        # Handle API Gateway event
        if "body" in event:
            data = json.loads(event["body"])
        else:
            data = event

        features = np.array([
            data["alcohol"],
            data["malic_acid"],
            data["ash"],
            data["alcalinity_of_ash"],
            data["magnesium"],
            data["total_phenols"],
            data["flavanoids"],
            data["nonflavanoid_phenols"],
            data["proanthocyanins"],
            data["color_intensity"],
            data["hue"],
            data["od280_od315"],
            data["proline"]
        ]).reshape(1, -1)

        prediction = model.predict(features)[0]

        return {
            "statusCode": 200,
            "body": json.dumps({
                "prediction": int(prediction)
            })
        }

    except Exception as e:
        return {
            "statusCode": 500,
            "body": json.dumps({
                "error": str(e)
            })
        }