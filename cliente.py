import time
import rpyc

ENDERECO_SERVIDOR = "localhost"
PORTA_SERVIDOR = 18861

def criar_lista_numeros():
    lista_valores = []

    qtd_elementos = int(input("Digite o tamanho do vetor: "))

    for indice in range(qtd_elementos):
        valor_digitado = int(input(f"Digite o {indice + 1}º número: "))
        lista_valores.append(valor_digitado)

    return lista_valores


def exibir_menu():
    print("\n=== CLIENTE RPC ===")
    print("1 - Somar dois números")
    print("2 - Converter texto para maiúsculas")
    print("3 - Adicionar item na lista remota")
    print("4 - Listar itens da lista remota")
    print("5 - Limpar lista remota")
    print("6 - Chamada lenta (RPC síncrono)")
    print("7 - ordenar vetor int")
    print("8 - criando anagrama")
    print("0 - Sair")

def verificar_conexao(conexao_atual):
    try:
        conexao_atual.root.get_service_name()
        return True

    except Exception:
        print("Servidor não está conectado.")
        return False

def iniciar_cliente():
    try:
        cliente_rpc = rpyc.connect(ENDERECO_SERVIDOR, PORTA_SERVIDOR)
        print(f"Conectado ao servidor {ENDERECO_SERVIDOR}:{PORTA_SERVIDOR}")
    except Exception as erro_conexao:
        print("Não foi possível conectar ao servidor.")
        print(f"Erro: {erro_conexao}")
        return

    while True:
        
        exibir_menu()
        escolha_usuario = input("Escolha uma opção: ").strip()

        try:
            if escolha_usuario == "1":
                if not verificar_conexao(cliente_rpc):
                    continue
                num1 = int(input("Digite o primeiro número: "))
                num2 = int(input("Digite o segundo número: "))
                retorno_servidor = cliente_rpc.root.somar(num1, num2)
                print(f"Resultado remoto: {retorno_servidor}")

            elif escolha_usuario == "2":
                if not verificar_conexao(cliente_rpc):
                    continue
                string_entrada = input("Digite um texto: ")
                retorno_servidor = cliente_rpc.root.maiusculas(string_entrada)
                print(f"Resultado remoto: {retorno_servidor}")

            elif escolha_usuario == "3":
                if not verificar_conexao(cliente_rpc):
                    continue
                novo_elemento = input("Digite o item a adicionar: ")
                retorno_servidor = cliente_rpc.root.adicionar_item(novo_elemento)
                print(f"Lista remota atual: {retorno_servidor}")

            elif escolha_usuario == "4":
                if not verificar_conexao(cliente_rpc):
                    continue
                retorno_servidor = cliente_rpc.root.listar_itens()
                print(f"Lista remota atual: {retorno_servidor}")

            elif escolha_usuario == "5":
                if not verificar_conexao(cliente_rpc):
                    continue
                retorno_servidor = cliente_rpc.root.limpar_itens()
                print(f"Lista remota após limpeza: {retorno_servidor}")

            elif escolha_usuario == "6":
                if not verificar_conexao(cliente_rpc):
                    continue
                tempo_espera = int(input("Quantos segundos o servidor deve demorar? "))
                tempo_inicial = time.time()
                retorno_servidor = cliente_rpc.root.demorar(tempo_espera)
                tempo_final = time.time()

                print(retorno_servidor)
                print(f"Tempo total de espera no cliente: {tempo_final - tempo_inicial:.2f} s")

            elif escolha_usuario == "7":
                if not verificar_conexao(cliente_rpc):
                    continue
                array_desordenado = criar_lista_numeros()
                print("Vetor original:", array_desordenado)
                array_resultante = cliente_rpc.root.ordenar_int(array_desordenado)
                print("Vetor ordenado:", array_resultante)
            
            elif escolha_usuario == "8":
                if not verificar_conexao(cliente_rpc):
                    continue
                termo_base = input("Digite uma palavra: ")
                resultado_anagrama = cliente_rpc.root.anagrama(termo_base)
                print(f"O anagrama da palavra {termo_base} é {resultado_anagrama}")
                
            elif escolha_usuario == "0":
                print("Encerrando cliente.")
                cliente_rpc.close()
                break
            
            else:
                print("Opção inválida.")

        except EOFError:
            print("\nConexão encerrada.")
            break
        except Exception as erro_chamada:
            print(f"Erro durante a chamada remota: {erro_chamada}")


if __name__ == "__main__":
    iniciar_cliente()