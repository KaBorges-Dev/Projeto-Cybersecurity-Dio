## Demonstração do Ransomware Simulado

Abaixo estão algumas imagens que mostram as etapas do desenvolvimento e da execução do projeto.

### 01 — Código gerador de arquivos

<img src="01-codigo-gerador.png" width="450">

Código responsável por criar a pasta `test_files` e gerar documentos fictícios que serão utilizados nos testes de criptografia.

### 02 — Execução do gerador de arquivos

<img src="02-execucao-gerador.png" width="850">

Demonstra a execução do script e a criação dos arquivos de teste, que servirão como base para a simulação.

### 03 — Código de criptografia

<img src="03-execucao-criptografia.png" width="350">

Apresenta a implementação da criptografia utilizando a biblioteca Fernet, incluindo a geração e o carregamento da chave e a criação de cópias criptografadas dos arquivos.

### 04 — Execução da criptografia

<img src="04-execucao-criptografia.png" width="650">

Mostra a execução do programa e a confirmação de que os arquivos de teste foram criptografados com sucesso.

### 05 — Arquivos criptografados

![Arquivos criptografados](images/ransoware/05-arquivos-criptografados.png)
<img src="05-arquvios-criptografados.png" width="650">

Exibe o conteúdo dos arquivos após a criptografia, demonstrando que os dados originais foram transformados em informações ilegíveis sem a chave correspondente.

### 06 — Código de descriptografia

![Código de descriptografia](images/ransoware/06-codigo-descriptografia.png)
<img src="06-codigo-descriptografia.png" width="650">

Apresenta o código responsável por utilizar a chave gerada anteriormente para descriptografar os arquivos e recuperar seu conteúdo original.

### 07 — Execução da descriptografia

![Execução da descriptografia](images/ransoware/07-execucao-descriptografia.png)
<img src="07-execucao-descriptografia.png" width="650">

Demonstra a execução do script de descriptografia e a verificação dos arquivos originais, concluindo a simulação de recuperação dos documentos.
