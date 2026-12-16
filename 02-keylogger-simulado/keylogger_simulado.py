# Keylogger Simulado - Projeto DIO
# Demonstração de registro de texto digitado voluntariamente

def main():
    print("=== Keylogger Simulado ===")
    print("Digite um texto de teste.")
    print("O programa registrará somente o texto informado aqui.\n")

    entrada = input("Digite sua mensagem: ")

    with open("registro_teste.txt", "a", encoding="utf-8") as arquivo:
        arquivo.write(entrada + "\n")

    print("\nRegistro de teste salvo com sucesso!")
    
if __name__ == "__main__":
    main()
