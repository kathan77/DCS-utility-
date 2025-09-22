# config.py

import json
import os

# ====== Load Database Credentials from JSON ======
CONFIG_JSON_PATH = os.path.join(os.getcwd(), "db_config.json")

if not os.path.exists(CONFIG_JSON_PATH):
    raise FileNotFoundError(f"[CONFIG] Missing db_config.json at {CONFIG_JSON_PATH}")

with open(CONFIG_JSON_PATH, "r") as f:
    DB_CREDENTIALS = json.load(f)

# ====== Connection String Builder ======
def get_connection_string():
    return (
        f"DRIVER={{{DB_CREDENTIALS['DB_DRIVER']}}};"
        f"SERVER={DB_CREDENTIALS['DB_SERVER']};"
        f"DATABASE={DB_CREDENTIALS['DB_DATABASE']};"
        f"UID={DB_CREDENTIALS['DB_USERNAME']};"
        f"PWD={DB_CREDENTIALS['DB_PASSWORD']}"
    )

# ====== Misc Settings ======
POLL_INTERVAL_SECONDS = 2
LOGGING_ENABLED = True
