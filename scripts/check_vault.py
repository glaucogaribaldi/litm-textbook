import json, base64, hashlib
from pathlib import Path
from cryptography.fernet import Fernet

ENC_VAULT_PATH = Path("C:/Users/zava/Documents/AIBOX_VAULT_KEYS_ENCRYPTED.enc")
VAULT_PASSPHRASE = "AIBOX_SOVEREIGN_KEY_ZAVATTONI_GIACOMO_2026"

key = base64.urlsafe_b64encode(hashlib.sha256(VAULT_PASSPHRASE.encode()).digest())
raw = Fernet(key).decrypt(ENC_VAULT_PATH.read_bytes())
data = json.loads(raw.decode("utf-8"))
print("VAULT_SECTIONS:", list(data.keys()))
for k in data:
    val_str = str(data[k])
    if any(term in k.lower() or term in val_str.lower() for term in ["piano", "ftp", "site", "web", "ovh", "aruba", "cpanel", "hosting", "apache", "nginx"]):
        print(f"MATCH: {k} ->", val_str[:120])