from cryptography.fernet import Fernet
import os

# Carregar a chave de criptografia
def CarregarChave():
    with open("chave.key", "rb") as arquivo:
        return arquivo.read()

# Descriptografar uma cópia de teste
def DescriptografarArquivo(arquivo, chave):
    f = Fernet(chave)

    with open(arquivo, "rb") as file:
        dados = file.read()

    dados_originais = f.decrypt(dados)

    destino = arquivo.replace(".encrypted", "")

    if os.path.exists(destino):
        print("Arquivo original ja existe:", destino)
        return

    with open(destino, "wb") as file:
        file.write(dados_originais)

    print("Arquivo recuperado:", destino)

# Execução da demonstração
def main():
    chave = CarregarChave()

    arquivos = [
        "test_files/documento.txt.encrypted",
        "test_files/anotacoes.txt.encrypted"
    ]

    for arquivo in arquivos:
        if os.path.isfile(arquivo):
            DescriptografarArquivo(arquivo, chave)

    print("Demonstracao de descriptografia concluida!")

if __name__ == "__main__":
    main()