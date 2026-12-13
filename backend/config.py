import os

DEFAULT_INCIDENT_ID = "00000000-0000-0000-0000-000000000001"
DEFAULT_INCIDENT_NAME = "Default Incident"
DB_PATH = "data/triage.db"

os.makedirs(os.path.dirname(DB_PATH), exist_ok=True)
