# Sistema RPC com Python (RPyC)

Atividade de sistema RPC em Python com a biblioteca RPyC.

**Nome:** João Victor Castelo Branco de Sena

---

### Instalação

Para instalar o RPyC, execute o comando abaixo no terminal:

    pip install rpyc

### Execução

O projeto possui dois arquivos principais:
* `servidor.py` — executa o servidor RPC.
* `cliente.py` — conecta ao servidor e permite realizar as operações.

**1. Executar o servidor**

Em um terminais execute:

    python servidor.py

**2. Executar o cliente**

Em outro terminal execute:

    python cliente.py

O cliente se conectará ao servidor e exibirá um menu com as operações disponíveis.

---

### Novidades

* Método para ordenar um vetor de inteiros
* Método para criar anagrama a partir de uma palavra
* Tratamento de erro e verificação de conexão ativa com o servidor antes das chamadas remotas
