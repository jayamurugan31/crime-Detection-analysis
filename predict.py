from __future__ import annotations

import joblib
import pandas as pd


MODEL_BUNDLE_PATH = "model_bundle.pkl"


def load_artifacts() -> dict:
    return joblib.load(MODEL_BUNDLE_PATH)


def predict_risk(features: dict[str, str]) -> str:
    """Predict risk label from raw (string) feature values.

    `features` must include keys for every feature in the training bundle.
    """
    bundle = load_artifacts()
    model = bundle["model"]
    feature_cols: list[str] = bundle["feature_cols"]
    feature_encoders = bundle["feature_encoders"]
    target_encoder = bundle["target_encoder"]

    missing = [c for c in feature_cols if c not in features]
    if missing:
        raise ValueError(f"Missing features: {missing}")

    row = {}
    for col in feature_cols:
        value = str(features[col])
        le = feature_encoders[col]
        if value not in le.classes_:
            allowed = ", ".join(map(str, le.classes_))
            raise ValueError(f"Invalid value for {col}: {value}. Allowed: {allowed}")
        row[col] = int(le.transform([value])[0])

    X = pd.DataFrame([row], columns=feature_cols)
    pred = int(model.predict(X)[0])
    return str(target_encoder.inverse_transform([pred])[0])
