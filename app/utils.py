from pathlib import Path

# Root folder of project (NEVER changes even in notebook)
BASE_DIR = Path(__file__).resolve().parent

MODEL_DIR = BASE_DIR / "model"
DATA_DIR = BASE_DIR / "data"

MODEL_DIR.mkdir(exist_ok=True)