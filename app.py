import streamlit as st
import json
from vc.vc_utils import generate_vc, verify_vc
from vc.qr_utils import generate_qr
from vc.sdjwt_utils import create_sdjwt
from consent.consent_manager import record_consent
from consent.log_viewer import show_consent_dashboard
import os

# ---------- UI Styling ----------
st.markdown("""
    <style>
        .stApp {
            background-color: #FFF9E6;
            color: #1A1A1A;
        }
        h1, h2, h3, h4, h5, h6, p, label {
            color: #1A1A1A !important;
        }
        .stButton>button {
            background-color: #FFE8A3;
            color: #1A1A1A;
            border-radius: 8px;
            border: 1px solid #E6C870;
        }
        div[data-testid="stFileUploader"] button 
        {
            background-color: #FFE8A3 !important;
            color: #1A1A1A !important;
            border: 1px solid #E6C870 !important;
            border-radius: 6px;
        }
    </style>
""", unsafe_allow_html=True)

# ---------- VC Generation ----------
st.title("Aadhaar VC Verification PoC")
st.markdown("**by YellowSense Technologies Pvt Ltd**")

name = st.text_input("Name")
age_band = st.selectbox("Age Band", ["18-30", "31-45", "46-60", "60+"])
gender = st.selectbox("Gender", ["Male", "Female", "Other"])

if st.button("Generate VC & QR"):
    if name:
        vc = generate_vc(name, age_band, gender)
        qr_path = generate_qr(vc)

        # Create SD-JWT style token
        sdjwt_token = create_sdjwt(vc)

        st.success("VC generated successfully")

        st.image(qr_path, caption="Aadhaar VC QR Code")

        st.subheader("Generated SD-JWT VC Token (PoC)")
        st.code(sdjwt_token)
    else:
        st.warning("Please enter name")

st.divider()

# ---------- DPDP Consent Layer ----------
st.subheader("DPDP Consent Before Verification")

purpose = st.text_input(
    "Purpose of Verification (e.g., Bank Onboarding, Event Check-in)",
    key="purpose_input"
)

consent_given = st.checkbox(
    "I consent to share only the required attributes for this purpose, as per DPDP guidelines.",
    key="consent_checkbox"
)

st.divider()

# ---------- VC Verification ----------
st.subheader("Verify Aadhaar VC")

uploaded_file = st.file_uploader(
    "Upload VC JSON",
    type=["json"]
)

if uploaded_file:

    # Enforce DPDP Consent
    if not consent_given or not purpose:
        st.error("❌ Verification blocked: DPDP consent and purpose are required.")
        st.stop()

    # Load VC JSON safely
    vc_data = json.loads(uploaded_file.read().decode("utf-8"))

    # Verify VC Signature
    if verify_vc(vc_data):

        # Record DPDP Consent Log
        record_consent(
            user_name=vc_data["credentialSubject"]["name"],
            purpose=purpose,
            attributes=list(vc_data["credentialSubject"].keys())
        )

        st.success("✅ VC Verified Successfully (DPDP-Compliant)")
        st.json(vc_data["credentialSubject"])

        st.info("📌 Consent logged in data/consent_logs.json")

    else:
        st.error("❌ VC Verification Failed")
    
    # Show DPDP Consent Logs Dashboard
show_consent_dashboard()