# Aadhaar VC DPDP Compliance PoC

> A privacy-first Aadhaar Verifiable Credential system implementing W3C VC, SD-JWT selective disclosure, QR-based credential sharing, and DPDP Act 2023 compliant consent verification.

<p align="center">
  <img src="assets/UIDAI MOU MEET.jpg" width="900"/>
</p>

<p align="center">
  <b>Official UIDAI Bengaluru Headquarters Visit & MOU Interaction</b><br>
  Research and presentation discussions around privacy-preserving digital identity systems and regulatory-aligned Aadhaar credential architectures.
</p>

---

## Overview

This project is a Proof-of-Concept (PoC) for a next-generation Aadhaar-based digital identity verification system designed around:

- Privacy-by-design principles
- DPDP Act 2023 compliance
- W3C Verifiable Credentials (VC)
- SD-JWT selective disclosure
- Consent-gated verification
- Tamper-proof credential validation

The system demonstrates how Aadhaar-linked digital credentials can be issued, verified, and audited while minimizing exposure of personal data and enforcing explicit user consent.

Unlike traditional identity verification systems, this architecture focuses on:

- Data minimization
- Purpose limitation
- Selective disclosure
- Consent auditability
- Privacy-preserving identity verification

This PoC simulates a future-ready digital identity infrastructure aligned with emerging UIDAI, W3C VC, and IETF SD-JWT standards.

---

# Key Features

- W3C-aligned Verifiable Credential (VC) generation
- SHA-256 tamper-proof credential proof validation
- SD-JWT (Selective Disclosure JWT) token creation
- QR-based credential sharing and verification
- DPDP Act 2023 compliant consent verification flow
- Purpose-limited identity verification
- Attribute minimization architecture
- Consent audit trail logging
- Privacy-preserving Aadhaar identity simulation
- Streamlit-based interactive demonstration UI
- Audit-ready verification workflow
- Zero raw Aadhaar number exposure
- Future-ready architecture for DID & VC ecosystems

---

# Privacy & Security Highlights

This project follows a privacy-by-design approach inspired by modern digital identity standards and India's DPDP Act 2023 principles.

## Security Measures Implemented

### SHA-256 Credential Integrity Verification
Every generated credential includes a SHA-256 proof hash to detect tampering or unauthorized modifications.

### Consent-Gated Verification
Verification cannot proceed unless:
- explicit consent is provided
- verification purpose is declared

### Data Minimization
The system intentionally avoids storing:
- Aadhaar number
- address
- DOB
- biometric data

Only privacy-safe attributes such as:
- name
- age band
- gender

are processed for verification.

### Purpose Limitation
Every verification request requires a stated purpose which gets logged into the audit trail.

### Audit Logging
Each verification event stores:
- user identity
- purpose
- attributes shared
- UTC timestamp

This creates an immutable-style audit history aligned with DPDP compliance workflows.

---

# Tech Stack

| Category | Technologies |
|---|---|
| Frontend | Streamlit |
| Backend | Python 3 |
| Credential Model | W3C Verifiable Credentials |
| Tokenization | SD-JWT |
| Cryptography | SHA-256 |
| QR Engine | qrcode |
| Data Storage | JSON-based audit logs |
| UI Styling | Custom CSS |
| Privacy Framework | DPDP Act 2023 Principles |
| Architecture Style | Modular Python Package Structure |

---

# System Architecture

text [ Citizen / User ]         │         ▼ [ Streamlit Application ]         │         ├── VC Generation Engine         │       ├── W3C VC Creation         │       ├── SHA-256 Proof Generation         │       └── QR Code Generation         │         ├── SD-JWT Layer         │       └── Selective Disclosure Token Creation         │         ├── DPDP Consent Engine         │       ├── Consent Validation         │       ├── Purpose Verification         │       └── Audit Logging         │         └── Verification Engine                 ├── Credential Upload                 ├── Signature Validation                 └── Consent Audit Dashboard 

---

# Project Structure

text aadhaar-vc-poc/ ├── app.py ├── vc/ │   ├── vc_utils.py │   ├── sdjwt_utils.py │   └── qr_utils.py ├── consent/ │   ├── consent_manager.py │   └── log_viewer.py ├── data/ ├── compliance/ ├── assets/ ├── README.md └── .gitignore 

---

# How It Works

## 1. Credential Generation
The system generates a W3C-aligned Verifiable Credential containing privacy-safe identity attributes.

## 2. Proof Hashing
A SHA-256 proof hash is attached to the credential to detect tampering.

## 3. SD-JWT Tokenization
The credential is converted into a compact SD-JWT token for selective disclosure workflows.

## 4. QR Credential Sharing
A QR code containing the VC payload is generated for verifier-side scanning.

## 5. Consent Validation
Before verification:
- the user must provide explicit consent
- the verification purpose must be declared

## 6. Verification & Audit Logging
Credential proof validation occurs and the event is logged into the DPDP audit trail.

---

# DPDP Act 2023 Alignment

| DPDP Principle | Implementation |
|---|---|
| Consent | Mandatory consent gate before verification |
| Purpose Limitation | Purpose field required for every verification |
| Data Minimization | No Aadhaar number or DOB stored |
| Transparency | Audit logs maintained |
| Accountability | Verification trail recorded |
| Privacy by Design | Minimal attribute exposure |
| User Awareness | Consent-driven verification workflow |

---

# Installation & Setup

## Clone Repository

bash id="8p7v9r" git clone https://github.com/YOUR_USERNAME/aadhaar-vc-poc.git cd aadhaar-vc-poc 

## Create Virtual Environment

bash id="nqf22d" python3 -m venv venv source venv/bin/activate 

## Install Dependencies

bash id="y4kg91" pip install streamlit qrcode pillow 

## Run Application

bash id="gtqzfh" streamlit run app.py 

Application runs at:

text id="3crlnu" http://localhost:8501 

---

# Future Enhancements

- Ed25519 / ECDSA-based production-grade VC signing
- DID (Decentralized Identifier) support
- Full selective disclosure claim release
- FastAPI REST API integration
- MongoDB / PostgreSQL audit storage
- VC revocation registry support
- GitHub Actions CI/CD pipeline
- Docker containerization
- Aadhaar Face RD integration
- DSAR (Data Subject Access Request) workflows
- Multi-verifier ecosystem support

---

# Potential Real-World Applications

- Aadhaar-based KYC systems
- Banking & fintech onboarding
- Privacy-preserving healthcare identity verification
- Government digital identity infrastructure
- Event & access verification systems
- Consent-driven citizen data sharing
- RegTech compliance platforms
- Digital trust ecosystems

---

# Repository Topics

text id="0k7t6j" verifiable-credentials aadhaar dpdp sd-jwt w3c-vc privacy-engineering digital-identity consent-management streamlit python govtech regtech identity-verification selective-disclosure 

---

# Disclaimer

This repository is a Proof-of-Concept created for research, innovation, and educational purposes.

This project is:
- NOT affiliated with UIDAI
- NOT an official Aadhaar implementation
- NOT intended for production identity verification

No real Aadhaar data is stored, processed, or transmitted within this project.

---

# Author

Dweep Solanki  
Cybersecurity Professional • Privacy Engineering • Digital Identity • RegTech • Secure Systems

---

# License

This project is licensed under the MIT License.