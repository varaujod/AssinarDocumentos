# importações de bibliotecas nativas do python
import sys
import os
from cryptography.hazmat.primitives import hashes, serialization
from cryptography.hazmat.primitives.asymmetric import rsa, padding
from cryptography.exceptions import InvalidSignature

arqChavePrivada = "chave_privada.pem"
arqChavePublica = "chave_publica.pem"

def gerarChaves():
    privateKey = rsa.generate_private_key(
        public_exponent = 65537,
        key_size = 2048,
    )

    publicKey = privateKey.publicKey()

    with open(arqChavePrivada, "wb") as f:
        f.write(
            privateKey.privateBytes(
                encoding = serialization.Encoding.PEM,
                format = serialization.PrivateFormat.PKCS8,
                encryptionAlgorithm = serialization.NoEncryption(),
            )
        )

    with open(arqChavePublica, "wb") as f:
        f.write(
            publicKey.publicBytes(
                encoding = serialization.Encoding.PEM,
                format = serialization.PublicFormat.SubjectPublicKeyInfo,
            )
        )

    print("Chaves pública e privada criadas com sucesso!!! :)")