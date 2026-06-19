# filepath: src/services/crypto.py

"""App-level symmetric encryption for sensitive KYC proof bytes.

Fernet (AES-128-CBC + HMAC authentication) over the proof blob bytes. The key
comes from PROOF_ENCRYPTION_KEY when set; otherwise it is derived deterministically
from SECRET_KEY so dev/test work without a separate secret. PRODUCTION should set
a dedicated PROOF_ENCRYPTION_KEY (a urlsafe-base64 32-byte Fernet key) so it can
be rotated independently of SECRET_KEY.

SCOPE: the proof BYTES only (ID photos / selfies). The extracted attributes
(VerificationData.field_value) are deliberately NOT encrypted here — matching and
the operator dashboard filter on them in SQL, which encryption would break, and
they are low-sensitivity strings. The backend is the decryption point: the bytes
sit encrypted at rest and are decrypted only when served to an operator/dashboard.
"""

import base64
import hashlib

from cryptography.fernet import Fernet

from config import settings


def _fernet() -> Fernet:
    key = settings.PROOF_ENCRYPTION_KEY
    if not key:
        # Derive a valid Fernet key from SECRET_KEY (dev/test convenience).
        key = base64.urlsafe_b64encode(
            hashlib.sha256(settings.SECRET_KEY.encode()).digest()
        ).decode()
    return Fernet(key)


def encrypt(plaintext: bytes) -> bytes:
    """Encrypt proof bytes for storage at rest."""
    return _fernet().encrypt(plaintext)


def decrypt(ciphertext: bytes) -> bytes:
    """Decrypt proof bytes for an operator/dashboard view."""
    return _fernet().decrypt(ciphertext)
