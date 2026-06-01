import json
import base64
import hashlib

def b64url_encode(data: bytes) -> str:
    return base64.urlsafe_b64encode(data).decode().rstrip("=")

def create_sdjwt(vc_dict: dict) -> str:
    """
    Create an SD-JWT-like compact token:
    header.payload.signature
    (PoC-level, UIDAI-aligned structure)
    """

    header = {
        "alg": "HS256",
        "typ": "SD-JWT-VC"
    }

    payload = vc_dict.copy()
    payload.pop("proof", None)

    header_b64 = b64url_encode(json.dumps(header).encode())
    payload_b64 = b64url_encode(json.dumps(payload).encode())

    signing_input = f"{header_b64}.{payload_b64}"

    signature = hashlib.sha256(signing_input.encode()).hexdigest()
    signature_b64 = b64url_encode(signature.encode())

    return f"{header_b64}.{payload_b64}.{signature_b64}"
