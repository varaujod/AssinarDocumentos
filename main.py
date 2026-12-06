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
        public_exponent=65537,
        key_size=2048,
    )

    publicKey = privateKey.public_key()

    with open(arqChavePrivada, "wb") as f:
        f.write(
            privateKey.private_bytes(
                encoding=serialization.Encoding.PEM,
                format=serialization.PrivateFormat.PKCS8,
                encryption_algorithm=serialization.NoEncryption(),
            )
        )

    with open(arqChavePublica, "wb") as f:
        f.write(
            publicKey.public_bytes(
                encoding=serialization.Encoding.PEM,
                format=serialization.PublicFormat.SubjectPublicKeyInfo,
            )
        )

    print("Chaves pública e privada criadas com sucesso")


def assinarDocumento(caminhoDoc, caminhoSig):
    if not os.path.exists(arqChavePrivada):
        print(f"Erro: '{arqChavePrivada}' não encontrada. Execute 'gerar-chaves' primeiro.")
        sys.exit(1)

    if not os.path.exists(caminhoDoc):
        print(f"Erro: Documento '{caminhoDoc}' não encontrado.")
        sys.exit(1)

    with open(arqChavePrivada, "rb") as f:
        privateKey = serialization.load_pem_private_key(f.read(), password=None)

    with open(caminhoDoc, "rb") as f:
        conteudo = f.read()

    assinatura = privateKey.sign(
        conteudo,
        padding.PSS(
            mgf=padding.MGF1(hashes.SHA256()),
            salt_length=padding.PSS.MAX_LENGTH,
        ),
        hashes.SHA256(),
    )

    with open(caminhoSig, "wb") as f:
        f.write(assinatura)

    print(f"Assinatura gerada com sucesso para {caminhoDoc}: {caminhoSig}")


def verificarAssinatura(caminhoDoc, caminhoSig):
    if not os.path.exists(arqChavePublica):
        print(f"Erro: '{arqChavePublica}' não encontrada. Execute 'gerar-chaves' primeiro.")
        sys.exit(1)

    if not os.path.exists(caminhoDoc):
        print(f"Erro: Documento '{caminhoDoc}' não encontrado.")
        sys.exit(1)

    if not os.path.exists(caminhoSig):
        print(f"Erro: Arquivo de assinatura '{caminhoSig}' não encontrado.")
        sys.exit(1)

    with open(arqChavePublica, "rb") as f:
        publicKey = serialization.load_pem_public_key(f.read())

    with open(caminhoDoc, "rb") as f:
        conteudo = f.read()

    with open(caminhoSig, "rb") as f:
        assinatura = f.read()

    try:
        publicKey.verify(
            assinatura,
            conteudo,
            padding.PSS(
                mgf=padding.MGF1(hashes.SHA256()),
                salt_length=padding.PSS.MAX_LENGTH,
            ),
            hashes.SHA256(),
        )
        print(f"Assinatura Válida para {caminhoDoc}")
    except InvalidSignature:
        print(f"Assinatura Inválida para {caminhoDoc}")


def main():
    if len(sys.argv) < 2:
        print("Uso:")
        print("  python main.py gerar-chaves")
        print("  python main.py assinar <documento.txt> <assinatura.sig>")
        print("  python main.py verificar <documento.txt> <assinatura.sig>")
        sys.exit(1)

    comando = sys.argv[1].lower()

    if comando == "gerar-chaves":
        gerarChaves()
    elif comando == "assinar":
        if len(sys.argv) != 4:
            print("Erro: Informe o documento e o arquivo de saída da assinatura.")
            print("Exemplo: python main.py assinar documento.txt assinatura.sig")
            sys.exit(1)
        assinarDocumento(sys.argv[2], sys.argv[3])
    elif comando == "verificar":
        if len(sys.argv) != 4:
            print("Erro: Informe o documento e o arquivo de assinatura.")
            print("Exemplo: python main.py verificar documento.txt assinatura.sig")
            sys.exit(1)
        verificarAssinatura(sys.argv[2], sys.argv[3])
    else:
        print(f"Comando desconhecido: '{comando}'")
        sys.exit(1)


if __name__ == "__main__":
    main()



    