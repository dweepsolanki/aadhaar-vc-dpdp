import json
import os
from datetime import datetime

CONSENT_LOG_FILE = "data/consent_logs.json"

def record_consent(user_name, purpose, attributes):
    """
    DPDP-aligned consent capture:
    - Purpose limitation
    - Attribute minimization
    - Audit-ready record
    """

    consent_entry = {
        "user": user_name,
        "purpose": purpose,
        "attributes_shared": attributes,
        "timestamp": datetime.utcnow().isoformat() + "Z"
    }

    # Ensure data folder exists
    os.makedirs("data", exist_ok=True)

    # Load existing logs
    if os.path.exists(CONSENT_LOG_FILE):
        with open(CONSENT_LOG_FILE, "r") as f:
            logs = json.load(f)
    else:
        logs = []

    # Append new consent record
    logs.append(consent_entry)

    # Save back
    with open(CONSENT_LOG_FILE, "w") as f:
        json.dump(logs, f, indent=2)

    return consent_entry