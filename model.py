
import logging
import joblib

from app.config import MODEL_PATH

logger = logging.getLogger(__name__)


class SpamClassifier:

    def __init__(self):
        self.pipeline = None
        self.model_version = None

    def load_model(self):
        if not MODEL_PATH.exists():
            raise FileNotFoundError(
                f"Model artifact not found: {MODEL_PATH}"
            )

        artifact = joblib.load(MODEL_PATH)

        self.pipeline = artifact["pipeline"]
        self.model_version = artifact.get(
            "model_version", "unknown"
        )

        logger.info(
            "Model loaded successfully. Version: %s",
            self.model_version
        )

    def predict(self, text: str):
        if self.pipeline is None:
            raise RuntimeError("Model has not been loaded.")

        prediction = self.pipeline.predict([text])[0]

        probabilities = self.pipeline.predict_proba([text])[0]
        classes = list(self.pipeline.classes_)

        spam_index = classes.index("spam")
        spam_probability = float(probabilities[spam_index])

        confidence = float(max(probabilities))

        return {
            "prediction": prediction,
            "is_spam": prediction == "spam",
            "spam_probability": spam_probability,
            "confidence": confidence
        }


classifier = SpamClassifier()
