import os
import base64

from cryptography.hazmat.primitives.ciphers.aead import AESGCM

KEY = b"12345678901234567890123456789012"

aesgcm = AESGCM(KEY)

def encrypt_data(data):

    nonce = os.urandom(12)

    encrypted = aesgcm.encrypt(
        nonce,
        data.encode(),
        None
    )

    return base64.b64encode(
        nonce + encrypted
    ).decode()

def decrypt_data(encrypted_data):

    raw = base64.b64decode(
        encrypted_data.encode()
    )

    nonce = raw[:12]

    ciphertext = raw[12:]

    decrypted = aesgcm.decrypt(
        nonce,
        ciphertext,
        None
    )

    return decrypted.decode()