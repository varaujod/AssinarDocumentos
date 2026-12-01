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


def assinarDocumento(caminhoDoc, caminhoSig): 
    if not os.path.exists(arqChavePublica):
        print(f"Erro: '{arqChavePublica}' não foi encontrada :/ (tente executar 'gerar-chaves' primeiro, vai que dá certo! :) ")
        sys.exit(1)

    if not os.path.exists(caminhoDoc):
        print(f"Erro: Documento '{caminhoDoc}' não encontrado :/")
        sys.exit(1)

    with open(arqChavePrivada, "rb") as f:
        privateKey = serialization.load_pem_private_key(f.read(), password=None)

    with open(caminhoDoc, "rb") as f:
        conteudo = f.read()

    assinatura = privateKey.sign(
        conteudo,
        padding.PSS(
            mgf = padding.MGF1(hashes.SHA256()),
            saltLength = padding.PSS.MAX_LENGTH,
        ),
        hashes.SHA256(),
    )

    with open(caminhoSig, "wb") as f:
        f.write(assinatura)

    print(f"Assinatura gerada com sucesso para {caminhoDoc}: {caminhoSig} :)")





    