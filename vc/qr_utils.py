import qrcode
import json

def generate_qr(vc_data, filename="vc_qr.png"):
    vc_json = json.dumps(vc_data)
    qr = qrcode.make(vc_json)
    qr.save(filename)
    return filename