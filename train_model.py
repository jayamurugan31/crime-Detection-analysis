import joblib
import pandas as pd
from sklearn.preprocessing import LabelEncoder
from sklearn.tree import DecisionTreeClassifier


DATA_PATH = "crime_dataset.csv"
MODEL_BUNDLE_PATH = "model_bundle.pkl"


def main() -> None:
    data = pd.read_csv(DATA_PATH)

    target_col = "Risk_Level"
    # Drop identifier-like columns from training features.
    drop_cols = {"Crime_ID"}

    feature_cols = [c for c in data.columns if c != target_col and c not in drop_cols]

    # Fit encoders per column so prediction can reproduce the same transforms.
    feature_encoders: dict[str, LabelEncoder] = {}
    X = data[feature_cols].copy()
    for col in feature_cols:
        le = LabelEncoder()
        X[col] = le.fit_transform(X[col].astype(str))
        feature_encoders[col] = le

    target_encoder = LabelEncoder()
    y = target_encoder.fit_transform(data[target_col].astype(str))

    model = DecisionTreeClassifier(random_state=42)
    model.fit(X, y)

    bundle = {
        "model": model,
        "feature_cols": feature_cols,
        "feature_encoders": feature_encoders,
        "target_encoder": target_encoder,
    }

    joblib.dump(bundle, MODEL_BUNDLE_PATH)
    print(f"Model bundle trained & saved to {MODEL_BUNDLE_PATH}")


if __name__ == "__main__":
    main()
