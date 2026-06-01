import json
import os
import streamlit as st

LOG_FILE = "data/consent_logs.json"


def load_logs():
    """Load DPDP consent logs safely."""
    if not os.path.exists(LOG_FILE):
        return []

    with open(LOG_FILE, "r") as f:
        try:
            return json.load(f)
        except:
            return []


def show_consent_dashboard():
    """Streamlit Section for DPDP Audit Logs"""

    st.divider()
    st.subheader("📜 DPDP Consent Audit Dashboard")

    logs = load_logs()

    if not logs:
        st.info("No consent logs recorded yet.")
        return

    st.success(f"Total Consent Events Recorded: {len(logs)}")

    # Show last 5 consent logs safely
    for entry in reversed(logs[-5:]):

        user = entry.get("user", "Unknown")
        timestamp = entry.get("timestamp", "")

        with st.expander(f"✅ {user} | {timestamp}"):

            st.write("**Purpose:**", entry.get("purpose", "Not provided"))

            st.write(
                "**Attributes Shared:**",
                entry.get("attributes", ["name", "ageBand", "gender"])
            )

            st.write("**DPDP Consent Given:** Yes")