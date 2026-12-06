import hashlib
import secrets


def derive_keystream(key: str, nonce_hex: str, length: int) -> bytes:
    out = bytearray()
    counter = 0
    while len(out) < length:
        block = hashlib.sha256(f"{key}:{nonce_hex}:{counter}".encode("utf-8")).digest()
        out.extend(block)
        counter += 1
    return bytes(out[:length])


def encrypt_xor(plaintext: str, key: str, nonce_hex: str | None = None) -> str:
    nonce = nonce_hex or secrets.token_hex(8)
    plain_bytes = plaintext.encode("utf-8")
    ks = derive_keystream(key, nonce, len(plain_bytes))
    cipher_bytes = bytes(p ^ k for p, k in zip(plain_bytes, ks))
    return f"{nonce}:{cipher_bytes.hex()}"


def decrypt_xor(stored: str, key: str) -> str:
    nonce, cipher_hex = stored.split(":", 1)
    cipher_bytes = bytes.fromhex(cipher_hex)
    ks = derive_keystream(key, nonce, len(cipher_bytes))
    plain_bytes = bytes(c ^ k for c, k in zip(cipher_bytes, ks))
    return plain_bytes.decode("utf-8", errors="replace")
