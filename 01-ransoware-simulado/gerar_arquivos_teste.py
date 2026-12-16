import os

# Pasta onde ficarão os arquivos de teste
diretorio = "test_files"

# Cria a pasta caso ela ainda não exista
os.makedirs(diretorio, exist_ok=True)

# Conteúdo dos documentos fictícios
arquivos = {
    "documento.txt": "Documento fictício para teste de criptografia.",
    "anotacoes.txt": "Anotações do laboratório de cibersegurança DIO."
}

# Cria os arquivos sem sobrescrever os existentes
for nome, conteudo in arquivos.items():
    caminho = os.path.join(diretorio, nome)

    if not os.path.exists(caminho):
        with open(caminho, "w", encoding="utf-8") as arquivo:
            arquivo.write(conteudo)

print("Arquivos de teste preparados com sucesso!")