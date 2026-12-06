# Assinador e Verificador de Documentos Digitais

Aplicação de linha de comando (CLI) desenvolvida em Python para geração de par de chaves assimétricas (RSA 2048 bits), assinatura digital (SHA-256 com padding PSS) e verificação de integridade e autenticidade de documentos.

Atividade referente ao **Slide 3.6 — Exercício 1** da disciplina de **Segurança da Informação** — Análise e Desenvolvimento de Sistemas (IFSP — Campus Boituva).

---

## Integrantes do Grupo

* **Bruna Serra Amorim**
* **Vinicius Araujo**

---

## Pré-requisitos e Instalação

É necessário ter o **Python 3.8+** instalado. Na raiz do projeto, instale a biblioteca `cryptography` listada no `requirements.txt`:

```bash
pip install -r requirements.txt
```

*(Caso o comando `pip` não esteja diretamente no PATH do sistema, execute `python -m pip install -r requirements.txt`)*

---

## Sintaxe de Execução

Execute os comandos via terminal dentro do diretório onde se encontra o arquivo `main.py`:

### 1. Gerar par de chaves (pública e privada)
Cria os arquivos `chave_privada.pem` e `chave_publica.pem` na pasta atual:

```bash
python main.py gerar-chaves
```

### 2. Assinar um documento
Gera o arquivo de assinatura digital a partir do documento informado utilizando a chave privada:

```bash
python main.py assinar <documento.txt> <assinatura.sig>
```

**Exemplo:**
```bash
python main.py assinar documento.txt assinatura.sig
```

### 3. Verificar assinatura de um documento
Verifica se o documento permanece íntegro e se a assinatura corresponde à chave pública:

```bash
python main.py verificar <documento.txt> <assinatura.sig>
```

**Exemplo:**
```bash
python main.py verificar documento.txt assinatura.sig
```
