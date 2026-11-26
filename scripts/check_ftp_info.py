import json, base64, hashlib
from pathlib import Path
from cryptography.fernet import Fernet

ENC_VAULT_PATH = Path("C:/Users/zava/Documents/AIBOX_VAULT_KEYS_ENCRYPTED.enc")
VAULT_PASSPHRASE = "AIBOX_SOVEREIGN_KEY_ZAVATTONI_GIACOMO_2026"

key = base64.urlsafe_b64encode(hashlib.sha256(VAULT_PASSPHRASE.encode()).digest())
raw = Fernet(key).decrypt(ENC_VAULT_PATH.read_bytes())
data = json.loads(raw.decode("utf-8"))
ftp_info = data.get("ftp_servers", {}).get("pianodivino", {})
print("FTP_INFO:", {k: ftp_info[k] for k in ftp_info if "pass" not in k.lower()})
cfg_path = Path(r"C:\Users\zava\.openclaw") / ftp_info.get("config_file", "")
print("CONFIG_PATH_EXISTS:", cfg_path, cfg_path.exists())