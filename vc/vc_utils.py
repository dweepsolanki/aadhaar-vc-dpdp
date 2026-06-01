import json
import hashlib
from datetime import datetime

def generate_vc(user_name, age_band, gender):
    vc = {
        "type": ["VerifiableCredential", "AadhaarVC"],
        "issuer": "UIDAI (Mock)",
        "issuanceDate": datetime.utcnow().isoformat() + "Z",
        "credentialSubject": {
            "name": user_name,
            "ageBand": age_band,
            "gender": gender
        }
    }

    vc_str = json.dumps(vc, sort_keys=True)
    signature = hashlib.sha256(vc_str.encode()).hexdigest()

    vc["proof"] = {
        "type": "SHA256Hash",
        "signature": signature
    }

    return vc

def verify_vc(vc):
    proof = vc.get("proof", {})
    signature = proof.get("signature")

    vc_copy = vc.copy()
    vc_copy.pop("proof", None)

    vc_str = json.dumps(vc_copy, sort_keys=True)
    expected_signature = hashlib.sha256(vc_str.encode()).hexdigest()

    return signature == expected_signature