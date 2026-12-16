from cryptography.fernet import Fernet
import os

# 1. Gerar ou carregar a chave de criptografia

def GerarChave():
    if not os.path.exists("chave.key"):
        chave = Fernet.generate_key()

        with open("chave.key", "wb") as arquivo:
            arquivo.write(chave)

def CarregarChave():
    with open("chave.key", "rb") as arquivo:
        return arquivo.read()

# 2. Criptografar um arquivo de teste,
# criando uma cópia protegida

def CriptografarArquivo(arquivo, chave):
    f = Fernet(chave)

    with open(arquivo, "rb") as file:
        dados = file.read()

    dados_criptografados = f.encrypt(dados)

    destino = arquivo + ".encrypted"

    if os.path.exists(destino):
        print("Copia criptografada ja existe:", destino)
        return

    with open(destino, "wb") as file:
        file.write(dados_criptografados)

    print("Arquivo protegido:", destino)

# 3. Execução da demonstração

def main():
    GerarChave()
    chave = CarregarChave()

    arquivos = [
        "test_files/documento.txt",
        "test_files/anotacoes.txt"
    ]

    for arquivo in arquivos:
        if os.path.isfile(arquivo):
            CriptografarArquivo(arquivo, chave)

    print("Demonstracao de criptografia concluida!")

if __name__ == "__main__":
    main()
