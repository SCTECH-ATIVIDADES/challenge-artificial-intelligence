from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[2]

DATA_RAW = PROJECT_ROOT / "data" / "raw" / "hotel_bookings.csv"
DATA_PROCESSED_DIR = PROJECT_ROOT / "data" / "processed"
DATA_PROCESSED = DATA_PROCESSED_DIR / "hotel_bookings_clean.csv"
DATA_SAMPLED_DIR = PROJECT_ROOT / "data" / "sampled"
DATA_SAMPLED = DATA_SAMPLED_DIR / "hotel_bookings_amostra.csv"
FIGURES_DIR = PROJECT_ROOT / "outputs" / "figures"
MODEL_DIR = PROJECT_ROOT / "outputs" / "model"
METRICS_FILE = MODEL_DIR / "metrics.json"

SEED = 42
TEST_SIZE = 0.2

MODEL_PRESETS = {
    "decision_tree": {
        "max_depth": 10,
        "min_samples_leaf": 5,
        "random_state": SEED,
    },
    "random_forest": {
        "n_estimators": 100,
        "max_depth": 15,
        "min_samples_leaf": 5,
        "random_state": SEED,
        "n_jobs": -1,
    },
}

MONTHS = [
    "January", "February", "March", "April", "May", "June",
    "July", "August", "September", "October", "November", "December",
]