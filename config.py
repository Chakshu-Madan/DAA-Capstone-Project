from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"
RESULTS_DIR = BASE_DIR / "results"
SCREENSHOTS_DIR = BASE_DIR / "screenshots"
PARCELS_FILE = DATA_DIR / "parcels.json"
LOCATIONS_FILE = DATA_DIR / "locations.json"

START_LOCATION = "DEPOT"
PRIORITY_RANK = {"High": 1, "Medium": 2, "Low": 3}
