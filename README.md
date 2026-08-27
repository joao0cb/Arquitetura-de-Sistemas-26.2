Sistema RPC com Python (RPyC)
Atividade de sistema RPC em Python com a biblioteca RPyC.

Nome: João Victor Castelo Branco de Sena

Instalação
Para instalar o RPyC, execute o comando abaixo:

Bash
pip install rpyc
Execução
O projeto possui dois arquivos principais:

servidor.py — executa o servidor RPC.

cliente.py — conecta ao servidor e permite realizar as operações.

1. Executar o servidor

Abra um terminal na pasta da atividade:

Bash
cd as_unicap-main/praticas/rpc_pratica
Em seguida, execute:

Bash
python servidor.py
2. Executar o cliente

Abra um segundo terminal no mesmo diretório e execute:

Bash
python cliente.py
O cliente se conectará ao servidor e exibirá um menu interativo com as operações disponíveis.

Novidades
Método para ordenar um vetor de inteiros

Método para criar anagrama a partir de uma palavra