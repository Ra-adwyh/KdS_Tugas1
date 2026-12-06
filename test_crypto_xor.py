import unittest
from crypto_xor import decrypt_xor, encrypt_xor


class TestStreamXor(unittest.TestCase):
    def test_roundtrip(self):
        key = "HMIF-2026-KETUA-KUNCI"
        msg = "drive://HMIF-2026/LPJ-Seminar-Web.pdf"
        stored = encrypt_xor(msg, key, nonce_hex="0102030405060708")
        self.assertEqual(decrypt_xor(stored, key), msg)

    def test_unique_nonce_changes_ciphertext(self):
        key = "HMIF-2026-KETUA-KUNCI"
        c1 = encrypt_xor("2306101421", key)
        c2 = encrypt_xor("2306101421", key)
        self.assertNotEqual(c1, c2)


if __name__ == "__main__":
    unittest.main()
