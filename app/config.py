
import os
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

MODEL_PATH = Path(
    os.getenv(
        "MODEL_PATH",
        str(BASE_DIR / "models" / "spam_pipeline.joblib")
    )
)

APP_NAME = "Spam Classification API"
APP_VERSION = "1.0.0"
